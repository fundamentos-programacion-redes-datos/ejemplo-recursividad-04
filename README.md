# Recursividad en Python

## 1. Introducción

La **recursividad** es una técnica de programación que permite que una función se llame a sí misma para resolver un problema. Cada llamada representa una nueva ejecución de la función, con sus propias variables locales. Las llamadas anteriores permanecen pendientes hasta que la ejecución más reciente devuelve un resultado.

En este ejemplo se utiliza la recursividad para validar el ingreso de edades. Si el usuario proporciona una edad negativa, la función vuelve a ejecutarse; si proporciona una edad mayor o igual a cero, retorna el valor ingresado.

El ejemplo también integra conceptos estudiados previamente: funciones, parámetros, retorno de valores, estructuras condicionales, ciclos repetitivos, contadores y listas.

## 2. Objetivo del ejemplo

Desarrollar un programa que permita ingresar cuatro edades, validar que sean mayores o iguales a cero, almacenarlas en una lista y finalmente presentarlas en pantalla.

La solución utiliza dos mecanismos de repetición con diferentes responsabilidades:

- El ciclo `while` controla la cantidad de edades que se deben almacenar.
- La recursividad permite solicitar nuevamente una edad cuando el usuario ingresa un valor negativo.

## 3. Código fuente

```python
"""
    Ejemplo de recursividad
"""

def ingresar_edad(numero):
    v = input(f"Ingrese la {numero} edad: ")
    v = int(v)

    if v >= 0:
        return v
    else:
        return ingresar_edad(numero)


def ingresar_datos(valor):
    i = 1
    lista = []
    while i <= valor:
        edad = ingresar_edad(i)
        lista.append(edad)
        i = i + 1

    return lista


# Punto de entrada principal del script
if __name__ == '__main__':
    mi_lista = ingresar_datos(4)
    for l in mi_lista:
        print(l)
```

## 4. Análisis de la función recursiva `ingresar_edad()`

```python
def ingresar_edad(numero):
    v = input(f"Ingrese la {numero} edad: ")
    v = int(v)

    if v >= 0:
        return v
    else:
        return ingresar_edad(numero)
```

Esta función recibe el parámetro `numero`, que identifica la posición de la edad que se está solicitando. La variable local `v` almacena el valor ingresado por el usuario, convertido a un número entero mediante `int()`.

Una función recursiva necesita distinguir dos situaciones fundamentales.

### 4.1. Caso base

```python
if v >= 0:
    return v
```

El **caso base** es la condición que permite finalizar las llamadas recursivas. Si la edad ingresada es mayor o igual a cero, la función retorna el valor de `v` sin realizar una nueva llamada.

Por ejemplo, si se ingresa `18`, la función retorna `18`.

### 4.2. Caso recursivo

```python
else:
    return ingresar_edad(numero)
```

El **caso recursivo** se produce cuando la edad es negativa. En esta situación, la función se llama a sí misma para solicitar un nuevo valor.

Obsérvese que el parámetro `numero` se mantiene: todavía se necesita obtener una edad válida para la misma posición de la lista. El nuevo intento proporciona un nuevo valor para `v`.

| Elemento | Implementación en el ejemplo |
| --- | --- |
| Función recursiva | `ingresar_edad(numero)` |
| Caso base | `v >= 0` |
| Caso recursivo | `v < 0` |
| Llamada recursiva | `ingresar_edad(numero)` |
| Retorno del resultado | `return ingresar_edad(numero)` |

## 5. Seguimiento de las llamadas recursivas

Supóngase que se ejecuta la instrucción:

```python
edad = ingresar_edad(1)
```

El usuario proporciona tres edades negativas antes de ingresar una edad válida:

```text
Ingrese la 1 edad: -10
Ingrese la 1 edad: -5
Ingrese la 1 edad: -2
Ingrese la 1 edad: 20
```

### 5.1. Proceso de llamadas

