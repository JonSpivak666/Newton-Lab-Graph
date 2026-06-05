<img width="2560" height="1440" alt="Lab Graph" src="https://github.com/user-attachments/assets/001359fd-3890-4312-8768-8aaad2a0e42f" />

# Newton Lab Systems Graph

## Mathematical Visualization Laboratory

### Aplicación Web

https://newton-lab-graph.streamlit.app/

Newton Lab Systems Graph es una aplicación desarrollada con Python, Streamlit, SymPy y Plotly para la visualización interactiva de objetos matemáticos.

El objetivo del proyecto es proporcionar un entorno visual para la exploración de funciones, superficies, sistemas dinámicos y modelos matemáticos sin depender de software propietario.

---

## Características actuales

### Funciones 2D

Visualización interactiva de funciones de una variable.

Ejemplos:

```python
sin(x)
x**2
exp(-x)*cos(x)
a*sin(b*x)
```

---

### Curvas Paramétricas 2D

Visualización de trayectorias definidas mediante ecuaciones paramétricas.

Ejemplos:

```python
x(t)=cos(t)
y(t)=sin(t)
```

```python
x(t)=A*sin(a*t+d)
y(t)=B*sin(b*t)
```

Aplicaciones:

* Curvas de Lissajous
* Espirales
* Trayectorias físicas
* Movimiento armónico

---

### Curvas Paramétricas 3D

Visualización de curvas espaciales.

Ejemplos:

```python
x(t)=cos(t)
y(t)=sin(t)
z(t)=0.1*t
```

```python
x(t)=sin(3*t)
y(t)=cos(2*t)
z(t)=sin(t)
```

Aplicaciones:

* Hélices
* Curvas espaciales
* Trayectorias tridimensionales
* Sistemas dinámicos

---

### Superficies 3D

Visualización interactiva de superficies definidas por:

```python
z=f(x,y)
```

Ejemplos:

```python
sin(x**2+y**2)
```

```python
exp(-(x**2+y**2))
```

```python
x**2-y**2
```

---

### Curvas de Nivel

Visualización de mapas de contorno de funciones bidimensionales.

Ejemplos:

```python
x**2+y**2
```

```python
sin(x**2+y**2)
```

```python
x*y
```

---

### Superficies Implícitas

Visualización de superficies definidas mediante:

```python
F(x,y,z)=c
```

Ejemplos:

```python
x**2+y**2+z**2
```

```python
x**2+y**2-z**2
```

```python
sin(x)+cos(y)+z
```

---

### Campos Direccionales

Visualización gráfica de ecuaciones diferenciales de primer orden.

```python
y'=f(x,y)
```

Ejemplo:

```python
x-y
```

---

### Retratos de Fase

Visualización de sistemas dinámicos autónomos.

```python
x'=P(x,y)

y'=Q(x,y)
```

Ejemplo:

```python
x'=y

y'=-x
```

---

### Campos Vectoriales 3D

Visualización tridimensional mediante conos orientados.

Ejemplo:

```python
u=-y

v=x

w=0.5*z
```

---

### Parámetros Interactivos

La aplicación detecta automáticamente parámetros simbólicos.

Ejemplo:

```python
A*sin(a*x+b)
```

La aplicación genera controles interactivos para:

```python
A
a
b
```

---

### Exportación GIF

Las visualizaciones tridimensionales pueden exportarse como GIF rotatorios para:

* Presentaciones
* Redes sociales
* Divulgación científica
* Material educativo

---

# Guía de Sintaxis Matemática

Newton Lab Systems Graph utiliza SymPy como motor matemático.

Las expresiones deben escribirse usando sintaxis compatible con Python.

---

## Operadores Básicos

| Operación      | Sintaxis |
| -------------- | -------- |
| Suma           | `x+y`    |
| Resta          | `x-y`    |
| Multiplicación | `x*y`    |
| División       | `x/y`    |
| Potencia       | `x**2`   |

