#!/usr/bin/env python3
"""move_turtle.py - Nodo 'turtle_controller' del Laboratorio 04 (ROS 2 Lyrical Luth).

Controla turtle1 desde el teclado (sin turtle_teleop_key), ejecuta figuras,
letras y una trayectoria automática. Ninguna rutina bloquea el nodo: cada
trayectoria se convierte en una lista de pasos que un temporizador consume
a 20 Hz.

Teclas:
  Flechas  movimiento manual        S  cuadrado        T  triángulo
  A  patrulla automática            R  reiniciar      P  lápiz on/off
  M, F, C  letras (adaptar a las iniciales del equipo)
  Q  detener todo                   X  salir
"""
import math
import os
import select
import sys
import termios
import tty
from collections import deque

import rclpy
from geometry_msgs.msg import Twist
from rclpy.node import Node
from std_srvs.srv import Empty
from turtlesim_msgs.msg import Pose
from turtlesim_msgs.srv import SetPen, TeleportAbsolute

# --------------------------------------------------------------------------
# Parámetros
# --------------------------------------------------------------------------
DT = 0.05                  # periodo del lazo de control [s] (20 Hz)
V_MANUAL = 2.0             # velocidad lineal manual [m/s de turtlesim]
W_MANUAL = 2.0             # velocidad angular manual [rad/s]
KEY_HOLD = 0.25            # una tecla mantiene el movimiento este tiempo [s]
V_AUTO = 2.0               # velocidad lineal de las figuras
W_AUTO = math.pi / 2       # velocidad angular de las figuras [rad/s]
WORLD = 11.0889            # lado de la ventana de turtlesim
MARGIN = 1.0               # distancia al borde que activa la evasión
CENTER = (WORLD / 2.0, WORLD / 2.0)
ARROWS = {'A': 'up', 'B': 'down', 'C': 'right', 'D': 'left'}


def wrap(angle):
    """Normaliza un ángulo al rango [-pi, pi]."""
    return math.atan2(math.sin(angle), math.cos(angle))


# --------------------------------------------------------------------------
# Constructor de trayectorias (lógica pura, sin ROS)
# --------------------------------------------------------------------------
class Path:
    """Lista de pasos ('mv', v, w, ticks) y ('call', funcion).

    Cada paso 'mv' aplica (v, w) durante 'ticks' ciclos de DT. Los valores se
    ajustan para que la distancia o el ángulo sean exactos pese a cuantizar
    el tiempo en ciclos.
    """

    def __init__(self, heading=0.0):
        self.steps = []
        self.heading = heading     # orientación estimada al construir la ruta

    def forward(self, dist, v=V_AUTO):
        ticks = max(1, round(abs(dist) / v / DT))
        self.steps.append(('mv', dist / (ticks * DT), 0.0, ticks))
        return self

    def turn(self, angle):
        """Gira 'angle' rad (positivo = antihorario)."""
        if abs(angle) < 1e-9:
            return self
        ticks = max(1, round(abs(angle) / W_AUTO / DT))
        self.steps.append(('mv', 0.0, angle / (ticks * DT), ticks))
        self.heading = wrap(self.heading + angle)
        return self

    def face(self, heading):
        """Gira por el camino más corto hasta la orientación absoluta dada."""
        return self.turn(wrap(heading - self.heading))

    def arc(self, radius, angle, v=V_AUTO):
        """Arco de circunferencia; 'angle' > 0 es antihorario."""
        length = abs(radius * angle)
        ticks = max(1, round(length / v / DT))
        self.steps.append(('mv', length / (ticks * DT),
                           angle / (ticks * DT), ticks))
        self.heading = wrap(self.heading + angle)
        return self

    def wait(self, ticks=4):
        self.steps.append(('mv', 0.0, 0.0, ticks))
        return self

    def call(self, fn):
        self.steps.append(('call', fn))
        return self


def square(side=2.0):
    path = Path()
    for _ in range(4):
        path.forward(side).turn(math.pi / 2)
    return path


def triangle(side=2.0):
    path = Path()
    for _ in range(3):
        path.forward(side).turn(2.0 * math.pi / 3.0)   # ángulo externo: 120 grados
    return path

def letter_d(path, s):
    h = 2.0 * s

    # Tallo vertical
    path.face(math.pi / 2).forward(h)

    # Curva hacia la derecha para cerrar la D
    path.face(0.0).arc(h / 2, -math.pi)