| Llamada | Función | Valor local de `v` | Acción |
| --- | --- | ---: | --- |
| 1 | `ingresar_edad(1)` | -10 | Llama nuevamente a la función. |
| 2 | `ingresar_edad(1)` | -5 | Llama nuevamente a la función. |
| 3 | `ingresar_edad(1)` | -2 | Llama nuevamente a la función. |
| 4 | `ingresar_edad(1)` | 20 | Retorna 20 (caso base). |

```text
Llamada 1: ingresar_edad(1)  v = -10
    └── Llamada 2: ingresar_edad(1)  v = -5
          └── Llamada 3: ingresar_edad(1)  v = -2
                └── Llamada 4: ingresar_edad(1)  v = 20
                      └── Caso base: return 20
```

Cada llamada dispone de su propia variable local `v`. Por lo tanto, aunque se ejecuta la misma función, los valores de las cuatro ejecuciones son independientes.

### 5.2. Proceso de retorno

Cuando la cuarta llamada encuentra una edad válida, las llamadas pendientes finalizan en orden inverso:

```text
Llamada 4 (v = 20)   retorna 20
        ↓
Llamada 3 (v = -2)   retorna 20
        ↓
Llamada 2 (v = -5)   retorna 20
        ↓
Llamada 1 (v = -10)  retorna 20
        ↓
edad = 20
```

Este mecanismo se relaciona con la **pila de llamadas** (*call stack*), que mantiene los contextos de ejecución de las funciones pendientes. La última llamada realizada es la primera en finalizar.

> No se almacenan las edades negativas. Las llamadas anteriores transmiten el valor válido obtenido por la última llamada.

## 6. Importancia del `return` en la recursividad

La instrucción:

```python
return ingresar_edad(numero)
```

primero ejecuta una nueva llamada y, cuando esta finaliza, devuelve su resultado a quien llamó a la función actual.

No es equivalente a escribir:

```python
else:
    ingresar_edad(numero)
```

En esta segunda versión, se realiza la llamada recursiva, pero se descarta su resultado. Al finalizar la llamada original sin un `return` explícito, Python devuelve `None`.

Por ejemplo, si se ingresa `-5` y posteriormente `20`, la versión correcta retorna `20`, mientras que la versión sin `return` retorna `None`.

## 7. Análisis de la función `ingresar_datos()`

```python
def ingresar_datos(valor):
    i = 1
    lista = []
    while i <= valor:
        edad = ingresar_edad(i)
        lista.append(edad)
        i = i + 1

    return lista
```

Esta función recibe la cantidad de edades que se desea ingresar mediante el parámetro `valor`. Inicializa el contador `i` y una lista vacía.

En cada iteración del ciclo `while`:

1. Invoca a `ingresar_edad(i)` para obtener una edad válida.
2. Espera a que finalicen las posibles llamadas recursivas.
3. Almacena la edad retornada mediante `lista.append(edad)`.
4. Incrementa el contador `i` en una unidad.

Al finalizar el ciclo, retorna la lista completa.

Es importante distinguir que `ingresar_datos()` **no es una función recursiva**: utiliza un ciclo `while` e invoca a otra función que sí es recursiva.

El contador únicamente avanza después de obtener y almacenar una edad válida. Los intentos incorrectos no consumen posiciones de la lista.

## 8. Punto de entrada principal del programa

```python
if __name__ == '__main__':
    mi_lista = ingresar_datos(4)
    for l in mi_lista:
        print(l)
```

La condición `if __name__ == '__main__':` permite que este bloque se ejecute cuando el archivo se ejecuta directamente como programa. Si el archivo se importa como módulo desde otro script, el bloque no se ejecuta automáticamente.

La instrucción `ingresar_datos(4)` solicita cuatro edades válidas y almacena la lista retornada en `mi_lista`. El ciclo `for` recorre la lista y presenta cada edad en una línea independiente.

## 9. Ejemplo completo de ejecución

```text
Ingrese la 1 edad: -5
Ingrese la 1 edad: 18
Ingrese la 2 edad: 21
Ingrese la 3 edad: -8
Ingrese la 3 edad: -2
Ingrese la 3 edad: 25
Ingrese la 4 edad: 30
18
21
25
30
```

