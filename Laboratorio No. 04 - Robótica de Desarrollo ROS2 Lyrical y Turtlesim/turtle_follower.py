#!/usr/bin/env python3
"""turtle_follower.py - Nodo 'turtle_follower' del Laboratorio 04 (ROS 2 Lyrical Luth).

Crea turtle2 con el servicio /spawn y la hace seguir a turtle1 con un
controlador proporcional sobre la distancia y el error de orientación.
"""
import math

import rclpy
from geometry_msgs.msg import Twist
from rclpy.node import Node
from turtlesim_msgs.msg import Pose
from turtlesim_msgs.srv import Spawn


def wrap(angle):
    """Normaliza un ángulo al rango [-pi, pi]."""
    return math.atan2(math.sin(angle), math.cos(angle))


def clamp(value, limit):
    return max(-limit, min(limit, value))


def follow_command(leader, follower, k_lin=1.5, k_ang=4.0, k_theta=2.0,
                   dist_stop=0.5, v_max=3.0, w_max=4.0):
    """Calcula (v, w) para que 'follower' se acerque a 'leader'.

    leader y follower son (x, y, theta). Tres casos:
      1. Muy cerca: se detiene y copia la orientación del líder.
      2. Muy desalineado: gira sobre su eje sin avanzar.
      3. Alineado: avanza proporcional a la distancia y corrige el rumbo.
    """
    lx, ly, ltheta = leader
    fx, fy, ftheta = follower
    dx, dy = lx - fx, ly - fy
    dist = math.hypot(dx, dy)
    if dist < dist_stop:
        return 0.0, clamp(k_theta * wrap(ltheta - ftheta), w_max)
    err = wrap(math.atan2(dy, dx) - ftheta)
    if abs(err) > 1.2:
        return 0.0, clamp(k_ang * err, w_max)
    v = clamp(k_lin * dist * max(0.25, math.cos(err)), v_max)
    return v, clamp(k_ang * err, w_max)


class TurtleFollower(Node):
    def __init__(self):
        super().__init__('turtle_follower')
        self.declare_parameter('spawn_x', 2.0)
        self.declare_parameter('spawn_y', 2.0)
        self.declare_parameter('k_lin', 1.5)
        self.declare_parameter('k_ang', 4.0)
        self.declare_parameter('dist_stop', 0.5)

        self.spawn_cli = self.create_client(Spawn, '/spawn')
        self.cmd_pub = self.create_publisher(Twist, '/turtle2/cmd_vel', 10)
        self.create_subscription(Pose, '/turtle1/pose', self.on_leader, 10)
        self.create_subscription(Pose, '/turtle2/pose', self.on_follower, 10)
        self.leader = None
        self.follower = None
        self.spawn_sent = False
        self.create_timer(0.5, self.try_spawn)
        self.create_timer(0.05, self.control_loop)

    def on_leader(self, msg):
        self.leader = (msg.x, msg.y, msg.theta)

    def on_follower(self, msg):
        self.follower = (msg.x, msg.y, msg.theta)

    def try_spawn(self):
        """Crea turtle2 cuando /spawn está disponible, sin bloquear el nodo."""
        if self.spawn_sent:
            return
        if not self.spawn_cli.service_is_ready():
            self.get_logger().info('Esperando el servicio /spawn...')
            return
        req = Spawn.Request()
        req.x = float(self.get_parameter('spawn_x').value)
        req.y = float(self.get_parameter('spawn_y').value)
        req.theta = 0.0
        req.name = 'turtle2'
        self.spawn_sent = True
        self.spawn_cli.call_async(req).add_done_callback(self.on_spawn)

    def on_spawn(self, future):
        try:
            self.get_logger().info(f'turtle2 creada: {future.result().name}')
        except Exception as exc:        # p. ej. turtle2 ya existe
            self.get_logger().warn(f'No se pudo crear turtle2 ({exc}); '
                                   'se asume que ya existe.')

    def control_loop(self):
        if self.leader is None or self.follower is None:
            return
        v, w = follow_command(
            self.leader, self.follower,
            k_lin=self.get_parameter('k_lin').value,
            k_ang=self.get_parameter('k_ang').value,
            dist_stop=self.get_parameter('dist_stop').value)
        msg = Twist()
        msg.linear.x, msg.angular.z = float(v), float(w)
        self.cmd_pub.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = TurtleFollower()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        if rclpy.ok():
            node.cmd_pub.publish(Twist())
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
