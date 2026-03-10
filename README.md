
Aplicación en **Python** que utiliza **LLMs (Large Language Models)** para analizar automáticamente documentos funcionales y técnicos.

La aplicación permite subir archivos **PDF, DOCX o TXT**, extraer su contenido y generar un análisis estructurado que incluye:

- Resumen ejecutivo
- Requerimientos funcionales detectados
- Riesgos técnicos
- Dependencias
- Tareas técnicas sugeridas
- Preguntas abiertas

El objetivo del proyecto es demostrar cómo integrar **IA generativa en procesos de análisis documental**, automatizando tareas que normalmente se realizan de forma manual.

---

# Arquitectura

El flujo de la aplicación es el siguiente:

```

Usuario sube archivo
↓
Python extrae texto
↓
Se limpia / recorta contenido
↓
Prompt estructurado
↓
LLM analiza el documento
↓
La aplicación muestra el resultado

```

---

# Tecnologías utilizadas

- Python
- Streamlit
- OpenAI API
- pypdf
- python-docx
- python-dotenv

---

# Estructura del proyecto

```

ai_requirement_analyzer/
│
├── app.py
├── analyzer.py
├── file_utils.py
├── prompts.py
├── requirements.txt
└── .env

````

### Descripción de los archivos

| Archivo | Descripción |
|------|------|
| app.py | Interfaz web construida con Streamlit |
| analyzer.py | Conexión con OpenAI API y lógica de análisis |
| file_utils.py | Funciones para extraer texto desde PDF, DOCX y TXT |
| prompts.py | Prompt utilizado para analizar documentos |
| requirements.txt | Dependencias del proyecto |

---

# Instalación

Clonar el repositorio:

```bash
git clone https://github.com/tu_usuario/ai_requirement_analyzer.git
cd ai_requirement_analyzer
````

Crear entorno virtual (recomendado):

```bash
python -m venv venv
```

Activar entorno virtual.

Windows:

```bash
venv\Scripts\activate
```

Linux / Mac:

```bash
source venv/bin/activate
```

Instalar dependencias:

```bash
pip install -r requirements.txt
```

---

# Configuración de la API

Crear un archivo `.env` en la raíz del proyecto:

```env
OPENAI_API_KEY=tu_api_key_aqui
```

Puedes obtener tu API Key en:

[https://platform.openai.com](https://platform.openai.com)

---

# Ejecutar la aplicación

```bash
streamlit run app.py
```

La aplicación se abrirá automáticamente en el navegador.

---

# Uso

1. Subir un archivo **PDF, DOCX o TXT**
2. El sistema extrae el texto
3. Se envía al modelo de IA
4. Se genera el análisis automáticamente

El resultado incluirá:

* Resumen ejecutivo
* Requerimientos detectados
* Riesgos
* Dependencias
* Tareas sugeridas
* Preguntas abiertas

---

# Ejemplo de salida

```
Resumen Ejecutivo
El documento describe la implementación de un módulo de autenticación para el sistema de clientes.

Requerimientos Identificados
- Implementar login mediante usuario y contraseña
- Integración con servicio de autenticación externo

Riesgos
- Dependencia del servicio de autenticación externo
- Posible impacto en seguridad si no se valida correctamente

Dependencias
- API de autenticación
- Base de datos de usuarios

Tareas Técnicas
- Crear endpoint de autenticación
- Implementar validación de tokens

Preguntas Abiertas
- ¿El sistema requiere autenticación multifactor?
```

---

# Posibles mejoras

Este proyecto corresponde a un **MVP**. Algunas mejoras futuras incluyen:

### Exportación de resultados

* Generar informes en Word o PDF automáticamente

### Análisis de múltiples documentos

* Permitir cargar varios archivos y analizarlos en conjunto

### Tipos de análisis

Agregar modos de análisis:

* análisis funcional
* análisis técnico
* análisis de riesgos
* generación de preguntas para reuniones

### RAG (Retrieval Augmented Generation)

Integrar:

* embeddings
* base de datos vectorial
* búsqueda semántica en múltiples documentos

---

# Caso de uso profesional

Este tipo de solución puede utilizarse para:

* análisis de especificaciones funcionales
* revisión de documentación técnica
* análisis de requerimientos de software
* apoyo en gestión de proyectos

---

# Valor profesional del proyecto

Este proyecto demuestra experiencia en:

* integración de **LLMs en aplicaciones**
* automatización de análisis documental
* desarrollo de herramientas **AI-powered**
* uso de **OpenAI API en Python**
* construcción de aplicaciones con **Streamlit**

---

# Licencia

MIT License