| Posición | Valores ingresados | Edad almacenada | Estado de la lista |
| ---: | --- | ---: | --- |
| 1 | -5, 18 | 18 | `[18]` |
| 2 | 21 | 21 | `[18, 21]` |
| 3 | -8, -2, 25 | 25 | `[18, 21, 25]` |
| 4 | 30 | 30 | `[18, 21, 25, 30]` |

Se realizan siete ingresos, pero solamente cuatro edades se almacenan en la lista. Los otros tres ingresos provocan llamadas recursivas adicionales.

## 10. Flujo general de la solución

```mermaid
flowchart TD
    A[Programa principal] --> B[ingresar_datos con valor 4]
    B --> C[Inicializar contador y lista]
    C --> D{Quedan edades por ingresar?}
    D -->|Sí| E[ingresar_edad]
    E --> F[Leer edad]
    F --> G{Edad mayor o igual a cero?}
    G -->|No| H[Realizar llamada recursiva]
    H --> F
    G -->|Sí| I[Retornar edad por las llamadas pendientes]
    I --> J[Almacenar edad e incrementar contador]
    J --> D
    D -->|No| K[Retornar lista]
    K --> L[Presentar edades con for]
```

El diagrama resume el flujo lógico. Las nuevas ejecuciones de `ingresar_edad()` permanecen apiladas hasta alcanzar el caso base; no se trata de un ciclo `while` dentro de esa función.

## 11. Recursividad frente a iteración

Este mismo proceso de validación también se puede implementar mediante un ciclo repetitivo.

### Solución recursiva

```python
def ingresar_edad(numero):
    v = int(input(f"Ingrese la {numero} edad: "))

    if v >= 0:
        return v
    else:
        return ingresar_edad(numero)
```

### Solución iterativa

```python
def ingresar_edad(numero):
    v = int(input(f"Ingrese la {numero} edad: "))

    while v < 0:
        v = int(input(f"Ingrese la {numero} edad: "))

    return v
```

| Característica | Recursividad | Iteración |
| --- | --- | --- |
| Mecanismo de repetición | Llamadas a la misma función | Ciclo `while` |
| Finalización | Caso base | Condición del ciclo falsa |
| Contextos de ejecución | Uno por cada llamada pendiente | Una sola llamada a la función |
| Variables locales | Independientes en cada llamada | Se reutilizan dentro del ciclo |
| Memoria auxiliar para los intentos | Crece con las llamadas pendientes | Constante respecto al número de intentos |

Para validar entradas en una aplicación real, normalmente resulta más conveniente la solución iterativa. La solución recursiva de este ejemplo tiene una finalidad didáctica: comprender las llamadas a funciones, sus contextos de ejecución y la propagación del resultado.

## 12. Consideraciones importantes

- El criterio de validación del ejemplo acepta cualquier entero mayor o igual a cero. No establece una edad máxima.
- Se supone que el usuario ingresa valores enteros. Si introduce texto o un número decimal como `18.5`, `int()` producirá una excepción `ValueError`.
- La finalización de la recursividad depende de que el usuario proporcione una edad válida. Si se realizan demasiadas llamadas recursivas, Python puede generar una excepción `RecursionError`.
- El código se mantiene sencillo para concentrar la explicación en la recursividad, sin incorporar mecanismos adicionales de manejo de excepciones.

## 13. Ejecución del programa

El ejemplo utiliza Python 3.6 o superior y no requiere instalar librerías externas.

Si el código se encuentra en un archivo denominado `ejemplo.py`, se puede ejecutar desde una terminal mediante:

```bash
python3 ejemplo.py
```

## 14. Conclusión

Este ejemplo permite comprender que la recursividad no consiste únicamente en repetir instrucciones, sino en generar nuevas ejecuciones de una función hasta alcanzar un caso base. Cada ejecución tiene su propio contexto y puede retornar un resultado a la llamada anterior.

El uso conjunto de funciones, recursividad, condicionales, ciclos y listas demuestra cómo distintos conceptos de programación pueden colaborar dentro de una misma solución, cada uno con una responsabilidad específica.

**La recursividad no sustituye necesariamente a los ciclos repetitivos: constituye una estrategia adicional para diseñar y resolver problemas computacionales.**
