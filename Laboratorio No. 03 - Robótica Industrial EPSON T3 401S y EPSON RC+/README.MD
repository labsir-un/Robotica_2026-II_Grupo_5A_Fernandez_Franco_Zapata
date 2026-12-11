<div align="center">
<picture>
    <source srcset="https://imgur.com/5bYAzsb.png" media="(prefers-color-scheme: dark)">
    <source srcset="https://imgur.com/Os03JoE.png" media="(prefers-color-scheme: light)">
    <img src="https://imgur.com/Os03JoE.png" alt="Escudo UNAL" width="350px">
</picture>
<h3>Curso de Robótica 2026-I</h3>
<h1>Laboratorio No. 03</h1>
<h2>Robótica Industrial: Análisis y Operación del Manipulador EPSON T3-401S</h2>
<h3>EPSON T3-401S · EPSON RC+ 7.0</h3>

<p align="center">
  <img src="src/epson.jpg" alt="Manipulador EPSON T3-401S" width="85%">
  <br>
  <em><strong>Figura 1.</strong> Manipulador EPSON T3-401S.</em>
</p>

<h4>Profesores: Pedro Fabián Cárdenas Herrera · Manuel Felipe Carranza Montenegro</h4>
<p>
  <img alt="EPSON T3-401S" src="https://img.shields.io/badge/Robot-EPSON%20T3--401S-0066CC?logoColor=white">
  <img alt="EPSON RC+" src="https://img.shields.io/badge/Software-EPSON%20RC%2B%207.0-0099CC?logoColor=white">
  <img alt="SPEL+" src="https://img.shields.io/badge/Lenguaje-SPEL%2B-FF6600?logoColor=white">
  <img alt="Estado" src="https://img.shields.io/badge/Estado-Completo-brightgreen">
</p>
</div>

---

## Tabla de contenidos

