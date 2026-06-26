# Practical Case 2 - Activity 2

## Extractor de Entidades Nombradas (NER) en Texto Jurídico

Proyecto desarrollado para la **Actividad 2** del caso práctico de la asignatura **Inteligencia Artificial** de la Especialización en Desarrollo de Software de **Uniasturias**.

El objetivo del proyecto es implementar un sistema sencillo de **Reconocimiento de Entidades Nombradas (NER)** utilizando la librería **spaCy** y el modelo **es_core_news_md**, con el fin de identificar automáticamente información relevante presente en textos jurídicos, como nombres de personas, fechas, organismos públicos, normas jurídicas y otros elementos de interés.

---

# Estructura del proyecto

```text
practical_case_2_activity_2/
│
├── data/
│   └── textos_juridicos.txt
│
├── output/
│   └── resultado.html
│
├── src/
│   ├── main.py
│   └── patterns.py
│
├── README.md
├── requirements.txt
└── .gitignore
```

---

# Requisitos

* Python 3.12
* Entorno virtual (venv)

---

# Instalación

## 1. Crear el entorno virtual

```bash
py -3.12 -m venv venv
```

## 2. Activar el entorno virtual

**Windows PowerShell**

```powershell
.\venv\Scripts\Activate.ps1
```

## 3. Instalar las dependencias

```bash
pip install -r requirements.txt
```

## 4. Descargar el modelo de spaCy

```bash
python -m spacy download es_core_news_md
```

---

# Ejecución

Desde la raíz del proyecto ejecutar:

```bash
python src/main.py
```

---

# Funcionamiento

Actualmente el programa realiza las siguientes tareas:

1. Carga el modelo **es_core_news_md** de spaCy.
2. Lee el archivo **textos_juridicos.txt** ubicado en la carpeta **data**.
3. Separa automáticamente los diez textos jurídicos.
4. Procesa cada texto mediante el modelo de reconocimiento de entidades.
5. Muestra por consola las entidades detectadas automáticamente por spaCy.
6. Reconoce entidades detectadas automáticamente por el modelo, como personas, fechas y lugares.
7. Reconoce entidades jurídicas personalizadas, como normas jurídicas, tipos de violencia y organismos públicos.
8. Muestra por consola todas las entidades encontradas para cada caso jurídico.

jurídicas específicas y posteriormente se visualizarán los resultados utilizando **displacy**.

---

# Dependencias

El proyecto utiliza las dependencias definidas en el archivo **requirements.txt**.

```text
spacy==3.8.7
```

---

# Estado del proyecto

* [x] Creación de la estructura del proyecto.
* [x] Configuración del entorno virtual.
* [x] Instalación de spaCy.
* [x] Instalación del modelo **es_core_news_md**.
* [x] Creación del conjunto de textos jurídicos.
* [x] Lectura de los textos desde el archivo **textos_juridicos.txt**.
* [x] Reconocimiento automático de entidades mediante spaCy.
* [x] Incorporación de reglas mediante **EntityRuler**.
* [x] Reconocimiento de normas jurídicas personalizadas.
* [x] Reconocimiento de tipos de violencia.
* [x] Visualización de entidades con **displacy**.
* [x] Documentación final del proyecto.

---

## Visualización de entidades

El proyecto utiliza **displacy**, la herramienta de visualización incluida en spaCy, para representar gráficamente las entidades reconocidas en los textos jurídicos.

Al finalizar el procesamiento de los casos, la aplicación inicia un servidor web local y muestra en el navegador el primer texto jurídico con las entidades resaltadas mediante diferentes colores según su categoría. Esta visualización facilita la verificación del funcionamiento del reconocimiento de entidades y permite identificar de forma clara tanto las entidades detectadas automáticamente por spaCy como las incorporadas mediante **EntityRuler**.

---

# Tecnologías utilizadas

* Python 3.12
* spaCy 3.8.7
* Modelo **es_core_news_md**
* Visual Studio Code
* Git
* GitHub

---

# Autor

Proyecto desarrollado con fines académicos para la Especialización en Desarrollo de Software de **Uniasturias** por Carlos Mauricio Martinez Sarmiento".
