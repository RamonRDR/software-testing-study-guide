# Encontrar el commit con git bisect

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Usar una prueba como verificación de git bisect para hallar el commit que rompió una regla

## Prerrequisitos

[Pruebas de regresión](../regression-tests/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`. También necesitas Git, que usaste para descargar la guía.

## Conceptos

A veces una regla funcionaba el mes pasado y no funciona hoy, y hay muchos commits entre los dos momentos. `git bisect` encuentra el commit que la rompió. Le das un commit malo, en el que la regla está rota, y un commit bueno, más antiguo, en el que todavía funcionaba. Git te lleva a un commit intermedio y pregunta cuál de los dos es. Cada respuesta elimina la mitad de los commits que quedan, así que mil commits necesitan unas diez respuestas.

Una prueba puede responder en tu lugar. Con `git bisect run`, Git ejecuta un comando en cada commit y lee su código de salida: 0 significa bueno, y 1 significa malo. pytest termina con 0 cuando pasan todas las pruebas y con 1 cuando falla alguna.

En cada paso, Git cambia los archivos de la carpeta por los de otro commit. Por eso la prueba debe estar en un archivo que no esté en ningún commit. Git no toca ese archivo.

## Ejemplos

Vas a practicar en un repositorio separado, y no en el de la guía. Un pequeño script lo crea, con 12 commits, al lado de la carpeta de la guía:

```bash
python practice/m06/bisecting-history/example/make_history.py ../../shop-history
cd ../../shop-history
git log --oneline
```

```text
24aa3fe Correct the opening hours
dc18958 Add the opening hours
8e21fb5 Shorten the cost rule
c458e10 Name the cost
2d2deae Mention the weekend
43c31e8 Simplify the weekend rule
54166a8 Describe the module
b647b52 Explain the delivery cost
d3064c8 Add the delivery cost
f158ab5 Explain the delivery day
f753ef0 Add a README
337e827 Add the delivery day
```

El commit más nuevo está arriba. La carpeta también tiene `test_thursday.py`, que no está en ningún commit:

```python
from datetime import date

from delivery import delivery_day


def test_order_on_thursday_arrives_on_monday():
    assert delivery_day(date(2027, 1, 14)) == date(2027, 1, 18)
```

En `HEAD`, el commit actual, esta prueba falla. `HEAD~11` es el commit 11 pasos antes, el primero, en el que la regla estaba bien. Empieza por el commit malo y después da el bueno:

```bash
git bisect start HEAD HEAD~11
git bisect run python -m pytest -q test_thursday.py
git show refs/bisect/bad
git bisect reset
```

## Resultados esperados

Git y pytest escriben más que esto. Estas son las líneas que importan:

```text
Bisecting: 5 revisions left to test after this (roughly 3 steps)
[54166a8df84ece5b01fc51f6bd7dd27043f03381] Describe the module
1 passed in 0.01s
Bisecting: 2 revisions left to test after this (roughly 2 steps)
[c458e10f5eaa7f7e7057d6950dabd71379ba46fa] Name the cost
1 failed in 0.02s
Bisecting: 0 revisions left to test after this (roughly 1 step)
[2d2deaec4203f32eafcb6355867eb89b5e2ca2a6] Mention the weekend
1 failed in 0.02s
Bisecting: 0 revisions left to test after this (roughly 0 steps)
[43c31e895955ccf804bb077747577e1669474441] Simplify the weekend rule
1 failed in 0.01s
43c31e895955ccf804bb077747577e1669474441 is the first bad commit
    Simplify the weekend rule
```

Bastaron cuatro ejecuciones de la prueba. El commit encontrado no es uno de los últimos, y su mensaje solo habla de una simplificación. `git show refs/bisect/bad` muestra el cambio, porque `refs/bisect/bad` es el nombre que Git da al commit encontrado:

```diff
-    while day.weekday() >= 5:
+    if day.weekday() > 5:
```

Ahora tienes la causa, y no solo el síntoma: con `>`, el sábado, que es el número 5, dejó de formar parte del fin de semana. El último comando, `git bisect reset`, devuelve la carpeta al commit más nuevo.

## Errores comunes

Intercambiar los dos commits: el malo va primero. Usar como bueno un commit en el que la prueba no puede ejecutarse, por ejemplo porque la función todavía no existía: pytest termina con 2, y Git entiende como malo cualquier código de 1 a 127, excepto 125, que significa "salta este commit". Usar una prueba que falla solo a veces: una respuesta equivocada lleva al commit equivocado. Olvidar `git bisect reset` y trabajar en un commit antiguo.

## Seguridad

Bisect cambia los archivos de la carpeta muchas veces. Antes de usarlo en tu propio proyecto, guarda tus cambios en un commit. El script de esta lección rechaza una carpeta que ya existe y una que está dentro de otro repositorio. Cuando termines la actividad, puedes borrar `shop-history`.

## Actividad guiada

En el mismo repositorio hay otro defecto. La regla es "los pedidos de 10 unidades o más tienen entrega gratis", pero hoy un pedido de 10 unidades paga.

1. En la carpeta `shop-history`, escribe `test_cost.py` con una prueba para esta regla. La función es `delivery_cost(units)`, en `delivery.py`. Mira cómo falla la prueba.
2. Con `git log --oneline`, elige un commit bueno en el que esta función ya existía.
3. Ejecuta bisect con tu prueba. ¿Qué commit rompió la regla, y qué cambió en él?
4. Vuelve al commit más nuevo con `git bisect reset`.

Compara con la [respuesta](../answers/README.es.md#encontrar-el-commit-con-git-bisect).

## Resumen

Dale a Git un commit malo, uno bueno y una prueba que responda sin dudas. En pocos pasos, muestra el cambio que rompió la regla.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Pruebas de regresión](../regression-tests/README.es.md)