1. [Introducción](#introducción)
2. [Cuadro comparativo: Motoman MH6, IRB140 y EPSON T3-401S](#1-cuadro-comparativo-motoman-mh6-irb140-y-epson-t3-401s)
3. [Configuración de la posición Home](#2-configuración-de-la-posición-home)
4. [Movimientos manuales](#3-movimientos-manuales)
5. [Niveles de velocidad y potencia](#4-niveles-de-velocidad-y-potencia)
6. [Funcionalidades de EPSON RC+ 7.0 y comunicación con el manipulador](#5-funcionalidades-de-epson-rc-70-y-comunicación-con-el-manipulador)
7. [Comparación entre EPSON RC+ 7.0, RoboDK y RobotStudio](#6-comparación-entre-epson-rc-70-robodk-y-robotstudio)
8. [Diseño técnico del gripper neumático por vacío](#7-diseño-técnico-del-gripper-neumático-por-vacío)
9. [Diagrama de flujo de la rutina](#8-diagrama-de-flujo-de-la-rutina)
10. [Plano de planta y definición del pallet](#9-plano-de-planta-y-definición-del-pallet)
11. [Código desarrollado en SPEL+](#10-código-desarrollado-en-spel)
12. [Resultados y simulación](#11-resultados-y-simulación)
13. [Conclusiones](#12-conclusiones)
14. [Referencias](#referencias)

---

## Introducción

Los manipuladores industriales son piezas centrales de la automatización moderna. Cada modelo tiene características técnicas y configuraciones iniciales que lo hacen adecuado para ciertas tareas. En este laboratorio se trabajó con el **EPSON T3-401S**, un robot SCARA de 4 grados de libertad, utilizando **EPSON RC+ 7.0** como entorno de programación, simulación y operación.

Los objetivos fueron:

- Comparar el EPSON T3-401S con el ABB IRB140 y el Motoman MH6.
- Identificar las configuraciones Home, los modos de movimiento manual y los niveles de velocidad.
- Diseñar y documentar un gripper neumático por vacío.
- Programar en SPEL+ una rutina de paletizado con dos huevos sobre una cubeta de 30 posiciones (6×5).

La rutina debe cumplir tres restricciones:

- Los huevos deben ocupar **todas** las posiciones de la cubeta.
- El movimiento es **alternado**: se mueve un huevo y luego el otro.
- Cada desplazamiento sigue el **patrón del caballo de ajedrez** (2 casillas en una dirección y 1 en la perpendicular).

Los huevos parten de los extremos de la diagonal de la cubeta: el huevo A en la posición **1** y el huevo B en la posición **30**.

---

## 1. Cuadro comparativo: Motoman MH6, IRB140 y EPSON T3-401S

| Característica | Motoman MH6 | ABB IRB140 | EPSON T3-401S |
|:---|:---:|:---:|:---:|
| **Fabricante** | Yaskawa Motoman | ABB | EPSON |
| **Estructura** | Articulado vertical | Articulado vertical | SCARA (horizontal) |
| **Grados de libertad** | 6 (+2 externos en el laboratorio) | 6 | 4 (J1, J2 rotacionales, J3 prismático, J4 rotacional) |
| **Carga máxima** | 6 kg | 6 kg | 3 kg |
| **Alcance horizontal** | 1422 mm | 810 mm | 400 mm |
| **Repetibilidad** | ±0.08 mm | ±0.03 mm | ±0.02 mm |
| **Peso del manipulador** | 130 kg | 98 kg | 16 kg |
| **Controlador** | DX100 | IRC5 | Integrado en la base |
| **Montaje** | Suelo, pared, techo | Suelo, pared, invertido | Mesa |
| **Software de programación** | MotoSim EG / RoboDK | RobotStudio / RoboDK | EPSON RC+ 7.0 |
| **Lenguaje** | INFORM III | RAPID | SPEL+ |
| **Velocidad máxima** | Eje 1: 220 °/s · Eje 6: 610 °/s | Eje 1: 200 °/s · Eje 6: 450 °/s | J1+J2: ~3700 mm/s · J4: ~2600 °/s |
| **Aplicaciones típicas** | Soldadura, ensamble, paletizado, manejo de materiales | Ensamble, manufactura, sala limpia, fundición | Pick and place, ensamble de electrónica, paletizado ligero |

**Análisis.** El EPSON T3-401S tiene dos ejes menos y un alcance mucho menor que los otros dos robots, y solo puede orientar la herramienta alrededor del eje vertical . A cambio es el más liviano, el más rápido en el plano horizontal y tiene la mejor repetibilidad de los tres. Esto lo hace altamente adecuado para pick and place y paletizado de objetos pequeños.

---

## 2. Configuración de la posición Home

El Home es la postura de referencia desde la cual el robot inicia y termina cada rutina. Se identificaron dos configuraciones:

| Configuración | J1 | J2 | J3 | J4 | Pulsos |
|---|:---:|:---:|:---:|:---:|---|
| **Home 1 (predeterminado de fábrica)** | 0° | 0° | 0 mm | 0° | 0, 0, 0, 0 |
| **Home 2 (laboratorio)** | 90° | 0° | 0 mm | 0° | 204800, 0, 0, 0 |

En el Home del laboratorio, la posición cartesiana equivalente es **X = 0 mm, Y = 400 mm, Z = 0 mm, U = 90°** con orientación *Righty*.

Con J1 = 90° el brazo queda extendido sobre el eje Y, orientado hacia la mesa donde se realiza la manipulación, y fuera del camino de la cubeta y de otros elementos de la celda. El cambio no altera los límites mecánicos del robot, solo cambia el punto de referencia desde el cual el controlador mide las posiciones articulares.

El Home se puede definir de dos formas:
1. **Desde EPSON RC+:** en *Robot Manager* se mueve el brazo a la postura deseada y se guardan los pulsos de cada articulación.
2. **Desde código:** con la instrucción `HomeSet 204800, 0, 0, 0`, que deja el origen dentro del proyecto y no depende de la configuración del computador.

---

## 3. Movimientos manuales

El movimiento manual se realiza con la ventana **Jog & Teach** (*Mover y enseñar*) del **Robot Manager**.

**Paso 1. Habilitar el robot.**
1. Con el Teach Pendant TP3, colocar el selector en modo `TEACH/T1`.
2. Abrir el **Robot Manager** (Tools → Robot Manager).
3. Presionar **Reset** para limpiar alarmas y luego **Motor ON**.

**Paso 2. Seleccionar el modo de operación (`Mode`).**

| Modo | Descripción |
|---|---|
| **Joint** | Mueve cada articulación (J1, J2, J3, J4) de forma independiente. |
| **World** | Mueve el TCP en X, Y, Z respecto a la base fija del robot. |
| **Tool** | Igual que World, pero referido a la orientación de la herramienta. |
| **Local** | Movimiento respecto a un sistema de coordenadas local definido por el usuario. |
| **ECP** | Movimiento respecto a un punto de control externo. |

**Paso 3. Ejecutar traslaciones y rotaciones.**
- **Modo Joint:** los botones `J1+/J1-`, `J2+/J2-`, `J3+/J3-` y `J4+/J4-` giran la base, mueven el segundo eslabón, suben o bajan el eje Z y giran la muñeca.
- **Modo World:** `+X/-X`, `+Y/-Y` y `+Z/-Z` producen las traslaciones. La única rotación disponible es `+U/-U`, alrededor del eje vertical. `V` y `W` quedan deshabilitados porque el robot es de 4 ejes.

**Paso 4. Definir el tamaño del paso (`Jog Distance`).**

| Opción | Uso recomendado |
|---|---|
| **Continuous** | Se mueve mientras se mantiene presionado el botón. Desplazamientos largos. |
| **Long** | Pasos grandes entre zonas distantes de la mesa. |
| **Medium** | Acercamientos intermedios. |
| **Short** | Ajuste fino cerca de la cubeta y de los objetos a manipular. |

La posición actual se lee en el panel de Jog & Teach y con el botón **Teach** se guarda como punto. Así se enseñaron los tres puntos del pallet.

---

## 4. Niveles de velocidad y potencia

EPSON RC+ maneja dos parámetros distintos que se combinan al operar:

| Parámetro | Valores | Efecto | Dónde se cambia |
|---|---|---|---|
| **Speed** (velocidad) | `Low` / `High` en Jog & Teach. En programa: `Speed 1–100` | Qué tan rápido se mueve el robot. | Panel *Jog & Teach* o instrucción `Speed` |
| **Power** (potencia) | `Low` / `High` | Torque disponible en los motores. | Panel de control o instrucción `Power` |

- **Speed Low:** aproximaciones a la cubeta, enseñanza de puntos y primeras pruebas.
- **Speed High:** movimientos libres o cuando la trayectoria ya fue validada.
- **Power Low:** limita el torque y reduce el riesgo ante una colisión durante la programación.
- **Power High:** habilita el torque nominal completo para la ejecución normal.

La combinación recomendada para enseñar puntos es **velocidad baja + potencia alta**. La combinación velocidad alta + potencia baja puede producir errores de seguridad porque el robot no tiene torque suficiente para la aceleración solicitada.

Los valores de `Accel` y `Speed` en programa deben ajustarse adecuadamente al transportar objetos. Con valores altos, la inercia puede comprometer la sujeción del objeto en la ventosa.

---

## 5. Funcionalidades de EPSON RC+ 7.0 y comunicación con el manipulador

### Principales funcionalidades

| Funcionalidad | Descripción |
|---|---|
| **Editor SPEL+** | Escritura, compilación y depuración del programa (paso a paso, puntos de interrupción, monitoreo de variables). |
| **Robot Manager** | Motores, frenos, Jog & Teach, herramientas (*Tool*), sistemas locales y gestión de puntos. |
| **Simulador 3D** | Ejecuta el programa sobre un controlador virtual, muestra el recorrido del TCP y permite revisar colisiones antes de usar el robot real. |
| **Pallet** | Genera una matriz de posiciones a partir de tres puntos enseñados. |
| **Monitor de E/S** | Visualiza y fuerza entradas y salidas digitales, como la que controla la electroválvula del gripper. |
| **Opcionales** | Vision Guidance, Conveyor Tracking y control de fuerza, que requieren módulos o licencias adicionales. |

### Comunicación con el manipulador

<p align="center">
  <img src="src/PanelDeControl.png" alt="Manipulador EPSON T3-401S" width="85%">
  <br>
  <em><strong>Figura 2.</strong> Administrador del robot.</em>
</p>

El T3-401S tiene un controlador integrado. EPSON RC+ actúa como interfaz entre el computador y ese controlador, y no alimenta los motores directamente.

- **Conexión física:** USB o Ethernet.
- **Configuración:** `Setup → PC to Controller Communications`. Para simular se agrega un controlador virtual en esa misma ventana.

### Proceso de ejecución de un movimiento

1. El usuario escribe el programa en SPEL+.
2. EPSON RC+ compila y transfiere el proyecto al controlador.
3. El controlador interpreta cada instrucción (`Jump`, `Go`, `On`, `Off`, etc.).
4. Planifica la trayectoria: perfiles de velocidad y aceleración según `Speed` y `Accel`.
5. Resuelve la cinemática inversa para obtener los ángulos de J1, J2, J4 y el desplazamiento de J3.
6. El lazo de servocontrol envía las órdenes a los servomotores y compara con los encoders de cada eje.
7. El estado y las alarmas se devuelven a EPSON RC+, donde se visualizan.

---

## 6. Comparación entre EPSON RC+ 7.0, RoboDK y RobotStudio

| Aspecto | EPSON RC+ 7.0 | RoboDK | ABB RobotStudio |
|:---|:---|:---|:---|
| **Compatibilidad** | Solo robots EPSON | Multimarca (más de 50 fabricantes) | Solo robots ABB |
| **Lenguaje** | SPEL+ | Python, C#, C++ (API) y postprocesadores | RAPID |
| **Fidelidad de la simulación** | Alta, con controlador virtual oficial de EPSON | Media-alta; depende del modelo y la calibración | Máxima, con *Virtual Controller* idéntico al físico |
| **Ejecución en el robot real** | Directa, el mismo entorno simula y ejecuta | Mediante postprocesador, con verificación previa | Directa en robots ABB |
| **Licencia** | Incluida con el robot | Comercial | Suscripción |
| **Curva de aprendizaje** | Baja-media | Baja | Alta |
| **Fortalezas** | Pallet, pick and place SCARA, E/S digitales | Programación fuera de línea, CAD/CAM, comparación entre marcas | MultiMove, puesta en marcha virtual, tiempos de ciclo |
| **Limitaciones** | Solo EPSON, comunidad pequeña | Menor fidelidad con controladores propietarios | Solo ABB, requiere equipo con buenos recursos |

**Tipos de trayectoria en EPSON RC+ 7.0**

| Tipo | Instrucción | Descripción |
|---|---|---|
| Punto a punto | `Go` | Interpola en articulaciones. Es rápido, pero el TCP no sigue una recta. |
| Lineal | `Move` | El TCP sigue una línea recta entre dos puntos. |
| Circular | `Arc`, `Arc3` | El TCP sigue un arco o círculo. |
| Salto | `Jump` | Sube en Z, se traslada en horizontal y baja. Es el recomendado para pick and place. |
| Pallet | `Pallet` + `Jump` / `Go` | Recorre posiciones de una matriz definida. |

**Conclusión.** EPSON RC+ es la opción directa cuando el robot es EPSON, porque la simulación y la ejecución comparten entorno. RoboDK es más útil para comparar o programar robots de varias marcas. RobotStudio es la de mayor fidelidad, pero exclusiva para ABB.

---

## 7. Diseño técnico del gripper neumático por vacío

El gripper sujeta cada objeto con una ventosa conectada a un generador de vacío. El robot activa o desactiva el vacío con una salida digital.

<p align="center">
  <img src="src/GripperIso.png" alt="Manipulador EPSON T3-401S" width="85%">
  <br>
  <em><strong>Figura 3.</strong> imagen del cad del gripper.</em>
</p>

### Componentes

| Componente | Función |
|---|---|
| **Ventosa de silicona o elastómero (con fuelle)** | Contacto con la superficie curva del objeto. El fuelle se comprime al hacer contacto y amortigua el impacto. |
| **Generador de vacío (eyector Venturi)** | Convierte el aire comprimido en presión negativa. |
| **Electroválvula solenoide (24 VDC)** | Abre o cierra el paso de aire hacia el eyector, según la salida digital. |
| **Mangueras y conexiones neumáticas** | Conducen el aire entre la red, la válvula, el eyector y la ventosa. |
| **Soporte de montaje** | Fija el conjunto al flange del robot. |
| **Sensor de vacío (opcional)** | Confirma por una entrada digital que el objeto fue sujetado correctamente. |

### Configuración de E/S digitales

El gripper se controla con la salida digital **`DO_09`** (bit 9) y **lógica negada**:

| Instrucción | Estado de la electroválvula | Resultado |
|---|---|---|
| `Off DO_09` | Activa | Se genera vacío y **agarra** el objeto |
| `On DO_09` | Desactivada | Se rompe el vacío y **suelta** el objeto |

Con esta lógica, el estado por defecto de la salida (`Off`) deja el vacío activo. Por eso el programa inicia con `On DO_09` antes de mover el robot.

El nombre `DO_09` debe estar definido como etiqueta de E/S (*I/O Labels*) del proyecto. Si no se define, se usa directamente `Off 9` y `On 9`.

Entre la activación del vacío y el movimiento se deja una pausa corta (`Wait 0.3–0.5`) para que se establezca la succión. Si se usa sensor de vacío, la rutina espera su entrada (`Wait Sw(9) = Off, 1.5`) antes de levantar el objeto.

---

## 8. Diagrama de flujo de la rutina

```mermaid
flowchart TD
    A([Inicio]) --> B["Motor On / Power High<br>Accel 50,50 / Speed 50"]
    B --> C["On DO_09: vacío desactivado"]
    C --> D[Home]
    D --> E["Pallet 1, Origin, PointX, PointY, 6, 5"]
    E --> F["InitRutas: rutaA(1..30) y rutaB = 31 - rutaA"]
    F --> G["posA = 1, posB = 30, i = 2"]
    G --> H{"i <= 30?"}
    H -- Sí --> I["Jump Pallet(1, posA)"]
    I --> J["Off DO_09: agarrar huevo A"]
    J --> K["Jump Pallet(1, rutaA(i))"]
    K --> L["On DO_09: soltar huevo A<br>posA = rutaA(i)"]
    L --> M["Jump Pallet(1, posB)"]
    M --> N["Off DO_09: agarrar huevo B"]
    N --> O["Jump Pallet(1, rutaB(i))"]
    O --> P["On DO_09: soltar huevo B<br>posB = rutaB(i)"]
    P --> Q["i = i + 1"]
    Q --> H
    H -- No --> R[Home]
    R --> S[Motor Off]
    S --> T([Fin])
```

---

## 9. Plano de planta y definición del pallet

La cubeta tiene **6 columnas × 5 filas = 30 posiciones**, numeradas por filas desde la esquina del origen, con una separación entre centros de aproximadamente **45–48 mm**.

```text
        X →   Col1  Col2  Col3  Col4  Col5  Col6
Y ↓     Fil1 [ 1]  [ 2]  [ 3]  [ 4]  [ 5]  [ 6]
        Fil2 [ 7]  [ 8]  [ 9]  [10]  [11]  [12]
        Fil3 [13]  [14]  [15]  [16]  [17]  [18]
        Fil4 [19]  [20]  [21]  [22]  [23]  [24]
        Fil5 [25]  [26]  [27]  [28]  [29]  [30]
```

- **Huevo A:** posición inicial **1**.
- **Huevo B:** posición inicial **30**.

Para generar las 30 posiciones se enseñan con Jog & Teach tres puntos de referencia:

| Punto | Ubicación en la cubeta | Posición equivalente |
|---|---|:---:|
| `Origin` | Esquina de origen | 1 |
| `PointX` | Final de la primera fila (columna 6) | 6 |
| `PointY` | Final de la primera columna (fila 5) | 25 |

```spel
Pallet 1, Origin, PointX, PointY, 6, 5
```

Después de esta definición, la función `Pallet(1, n)` con `n` de 1 a 30 devuelve automáticamente las coordenadas cartesianas de cada celda de la matriz.

---

## 10. Código desarrollado en SPEL+

La estrategia de programación se basa en los siguientes principios:

1. Cada huevo recorre las 30 posiciones con un **recorrido de caballo abierto** (*open knight's tour*) sobre la malla 6×5.
2. El recorrido del huevo B es la **simetría central** del recorrido A: `rutaB(i) = 31 - rutaA(i)`. Esto garantiza que los dos huevos nunca coincidan en una misma celda durante el mismo paso.
3. En cada iteración se mueve primero el huevo A y luego el B, utilizando `Jump Pallet(1, n)` para levantar el gripper antes del desplazamiento horizontal.
4. El gripper se controla con lógica negada: `Off DO_09` (agarrar) y `On DO_09` (soltar).

**Recorrido del huevo A (29 saltos de caballo):**  
`1 → 9 → 5 → 18 → 29 → 21 → 25 → 14 → 27 → 19 → 8 → 16 → 20 → 7 → 3 → 11 → 24 → 28 → 15 → 4 → 12 → 23 → 10 → 2 → 13 → 26 → 22 → 30 → 17 → 6`

**Recorrido del huevo B (`31 - A`):**  
`30 → 22 → 26 → 13 → 2 → 10 → 6 → 17 → 4 → 12 → 23 → 15 → 11 → 24 → 28 → 20 → 7 → 3 → 16 → 27 → 19 → 8 → 21 → 29 → 18 → 5 → 9 → 1 → 14 → 25`

```spel
' ============================================================
' Laboratorio 03 
' Dos objetos, patrón del caballo, cubeta 6x5 (30 posiciones)
' Gripper de vacío con lógica negada en DO_09:
' 
' ============================================================
Global Integer rutaA(30)
Global Integer rutaB(30)

Function main
    Integer i, posA, posB

    Motor On
    Power High
    Accel 50, 50
    Speed 50

    On DO_09                 ' Estado seguro: vacío desactivado
    Home

    Pallet 1, Origin, PointX, PointY, 6, 5
    Call InitRutas

    posA = rutaA(1)          ' Objeto A inicia en la posición 1
    posB = rutaB(1)          ' Objeto B inicia en la posición 30

    For i = 2 To 30
        ' --- Turno del objeto A ---
        Call MoverHuevo(posA, rutaA(i))
        posA = rutaA(i)

        ' --- Turno del objeto B ---
        Call MoverHuevo(posB, rutaB(i))
        posB = rutaB(i)

        Print "Salto ", i - 1, " de 29 completado. A=", posA, " B=", posB
    Next

    Home
    Motor Off
Fend

' Recoge un objeto en 'origen' y lo deposita en 'destino'
Function MoverHuevo(origen As Integer, destino As Integer)
    Jump Pallet(1, origen)
    Call Agarrar
    Jump Pallet(1, destino)
    Call Soltar
Fend

Function Agarrar
    Off DO_09                ' Activa el vacío
    Wait 0.5                 ' Tiempo para que se establezca la succión
Fend

Function Soltar
    On DO_09                 ' Rompe el vacío
    Wait 0.5
Fend

' Rutas de caballo precalculadas (objeto B = simetría central de A)
Function InitRutas
    Integer i

    rutaA(1) = 1:   rutaA(2) = 9:   rutaA(3) = 5:   rutaA(4) = 18:  rutaA(5) = 29
    rutaA(6) = 21:  rutaA(7) = 25:  rutaA(8) = 14:  rutaA(9) = 27:  rutaA(10) = 19
    rutaA(11) = 8:  rutaA(12) = 16: rutaA(13) = 20: rutaA(14) = 7:  rutaA(15) = 3
    rutaA(16) = 11: rutaA(17) = 24: rutaA(18) = 28: rutaA(19) = 15: rutaA(20) = 4
    rutaA(21) = 12: rutaA(22) = 23: rutaA(23) = 10: rutaA(24) = 2:  rutaA(25) = 13
    rutaA(26) = 26: rutaA(27) = 22: rutaA(28) = 30: rutaA(29) = 17: rutaA(30) = 6

    For i = 1 To 30
        rutaB(i) = 31 - rutaA(i)
    Next
Fend
```

---

## 11. Resultados y simulación

La rutina de paletizado fue validada exitosamente en el entorno de simulación de EPSON RC+ 7.0. El simulador 3D permitió verificar la trayectoria del TCP, asegurar que no existieran colisiones con la cubeta y confirmar que la lógica de saltos de caballo se ejecutaba correctamente para ambos objetos de manera alternada, sin ocupar la misma celda simultáneamente gracias a la simetría central aplicada en las rutas.

<video width="640" controls>
  <source src="./src/simulacion.mp4" type="video/mp4">
</video>


---

## 12. Conclusiones

- El EPSON T3-401S es un manipulador SCARA compacto, rápido y de alta repetibilidad, lo que lo hace altamente apropiado para tareas de pick and place y paletizado de objetos pequeños, a pesar de sus limitaciones en alcance (400 mm) y grados de libertad (4 ejes).
- El uso de la instrucción `Pallet` , definida únicamente con tres puntos de referencia (Origen, PointX, PointY), optimiza significativamente la programación al evitar la enseñanza manual de las 30 posiciones individuales de la cubeta.
- La instrucción `Jump` es la estrategia de movimiento más adecuada para esta aplicación, ya que garantiza que el gripper se eleve en el eje Z antes del desplazamiento horizontal, previniendo colisiones con los objetos o las paredes de la cubeta.
- La simulación en EPSON RC+ 7.0 fue fundamental para validar la lógica del recorrido de caballo y la sincronización alternada, demostrando que la simetría central (`rutaB = 31 - rutaA`) evita eficazmente que ambos objetos ocupen la misma celda simultáneamente.
- La lógica negada en la salida digital (`Off DO_09` para agarrar, `On DO_09` para soltar) requiere una inicialización cuidadosa del estado de las E/S al inicio del programa para garantizar la seguridad de la operación desde el primer ciclo.

---

## Referencias

- [Epson SCARA T3-B401S, especificaciones oficiales](https://www.epson.eu/en_EU/products/robots/scara-robots/epson-scara-t3-b401s/p/35895)
- [EPSON RC+ 7.0 User's Guide](https://files.support.epson.com/far/docs/epson_rc_pl_70_users_guide-rc700_rc90(v75r9).pdf)
- [EPSON SPEL+ Language Reference](https://files.support.epson.com/far/docs/epson_spel_pl_70_language_reference-rc700_rc90(v75r8).pdf)
- [RoboDK, biblioteca de robots EPSON](https://robodk.com/robot/es/Epson/T3-401S)
- Guías y material del curso proporcionados en la plataforma académica.
