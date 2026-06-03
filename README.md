<img width="2560" height="1440" alt="Lab Graph" src="https://github.com/user-attachments/assets/001359fd-3890-4312-8768-8aaad2a0e42f" />

# Newton Lab Systems Graph

## Mathematical Visualization Laboratory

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

- Curvas de Lissajous
- Espirales
- Trayectorias físicas
- Movimiento armónico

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

### Campos Direccionales

Visualización gráfica de ecuaciones diferenciales de primer orden:

```python
y'=f(x,y)
```

Ejemplo:

```python
x-y
```

---

### Retratos de Fase

Visualización de sistemas dinámicos autónomos:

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

### Parámetros Interactivos

La aplicación detecta automáticamente parámetros simbólicos:

```python
A*sin(a*x+b)
```

y genera controles deslizantes para su manipulación en tiempo real.

---

## Tecnologías Utilizadas

- Python
- Streamlit
- SymPy
- NumPy
- Plotly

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

- [x] Funciones 2D
- [x] Curvas Paramétricas 2D
- [x] Superficies 3D
- [x] Campos Direccionales
- [x] Retratos de Fase

### Próximas Funcionalidades

- [ ] Curvas Paramétricas 3D
- [ ] Campos Vectoriales 3D
- [ ] Curvas de Nivel
- [ ] Superficies Implícitas
- [ ] Exportación PNG
- [ ] Exportación HTML
- [ ] Temas visuales personalizados

### Machine Learning Numerical Lab

Futuras versiones incorporarán:

- Aproximación de funciones mediante redes neuronales
- Métodos numéricos basados en Machine Learning
- Physics-Informed Neural Networks (PINNs)
- Deep Learning para ecuaciones diferenciales
- Modelado científico asistido por IA

---

## Autor

**Newton Lab Systems**

Desarrollado por Jonathan Sordo.

---

## Licencia

Proyecto de código abierto para fines educativos, científicos y de investigación.
