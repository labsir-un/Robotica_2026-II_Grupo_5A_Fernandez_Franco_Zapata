<!--

a
  PLANTILLA - LABORATORIO No. 04 (2026-II) - ROS 2 LYRICAL LUTH
  Versión para Ubuntu 26.04 LTS + ROS 2 Lyrical Luth. Sigue el enunciado oficial 2026-II
  (PDF en la carpeta superior) y las guías LabSIR de Lyrical. La versión para Jazzy/24.04
  se conserva sin cambios en ../README.MD.

  Esta carpeta es autocontenida: copiarla completa al repositorio del equipo, dentro de
  "Laboratorio No. 04 - Robótica de Desarrollo ROS Jazzy y Turtlesim" (nombre de carpeta
  del curso), renombrando GUIA_EJECUCION.MD si se desea. Contiene:
    README.MD                -> este informe
    GUIA_EJECUCION.MD        -> paso a paso para ejecutar y validar (no es parte de la entrega)
    src/my_turtle_controller -> paquete ROS 2 listo para compilar (código de la sección 11)
    scripts/                 -> scripts de verificación, compilación, ejecución y evidencias
    images/                  -> capturas y GIFs citados en el informe

  Los campos entre [CORCHETES] o marcados con "Insertar" deben completarse con el material
  propio del equipo (nombres, iniciales, capturas, enlaces, videos). La introducción oficial
  LabSIR del video y la referencia de Intro Linux se agregan manualmente (ver §13 y Referencias).

  Estado de validación: la lógica (figuras, letras, patrulla y seguidor) se verificó con una
  simulación cinemática fuera de ROS. El código NO se ha ejecutado contra turtlesim de
  Lyrical: validar con la GUIA_EJECUCION.MD y reemplazar las salidas referenciales de §9.
-->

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
<h4>Estudiantes: [Nombre Apellido] · [Nombre Apellido]</h4>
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