---

## Potencias

Correcto:

```python
x**2
x**3
(x+1)**2
```

Incorrecto:

```python
x^2
```

---

## Multiplicación

Correcto:

```python
2*x
a*sin(x)
x*y
```

Incorrecto:

```python
2x
asin(x)
xy
```

---

## Funciones Trigonométricas

```python
sin(x)
cos(x)
tan(x)

asin(x)
acos(x)
atan(x)
```

---

## Funciones Exponenciales

```python
exp(x)

exp(-x)

exp(-(x**2+y**2))
```

---

## Logaritmos

```python
log(x)

log(x+1)

log(x**2+1)
```

---

## Raíces

```python
sqrt(x)

sqrt(x**2+1)

sqrt(x**2+y**2)
```

---

## Constantes Matemáticas

```python
pi
E
```

Ejemplos:

```python
sin(pi*x)

E**x
```

---

## Variables por Modo

### Funciones 2D

```python
x
```

### Curvas Paramétricas

```python
t
```

### Superficies 3D

```python
x
y
```

### Campos Direccionales

```python
x
y
```

### Retratos de Fase

```python
x
y
```

### Campos Vectoriales 3D

```python
x
y
z
```

### Superficies Implícitas

```python
x
y
z
```

---

## Ejemplos Completos

### Función 2D

```python
exp(-0.1*x)*cos(3*x)
```

### Curva de Lissajous

```python
x(t)=sin(3*t)

y(t)=sin(2*t)
```

### Hélice 3D

```python
x(t)=cos(t)

y(t)=sin(t)

z(t)=0.1*t
```

### Superficie 3D

```python
sin(x**2+y**2)
```

### Curvas de Nivel

```python
x**2+y**2
```

### Superficie Implícita

```python
x**2+y**2+z**2
```

Nivel:

```python
4
```

### Campo Direccional

```python
x-y
```

### Retrato de Fase

```python
x'=y

y'=-x
```

### Campo Vectorial 3D

```python
u=-y

v=x

w=0.5*z
```

---

## Tecnologías Utilizadas

* Python
* Streamlit
* SymPy
* NumPy
* Plotly
* Kaleido
* ImageIO

---

## Instalación

Clonar el repositorio:

```bash
git clone https://github.com/JonSpivak666/Newton-Lab-Graph.git
```

Entrar al proyecto:

```bash
cd Newton-Lab-Graph
```

Crear entorno virtual:

```bash
python -m venv .venv
```

Activar entorno:

### macOS / Linux

```bash
source .venv/bin/activate
```

### Windows

```bash
.venv\Scripts\activate
```

Instalar dependencias:

```bash
pip install -r requirements.txt
```

Ejecutar aplicación:

```bash
streamlit run app.py
```

---

## Estructura del Proyecto

```text
Newton-Lab-Graph/
│
├── app.py
├── requirements.txt
│
├── core/
├── plots/
├── examples/
├── ui/
├── utils/
└── assets/
```

---

## Roadmap

### Visualización Matemática

* [x] Funciones 2D
* [x] Curvas Paramétricas 2D
* [x] Curvas Paramétricas 3D
* [x] Superficies 3D
* [x] Curvas de Nivel
* [x] Superficies Implícitas
* [x] Campos Direccionales
* [x] Retratos de Fase
* [x] Campos Vectoriales 3D
* [x] Exportación GIF

### Próximas Funcionalidades

* [ ] Campos Vectoriales Animados
* [ ] Curvas Paramétricas Animadas
* [ ] Curvas de Nivel Interactivas
* [ ] Temas Visuales Personalizados
* [ ] Exportación PDF
* [ ] Biblioteca de Ejemplos


## Autor

**Newton Lab Systems**

Desarrollado por Jonathan Sordo.



## Licencia

Proyecto de código abierto para fines educativos, científicos y de investigación.

