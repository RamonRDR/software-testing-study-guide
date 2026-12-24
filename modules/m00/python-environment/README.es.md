# Entorno virtual y dependencias fijadas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Crear un entorno virtual e instalar pytest desde el lock con hashes

## Prerrequisitos

[Por qué probar software](../why-test/README.es.md), Git, Python 3.12 e internet para descargar los paquetes.

## Conceptos

Un entorno virtual es una carpeta con sus propios paquetes de Python. Lo que instalas ahí no cambia el sistema ni tus otros proyectos.

Una dependencia fijada tiene una versión exacta. Esta guía va un paso más allá: el archivo `requirements/runtime.txt` es un lock. Enumera todos los paquetes, incluidos los que pytest necesita, con la versión exacta y los hashes de los archivos. Un hash es una huella digital: si el archivo descargado no es el que se registró, pip se niega a instalarlo.

Esto importa para las pruebas porque un resultado debe cambiar solo cuando cambia tu código, no porque una herramienta se haya actualizado durante la noche.

## Ejemplos

Descarga la guía y entra en su carpeta:

```bash
git clone https://github.com/RamonRDR/software-testing-study-guide.git
cd software-testing-study-guide
```

Crea y activa el entorno en Linux:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

En Windows, en PowerShell:

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
```

Instala el lock, entra en la carpeta del proyecto y ejecuta las pruebas de sus reglas. De aquí en adelante, todos los comandos de la guía se ejecutan en la carpeta `stockroom`, con el entorno activo:

```bash
python -m pip install --require-hashes --only-binary :all: -r requirements/runtime.txt
cd stockroom
python -m pytest --version
python -m pytest -q tests/test_rules.py
```

## Resultados esperados

La versión es la del lock, y las 28 pruebas de las reglas de inventario pasan. El tiempo cambia en cada ejecución:

```text
$ python -m pytest --version
pytest 9.2.0
```

```text
$ python -m pytest -q tests/test_rules.py
............................                                             [100%]
28 passed in 0.03s
```

## Errores comunes

"No module named pytest": el entorno no está activo, o la instalación no terminó. Actívalo de nuevo en cada terminal nueva. Usar otra versión de Python: la guía se prueba con Python 3.12. "Activate.ps1 cannot be loaded": PowerShell bloquea los scripts; ejecuta `Set-ExecutionPolicy -Scope Process RemoteSigned` e inténtalo de nuevo, lo que vale solo para esa ventana. Escribir solo `pytest` puede iniciar otra instalación; `python -m pytest` siempre usa el entorno activo.

## Seguridad

Instalar un paquete ejecuta el trabajo de otras personas en tu máquina. Los hashes garantizan que recibes los mismos archivos que esta guía registró, no que esos archivos estén libres de defectos. Nunca uses `sudo` para instalar paquetes.

## Actividad guiada

Pide a pip que instale pytest sin indicar su hash. La opción `--dry-run` solo simula, así que nada cambia en tu entorno:

```bash
python -m pip install --dry-run --force-reinstall --no-deps --require-hashes "pytest==9.2.0"
```

¿Lo aceptó pip? ¿Qué sugiere el mensaje, y por qué copiar esa sugerencia sin comprobarla sería un mal hábito? Compara con la [respuesta](../answers/README.es.md#entorno-virtual-y-dependencias-fijadas).

## Resumen

Un entorno por proyecto, versiones exactas y hashes: así el resultado de una prueba depende de tu código. Activa el entorno, entra en `stockroom` y ejecuta `python -m pytest -q`.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Por qué probar software](../why-test/README.es.md) · [Siguiente: El proyecto Stockroom](../the-stockroom-project/README.es.md)