| Nombre | Correo institucional | GitHub (URL del repositorio) | Aporte en el laboratorio |
|---|---|---|---|
| [Nombre Apellido] | [usuario]@unal.edu.co | [https://github.com/usuario](https://github.com/usuario) | [p. ej. control manual y figuras] |
| [Nombre Apellido] | [usuario]@unal.edu.co | [https://github.com/usuario](https://github.com/usuario) | [p. ej. líder-seguidor y arquitectura] |

---

## Tabla de contenidos

1. [Descripción general del laboratorio](#1-descripción-general-del-laboratorio)
2. [Estructura, entorno y ejecución](#2-estructura-entorno-y-ejecución)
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
15. [Resolución de problemas](#15-resolución-de-problemas)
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

### Cumplimiento de los requisitos del enunciado

| Requisito | Dónde se cumple | Estado |
|---|---|:---:|
| Movimiento con flechas, sin `turtle_teleop_key` | [§4](#4-control-manual-de-la-tortuga) | ☐ |
| Teclas S, T, R, P, A, Q | [§5](#5-acciones-complementarias-y-trayectorias-automáticas) | ☐ |
| Letras de las iniciales de cada integrante | [§6](#6-dibujo-de-letras-personalizadas) | ☐ |
| `turtle2` creada con servicio y siguiendo a `turtle1` | [§7](#7-sistema-líder-seguidor-con-dos-tortugas) | ☐ |
| Funciones automáticas que no bloquean el nodo | [§5](#5-acciones-complementarias-y-trayectorias-automáticas) | ☐ |
| Comandos de inspección con explicación | [§9](#9-verificación-de-la-arquitectura-ros-2) | ☐ |
| Diagrama de flujo en Mermaid | [§10](#10-diagrama-de-flujo) | ☐ |
| Código comentado en anexos | [§11](#11-código-fuente) | ☐ |
| Evidencias de ejecución | [§12](#12-evidencias-de-funcionamiento) | ☐ |
| Video de máximo 10 minutos | [§13](#13-video-explicativo) | ☐ |

### Entorno

| Parámetro | Valor |
|---|---|
| Sistema operativo | Ubuntu 26.04 LTS (Resolute Raccoon) |
| Distribución ROS 2 | Lyrical Luth (LTS) |
| Lenguaje | Python 3 con `rclpy` (3.14 en Ubuntu 26.04; Lyrical admite de 3.12 a 3.14) |
| Compilación | `colcon` (`ament_python`) |
| Simulador | `turtlesim` |
| Dependencias del paquete | `rclpy`, `geometry_msgs`, `std_srvs`, `turtlesim_msgs` |

> **Cambio respecto a Jazzy.** En Lyrical las interfaces de turtlesim (`Pose`, `Spawn`, `SetPen`, `TeleportAbsolute`, `Kill`) están en el paquete **`turtlesim_msgs`**. Por eso el código importa `from turtlesim_msgs.msg import Pose` y no `from turtlesim.msg import Pose`. Los campos de los mensajes no cambian.

---

## 2. Estructura, entorno y ejecución

```text
Laboratorio No. 04 - Robótica de Desarrollo ROS Jazzy y Turtlesim/
├── README.MD
├── GUIA_EJECUCION.MD                        # paso a paso para ejecutar y validar
├── images/                                  # capturas y GIFs del informe
├── scripts/
│   ├── _env.sh                              # variables comunes (no se ejecuta)
│   ├── 00_verificar_entorno.sh              # Ubuntu 26.04, ROS 2 Lyrical, paquetes, sesión gráfica
│   ├── 01_compilar.sh                       # colcon build (build/install/log fuera del repositorio)
│   ├── 02_lanzar_simulacion.sh              # turtlesim + turtle_follower
│   ├── 03_lanzar_controlador.sh             # nodo de teclado (move_turtle)
│   ├── 04_capturar_evidencias.sh            # guarda la salida de los comandos de inspección
│   ├── 05_prueba_seguidor_sin_teclado.sh    # prueba del seguidor sin usar el teclado
│   └── 06_pruebas_logica.sh                 # pruebas automáticas de la lógica de control
└── src/
    └── my_turtle_controller/
        ├── package.xml
        ├── setup.py                         # entry points move_turtle y turtle_follower
        ├── setup.cfg
        ├── resource/my_turtle_controller
        ├── launch/lab4_sim.launch.py        # turtlesim + turtle_follower
        ├── test/test_logica.py              # pruebas de la lógica (sin simulador)
        └── my_turtle_controller/
            ├── __init__.py
            ├── move_turtle.py               # nodo turtle_controller
            └── turtle_follower.py           # nodo turtle_follower
```

| Archivo | Descripción |
|---|---|
| `move_turtle.py` | Teclado, control manual, figuras, letras, patrulla, lápiz y reinicio de `turtle1`. |
| `turtle_follower.py` | Crea `turtle2` con `/spawn` y calcula el seguimiento de `turtle1`. |
| `lab4_sim.launch.py` | Lanza `turtlesim_node` y `turtle_follower` con un solo comando. |
| `setup.py` | Registra los ejecutables en `entry_points` e instala los archivos de lanzamiento. |
| `package.xml` | Declara las dependencias, incluida `turtlesim_msgs`. |

> No se suben las carpetas `build/`, `install/` ni `log/`. El script `01_compilar.sh` las genera en `~/ros2_ws`, fuera del repositorio.

### Preparación del entorno

Se asume Ubuntu 26.04 LTS con ROS 2 Lyrical instalado (`ros-lyrical-desktop`). Paquetes adicionales:

```bash
sudo apt update
sudo apt install -y ros-lyrical-turtlesim ros-lyrical-rqt ros-lyrical-rqt-common-plugins \
                    ros-lyrical-rqt-graph python3-colcon-common-extensions python3-pytest terminator
```

Verificación rápida (o ejecutar `./scripts/00_verificar_entorno.sh`):

```bash
source /opt/ros/lyrical/setup.bash
printenv | grep ROS_DISTRO              # ROS_DISTRO=lyrical
lsb_release -a                          # Ubuntu 26.04 LTS (Resolute Raccoon)
ros2 pkg executables turtlesim          # turtlesim_node, turtle_teleop_key, ...
ros2 interface list | grep turtlesim_msgs
```

### Creación del paquete y compilación

El paquete está incluido en `src/my_turtle_controller`. Si se quisiera crear desde cero, el nombre del paquete va inmediatamente después de `ros2 pkg create`:

```bash
mkdir -p ~/ros2_ws/src && cd ~/ros2_ws/src
ros2 pkg create my_turtle_controller --build-type ament_python --license Apache-2.0 \
  --dependencies rclpy geometry_msgs std_srvs turtlesim_msgs
# Copiar move_turtle.py y turtle_follower.py a my_turtle_controller/my_turtle_controller/
```

En `setup.py`:

```python
entry_points={
    'console_scripts': [
        'move_turtle = my_turtle_controller.move_turtle:main',
        'turtle_follower = my_turtle_controller.turtle_follower:main',
    ],
},
```

Compilación con el script (recomendado) o a mano:

```bash
./scripts/01_compilar.sh
# equivalente manual, desde ~/ros2_ws:
#   colcon build --base-paths <ruta-al-laboratorio>/src --symlink-install --packages-select my_turtle_controller
source /opt/ros/lyrical/setup.bash
source ~/ros2_ws/install/setup.bash
```

### Ejecución

Con los scripts (una terminal por comando):

```bash
./scripts/02_lanzar_simulacion.sh     # Terminal 1: turtlesim + turtle_follower
./scripts/03_lanzar_controlador.sh    # Terminal 2: teclado (necesita una terminal interactiva)
```

O con los comandos de ROS 2 directamente:

```bash
# Terminal 1: simulador
ros2 run turtlesim turtlesim_node

# Terminal 2: seguidor (crea turtle2 y la hace seguir a turtle1)
ros2 run my_turtle_controller turtle_follower

# Terminal 3: controlador con teclado
ros2 run my_turtle_controller move_turtle

# Alternativa a las terminales 1 y 2:
ros2 launch my_turtle_controller lab4_sim.launch.py
```

### Scripts de apoyo

| Script | Función |
|---|---|
| `00_verificar_entorno.sh` | Comprueba Ubuntu 26.04, `ROS_DISTRO=lyrical`, paquetes, interfaces `turtlesim_msgs` y sesión gráfica. |
| `01_compilar.sh` | Compila el paquete con `colcon` en `~/ros2_ws` y avisa de dependencias faltantes. |
| `02_lanzar_simulacion.sh` | Lanza turtlesim y el seguidor. |
| `03_lanzar_controlador.sh` | Lanza el nodo de teclado. |
| `04_capturar_evidencias.sh` | Ejecuta los comandos de inspección y guarda las salidas en `evidencias/consola/`. Con `--rqt` abre `rqt_graph`. |
| `05_prueba_seguidor_sin_teclado.sh` | Mueve `turtle1` con `ros2 topic pub` y mide la distancia final entre las tortugas. |
| `06_pruebas_logica.sh` | Ejecuta `pytest` sobre la lógica de figuras, letras, patrulla y seguidor. |

---

## 3. Familiarización con la consola de Linux

Comandos utilizados durante el laboratorio:

| Comando | Uso en el laboratorio |
|---|---|
| `pwd`, `ls -la`, `cd` | Ubicarse y recorrer el workspace. |
| `mkdir -p`, `cp`, `mv`, `rm` | Crear carpetas y organizar los archivos del paquete. |
| `cat`, `less`, `nano` / `code` | Leer y editar el código. |
| `grep -rn "texto" .` | Buscar texto dentro del código. |
| `source /opt/ros/lyrical/setup.bash` | Cargar el entorno de ROS 2. |
| `colcon build`, `source install/setup.bash` | Compilar y cargar el workspace. |
| `printenv ROS_DISTRO` | Verificar la distribución activa (`lyrical`). |
| `lsb_release -a` | Verificar la versión de Ubuntu (26.04). |
| `Ctrl+C` | Detener un nodo. |

> 📷 **Insertar:** captura de la terminal (por ejemplo con Terminator, varios paneles) con los nodos en ejecución (`images/consola.png`).

---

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

> Ejemplo del enunciado: *Manuel Felipe Carranza Montenegro* usa `M` (Manuel y Montenegro), `F` (Felipe) y `C` (Carranza). El código de referencia implementa justamente `M`, `F` y `C`.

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

`./scripts/04_capturar_evidencias.sh` ejecuta todos los comandos de esta sección y guarda cada salida en `evidencias/consola/`. El enunciado pide **capturas de pantalla o salidas de consola**: se pueden usar los archivos generados, las capturas de pantalla o ambos.

Las salidas siguientes son **referenciales**. Reemplazarlas por las del equipo y adjuntar la captura.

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

Los archivos completos están en [`src/my_turtle_controller/my_turtle_controller/`](src/my_turtle_controller/my_turtle_controller/). Se incluyen aquí como referencia. Las pruebas de la lógica están en [`src/my_turtle_controller/test/test_logica.py`](src/my_turtle_controller/test/test_logica.py).

<details>
<summary><b>move_turtle.py</b> (nodo <code>turtle_controller</code>)</summary>

```python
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


def letter_m(path, s):
    h, w = 2.0 * s, 1.2 * s
    slope = math.atan2(h / 2.0, w / 2.0)
    diag = math.hypot(w / 2.0, h / 2.0)
    path.face(math.pi / 2).forward(h)
    path.face(-slope).forward(diag)
    path.face(slope).forward(diag)
    path.face(-math.pi / 2).forward(h)


def letter_f(path, s):
    h, w = 2.0 * s, 1.0 * s
    path.face(math.pi / 2).forward(h)          # tallo
    path.face(0.0).forward(w)                  # barra superior
    path.face(math.pi).forward(w)              # regreso sobre el mismo trazo
    path.face(-math.pi / 2).forward(h / 2.0)   # bajar a la mitad
    path.face(0.0).forward(0.8 * w)            # barra central


def letter_c(path, s):
    path.face(3.0 * math.pi / 4.0)             # tangente en el punto inicial
    path.arc(s, 1.5 * math.pi)                 # arco de 270 grados


# tecla -> (función de dibujo, posición inicial, escala)
LETTERS = {
    'm': (letter_m, (1.5, 3.0), 1.4),
    'f': (letter_f, (4.5, 3.0), 1.4),
    'c': (letter_c, (8.0 + 1.4 * math.cos(math.pi / 4),
                     4.5 + 1.4 * math.sin(math.pi / 4)), 1.4),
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
```

</details>

<details>
<summary><b>turtle_follower.py</b> (nodo <code>turtle_follower</code>)</summary>

```python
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
```

</details>

### Manejo de errores

- Antes de llamar a un servicio se verifica `service_is_ready()` y se avisa por el registro si no está disponible.
- Si no ha llegado la primera pose, las rutinas que la necesitan se rechazan con una advertencia.
- La creación de `turtle2` está dentro de una función de respuesta con `try/except`. Si `turtle2` ya existe, el nodo lo informa y continúa.
- Al salir (`X` o `Ctrl+C`) se detiene la tortuga y se restaura la terminal en un bloque `finally`.

---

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

---

## 15. Resolución de problemas

| Síntoma | Causa probable | Solución |
|---|---|---|
| `ros2: command not found` | No se cargó el entorno de ROS 2. | `source /opt/ros/lyrical/setup.bash` |
| `Package 'turtlesim' not found` | Falta el paquete o la distribución activa no es Lyrical. | `sudo apt install -y ros-lyrical-turtlesim` y `printenv ROS_DISTRO` |
| `ModuleNotFoundError: No module named 'turtlesim'` o `turtlesim.msg` no existe | El código usa los imports de Jazzy. | En Lyrical las interfaces están en `turtlesim_msgs`: `from turtlesim_msgs.msg import Pose`. Se comprueba con `ros2 interface show turtlesim_msgs/msg/Pose`. |
| La ventana de turtlesim no aparece | Sesión sin entorno gráfico, máquina virtual sin aceleración o `DISPLAY` vacío. | `echo $DISPLAY`. Usar Ubuntu 26.04 con escritorio gráfico, nativo o en una VM bien configurada. |
| `Package 'my_turtle_controller' not found` | No se compiló o no se cargó el workspace. | `./scripts/01_compilar.sh` y `source ~/ros2_ws/install/setup.bash` |
| `move_turtle` termina al instante con "necesita una terminal interactiva" | Se ejecutó sin terminal (redirigido o desde un IDE sin TTY). | Ejecutarlo en una terminal real. |
| `turtle2` no aparece | `turtle_follower` no está en ejecución, o `turtle2` ya existía. | Lanzar el seguidor y revisar su registro. Reiniciar turtlesim si `turtle2` quedó de una ejecución previa. |
| `ros2 node list` no muestra todos los nodos | El daemon de ROS 2 quedó desactualizado. | `ros2 daemon stop && ros2 daemon start` |
| `rqt` abre sin plugins | Faltan los plugins comunes. | `sudo apt install -y ros-lyrical-rqt ros-lyrical-rqt-common-plugins` y `rqt --force-discover` |
| `rqt_graph` no existe | Falta el paquete. | `sudo apt install -y ros-lyrical-rqt-graph` |
| La terminal queda sin eco tras un cierre brusco | Se interrumpió `move_turtle` antes de restaurar la terminal. | Ejecutar `reset` o `stty sane`. |

---

## Referencias

<!-- Agregar manualmente la referencia de Intro Linux -->
- [LabSIR UN. Intro ROS 2 Lyrical Luth (instalación en Ubuntu 26.04)](https://github.com/labsir-un/Robotica_2026-II_Instalacion_ROS2_Lyrical_Ubuntu_26.04)
- [LabSIR UN. Intro Turtlesim con ROS 2 Lyrical Luth](https://github.com/labsir-un/Robotica_2026-II_Turtlesim_ROS2_Lyrical)
- [LabSIR UN. Arquitectura de funcionamiento de ROS 2 Lyrical Luth](https://github.com/labsir-un/Robotica_2026-II_Arquitectura_Funcionamiento_ROS2_Graph)
- [Open Robotics. ROS 2 Lyrical Luth, guía de instalación](https://docs.ros.org/en/lyrical/Get-Started/Installation.html)
- [Open Robotics. ROS 2 Lyrical Luth, paquetes Deb para Ubuntu](https://docs.ros.org/en/lyrical/Get-Started/Installation/Ubuntu-Install-Debs.html)
- [Open Robotics. Using turtlesim, ros2, and rqt (Lyrical)](https://docs.ros.org/en/lyrical/Get-Started/Introducing-Turtlesim/Introducing-Turtlesim.html)
