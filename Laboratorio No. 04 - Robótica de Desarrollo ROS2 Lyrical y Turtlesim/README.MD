

<div align="center">
<picture>
    <source srcset="https://imgur.com/5bYAzsb.png" media="(prefers-color-scheme: dark)">
    <source srcset="https://imgur.com/Os03JoE.png" media="(prefers-color-scheme: light)">
    <img src="https://imgur.com/Os03JoE.png" alt="Escudo UNAL" width="350px">
</picture>
<h3>Curso de Robótica 2026-II</h3>
<h1>Laboratorio No. 04</h1>
<h2>Robótica de Desarrollo: Intro a ROS 2 Lyrical Luth — Turtlesim</h2>
<h3>ROS 2 Lyrical Luth · Ubuntu 26.04 LTS</h3>
<h4>Profesores: Pedro Fabián Cárdenas Herrera · Manuel Felipe Carranza Montenegro</h4>
<p>
  <img alt="Ubuntu 26.04 LTS" src="https://img.shields.io/badge/Ubuntu-26.04%20LTS-E95420?logo=ubuntu&logoColor=white">
  <img alt="ROS 2 Lyrical" src="https://img.shields.io/badge/ROS%202-Lyrical-22314E?logo=ros&logoColor=white">
  <img alt="Python" src="https://img.shields.io/badge/Lenguaje-Python-3776AB?logo=python&logoColor=white">
  <img alt="turtlesim" src="https://img.shields.io/badge/Simulador-turtlesim-2ea44f">
  <img alt="Paquete" src="https://img.shields.io/badge/Package-my__turtle__controller-2ea44f">
</p>
</div>

---

## Integrantes

| Nombre |  Aporte en el laboratorio |
|---|---|
| Diego Fernandez |  control manual y figuras |
| Alejandro Zapata |  rutinas automaticas y arquitectura |

---

## Tabla de contenidos

