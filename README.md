# CLI Python Templates

¡Bienvenido al repositorio colaborativo `CLI Python Templates`! Este proyecto nació de una inspiradora charla sobre la creación de interfaces de línea de comandos en Python, impartida por Patricio, miembro activo de la comunidad [Pythonistas-GDL](https://github.com/Pythonistas-GDL).

El objetivo principal de este repositorio es proporcionar plantillas (templates) y ejemplos listos para usar, que ayuden a desarrolladores y entusiastas de Python a crear sus propias herramientas de línea de comandos (CLI) usando tres de las bibliotecas más populares:

- **`argparse`**: La solución estándar incluida en la biblioteca estándar de Python.  
- **`Click`**: Una biblioteca de terceros, poderosa y fácil de usar.  
- **`Typer`**: Basada en `Click`, aprovecha los type hints de Python 3.6+ para generar CLIs de manera más sencilla y moderna.

## Contenido del Repositorio

Este repositorio está organizado en las siguientes secciones:

### 1. Plantillas Básicas de CLI

- **`argparse-template/`**:  
  Contiene una plantilla base para crear una CLI con la biblioteca estándar `argparse`.  
  Archivo principal: `main_argparse.py`.

- **`click-template/`**:  
  Contiene una plantilla base para crear una CLI usando `Click`, una popular biblioteca que simplifica el trabajo con opciones y comandos.  
  Archivo principal: `main_click.py`.

- **`typer-template/`**:  
  Contiene una plantilla base para crear una CLI moderna con `Typer`, que aprovecha las anotaciones de tipo (`type hints`) en Python para generar interfaces más limpias y fáciles de mantener.  
  Archivo principal: `main_typer.py`.

### 2. Ejemplos Prácticos

- **`examples/taxis_example/`**:  
  Un ejemplo más avanzado inspirado en el proyecto de Patricio para procesar correos de recibos de taxis y extraer información útil de ellos usando una CLI.  
  Archivo principal: `taxis.py`.

- **`examples/deble_example/`** (en desarrollo):  
  Un ejemplo de una CLI compleja que interactúa con una base de datos SQLite para realizar operaciones como listar, editar, y agregar registros, demostrando el uso de subcomandos.

## Cómo Empezar

Si deseas empezar a usar este repositorio en tu entorno local, sigue estos pasos:

### 1. Clonar el Repositorio

Clona el repositorio desde GitHub a tu máquina local:

```  
git clone https://github.com/TU-USUARIO/cli-python-templates.git  
cd cli-python-templates  
```  

### 2. Configurar el Entorno Virtual

Este proyecto usa [UV](https://github.com/astral-sh/uv), una herramienta ultrarrápida para la gestión de entornos virtuales y dependencias en Python.

Si no tienes UV instalado, puedes hacerlo con:

```  
pipx install uv  
```  

Luego, crea y activa el entorno virtual:

```  
uv venv .venv  
# En Windows  
.venv\Scripts\activate  
# En Mac/Linux  
source .venv/bin/activate  
```  

### 3. Instalar las Dependencias

Instala las dependencias listadas en `pyproject.toml` usando UV:

```  
uv pip install -r pyproject.toml  
```  

Las principales dependencias son:

- `Click`  
- `Typer`  
- `Rich` (para mejorar la salida en terminal con colores y formato)

### 4. Probar las Plantillas

Cada plantilla se puede probar ejecutando el archivo principal correspondiente.

#### Para `argparse`:

```  
python argparse-template/main_argparse.py --help  
```  

#### Para `Click`:

```  
python click-template/main_click.py --help  
```  

Al migrar de argparse a Click, la opción `--output-file` conserva el nombre
`output_file` en Python. En argparse lo lees como `args.output_file`; en
Click lo recibes como parámetro de la función. Si lo llamas `outputfile`,
Click pasa un argumento de palabra clave inesperado y se produce un `TypeError`.

Para probar ambas versiones desde la raíz del proyecto:

```bash
python -m unittest discover -s tests -v
```

#### Para `Typer`:

```  
python typer-template/main_typer.py --help  
```  

### 5. Ejecutar los Ejemplos

Ejecuta el ejemplo de taxis:

```  
python examples/taxis_example/taxis.py --file bandeja/ --verbose  
```  

Este ejemplo (en desarrollo) simula la lectura de correos electrónicos para extraer recibos de taxis.

## Créditos

Queremos dar un enorme agradecimiento a [Patricio](https://github.com/ppaez) por la charla que inspiró este proyecto. Patricio es un entusiasta de Python, apasionado por colaborar en proyectos open source y compartir su conocimiento.

También agradecemos a la comunidad [Pythonistas-GDL](https://github.com/Pythonistas-GDL), una vibrante comunidad de desarrolladores Python en Guadalajara, México, que ha sido fundamental en la realización de esta iniciativa. ¡Gracias por su apoyo, entusiasmo y contribución constante al ecosistema de Python!

## Cómo Contribuir

¡Este es un proyecto abierto y colaborativo! Invitamos a cualquier persona interesada en las interfaces de línea de comandos en Python a contribuir.

### ¿Cómo Puedes Contribuir?

- **Mejorando las Plantillas**:  
  Si tienes ideas para expandir las plantillas existentes (por ejemplo, agregar más opciones, manejo de errores, o ejemplos avanzados), no dudes en abrir un Pull Request.

- **Agregando Nuevos Ejemplos**:  
  Si tienes un caso de uso real que pueda servir de inspiración para otros, ¡estaremos encantados de incluirlo en la carpeta `examples/`!

- **Documentación**:  
  Siempre es bienvenida la mejora de la documentación, ya sea agregando más explicaciones, diagramas, o tutoriales paso a paso.

- **Reportando Problemas**:  
  Si encuentras algún problema o tienes sugerencias sobre cómo mejorar el repositorio, por favor abre un issue en GitHub. ¡Todas las ideas son valiosas!

### Pasos para Contribuir

1. Haz un fork de este repositorio.  
2. Crea una rama nueva para tu contribución. Por ejemplo:  
```  
git checkout -b mejora-readme  
```  
3. Realiza tus cambios y asegúrate de que todo funcione correctamente.  
4. Haz commit y push a tu fork.  
5. Abre un Pull Request describiendo tus contribuciones.

### Reglas de Estilo

- Utiliza `black` como formateador para mantener un estilo de código uniforme.  
- Sigue las mejores prácticas de Python (PEP 8).  
- Usa comentarios claros y `docstrings` cuando sea necesario, especialmente para las funciones principales de la CLI.

### Para Empezar a Contribuir

Si es tu primera vez contribuyendo a un proyecto open source, no te preocupes. Tenemos algunas tareas para principiantes, etiquetadas como `good first issue` en el repositorio. ¡Ese es un excelente punto de partida!

## Recursos Útiles

- Documentación oficial de `argparse`: https://docs.python.org/3/library/argparse.html  
- Documentación oficial de `Click`: https://click.palletsprojects.com/  
- Documentación oficial de `Typer`: https://typer.tiangolo.com/  
- Documentación oficial de `Rich`: https://rich.readthedocs.io/en/stable/  
- Comunidad de Pythonistas-GDL: https://pythonistas-gdl.org/

## Licencia

Este proyecto está bajo la licencia MIT. Consulta el archivo `LICENSE` para más detalles.

## Contáctanos

Si tienes preguntas o sugerencias, siéntete libre de abrir un issue o contactar directamente a la comunidad de [Pythonistas-GDL](https://github.com/Pythonistas-GDL).

¡Esperamos tus contribuciones y que este repositorio te sea útil para tus proyectos de CLI en Python!
