# dask-500gb

Este repositorio muestra un ejemplo práctico de **procesamiento de grandes volúmenes de datos (≈500 GB)** utilizando **Dask** en Python. El objetivo principal es demostrar cómo trabajar con datasets que **no caben en memoria**, aprovechando computación paralela y por bloques.

---

## Descripción del proyecto

`dask-500gb` es un proyecto experimental orientado a:

* Procesar datasets muy grandes (cientos de GB)
* Evitar cargar todos los datos en RAM
* Utilizar una API similar a **pandas**, pero escalable
* Ejecutar cálculos de forma paralela en múltiples núcleos

El proyecto se apoya en **Dask**, una librería de Python diseñada para análisis de datos a gran escala.

---

## Tecnologías utilizadas

* **Python 3.9+**
* **Dask**
* (Opcional) pandas, numpy u otras dependencias listadas en `requirements.txt`

---

## Estructura del repositorio

```
dask-500gb/
├── data/
│   └── (datos de ejemplo o subconjuntos del dataset)
├── process.py
├── requirements.txt
└── README.md
```

### data/

Contiene datos de ejemplo o fragmentos del dataset original.
En un escenario real, este directorio puede representar cientos de archivos que, en conjunto, suman cientos de GB.

### process.py

Script principal del proyecto. Se encarga de:

* Cargar datos en paralelo usando Dask
* Procesar y transformar el dataset
* Ejecutar cálculos distribuidos
* Generar resultados sin sobrecargar la memoria

### requirements.txt

Lista de dependencias necesarias para ejecutar el proyecto.

---

## Instalación

1. Clona el repositorio:

```bash
git clone https://github.com/HenzeI/dask-500gb.git
cd dask-500gb
```

2. Crea y activa un entorno virtual:

```bash
python -m venv venv
source venv/bin/activate     # Linux / macOS
venv\Scripts\activate        # Windows
```

3. Instala las dependencias:

```bash
pip install -r requirements.txt
```

---

## Uso

Ejecuta el script principal:

```bash
python process.py
```

Dependiendo de la implementación, el script puede:

* Leer múltiples archivos de datos en paralelo
* Dividir el dataset en particiones
* Aplicar transformaciones y agregaciones
* Escribir los resultados en disco

> Se recomienda probar primero con un subconjunto pequeño de datos antes de ejecutar el procesamiento completo.

---

## ¿Por qué Dask?

Dask es ideal para este tipo de escenarios porque:

* Permite trabajar con datos más grandes que la memoria disponible
* Escala desde una laptop hasta un cluster
* Mantiene una sintaxis familiar (similar a pandas)
* Optimiza automáticamente la ejecución de tareas

---

## Buenas prácticas

* Usa archivos particionados (CSV, JSONL, Parquet)
* Ajusta el tamaño de las particiones para tu hardware
* Monitorea el uso de memoria y CPU
* Ejecuta pruebas con datasets pequeños antes de escalar

---

## Casos de uso típicos

* Análisis de logs masivos
* Procesamiento de datos financieros históricos
* Limpieza y agregación de Big Data
* Pruebas de rendimiento con Dask

---

## Licencia

Este proyecto no especifica una licencia por defecto.
Puedes añadir una licencia (MIT, Apache 2.0, etc.) según tus necesidades.

---

## Notas finales

Este repositorio es ideal como **ejemplo educativo** o **prueba de concepto** para aprender cómo manejar grandes volúmenes de datos en Python sin necesidad de frameworks más complejos como Spark.