1. [Descripción general del laboratorio](#1-descripción-general-del-laboratorio)
3. [Familiarización con la consola de Linux](#3-familiarización-con-la-consola-de-linux)
4. [Control manual de la tortuga](#4-control-manual-de-la-tortuga)
5. [Acciones complementarias y trayectorias automáticas](#5-acciones-complementarias-y-trayectorias-automáticas)
6. [Dibujo de letras personalizadas](#6-dibujo-de-letras-personalizadas)
7. [Sistema líder-seguidor con dos tortugas](#7-sistema-líder-seguidor-con-dos-tortugas)
8. [Nodos, tópicos y servicios utilizados](#8-nodos-tópicos-y-servicios-utilizados)
9. [Verificación de la arquitectura ROS 2](#9-verificación-de-la-arquitectura-ros-2)
10. [Diagrama de flujo](#10-diagrama-de-flujo)
11. [Código fuente](#11-código-fuente)
12. [Evidencias de funcionamiento](#12-evidencias-de-funcionamiento)
13. [Video explicativo](#13-video-explicativo)
14. [Conclusiones](#14-conclusiones)

16. [Referencias](#referencias)

---

## 1. Descripción general del laboratorio

Este laboratorio introduce ROS 2 Lyrical Luth con el simulador **turtlesim**. Se desarrolló un paquete Python (`my_turtle_controller`) con dos nodos propios basados en `rclpy`:

- **`turtle_controller`** (`move_turtle.py`): lee el teclado, controla `turtle1`, ejecuta figuras, letras y una trayectoria automática.
- **`turtle_follower`** (`turtle_follower.py`): crea `turtle2` con el servicio `/spawn` y la hace seguir a `turtle1`.

### Objetivos

- Conocer y explicar los conceptos básicos de ROS 2: nodos, tópicos, servicios y herramientas de inspección.
- Usar los comandos fundamentales de Linux en Ubuntu 26.04 LTS.
- Conectar nodos de ROS 2 Lyrical Luth con Python e implementar nodos propios con publicación, suscripción y servicios.
- Analizar la arquitectura de comunicación de la aplicación con `ros2` CLI y `rqt_graph`.



### Entorno

| Parámetro | Valor |
|---|---|
| Sistema operativo | Ubuntu 26.04 LTS (Resolute Raccoon) |
| Distribución ROS 2 | Lyrical Luth (LTS) |
| Lenguaje | Python 3 con `rclpy` (3.14 en Ubuntu 26.04; Lyrical admite de 3.12 a 3.14) |
| Compilación | `colcon` (`ament_python`) |
| Simulador | `turtlesim` |
| Dependencias del paquete | `rclpy`, `geometry_msgs`, `std_srvs`, `turtlesim_msgs` |


---

| Archivo | Descripción |
|---|---|
| `move_turtle.py` | Teclado, control manual, figuras, letras, patrulla, lápiz y reinicio de `turtle1`. |
| `turtle_follower.py` | Crea `turtle2` con `/spawn` y calcula el seguimiento de `turtle1`. |
| `setup.py` | Registra los ejecutables en `entry_points` e instala los archivos de lanzamiento. |
| `package.xml` | Declara las dependencias, incluida `turtlesim_msgs`. |

 

### Creación del paquete y compilación

El paquete está incluido en `src/my_turtle_controller`.

En `setup.py`:

```python
entry_points={
    'console_scripts': [
        'move_turtle = my_turtle_controller.move_turtle:main',
        'turtle_follower = my_turtle_controller.turtle_follower:main',
    ],
},
```

Compilación con el script a mano:

```bash
source /opt/ros/lyrical/setup.bash
source ~/ros2_ws/install/setup.bash
```

### Ejecución



O con los comandos de ROS 2 directamente:

```bash
# Terminal 1: simulador
ros2 run turtlesim turtlesim_node

# Terminal 2: seguidor (crea turtle2 y la hace seguir a turtle1)
ros2 run my_turtle_controller turtle_follower

# Terminal 3: controlador con teclado
ros2 run my_turtle_controller move_turtle

```
## 4. Control manual de la tortuga

`turtle1` se controla con las flechas del teclado y sin `turtle_teleop_key`. El nodo `turtle_controller` publica `geometry_msgs/Twist` en `/turtle1/cmd_vel` con un temporizador de 20 Hz.

| Tecla | Acción | Velocidad |
|:---:|---|---|
| `↑` | Avanzar | `linear.x = +2.0` |
| `↓` | Retroceder | `linear.x = -2.0` |
| `←` | Girar a la izquierda | `angular.z = +2.0` |
| `→` | Girar a la derecha | `angular.z = -2.0` |

### Decisiones de diseño

- **Lectura sin bloqueo.** La terminal se pone en modo `cbreak` y se lee `stdin` con `select` y `os.read`. No se usa `input()` porque detendría el ciclo de ROS hasta presionar Enter. `Ctrl+C` sigue funcionando y la configuración de la terminal se restaura siempre en el bloque `finally`.
- **Flechas.** Llegan como secuencias de escape (`ESC [ A/B/C/D`) que `read_keys()` traduce a `up`, `down`, `right`, `left`.
- **Movimiento por pulsación.** Cada pulsación mantiene la velocidad durante `KEY_HOLD = 0.25 s`. Si se suelta la tecla, la tortuga se detiene sola, porque la terminal no informa cuándo se suelta una tecla.
- **Un solo publicador.** Todos los modos (manual, figura, patrulla) pasan por `control_loop()`, que publica un único `Twist` por ciclo. Así no compiten varias fuentes de velocidad.

```python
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
```

> 📷 **Insertar:** GIF o captura del movimiento manual (`images/manual.gif`).

---

## 5. Acciones complementarias y trayectorias automáticas

Todas las acciones están en `move_turtle.py` como funciones independientes y se activan desde el teclado.

| Tecla | Acción | Función |
|:---:|---|---|
| `S` | Dibuja un cuadrado | `square(side)` |
| `T` | Dibuja un triángulo equilátero | `triangle(side)` |
| `R` | Reinicia la posición de la tortuga al centro | `start_reset()` |
| `P` | Activa o desactiva el lápiz | `/turtle1/set_pen` |
| `A` | Trayectoria automática que evita los bordes | `patrol_command()` |
| `Q` | Detiene por completo el movimiento | `stop_turtle()` |
| `X` | Sale del programa de forma segura | `handle_key('x')` |

### Trayectorias sin bloqueo

Una figura es una lista de pasos `('mv', v, w, ticks)` o `('call', funcion)`. El temporizador de 20 Hz consume un tick por ciclo, de modo que el nodo sigue leyendo el teclado y atendiendo las suscripciones mientras dibuja. `Q` vacía la lista y detiene la tortuga en el siguiente ciclo.

El tiempo se cuantiza en ciclos de `DT = 0.05 s`. Para que la distancia y el ángulo sean exactos, `Path.forward()` y `Path.turn()` recalculan la velocidad con `v = distancia / (ticks · DT)` y `w = ángulo / (ticks · DT)`.

| Figura | Construcción | Parámetros |
|---|---|---|
| Cuadrado | 4 × (avanzar `L`, girar 90°) | `L = 2.0`, `v = 2.0`, `w ≈ π/2 rad/s` |
| Triángulo equilátero | 3 × (avanzar `L`, girar 120°) | `L = 2.0`. El giro de 120° es el ángulo externo; el interno es 60° |

### Trayectoria automática (tecla `A`)

`patrol_command()` se evalúa en cada ciclo con la pose de `/turtle1/pose`:

1. Si la tortuga está a menos de `MARGIN = 1.0` de un borde de la ventana (lado 11.09), gira sin avanzar hacia el centro con `w = 3·error` saturada a ±2.5 rad/s.
2. Cuando el error de orientación es menor de 0.2 rad, avanza a 1.5 hacia el centro.
3. Lejos de los bordes avanza a 2.0 con un giro suave de 0.6 rad/s, que genera un recorrido curvo.

> 📷 **Insertar:** capturas del cuadrado, el triángulo y la patrulla (`images/figuras.png`, `images/patrulla.gif`).

---

## 6. Dibujo de letras personalizadas

La tortuga dibuja la inicial de cada nombre y apellido de los integrantes. Cada letra es una función `letter_x(path, escala)` que añade segmentos y giros a un `Path`. Antes de dibujar, el nodo levanta el lápiz, teletransporta la tortuga a la posición inicial de la letra con `/turtle1/teleport_absolute` y vuelve a bajar el lápiz.

### Asignación de teclas

| Integrante | Nombre completo | Iniciales | Teclas |
|---|---|---|:---:|
| [Integrante 1] | [Nombre Apellido1 Apellido2] | [N, A, A] | [`X`, `Y`, `Z`] |
| [Integrante 2] | [Nombre Apellido1 Apellido2] | [N, A, A] | [`X`, `Y`, `Z`] |


**Conflicto con teclas reservadas.** Las teclas `S`, `T`, `R`, `P`, `A`, `Q` y `X` ya tienen otra función. Si una inicial coincide con ellas, se le asigna una tecla alternativa y se documenta aquí (por ejemplo, la letra `P` en la tecla `V`).

### Trazado de las letras de referencia

| Letra | Trazos |
|:---:|---|
| `M` | Subir `2s`, bajar en diagonal hasta la mitad, subir en diagonal, bajar `2s`. |
| `F` | Subir `2s`, barra superior, retroceder sobre ella, bajar `s`, barra central. |
| `C` | Arco de 270° de radio `s`. |

Cada trazo se orienta con `Path.face(ángulo)` (orientación absoluta por el camino más corto) y la escala `s` ajusta el tamaño de toda la letra. Para agregar una letra basta definir su función y una entrada en el diccionario `LETTERS`:

```python
LETTERS = {
    'm': (letter_m, (1.5, 3.0), 1.4),   # tecla: (función, posición inicial (x, y), escala)
    'f': (letter_f, (4.5, 3.0), 1.4),
    'c': (letter_c, (8.0 + 1.4 * math.cos(math.pi / 4), 4.5 + 1.4 * math.sin(math.pi / 4)), 1.4),
}
```

> 📷 **Insertar:** captura de la ventana de turtlesim con todas las letras dibujadas (`images/letras.png`).

---

## 7. Sistema líder-seguidor con dos tortugas

`turtle1` es la líder y se controla desde el teclado. `turtle2` la sigue de forma autónoma. El nodo `turtle_follower`:

1. **Crea `turtle2`** con el servicio `/spawn`. La llamada es asíncrona (`call_async`) con un temporizador que espera al servicio, así el arranque no se bloquea.
2. **Lee las poses** de `/turtle1/pose` y `/turtle2/pose` (`turtlesim_msgs/msg/Pose`).
3. **Calcula** la distancia y la orientación relativa.
4. **Publica** `Twist` en `/turtle2/cmd_vel` a 20 Hz.

### Modelo de control

$$dx = x_1 - x_2,\qquad dy = y_1 - y_2,\qquad d = \sqrt{dx^2 + dy^2}$$

$$e_\theta = \operatorname{atan2}\!\big(\sin(\theta_d - \theta_2),\ \cos(\theta_d - \theta_2)\big),\qquad \theta_d = \operatorname{atan2}(dy, dx)$$

La normalización con `atan2(sin, cos)` mantiene el error en $[-\pi, \pi]$ y hace que la tortuga gire siempre por el camino más corto.

| Caso | Condición | `v` (lineal) | `w` (angular) |
|---|---|---|---|
| Muy cerca | $d < d_{stop}$ | 0 | $K_\theta(\theta_1 - \theta_2)$ (copia la orientación del líder) |
| Muy desalineada | $\lvert e_\theta\rvert > 1.2$ rad | 0 | $K_{ang}\,e_\theta$ |
| Alineada | resto | $K_{lin}\,d\,\max(0.25, \cos e_\theta)$ | $K_{ang}\,e_\theta$ |

| Parámetro | Valor | Descripción |
|---|:---:|---|
| `k_lin` | 1.5 | Ganancia proporcional de la velocidad lineal. |
| `k_ang` | 4.0 | Ganancia proporcional de la velocidad angular. |
| `dist_stop` | 0.5 | Distancia a la que deja de avanzar. |
| `k_theta` | 2.0 | Ganancia con la que copia la orientación del líder cuando está muy cerca. |
| `v_max`, `w_max` | 3.0, 4.0 | Saturaciones de velocidad. |
| `spawn_x`, `spawn_y` | 2.0, 2.0 | Posición inicial de `turtle2`. |

`k_lin`, `k_ang`, `dist_stop`, `spawn_x` y `spawn_y` son parámetros de ROS 2 y se pueden cambiar sin editar el código:

```bash
ros2 run my_turtle_controller turtle_follower --ros-args -p k_lin:=2.0 -p dist_stop:=0.8
```

> 📷 **Insertar:** captura o GIF con ambas tortugas y el rastro del seguimiento (`images/lider_seguidor.gif`).

---

## 8. Nodos, tópicos y servicios utilizados

### Nodos

| Nodo | Origen | Función |
|---|---|---|
| `/turtlesim` | `turtlesim_node` | Simulador. Publica las poses y recibe las velocidades. |
| `/turtle_controller` | `move_turtle.py` | Teclado, figuras, letras, patrulla, lápiz y reinicio de `turtle1`. |
| `/turtle_follower` | `turtle_follower.py` | Creación de `turtle2` y seguimiento de `turtle1`. |

### Tópicos

| Tópico | Tipo | Publica | Se suscribe |
|---|---|---|---|
| `/turtle1/cmd_vel` | `geometry_msgs/msg/Twist` | `/turtle_controller` | `/turtlesim` |
| `/turtle1/pose` | `turtlesim_msgs/msg/Pose` | `/turtlesim` | `/turtle_controller`, `/turtle_follower` |
| `/turtle2/cmd_vel` | `geometry_msgs/msg/Twist` | `/turtle_follower` | `/turtlesim` |
| `/turtle2/pose` | `turtlesim_msgs/msg/Pose` | `/turtlesim` | `/turtle_follower` |

### Servicios

> En Lyrical el tipo de un servicio de turtlesim se consulta con `ros2 service type /spawn`, que devuelve `turtlesim_msgs/srv/Spawn`.

| Servicio | Tipo | Cliente | Uso |
|---|---|---|---|
| `/spawn` | `turtlesim_msgs/srv/Spawn` | `/turtle_follower` | Crear `turtle2`. |
| `/turtle1/set_pen` | `turtlesim_msgs/srv/SetPen` | `/turtle_controller` | Activar o desactivar el lápiz (tecla `P`) y levantarlo para teletransportar. |
| `/turtle1/teleport_absolute` | `turtlesim_msgs/srv/TeleportAbsolute` | `/turtle_controller` | Reiniciar la posición (tecla `R`) y ubicar las letras. |

---

## 9. Verificación de la arquitectura ROS 2

Con `turtlesim_node`, `turtle_follower` y `move_turtle` en ejecución, en una terminal nueva:

```bash
source /opt/ros/lyrical/setup.bash
source ~/ros2_ws/install/setup.bash
```
### 9.1 `ros2 node list`

Lista los nodos activos del grafo. Confirma que el simulador y los dos nodos propios están conectados al mismo grafo.

```text
$ ros2 node list
/turtle_controller
/turtle_follower
/turtlesim
```

> 📷 **Insertar:** `images/node_list.png`

### 9.2 `ros2 topic list`

Muestra los tópicos disponibles. Aparecen los de velocidad y pose de ambas tortugas, que son los canales por los que se cierra el lazo de control.

```text
$ ros2 topic list
/parameter_events
/rosout
/turtle1/cmd_vel
/turtle1/color_sensor
/turtle1/pose
/turtle2/cmd_vel
/turtle2/color_sensor
/turtle2/pose
```

Con los tipos de mensaje (`ros2 topic list -t`), la pose y el sensor de color pertenecen a `turtlesim_msgs`:

```text
$ ros2 topic list -t
...
/turtle1/cmd_vel [geometry_msgs/msg/Twist]
/turtle1/color_sensor [turtlesim_msgs/msg/Color]
/turtle1/pose [turtlesim_msgs/msg/Pose]
...
```

> 📷 **Insertar:** `images/topic_list.png`

### 9.3 `ros2 topic echo /turtle1/pose`

Imprime los mensajes `turtlesim_msgs/msg/Pose` en tiempo real: posición `(x, y)`, orientación `theta` y velocidades. Es la realimentación que usan el seguidor y la patrulla.

```text
$ ros2 topic echo --once /turtle1/pose
x: 5.544444561004639
y: 5.544444561004639
theta: 0.0
linear_velocity: 0.0
angular_velocity: 0.0
---
```

> 📷 **Insertar:** `images/topic_echo_pose.png`

### 9.4 `ros2 topic info /turtle1/cmd_vel`

Informa el tipo de mensaje y cuántos nodos publican y se suscriben. Debe haber un publicador (`/turtle_controller`) y un suscriptor (`/turtlesim`), lo que confirma que no hay otra fuente de velocidad como `turtle_teleop_key`.

```text
$ ros2 topic info /turtle1/cmd_vel
Type: geometry_msgs/msg/Twist
Publisher count: 1
Subscription count: 1
```

> 📷 **Insertar:** `images/topic_info.png`

### 9.5 `ros2 service list`

Lista los servicios del grafo. Se verifica que `/spawn`, `/turtle1/set_pen` y `/turtle1/teleport_absolute`, usados por los nodos propios, están disponibles.

```text
$ ros2 service list
/clear
/kill
/reset
/spawn
/turtle1/set_pen
/turtle1/teleport_absolute
/turtle1/teleport_relative
/turtle2/set_pen
...
```

> 📷 **Insertar:** `images/service_list.png`

### 9.6 `rqt_graph`

Dibuja el grafo de computación: nodos como óvalos y tópicos como flechas entre publicadores y suscriptores. Permite ver el lazo `turtlesim → pose → nodos propios → cmd_vel → turtlesim`.

```bash
sudo apt install -y ros-lyrical-rqt ros-lyrical-rqt-graph    # solo la primera vez
ros2 run rqt_graph rqt_graph
```

Si el grafo no muestra los nodos o aparece incompleto, se actualiza con el botón de refrescar y, si sigue desactualizado, con `ros2 daemon stop && ros2 daemon start`.

> 📷 **Insertar:** `images/rqt_graph.png`

---

## 10. Diagrama de flujo

```mermaid
flowchart TD
    A([Inicio de los nodos]) --> B["turtle_controller: crear publicador cmd_vel,<br>suscriptor pose y clientes de servicios"]
    A --> C["turtle_follower: crear turtle2 con /spawn<br>y suscriptores de pose"]
    B --> D["Poner la terminal en modo cbreak"]
    D --> E["Ciclo de 20 Hz: leer teclado"]
    E --> F{"Tecla recibida"}
    F -->|"Flechas"| G["Modo MANUAL: fijar v y w durante 0.25 s"]
    F -->|"S, T, M, F, C, R"| H["Modo PATH: cargar lista de pasos"]
    F -->|"A"| I["Modo AUTO: patrulla con evasión de bordes"]
    F -->|"P"| J["Llamar a /turtle1/set_pen"]
    F -->|"Q"| K["Detener y vaciar trayectorias"]
    F -->|"X o Ctrl+C"| Z["Detener tortuga, restaurar terminal<br>y cerrar nodos"]
    F -->|"Sin tecla"| L
    G --> L
    H --> L
    I --> M["Leer /turtle1/pose y calcular v, w"]
    M --> L
    J --> L
    K --> L
    L["Publicar Twist en /turtle1/cmd_vel"] --> E

    C --> N["Leer /turtle1/pose y /turtle2/pose"]
    N --> O["Calcular distancia d y error angular"]
    O --> P{"Caso de seguimiento"}
    P -->|"d menor que dist_stop"| Q["v = 0, copiar orientación del líder"]
    P -->|"Muy desalineada"| R["v = 0, girar hacia el líder"]
    P -->|"Alineada"| S["v proporcional a d, w proporcional al error"]
    Q --> T["Publicar Twist en /turtle2/cmd_vel"]
    R --> T
    S --> T
    T --> N
```

---

## 11. Código fuente

Los archivos completos están en [`src/my_turtle_controller/my_turtle_controller/`](src/my_turtle_controller/my_turtle_controller/). 



## 12. Evidencias de funcionamiento

| Evidencia | Archivo |
|---|---|
| Movimiento manual con las flechas | `images/manual.gif` |
| Cuadrado y triángulo | `images/figuras.png` |
| Trayectoria automática (patrulla) | `images/patrulla.gif` |
| Letras personalizadas | `images/letras.png` |
| Sistema líder-seguidor | `images/lider_seguidor.gif` |
| Salida de `ros2 node list`, `topic list`, `topic echo`, `topic info` y `service list` | [§9](#9-verificación-de-la-arquitectura-ros-2) y `evidencias/consola/*.txt` |
| Arquitectura en `rqt_graph` | `images/rqt_graph.png` |

> 📷 **Insertar** cada archivo con `![descripción](images/archivo.png)` junto a su descripción.

---

## 13. Video explicativo

Duración máxima: **10 minutos**. Estructura exigida:

1. **Introducción oficial** del laboratorio LabSIR. <!-- Agregar manualmente -->
2. **Presentación del equipo:** diapositiva con integrantes, nombres y aportes.
3. **Análisis, desarrollo e implementación:** explicación del código, decisiones técnicas y funcionamiento.
4. **Arquitectura ROS 2:** nodos, tópicos y servicios utilizados.
5. **Conclusiones:** reflexiones del equipo y aprendizajes.

[![Video del laboratorio](https://img.youtube.com/vi/[ID_VIDEO]/maxresdefault.jpg)](https://youtu.be/[ID_VIDEO])

---

## 14. Conclusiones

- Los nodos de ROS 2 se comunican por tópicos para flujos continuos (velocidad y pose) y por servicios para acciones puntuales (crear una tortuga, mover el lápiz, teletransportar).
- Un único temporizador que publica el `Twist` y una lista de pasos por trayectoria permiten dibujar figuras sin bloquear la lectura del teclado ni las suscripciones.
- El seguimiento con un controlador proporcional sobre la distancia y el error angular normalizado lleva a `turtle2` hasta la zona de parada. El caso de giro en sitio evita que avance en dirección contraria al líder.
- [Agregar conclusiones propias del equipo: dificultades, ajustes de parámetros, mejoras posibles.]


## Referencias

<!-- Agregar manualmente la referencia de Intro Linux -->
- [LabSIR UN. Intro ROS 2 Lyrical Luth (instalación en Ubuntu 26.04)](https://github.com/labsir-un/Robotica_2026-II_Instalacion_ROS2_Lyrical_Ubuntu_26.04)
- [LabSIR UN. Intro Turtlesim con ROS 2 Lyrical Luth](https://github.com/labsir-un/Robotica_2026-II_Turtlesim_ROS2_Lyrical)
- [LabSIR UN. Arquitectura de funcionamiento de ROS 2 Lyrical Luth](https://github.com/labsir-un/Robotica_2026-II_Arquitectura_Funcionamiento_ROS2_Graph)
- [Open Robotics. ROS 2 Lyrical Luth, guía de instalación](https://docs.ros.org/en/lyrical/Get-Started/Installation.html)
- [Open Robotics. ROS 2 Lyrical Luth, paquetes Deb para Ubuntu](https://docs.ros.org/en/lyrical/Get-Started/Installation/Ubuntu-Install-Debs.html)
- [Open Robotics. Using turtlesim, ros2, and rqt (Lyrical)](https://docs.ros.org/en/lyrical/Get-Started/Introducing-Turtlesim/Introducing-Turtlesim.html)
