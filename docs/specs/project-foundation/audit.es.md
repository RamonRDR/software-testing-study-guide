# Auditoría

[English](audit.md) · [Português](audit.pt-BR.md) · [Español](audit.es.md)

## Sprint 1

Verificado localmente el 23/12/2026 con Python 3.12.3 en Linux:

- El validador de la fundación, el validador del currículo y las pruebas unitarias pasan, solo con la biblioteca estándar.
- La suite de Stockroom pasa con pytest 9.2.0 y pytest-cov 7.1.0 del lock con hashes, en el orden del archivo y en el orden inverso, con cobertura total de ramas.
- El smoke señala un defecto plantado en las reglas, una prueba que depende del orden, una prueba omitida y un recuento incorrecto.

Repositorio verificado por lectura el mismo día: público, MIT, `main` en `b372891`, solo squash, eliminación automática de ramas fusionadas, secret scanning y push protection activados. El ruleset `main protection` (30372933) está activo y sin bypass; exige PR, conversaciones resueltas e historial lineal, y bloquea la eliminación y el force push.

Este registro no verifica: Windows, los checks obligatorios ni Codex Review. Su evidencia queda en el PR.

## Sprint 2

Verificado localmente el 23/12/2026 con Python 3.12.3 en Linux:

- Todos los comandos y sesiones de Python de M00 se ejecutaron, y la salida coincide con el texto, sin contar los tiempos.
- Las soluciones encuentran todos los defectos plantados de sus ejercicios, y la suite del propio proyecto encuentra los seis del catálogo.
- Los tres starts se comportan como se documenta: dos no tienen pruebas recolectadas, y uno no encuentra ninguno de los dos defectos.
- La actividad del ciclo diario se hizo a mano: la prueba prevista falló, pasó después de deshacer el cambio, y no quedó ningún cambio.

Este registro no verifica: los comandos de PowerShell de la lección de entorno, Windows ni Codex Review. Los dos últimos quedan en el PR. Los defectos plantados muestran lo que una suite detecta, no que esté completa.

## Sprint 3

Verificado localmente el 23/12/2026 con Python 3.12.3 en Linux:

- Todos los comandos y sesiones de Python de M00 a M03 se ejecutaron, y la salida coincide con el texto, sin contar los tiempos.
- Los comandos también se ejecutaron con Python 3.12.13, que subraya más código en un traceback que 3.12.3. La prueba de las lecciones ignora esas líneas.
- Las soluciones encuentran todos los defectos plantados de sus ejercicios, y la suite del propio proyecto encuentra los 32 de los catálogos.
- Esa última comprobación encontró un hueco en la suite: ninguna prueba notaba los acentos guardados como códigos. Se añadió una prueba.
- Los tres módulos se escribieron por separado y después se leyeron en conjunto en inglés. Las traducciones se leyeron por muestra.

Este registro no verifica: los comandos de PowerShell sobre el código de salida de M01, Windows ni Codex Review. Los dos últimos quedan en el PR. Dos afirmaciones de M03 sobre las carpetas temporales de pytest vienen de su documentación y no se probaron.

## Sprint 4

Verificado localmente el 24/12/2026 con Python 3.12.3 y 3.12.13 en Linux:

- Todos los comandos y sesiones de Python de M00 a M06 se ejecutaron con las dos versiones, y la salida coincide con el texto.
- Las soluciones encuentran todos los defectos plantados de sus ejercicios, y la suite del propio proyecto encuentra los 59 de los catálogos.
- El script de la lección de bisect y su primera búsqueda tienen pruebas que se ejecutan en una carpeta temporal.
- Los tres módulos se escribieron por separado y después se leyeron en conjunto en inglés. Las traducciones se leyeron por muestra.

CI no compara: las sesiones de pdb y la salida de `git bisect`, copiadas de ejecuciones reales con rutas acortadas y solo las líneas que importan. Este registro no verifica: Windows ni Codex Review, que quedan en el PR.

## Sprint 5

Verificado localmente el 24/12/2026 con Python 3.12.3 y 3.12.13 en Linux:

