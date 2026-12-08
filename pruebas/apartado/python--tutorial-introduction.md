Una introducción informal a Python

En los siguientes ejemplos, la entrada y la salida se distinguen por la presencia o ausencia de prompts (`>>>` y `...`): para repetir el ejemplo, escribe todo después del prompt, cuando aparece; las líneas que no comienzan con un prompt son emitidas desde el intérprete. Ten en cuenta que en un ejemplo un prompt secundario en una linea en solitario significa que debes escribir una línea en blanco. Esto se utiliza para finalizar un comando multilínea.

Muchos de los ejemplos de este manual, incluso aquellos ingresados en el prompt interactivo, incluyen comentarios. Los comentarios en Python comienzan con el carácter numeral, `#`, y se extienden hasta el final visible de la línea. Un comentario quizás aparezca al comienzo de la línea o seguido de espacios en blanco o código, pero no dentro de una cadena de caracteres. Un carácter numeral dentro de una cadena de caracteres es sólo un carácter numeral. Ya que los comentarios son para aclarar código y no son interpretados por Python, pueden omitirse cuando se escriben los ejemplos.

Algunos ejemplos::

Usando Python como una calculadora

Probemos algunos comandos simples de Python. Inicia el intérprete y espera el prompt primario, `>>>`. (No debería tardar mucho.)

Números

El intérprete funciona como una simple calculadora: puedes introducir una expresión en él y este escribirá los valores. La sintaxis es sencilla: los operadores `+`, `-`, `*` y `/` se pueden usar para realizar operaciones aritméticas; los paréntesis (`()`) pueden ser usados para agrupar. Por ejemplo::

Los números enteros (ej. `2`, `4`, `20`) tienen tipo `int`, los que tienen una parte fraccionaria (por ejemplo `5.0`, `1.6`) tiene el tipo `float`. Vamos a ver más acerca de los tipos numéricos más adelante en el tutorial.

La división (`/`) siempre retorna un número decimal de punto flotante. Para hacer `floor division` y obtener un número entero como resultado  puede usarse el operador `//`; para calcular el resto puedes usar `%`::

