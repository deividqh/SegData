# Sdata + XindeX

Herramientas de terminal para pedir, validar y transformar datos introducidos por teclado, junto con un sistema de menús jerárquicos e impresión tabular.

El proyecto permite trabajar de dos formas:

- **Modo interactivo:** solicita valores al usuario hasta recibir una entrada válida y devuelve un diccionario.
- **Modo programático:** valida valores o diccionarios completos sin usar input().

El índice visual incluido en over_main_TeclaData.py sirve como demostración de los tipos admitidos, los valores por defecto y el sistema de menús.

## Contenido

- [Características](#características)
- [Requisitos](#requisitos)
- [Instalación](#instalación)
- [Inicio rápido](#inicio-rápido)
- [Estructura del proyecto](#estructura-del-proyecto)
- [Arquitectura](#arquitectura)
- [Tipos de datos admitidos](#tipos-de-datos-admitidos)
- [Uso interactivo con Sdata.get_data](#uso-interactivo-con-sdataget_data)
- [Validación sin consola](#validación-sin-consola)
- [Validación de diccionarios](#validación-de-diccionarios)
- [Campos obligatorios, opcionales y valores por defecto](#campos-obligatorios-opcionales-y-valores-por-defecto)
- [Valores por defecto registrados](#valores-por-defecto-registrados)
- [Referencia de StringTo](#referencia-de-stringto)
- [Validadores puros](#validadores-puros)
- [Sistema de menús XindeX](#sistema-de-menús-xindex)
- [Motor visual Franky](#motor-visual-franky)
- [Utilidades de terminal](#utilidades-de-terminal)
- [Convenciones de retorno](#convenciones-de-retorno)
- [Cómo ampliar el proyecto](#cómo-ampliar-el-proyecto)
- [Comprobaciones del proyecto](#comprobaciones-del-proyecto)
- [Solución de problemas](#solución-de-problemas)
- [Limitaciones actuales](#limitaciones-actuales)

## Características

- Conversión y validación de enteros, decimales, booleanos, fechas y horas.
- Validación de DNI español, correo electrónico e IPv4.
- Selección limitada a un conjunto de opciones mediante BETWEEN.
- Lectura de list, tuple, set y matrices escritas con sintaxis Python.
- Campos obligatorios, opcionales y con valor por defecto.
- Validación individual o por esquema.
- Acumulación de entradas en un diccionario.
- Cancelación de entradas obligatorias mediante <<<.
- Menús jerárquicos con funciones asociadas.
- Índices numéricos, alfabéticos o mixtos.
- Ejecución normal, en submenú o mediante procesos.
- Presentación con colores, marcos, cabecera y pie.

## Requisitos

- Python **3.12 o posterior**. El código utiliza sintaxis de f-strings disponible desde Python 3.12.
- Una terminal con soporte Unicode para mostrar correctamente los marcos y símbolos.
- Dependencias externas:

| Paquete | Versión | Uso |
|---|---:|---|
| colorama | 0.4.6 | Colores ANSI y compatibilidad con terminales de Windows. |
| pyfiglet | 1.0.2 | Generación de texto grande en terminal. |

El resto de módulos utilizados pertenece a la biblioteca estándar de Python.

## Instalación

Ejecuta los comandos desde la raíz del proyecto.

### 1. Crear un entorno virtual

~~~powershell
python -m venv .venv
~~~

### 2. Activarlo en PowerShell

~~~powershell
.\.venv\Scripts\Activate.ps1
~~~

En CMD:

~~~bat
.venv\Scripts\activate.bat
~~~

### 3. Instalar las dependencias

~~~powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
~~~

## Inicio rápido

Inicia la aplicación de demostración:

~~~powershell
python over_main_TeclaData.py
~~~

El programa muestra un menú con ejemplos de todos los tipos gestionados por Sdata.

Controles principales del menú:

| Entrada | Acción |
|---|---|
| a, b.1, c.2, etc. | Ejecuta la opción asociada al índice. |
| <<< | Sale del menú o cancela una petición obligatoria. |
| < | Vuelve a imprimir el menú. |
| ? | Muestra las funciones y definiciones de las opciones. |
| ?? | Muestra la ayuda de XindeX. |
| help | Muestra la ayuda de funciones. |

Importación básica:

~~~python
from data_seg.Sdata import Sdata

resultado = Sdata.validar_dato("42", int)

if resultado.valido:
    print(resultado.valor)  # 42
else:
    print(resultado.error)
~~~

## Estructura del proyecto

~~~text
Teclado/
├── data_seg/
│   ├── __init__.py
│   ├── Sdata.py
│   ├── sdata_console.py
│   ├── sdata_validators.py
│   └── terminal_utils.py
├── menu/
│   ├── __init__.py
│   ├── classXindeX.py
│   └── Franky.py
├── over_main_TeclaData.py
├── requirements.txt
└── readme.md
~~~

### Responsabilidad de cada archivo

| Archivo | Responsabilidad |
|---|---|
| data_seg/Sdata.py | Fachada principal, resultados de validación, valores por defecto y compatibilidad con StringTo. |
| data_seg/sdata_console.py | Interacción mediante input(), repetición de entradas inválidas y cancelación. |
| data_seg/sdata_validators.py | Conversores y validadores puros, sin interacción con el usuario. |
| data_seg/terminal_utils.py | Texto grande, tamaño de terminal e impresión con pausas. |
| menu/classXindeX.py | Creación, relación, presentación y ejecución de menús jerárquicos. |
| menu/Franky.py | Celdas, rangos, tableros, marcos y presentación visual. |
| over_main_TeclaData.py | Punto de entrada y demostración interactiva de Sdata. |
| requirements.txt | Versiones de las dependencias externas. |

## Arquitectura

El flujo de una petición interactiva es:

~~~text
Sdata.get_data()
    └── sdata_console.pedir_dato()
            ├── input()
            └── Sdata.validar_dato()
                    └── sdata_validators
~~~

El flujo de la aplicación de demostración es:

~~~text
over_main_TeclaData.py
    ├── data_seg.Sdata
    └── menu.Over_Main
            ├── XindeX
            └── Franky
~~~

Esta separación permite validar datos sin consola, reutilizar la consola sin duplicar conversiones y modificar la presentación sin mezclarla con la lógica de datos.

## Tipos de datos admitidos

Sdata.TIPOS_VALIDOS contiene los tipos registrados.

| Tipo solicitado | Entrada de ejemplo | Resultado | Observaciones |
|---|---|---|---|
| str | "  hola  " | "hola" | Las cadenas se limpian con strip(). |
| int | "-25" | -25 | No admite decimales ni valores bool. |
| float | "3.14" | 3.14 | Usa punto decimal. También admite enteros y signos. |
| bool | "si" | True | La comparación ignora mayúsculas y espacios. |
| date | "31/12/2026" | date(2026, 12, 31) | Formato dd/mm/AAAA. |
| time | "09:45" | time(9, 45) | Formato HH:MM. |
| list | "uno, dos" | ["uno", "dos"] | Los elementos se conservan como cadenas. |
| tuple | "uno, dos" | ("uno", "dos") | Los elementos se conservan como cadenas. |
| set | "uno, dos" | {"uno", "dos"} | El orden no está garantizado. |
| "DNI" | "00000000T" | "00000000T" | Comprueba formato y letra de control. |
| "EMAIL" | "ana@example.com" | "ana@example.com" | Valida una estructura local@dominio. |
| "IP" | "192.168.1.1" | "192.168.1.1" | Solo IPv4; devuelve su forma canónica. |
| "BETWEEN" | "h" | "H" | Compara sin distinguir mayúsculas y devuelve la opción original. |
| "MATRIX" | "[[1, 2], [3]]" | [[1, 2], [3]] | Debe ser una lista de listas; puede ser irregular o vacía. |

Los nombres especiales no distinguen mayúsculas y minúsculas. Por ejemplo, "between", "BETWEEN" y " Between " se normalizan a BETWEEN.

### Valores booleanos

Se interpretan como True:

~~~text
v, verdad, verdadero, t, true, y, yes, si, s
~~~

Se interpretan como False:

~~~text
f, false, no, n, falso
~~~

No se acepta actualmente la variante acentuada "sí".

### Colecciones

Las colecciones separan una cadena por comas y limpian los espacios:

~~~python
resultado = Sdata.validar_dato("rojo, verde, azul", list)

print(resultado.valor)
# ["rojo", "verde", "azul"]
~~~

No se realiza conversión individual de sus elementos. Por ejemplo, "1, 2" produce ["1", "2"], no [1, 2].

### Matrices

MATRIX utiliza ast.literal_eval(), por lo que interpreta literales de Python sin ejecutar el texto recibido:

~~~python
resultado = Sdata.validar_dato(
    "[[1, 2], ['tres'], []]",
    "MATRIX"
)

print(resultado.valor)
# [[1, 2], ["tres"], []]
~~~

Son válidas las matrices vacías, irregulares y con valores de tipos diferentes. La estructura exterior y cada fila deben ser listas.

## Uso interactivo con Sdata.get_data

Firma:

~~~python
Sdata.get_data(
    key_dict,
    dicc=None,
    tipo=str,
    msg_entrada="Intro... ",
    permite_nulo=False,
    valores_between=None,
    obligatorio=None,
    valor_por_defecto=SIN_VALOR_POR_DEFECTO,
)
~~~

### Parámetros

| Parámetro | Descripción |
|---|---|
| key_dict | Clave utilizada en el diccionario devuelto. |
| dicc | Diccionario existente al que se añadirá la nueva clave cuando sea posible. |
| tipo | Tipo Python o nombre de un tipo especial. |
| msg_entrada | Mensaje mostrado al usuario. Para BETWEEN también puede contener las opciones. |
| permite_nulo | En el modo compatible, permite una entrada vacía y usa el valor registrado por defecto. |
| valores_between | Opciones permitidas para BETWEEN. |
| obligatorio | Si es True, rechaza el vacío; si es False, permite un valor opcional. |
| valor_por_defecto | Valor usado cuando obligatorio=False y la entrada está vacía. |

### Ejemplo acumulativo

~~~python
from datetime import date

from data_seg.Sdata import Sdata


datos = Sdata.get_data(
    key_dict="nombre",
    tipo=str,
    msg_entrada="Introduce tu nombre",
)

if datos is not None:
    datos = Sdata.get_data(
        dicc=datos,
        key_dict="edad",
        tipo=int,
        msg_entrada="Introduce tu edad",
    )

if datos is not None:
    datos = Sdata.get_data(
        dicc=datos,
        key_dict="fecha",
        tipo=date,
        msg_entrada="Introduce una fecha (dd/mm/AAAA)",
    )

print(datos)
~~~

Ejemplo de resultado:

~~~python
{
    "nombre": "Ana",
    "edad": 34,
    "fecha": date(2026, 12, 31),
}
~~~

### Ejemplo con BETWEEN

~~~python
datos = Sdata.get_data(
    key_dict="orientacion",
    tipo="BETWEEN",
    msg_entrada=["VERTICAL", "HORIZONTAL"],
    valores_between=["V", "H"],
)
~~~

msg_entrada controla el texto visible y valores_between controla qué respuestas son válidas. Si valores_between no se proporciona, la consola usa msg_entrada como conjunto de opciones.

### Cancelación

Cuando el campo es obligatorio, el mensaje incluye [ <<< ABORT ]. Si el usuario introduce <<<:

- pedir_dato() devuelve el objeto interno PETICION_ABORTADA.
- Sdata.get_data() transforma esa señal en None.

Por tanto, el código que llama a get_data() debe comprobar si el resultado es None antes de continuar.

### Acumulación y claves repetidas

Cuando dicc contiene datos y key_dict todavía no existe, get_data() modifica y devuelve ese mismo diccionario.

Si no se proporciona dicc, el diccionario está vacío o la clave ya existe, se devuelve un diccionario nuevo con únicamente la clave solicitada. Una clave existente no se sobrescribe dentro del diccionario recibido.

## Validación sin consola

validar_dato() no llama a input() ni modifica diccionarios.

Firma:

~~~python
Sdata.validar_dato(
    valor,
    tipo=str,
    permite_nulo=False,
    valores_between=None,
    obligatorio=None,
    valor_por_defecto=SIN_VALOR_POR_DEFECTO,
)
~~~

Devuelve una instancia inmutable de ResultadoValidacion:

| Atributo | Tipo | Contenido |
|---|---|---|
| valido | bool | Indica si la validación terminó correctamente. |
| valor | object | Valor transformado; por defecto None. |
| error | str | Mensaje de error; vacío si la validación fue correcta. |

### Ejemplos

~~~python
from datetime import date

from data_seg.Sdata import Sdata


entero = Sdata.validar_dato(" 42 ", int)
decimal = Sdata.validar_dato("3.14", float)
booleano = Sdata.validar_dato("si", bool)
fecha = Sdata.validar_dato("31/12/2026", date)
opcion = Sdata.validar_dato(
    "h",
    "BETWEEN",
    valores_between=["V", "H"],
)

assert entero.valor == 42
assert decimal.valor == 3.14
assert booleano.valor is True
assert fecha.valor == date(2026, 12, 31)
assert opcion.valor == "H"
~~~

### Comprobar errores

~~~python
resultado = Sdata.validar_dato("12.5", int)

if not resultado.valido:
    print(resultado.error)
    # El valor no es válido para INT
~~~

Un tipo no registrado produce un resultado inválido:

~~~python
resultado = Sdata.validar_dato("dato", dict)

print(resultado.valido)  # False
print(resultado.error)   # Tipo no admitido: <class 'dict'>
~~~

## Validación de diccionarios

validar_datos() valida varios campos mediante un esquema:

~~~python
from data_seg.Sdata import Sdata


datos = {
    "nombre": " Ana ",
    "edad": "34",
    "modo": "h",
    "alias": "",
    "campo_extra": "se ignora",
}

esquema = {
    "nombre": {
        "tipo": str,
    },
    "edad": {
        "tipo": int,
    },
    "modo": {
        "tipo": "BETWEEN",
        "valores_between": ["V", "H"],
    },
    "alias": {
        "tipo": str,
        "obligatorio": False,
        "valor_por_defecto": "sin alias",
    },
}

resultado = Sdata.validar_datos(datos, esquema)

print(resultado.valido)   # True
print(resultado.datos)
# {
#     "nombre": "Ana",
#     "edad": 34,
#     "modo": "H",
#     "alias": "sin alias",
# }
print(resultado.errores)  # {}
~~~

Cada regla admite:

| Clave | Valor por defecto | Función |
|---|---|---|
| tipo | str | Tipo Python o tipo especial. |
| obligatorio | True | Determina si el campo vacío es un error. |
| valor_por_defecto | Sin valor definido | Se usa cuando el campo es opcional y está vacío. |
| valores_between | None | Opciones válidas cuando tipo es BETWEEN. |

ResultadoDatos es una dataclass inmutable con:

| Atributo | Contenido |
|---|---|
| valido | True únicamente si no existe ningún error. |
| datos | Campos convertidos correctamente. |
| errores | Diccionario campo: mensaje para los campos inválidos. |

Los campos presentes en datos pero ausentes del esquema se ignoran. Los campos del esquema ausentes en datos se validan como None.

validar_datos() lanza TypeError cuando datos o esquema no son diccionarios, o cuando una regla no es un diccionario.

## Campos obligatorios, opcionales y valores por defecto

Existen dos modos para conservar compatibilidad con el comportamiento original.

### Modo compatible: obligatorio=None

| Entrada vacía | permite_nulo | Resultado |
|---|---:|---|
| Sí | False | Error: el dato es obligatorio. |
| Sí | True | Usa Sdata.VALORES_POR_DEFECTO para el tipo. |
| No | Cualquier valor | Valida y transforma la entrada. |

### Modo explícito: obligatorio=True o False

| Configuración | Entrada vacía | Resultado |
|---|---|---|
| obligatorio=True | Sí | Error: el dato es obligatorio. |
| obligatorio=False, sin valor_por_defecto | Sí | Valor válido None. |
| obligatorio=False, valor_por_defecto=None | Sí | Valor válido None. |
| obligatorio=False, valor_por_defecto="" | Sí | Cadena vacía válida. |
| obligatorio=False, default no vacío | Sí | El default se valida y transforma con el tipo solicitado. |

Ejemplo:

~~~python
resultado = Sdata.validar_dato(
    valor="",
    tipo=int,
    obligatorio=False,
    valor_por_defecto="18",
)

print(resultado.valor)  # 18, convertido a int
~~~

## Valores por defecto registrados

Se utilizan cuando obligatorio=None, permite_nulo=True y la entrada está vacía.

| Tipo | Valor por defecto |
|---|---|
| int | 0 |
| float | 0.0 |
| str | "" |
| bool | False |
| list | None |
| set | None |
| tuple | None |
| date | date(1900, 1, 1) |
| time | time(0, 0) |
| DNI | "00000000T" |
| EMAIL | "unknown@mail.com" |
| IP | "0.0.0.0" |
| BETWEEN | None |
| MATRIX | None |

### Consultar un valor

~~~python
valor = Sdata.get_valor_bydef(int)
print(valor)  # 0
~~~

### Cambiar un valor

~~~python
Sdata.set_valor_bydef(int, 18)
print(Sdata.get_valor_bydef(int))  # 18
~~~

### Restaurar todos los valores

~~~python
Sdata.reset_valores_bydef()
~~~

Los valores se guardan en un atributo de clase. El cambio afecta al proceso actual hasta que se restaure o termine la ejecución.

## Referencia de StringTo

StringTo mantiene una API de compatibilidad sobre los validadores puros.

~~~python
from data_seg.Sdata import StringTo
~~~

| Método | Retorno correcto | Retorno incorrecto |
|---|---|---|
| partirDNI(dni) | Tupla (numero, letra) | (None, None) |
| esDNI(dni) | True | False |
| partirIP(ip) | Tupla con cuatro grupos de texto | None |
| esIPValida(ip) | True | False |
| esMail(cadena) | Tupla (parte_local, dominio) | None |
| esDate(cadena, formato_entrada, formato_salida) | Fecha formateada como str | False |
| esHora(cadena, formato_entrada, formato_salida) | Hora formateada como str | False |
| esInt(valor) | int | False |
| esFrase(texto) | True | False; None si está vacío |
| es_char(texto) | True para un carácter imprimible | False |
| es_n_char(texto) | True para texto no vacío e imprimible | False |
| es_palabra(texto) | True para una letra, dígito o guion bajo | False |
| esFloat(valor) | float | False |
| cadena_to_lista(cadena, char=",") | list[str] | None |

Nota: esMail() devuelve las dos partes del correo, no un booleano. esInt("0") devuelve 0 y esFloat("0") devuelve 0.0; ambos valores son válidos aunque sean falsy en una condición.

## Validadores puros

Se pueden importar directamente cuando no se necesita la fachada Sdata:

~~~python
from data_seg.sdata_validators import convertir_ipv4, validar_dni


print(convertir_ipv4("192.168.001.001"))
print(validar_dni("00000000T"))
~~~

Funciones disponibles:

| Grupo | Funciones |
|---|---|
| Números | convertir_entero(), convertir_decimal() |
| Fecha y hora | convertir_fecha(), convertir_hora(), formatear_fecha(), formatear_hora() |
| DNI | partir_dni(), validar_dni(), convertir_dni() |
| Correo | partir_email(), convertir_email() |
| Red | convertir_ipv4(), partir_ipv4() |
| Colecciones | separar_lista(), convertir_matriz() |
| Texto | validar_frase(), validar_caracter(), validar_texto(), validar_caracter_palabra() |
| Utilidad | identidad() |

Los conversores devuelven None cuando no pueden producir el tipo solicitado. Las funciones formatear_fecha() y formatear_hora() devuelven False si la entrada no es válida.

## Sistema de menús XindeX

Importación:

~~~python
from menu.classXindeX import MenuDvd, Over_Main, TYPEX, XindeX
~~~

### Clases principales

| Clase | Responsabilidad |
|---|---|
| MenuDvd | Asocia un título, una lista de elementos y sus funciones. |
| XindeX | Gestiona varios menús, relaciones padre-hijo, índices y ejecución. |
| Over_Main | Amplía XindeX con colores, submenús y ejecución mediante procesos. |
| TYPEX | Enum con los tipos de índice disponibles. |

### Ejemplo mínimo

~~~python
from menu.classXindeX import Over_Main


def saludar():
    print("Hola")


def mostrar_detalle():
    print("Detalle ejecutado")


indice = Over_Main(
    tipo_index="a",
    b_mode_all=True,
    b_loop=True,
)

indice.addX(
    titulo="Principal",
    padre=None,
    ipadre=None,
    lst_items=[
        ("SALUDAR", saludar),
        ("OPCIONES", None),
    ],
)

indice.addX(
    titulo="SubOpciones",
    padre="Principal",
    ipadre="OPCIONES",
    lst_items=[
        ("DETALLE", mostrar_detalle),
    ],
)

indice.mystyca(
    titulo="Principal",
    head_datapush="MENÚ DE EJEMPLO",
    pad_x=10,
)
~~~

Cada elemento de lst_items es una tupla:

~~~python
("Texto visible", funcion)
~~~

La función se pasa sin paréntesis. También puede ser None para elementos sin acción directa.

### addX()

~~~python
indice.addX(
    titulo,
    lst_items,
    padre=False,
    ipadre=None,
)
~~~

| Parámetro | Uso |
|---|---|
| titulo | Identificador único del menú. |
| lst_items | Lista de pares (texto, función). |
| padre | Título del menú padre; None identifica el menú maestro. |
| ipadre | Índice o texto del elemento del padre donde se conecta el submenú. |

Devuelve el MenuDvd creado, False si el título ya existe o None si la estructura no es válida.

### Formatos de índice

| tipo_index | Formato aproximado |
|---|---|
| "1" o TYPEX.NUMERIC | 1, 1.1, 1.2 |
| "a" o TYPEX.ALF_MIN | a, a.1, a.2 |
| "A" o TYPEX.ALF_MAX | A, A.1, A.2 |
| "A1" o "1A" o TYPEX.MIXTO | Índice mixto en niveles jerárquicos. |

Un valor no reconocido utiliza el índice numérico.

### Modos de ejecución

| Parámetro | Comportamiento |
|---|---|
| b_mode_all=False | Los elementos padre actúan como directorios; se ejecutan únicamente los extremos. |
| b_mode_all=True | También se permite ejecutar la función asociada a elementos padre. |
| b_loop=True | El menú continúa activo hasta introducir <<<. |
| b_loop=False | El menú espera una selección válida y devuelve su índice. |

### Acciones avanzadas de Over_Main

| Sintaxis | Acción |
|---|---|
| **opcion | Abre recursivamente el submenú asociado a una opción padre. |
| =>opcion | Ejecuta la función en un proceso independiente. |
| =texto | Muestra el tramo del menú cuyas líneas empiezan por ese texto. |
| [opcion] | Ejecuta la función en un proceso daemon dependiente. |
| 2-8 | Muestra el intervalo de filas indicado en la vista con definiciones. |
| ► | Lista los procesos registrados. |
| ■nombre | Intenta detener el proceso registrado con ese nombre. |

Las acciones de procesos necesitan funciones ejecutables por multiprocessing. En Windows, el punto de entrada debe mantenerse protegido:

~~~python
if __name__ == "__main__":
    multiprocessing.freeze_support()
    main()
~~~

## Motor visual Franky

Franky es el motor utilizado por XindeX para representar el menú. Su jerarquía es:

~~~text
Celda
  └── Rango
        └── Tablero
              └── F_r_a_n_k_y
~~~

| Clase | Descripción |
|---|---|
| Celda | Posición individual identificada como A:0, B:2, etc. |
| Rango | Colección rectangular de celdas. |
| Tablero | Rango principal con filas, columnas y rangos auxiliares. |
| F_r_a_n_k_y | Tablero con cabecera, cuerpo, pie, estilos y marcos. |

Las filas empiezan en 0 y las columnas se representan con letras.

### Ejemplo básico

~~~python
from menu.Franky import F_r_a_n_k_y


tablero = F_r_a_n_k_y(
    dimension="3x3",
    head_datapush="DEMO",
    pie_datapush="FIN",
)

tablero.push(
    [["A", "B"], ["1", "2"]],
    celda_inicio="A:0",
)

tablero.style(estilo="unicode")
tablero.imprimir()
~~~

Estilos incluidos:

~~~text
default, unicode, doble, vacio, moderno, elegante, franky
~~~

Métodos principales heredados o expuestos:

| Método | Uso |
|---|---|
| push() | Introduce valores, listas o matrices desde una celda. |
| getting() / get_celda() | Recupera celdas o valores. |
| get_values() | Devuelve la matriz de valores. |
| delete() | Vacía posiciones seleccionadas. |
| crear_rango() | Registra un rango dentro del tablero. |
| buscar_rango() | Localiza rangos registrados. |
| delete_rango() | Elimina un rango registrado. |
| set_head() / set_pie() | Sustituye la cabecera o el pie. |
| set_excel() | Activa la ayuda visual de filas y columnas. |
| style() | Aplica un estilo o caracteres personalizados. |
| imprimir() | Renderiza el tablero en la terminal. |

## Utilidades de terminal

Importación:

~~~python
from data_seg.terminal_utils import (
    big_text,
    imprimir_con_pausa,
    obtener_tamaño_terminal,
)
~~~

| Función | Descripción |
|---|---|
| big_text(texto, color="WHITE") | Genera texto grande con pyfiglet, adaptado al ancho de la terminal. |
| obtener_tamaño_terminal() | Devuelve columnas y filas mediante shutil.get_terminal_size(). |
| imprimir_con_pausa(texto, lineas_por_pausa=None) | Imprime por bloques y espera Enter entre ellos. |

Sdata mantiene fachadas compatibles para estas funciones:

~~~python
Sdata.big_text("Hola")
Sdata.obtener_tamaño_terminal()
Sdata.imprimir_con_pausa(texto)
~~~

## Convenciones de retorno

| Operación | Éxito | Error o cancelación |
|---|---|---|
| Sdata.validar_dato() | ResultadoValidacion(valido=True, valor=...) | ResultadoValidacion(valido=False, error=...) |
| Sdata.validar_datos() | ResultadoDatos con datos y errores | Puede lanzar TypeError por estructura incorrecta. |
| Sdata.get_data() | dict | None al cancelar o usar un tipo no registrado. |
| Conversores puros | Valor convertido | Normalmente None. |
| formatear_fecha()/formatear_hora() | str | False. |
| Métodos StringTo numéricos | Número convertido | False. |

La mayoría de las validaciones esperables se expresan mediante valores de retorno. Los errores de programación en la estructura de validar_datos() se expresan mediante TypeError.

## Cómo ampliar el proyecto

### Añadir un tipo a Sdata

1. Crear un conversor pequeño en data_seg/sdata_validators.py.
2. Importarlo en data_seg/Sdata.py.
3. Registrarlo en Sdata.TIPOS_VALIDOS.
4. Añadir, si corresponde, un valor en Sdata.VALORES_POR_DEFECTO y reset_valores_bydef().
5. Añadir una opción de demostración en over_main_TeclaData.py.
6. Documentar el formato y añadir comprobaciones.

Ejemplo conceptual:

~~~python
def convertir_codigo(valor):
    valor = str(valor).strip().upper()
    return valor if valor.startswith("COD-") else None


Sdata.TIPOS_VALIDOS["CODIGO"] = convertir_codigo
Sdata.VALORES_POR_DEFECTO["CODIGO"] = "COD-000"
~~~

### Añadir una opción al menú

1. Crear una función sin argumentos o un callable compatible.
2. Añadir el par ("TEXTO", funcion) a lst_items.
3. Para un submenú, crear otro addX() indicando padre e ipadre.
4. Mantener títulos únicos.

## Comprobaciones del proyecto

Compilar todos los módulos:

~~~powershell
python -m compileall -q data_seg menu over_main_TeclaData.py
~~~

Comprobar dependencias instaladas:

~~~powershell
python -m pip check
~~~

Prueba rápida sin interacción:

~~~powershell
python -c "from data_seg.Sdata import Sdata; assert Sdata.validar_dato('42', int).valor == 42; print('OK')"
~~~

Probar la aplicación y salir inmediatamente:

~~~powershell
$env:PYTHONIOENCODING = "utf-8"
Write-Output "<<<" | python over_main_TeclaData.py
~~~

El repositorio no incluye actualmente una carpeta de pruebas automatizadas. Las comprobaciones anteriores sirven como validación mínima, pero no sustituyen una suite de tests.

## Solución de problemas

### ModuleNotFoundError

Ejecuta los comandos desde la raíz, donde están data_seg/, menu/ y over_main_TeclaData.py:

~~~powershell
Set-Location C:\ruta\al\proyecto\Teclado
python over_main_TeclaData.py
~~~

Respeta las mayúsculas de Sdata.py, Franky.py y classXindeX.py cuando trabajes en un sistema de archivos sensible a mayúsculas.

### No se encuentran colorama o pyfiglet

~~~powershell
python -m pip install -r requirements.txt
~~~

Comprueba que pip pertenece al mismo intérprete:

~~~powershell
python -m pip --version
python --version
~~~

### Los marcos Unicode no se imprimen correctamente

En PowerShell puedes forzar UTF-8 para el proceso:

~~~powershell
$env:PYTHONIOENCODING = "utf-8"
python over_main_TeclaData.py
~~~

En CMD:

~~~bat
chcp 65001
python over_main_TeclaData.py
~~~

### Una entrada se repite continuamente

La entrada no supera la validación. Revisa:

- El formato dd/mm/AAAA para date.
- El formato HH:MM para time.
- El punto decimal para float.
- La letra de control del DNI.
- Que BETWEEN reciba valores_between.
- Que MATRIX sea una lista de listas válida.

En campos obligatorios puedes introducir <<< para cancelar.

### El diccionario anterior no conserva una clave

Para acumular datos:

- Conserva el valor devuelto por cada llamada.
- Pasa ese valor mediante dicc en la siguiente llamada.
- Usa claves diferentes.

~~~python
datos = Sdata.get_data(key_dict="uno", tipo=int)

if datos is not None:
    datos = Sdata.get_data(
        dicc=datos,
        key_dict="dos",
        tipo=int,
    )
~~~

## Limitaciones actuales

- La entrada interactiva está diseñada para terminal y depende de input().
- El proyecto no incluye todavía un paquete instalable con pyproject.toml; debe ejecutarse desde su raíz o añadirse al PYTHONPATH.
- Las colecciones separadas por comas no convierten individualmente sus elementos.
- EMAIL comprueba una estructura razonable, pero no verifica la existencia del dominio o del buzón.
- Solo se admiten direcciones IPv4.
- Los cambios en VALORES_POR_DEFECTO viven únicamente en memoria.
- Franky y XindeX contienen una API extensa; esta documentación cubre su uso principal y los puntos de extensión estables utilizados por la aplicación.
- No existe actualmente un archivo de licencia en el repositorio. Conviene añadirlo antes de distribuir el proyecto.