def letter_f(path, s):
    h, w = 2.0 * s, 1.0 * s

    path.face(math.pi / 2).forward(h)
    path.face(0.0).forward(w)
    path.face(math.pi).forward(w)
    path.face(-math.pi / 2).forward(h / 2)
    path.face(0.0).forward(0.8 * w)


def letter_a(path, s):
    h, w = 2.0 * s, 1.2 * s

    angle = math.atan2(h, w / 2)
    diag = math.hypot(h, w / 2)

    # Primera diagonal
    path.face(angle).forward(diag)

    # Segunda diagonal
    path.face(-angle).forward(diag)

    # Subir hasta la mitad del lado derecho
    path.face(math.pi / 2).forward(h / 2)

    # Barra horizontal central
    path.face(math.pi).forward(w)


def letter_z(path, s):
    h, w = 2.0 * s, 1.2 * s

    diag = math.hypot(w, h)

    # Barra superior
    path.face(0.0).forward(w)

    # Diagonal descendente
    path.face(math.atan2(-h, -w)).forward(diag)

    # Barra inferior
    path.face(0.0).forward(w)


# tecla -> (función de dibujo, posición inicial, escala)
LETTERS = {
    'd': (letter_d, (2.2, 7.0), 1.0),
    'g': (letter_f, (7.2, 7.0), 1.0),
    'h': (letter_a, (2.2, 1.5), 1.0),
    'z': (letter_z, (7.2, 3.5), 1.0),
}


# --------------------------------------------------------------------------
# Patrulla automática (lógica pura)
# --------------------------------------------------------------------------
def patrol_command(x, y, theta, avoiding):
    """Devuelve (v, w, avoiding). Gira hacia el centro al acercarse a un borde."""
    near_edge = (x < MARGIN or x > WORLD - MARGIN or
                 y < MARGIN or y > WORLD - MARGIN)
    if near_edge or avoiding:
        target = math.atan2(CENTER[1] - y, CENTER[0] - x)
        err = wrap(target - theta)
        if abs(err) > 0.2:
            return 0.0, max(-2.5, min(2.5, 3.0 * err)), True
        return 1.5, 0.0, False
    return 2.0, 0.6, False


# --------------------------------------------------------------------------
# Teclado no bloqueante
# --------------------------------------------------------------------------
def read_keys():
    """Devuelve las teclas pendientes en stdin sin esperar."""
    fd = sys.stdin.fileno()
    keys = []
    while select.select([fd], [], [], 0)[0]:
        data = os.read(fd, 32).decode(errors='ignore')
        if not data:
            break
        i = 0
        while i < len(data):
            if data.startswith('\x1b[', i) and i + 2 < len(data):
                keys.append(ARROWS.get(data[i + 2], ''))
                i += 3
            else:
                keys.append(data[i].lower())
                i += 1
    return [k for k in keys if k]