Con Python, es posible usar el operador `**` para calcular potencias [#]_::

El signo igual (`=) se usa para asignar un valor a una variable. Después, no se muestra ningún resultado antes del siguiente prompt interactivo::

Si una variable no está "definida" (no se le ha asignado un valor), al intentar usarla dará un error::

Hay soporte completo de punto flotante; operadores con operando mezclados convertirán los enteros a punto flotante::

En el modo interactivo, la última expresión impresa se asigna a la variable `.  Esto significa que cuando se está utilizando Python como calculadora, es más fácil seguir calculando, por ejemplo::

Esta variable debe ser tratada como de sólo lectura por el usuario. No le asignes explícitamente un valor; crearás una variable local independiente con el mismo nombre enmascarando la variable con el comportamiento mágico.

Además de `int` y `float`, Python admite otros tipos de números, como `decimal.Decimal` y `fractions.Fraction`. Python también tiene soporte incorporado para `complex numbers`, y usa el sufijo `j` o `J` para indicar la parte imaginaria (por ejemplo, `3+5j`).

Texto

Python puede manipular texto (representado por el tipo `str`, conocido como "cadenas de caracteres") al igual que números. Esto incluye caracteres "`!`", palabras "`conejo`", nombres "`París`", oraciones "`¡Te tengo a la vista!`", etc. "`Yay! :)`". Se pueden encerrar en comillas simples (`'...'`) o comillas dobles (`"..."`) con el mismo resultado [#]_.

Para citar una cita, debemos "escapar" la cita precediéndola con `\`. Alternativamente, podemos usar el otro tipo de comillas::

En el intérprete de Python, la definición de cadena y la cadena de salida pueden verse diferentes. La función `print` produce una salida más legible, omitiendo las comillas de encuadre e imprimiendo caracteres escapados y especiales::

Si no quieres que los caracteres precedidos por `\` se interpreten como caracteres especiales, puedes usar *cadenas sin formato* agregando una `r` antes de la primera comilla::

Hay un aspecto sutil en las cadenas sin formato: una cadena sin formato no puede terminar en un número impar de caracteres `\`; consultar `en preguntas frequentes` para obtener más información y soluciones.

Las cadenas se pueden concatenar (pegar juntas) con el operador `+` y se pueden repetir con `*`::

Dos o más *cadenas literales* (es decir, las encerradas entre comillas) una al lado de la otra se concatenan automáticamente. ::

Esta característica es particularmente útil cuando quieres dividir cadenas largas::

Esto solo funciona con dos literales, no con variables ni expresiones::

Si quieres concatenar variables o una variable y un literal, usa `+`::

Las cadenas de texto se pueden *indexar* (subíndices), el primer carácter de la cadena tiene el índice 0. No hay un tipo de dato diferente para los caracteres; un carácter es simplemente una cadena de longitud uno::

Los índices también pueden ser números negativos, para empezar a contar desde la derecha::

Nótese que -0 es lo mismo que 0, los índice negativos comienzan desde -1.

Además de los índices, las *rebanadas* (slicing) también están soportadas. Mientras que la indexación se utiliza para obtener caracteres individuales, *rebanar* te permite obtener una subcadena::

Los índices de las rebanadas tienen valores por defecto útiles; el valor por defecto para el primer índice es cero, el valor por defecto para el segundo índice es la longitud de la cadena a rebanar. ::

Nótese cómo el inicio siempre se incluye y el final siempre se excluye. Esto asegura que `s[:i] + s[i:]` siempre sea igual a `s`::

Una forma de recordar cómo funcionan las rebanadas es pensar que los índices apuntan *entre* caracteres, con el borde izquierdo del primer carácter numerado 0. Luego, el punto derecho del último carácter de una cadena de *n* caracteres tiene un índice *n*, por ejemplo ::

La primera fila de números da la posición de los índices 0...6 en la cadena; La segunda fila da los correspondientes indices negativos. La rebanada desde *i* hasta *j* consta de todos los caracteres entre los bordes etiquetados *i* y *j*, respectivamente.

Para índices no negativos, la longitud de la rebanada es la diferencia de los índices, si ambos están dentro de los límites. Por ejemplo, la longitud de `word[1:3]` es 2.

Intentar usar un índice que es muy grande resultará en un error::

Sin embargo, los índices de rebanadas fuera de rango se manejan satisfactoriamente cuando se usan para rebanar::

Las cadenas de Python no se pueden modificar, son `immutable`. Por eso, asignar a una posición indexada de la cadena resulta en un error:

Si necesitas una cadena diferente, deberías crear una nueva::

La función incorporada `len` retorna la longitud de una cadena::

`textseq`

Las cadenas de texto son ejemplos de *tipos secuencias* y soportan las operaciones comunes para esos tipos.

`string-methods`

Las cadenas de texto soportan una gran cantidad de métodos para transformaciones básicas y búsqueda.

`f-strings`

Literales de cadena que tienen expresiones embebidas.

`formatstrings`

Aquí se da información sobre formateo de cadenas de texto con `str.format`.

`old-string-formatting`

Aquí se describen con más detalle las antiguas operaciones para formateo utilizadas cuando una cadena de texto está a la izquierda del operador `%`.

Listas

Python tiene varios tipos de datos *compuestos*, utilizados para agrupar otros valores. El más versátil es la *lista*, la cual puede ser escrita como una lista de valores separados por coma (ítems) entre corchetes. Las listas pueden contener ítems de diferentes tipos, pero usualmente los ítems son del mismo tipo. ::

Al igual que las cadenas (y todas las demás tipos integrados `sequence`), las listas se pueden indexar y segmentar:

Las listas también admiten operaciones como concatenación::

A diferencia de las cadenas, que son `immutable`, las listas son de tipo `mutable`, es decir, es posible cambiar su contenido::

Todas las operaciones de rebanado retornan una nueva lista que contiene los elementos pedidos. Esto significa que la siguiente rebanada retorna una `shallow copy` de la lista::

También es posible asignar a una rebanada, y esto incluso puede cambiar la longitud de la lista o vaciarla totalmente::

La función predefinida `len` también sirve para las listas ::

Es posible anidar listas (crear listas que contengan otras listas), por ejemplo::

Primeros pasos hacia la programación

Este ejemplo introduce varias características nuevas.

La primera línea contiene una *asignación múltiple*: las variables `a` y `b` obtienen simultáneamente los nuevos valores 0 y 1. En la última línea esto se usa nuevamente, demostrando que las expresiones de la derecha son evaluadas primero antes de que se realice cualquiera de las asignaciones. Las expresiones del lado derecho se evalúan de izquierda a derecha.

El bucle `while` se ejecuta mientras la condición (aquí: `a < 10`) sea verdadera. En Python, como en C, cualquier valor entero que no sea cero es verdadero; cero es falso. La condición también puede ser una cadena de texto o una lista, de hecho, cualquier secuencia; cualquier cosa con una longitud distinta de cero es verdadera, las secuencias vacías son falsas. La prueba utilizada en el ejemplo es una comparación simple. Los operadores de comparación estándar se escriben igual que en C: `<` (menor que), `>` (mayor que), `==` (igual a), `<=` (menor que o igual a), `>=` (mayor que o igual a) y `!=` (distinto a).

El cuerpo del bucle está *indentado*: la indentación es la forma que usa Python para agrupar declaraciones. En el intérprete interactivo debes teclear un tabulador o espacio(s) para cada línea indentada. En la práctica vas a preparar entradas más complicadas para Python con un editor de texto; todos los editores de texto modernos tienen la facilidad de agregar la indentación automáticamente. Cuando se ingresa una instrucción compuesta de forma interactiva, se debe finalizar con una línea en blanco para indicar que está completa (ya que el analizador no puede adivinar cuando tecleaste la última línea). Nota que cada línea de un bloque básico debe estar sangrada de la misma forma.

El parámetro nombrado *end* puede usarse para evitar el salto de linea al final de la salida, o terminar la salida con una cadena diferente:

Notas al pie

Debido a que `**` tiene una prioridad mayor que `-`, `-3**2` se interpretará como `-(3**2)`, por lo tanto dará como resultado `-9`. Para evitar esto y obtener `9`, puedes usar `(-3)**2`.

A diferencia de otros lenguajes, caracteres especiales como ``\
` tienen el mismo significado con simple(`'...'`) y dobles (`"..."`) comillas. La única diferencia entre las dos es que dentro de las comillas simples no existe la necesidad de escapar `"` (pero tienes que escapar `\'``) y viceversa.

# (hash)

comentario

<!-- Fuente: https://github.com/python/python-docs-es/blob/efeacd71f89d2a193e808625bd3cb9241b86596f/tutorial/introduction.po
     Proyecto: python/python-docs-es (commit efeacd71f8).
     Licencia: PSF License Version 2 (ejemplos: Zero-Clause BSD), https://docs.python.org/es/3/license.html
     Cambios: texto de los msgstr del fichero .po, un párrafo por entrada, sin las entradas vacías ni las dudosas (fuzzy). El marcado en línea de reST pasa a Markdown. -->