- Todos los comandos y sesiones de Python de M00 a M08, y todos los comandos de M10, se ejecutaron con las dos versiones, y la salida coincide con el texto.
- Las soluciones encuentran todos los defectos plantados de sus ejercicios, y la suite del propio proyecto encuentra los 72 de los catálogos.
- Cada ejemplo de la referencia es un fragmento de un archivo o un comando real. CI no ejecuta los comandos escritos como comentario dentro de un fragmento.
- Los dos módulos y la referencia se escribieron por separado y después se leyeron en conjunto en inglés. Las traducciones se leyeron por muestra.
- El README listaba M01 a M03 dos veces desde el Sprint 4. Se corrigió, y ahora el validador rechaza una entrada repetida, ausente o fuera de lugar.

CI no compara las salidas de `--durations`, porque los tiempos cambian. El start del ejercicio de la prueba inestable no se ejecuta, porque solo falla a veces. Este registro no verifica: Windows ni Codex Review, que quedan en el PR.

## Sprint 6

Verificado localmente el 24/12/2026 con Python 3.12.3 y 3.12.13 en Linux:

- Todos los comandos de los proyectos y de sus soluciones se ejecutaron con las dos versiones, y la salida coincide con el texto.
- Las soluciones encuentran todos los defectos plantados de los 8 proyectos y 12 desafíos. La suite del propio proyecto encuentra los 131 de los catálogos, después de seis pruebas nuevas para detalles que antes no notaba.
- El código de los quizzes se ejecutó, y cada salida coincide con la respuesta publicada.
- Los proyectos, desafíos y evaluaciones se escribieron por separado y después se leyeron en conjunto en inglés. Las traducciones se leyeron por muestra.

Lo que las comprobaciones no demuestran: la calidad de una respuesta a una pregunta o entrevista, que depende de la rúbrica y de la persona, y el tiempo de cada proyecto, que es una estimación. La CI no ejecuta las extensiones de los proyectos. Este registro no verifica: Windows ni Codex Review, que quedan en el PR.

## Sprint 7

Verificado localmente el 24/12/2026 con Python 3.12.3 y 3.12.13 en Linux:

- Las páginas en portugués y español las leyeron completas revisores que no las escribieron, y el camino de quien aprende se siguió en inglés. Todas las correcciones se aplicaron en cada idioma en el que corresponden.
- El hallazgo más importante: en la primera actividad del ciclo diario de pruebas, el comando se detenía en una prueba distinta de la que está en la respuesta. La actividad ahora ejecuta el archivo correcto.
- El SQL básico que M05 necesita, la semilla de un generador aleatorio, `ANY` y los métodos detrás de `with` ahora se explican antes de usarse.
- El consumidor de referencia aceptó los archivos congelados de esta versión y rechazó cada caso inválido. El archivo con código plantado se leyó y nunca se ejecutó.

Lo que las comprobaciones no demuestran: que un sitio muestre el contenido correctamente, porque ninguno lo usa todavía, ni que las traducciones no tengan ningún error más. Este registro no verifica: Windows ni Codex Review, que quedan en el PR.

## Sprint 8

Verificado localmente el 24/12/2026 con Python 3.12.3 en Linux:

- El rojo tiene un contraste de 4,04:1 con el fondo azul marino y de 4,29:1 con el claro, así que se usa en formas, no en texto pequeño. A 24 píxeles, el libro y el símbolo de código pierden detalle.
- El README se vio en una simulación de GitHub, en anchos de escritorio y móvil, claro y oscuro.
- Después del merge del Sprint 7, una prueba de Windows falló en main, y otra falló en la única repetición, así que main queda en rojo hasta este PR. La causa: en Windows, pytest también lee las carpetas vecinas a la de la prueba, y otra prueba borró una de ellas en ese momento. El fallo se reprodujo en Linux con la parte de pytest para Windows y desaparece con `--confcutdir`. Los quizzes ahora usan esa opción. Los números del README vienen de la última ejecución en la que main estaba en verde, después del Sprint 6.

Este registro no verifica: cómo muestra cada sitio la imagen de vista previa, que el mantenedor sube en la configuración de GitHub, ni Windows ni Codex Review, que quedan en el PR.

## Sprint 9

Verificado el 24/12/2026:

- El fallo de Windows no volvió: el Sprint 8 pasó en Ubuntu y Windows en el PR y en main, y el README ahora usa los números de esa ejecución de main.
- La descripción, el sitio, la licencia MIT y los 20 temas del repositorio corresponden al contenido y no necesitan cambios.
- Este sprint cambia solo la presentación, las notas y sus verificaciones.

Este registro forma parte de la versión, así que se escribió antes del tag. El tag, la release y la imagen de vista previa se verifican después de la publicación, fuera de este archivo.