# --------------------------------------------------------------------------
# Nodo
# --------------------------------------------------------------------------
class TurtleController(Node):
    def __init__(self):
        super().__init__('turtle_controller')
        self.cmd_pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.create_subscription(Pose, '/turtle1/pose', self.on_pose, 10)
        self.pen_cli = self.create_client(SetPen, '/turtle1/set_pen')
        self.tp_cli = self.create_client(TeleportAbsolute,
                                         '/turtle1/teleport_absolute')
        self.clear_cli = self.create_client(Empty, '/clear')

        self.pose = None
        self.mode = 'MANUAL'            # MANUAL | PATH | AUTO
        self.steps = deque()
        self.current = (0.0, 0.0)
        self.ticks_left = 0
        self.manual = (0.0, 0.0)
        self.manual_until = 0.0
        self.avoiding = False
        self.pen_on = True
        self.running = True
        self.create_timer(DT, self.control_loop)
        self.get_logger().info('Listo. Flechas para mover; S T A R P M F C Q; X sale.')

    # ---- callbacks y utilidades --------------------------------------
    def on_pose(self, msg):
        self.pose = msg

    def now(self):
        return self.get_clock().now().nanoseconds * 1e-9

    def publish(self, v, w):
        msg = Twist()
        msg.linear.x = float(v)
        msg.angular.z = float(w)
        self.cmd_pub.publish(msg)

    def stop_turtle(self):
        self.mode = 'MANUAL'
        self.steps.clear()
        self.ticks_left = 0
        self.manual_until = 0.0
        self.avoiding = False
        self.publish(0.0, 0.0)

    # ---- servicios (asíncronos) --------------------------------------
    def set_pen(self, on):
        if not self.pen_cli.service_is_ready():
            self.get_logger().warn('/turtle1/set_pen no disponible')
            return
        req = SetPen.Request()
        req.r, req.g, req.b, req.width = 255, 255, 255, 3
        req.off = 0 if on else 1
        self.pen_cli.call_async(req)

    def teleport(self, x, y, theta=0.0):
        if not self.tp_cli.service_is_ready():
            self.get_logger().warn('/turtle1/teleport_absolute no disponible')
            return
        req = TeleportAbsolute.Request()
        req.x, req.y, req.theta = float(x), float(y), float(theta)
        self.tp_cli.call_async(req)

    # ---- inicio de rutinas -------------------------------------------
    def start_path(self, path):
        self.stop_turtle()
        self.steps = deque(path.steps)
        self.mode = 'PATH'

    def start_letter(self, key):
        draw, (x0, y0), scale = LETTERS[key]
        path = Path(heading=0.0)
        path.call(lambda: self.set_pen(False)).wait()
        path.call(lambda: self.teleport(x0, y0, 0.0)).wait()
        path.call(lambda: self.set_pen(self.pen_on)).wait()
        draw(path, scale)
        self.start_path(path)

    def start_reset(self):
        path = Path()
        path.call(lambda: self.set_pen(False)).wait()
        path.call(lambda: self.teleport(CENTER[0], CENTER[1], 0.0)).wait()
        path.call(lambda: self.set_pen(self.pen_on))
        self.start_path(path)

    # ---- teclado -----------------------------------------------------
    def handle_key(self, key):
        moves = {'up': (V_MANUAL, 0.0), 'down': (-V_MANUAL, 0.0),
                 'left': (0.0, W_MANUAL), 'right': (0.0, -W_MANUAL)}
        if key in moves:
            self.stop_turtle()
            self.manual = moves[key]
            self.manual_until = self.now() + KEY_HOLD
        elif key == 'q':
            self.stop_turtle()
        elif key == 'x':
            self.stop_turtle()
            self.running = False
        elif key == 'p':
            self.pen_on = not self.pen_on
            self.set_pen(self.pen_on)
            self.get_logger().info(f'Lápiz {"activado" if self.pen_on else "desactivado"}')
        elif self.pose is None:
            self.get_logger().warn('Aún no llega /turtle1/pose; ¿turtlesim está activo?')
        elif key == 's':
            self.start_path(square())
        elif key == 't':
            self.start_path(triangle())
        elif key == 'a':
            self.stop_turtle()
            self.mode = 'AUTO'
        elif key == 'r':
            self.start_reset()
        elif key in LETTERS:
            self.start_letter(key)

    # ---- lazo principal ----------------------------------------------
    def path_tick(self):
        while self.ticks_left == 0:
            if not self.steps:
                self.mode = 'MANUAL'
                return 0.0, 0.0
            step = self.steps.popleft()
            if step[0] == 'call':
                step[1]()
            else:
                self.current = (step[1], step[2])
                self.ticks_left = step[3]
        self.ticks_left -= 1
        return self.current

    def control_loop(self):
        for key in read_keys():
            self.handle_key(key)
        v, w = 0.0, 0.0
        if self.mode == 'PATH':
            v, w = self.path_tick()
        elif self.mode == 'AUTO' and self.pose is not None:
            v, w, self.avoiding = patrol_command(
                self.pose.x, self.pose.y, self.pose.theta, self.avoiding)
        elif self.now() < self.manual_until:
            v, w = self.manual
        self.publish(v, w)


def main(args=None):
    if not sys.stdin.isatty():
        print('Este nodo necesita una terminal interactiva.')
        return
    rclpy.init(args=args)
    node = TurtleController()
    fd = sys.stdin.fileno()
    saved = termios.tcgetattr(fd)
    try:
        tty.setcbreak(fd)
        while rclpy.ok() and node.running:
            rclpy.spin_once(node, timeout_sec=DT)
    except KeyboardInterrupt:
        pass
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, saved)
        if rclpy.ok():
            node.stop_turtle()
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
