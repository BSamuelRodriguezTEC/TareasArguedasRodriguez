"""Modulo con las funciones solicitadas en la Tarea 1.

Este archivo se llama "tarea_1_example_solution" porque asi lo
requiere el archivo de pruebas tarea_1_testing.py (linea
"import tarea_1_example_solution").

Contiene 4 funciones:
    - filtrar_vocales      (parte 1 del enunciado)
    - encontrar_extremos   (parte 2 del enunciado)
    - operation_selector   (evaluada por tarea_1_testing.py)
    - calculo_promedio     (evaluada por tarea_1_testing.py)
"""

# =============================================================
# PARTE 1: filtrar_vocales
# =============================================================

# Codigos de error/exito para filtrar_vocales
ERROR_CADENA_NO_STRING = -1
ERROR_CADENA_NO_ALFABETICA = -2
ERROR_CADENA_VACIA = -3
ERROR_CADENA_MUY_LARGA = -4
ERROR_BANDERA_NO_BOOLEANA = -5
EXITO_FILTRAR_VOCALES = 1


def filtrar_vocales(cadena, bandera):
    """Filtra las vocales o consonantes de una cadena de texto.

    Parametros de entrada:
        cadena (str): Texto del cual se desean extraer las vocales o
            las consonantes. Debe contener unicamente letras del
            abecedario, no puede estar vacio y su longitud maxima es
            de 30 caracteres.
        bandera (bool): Si es True se extraen las vocales. Si es
            False se extraen las consonantes.

    Valores de retorno:
        tuple(int, str or None): El primer valor es el codigo de
            error o exito. El segundo valor es el string filtrado
            (vocales o consonantes) en caso de exito, o None en caso
            de error.
    """
    # Se valida que la cadena sea efectivamente un string
    if not isinstance(cadena, str):
        return ERROR_CADENA_NO_STRING, None

    # Se valida que la cadena no este vacia
    # (se revisa antes que el chequeo alfabetico porque una cadena
    # vacia tambien hace fallar el metodo isalpha())
    if len(cadena) == 0:
        return ERROR_CADENA_VACIA, None

    # Se valida que la cadena solo contenga letras del abecedario
    if not cadena.isalpha():
        return ERROR_CADENA_NO_ALFABETICA, None

    # Se valida que la cadena no supere los 30 caracteres
    if len(cadena) > 30:
        return ERROR_CADENA_MUY_LARGA, None

    # Se valida que la bandera sea un booleano
    # (se descarta bool antes de int porque bool es subclase de int)
    if not isinstance(bandera, bool):
        return ERROR_BANDERA_NO_BOOLEANA, None

    vocales = "aeiouAEIOU"

    if bandera:
        # Se conservan unicamente las vocales, en el orden original
        resultado = "".join(letra for letra in cadena if letra in vocales)
    else:
        # Se conservan unicamente las consonantes, en el orden original
        resultado = "".join(
            letra for letra in cadena if letra not in vocales
        )

    return EXITO_FILTRAR_VOCALES, resultado


# =============================================================
# PARTE 2: encontrar_extremos
# =============================================================

# Codigos de error/exito para encontrar_extremos
ERROR_NO_ES_LISTA = -10
ERROR_ELEMENTOS_NO_NUMERICOS = -11
ERROR_LISTA_VACIA = -12
ERROR_LISTA_MUY_LARGA_EXTREMOS = -13
EXITO_ENCONTRAR_EXTREMOS = 2


def encontrar_extremos(lista_numeros):
    """Encuentra el valor minimo y maximo de una lista de numeros.

    Parametros de entrada:
        lista_numeros (list): Lista de numeros (int o float) de la
            cual se desea obtener el minimo y el maximo. No puede
            estar vacia ni contener mas de 15 elementos.

    Valores de retorno:
        tuple(int, number or None, number or None): El primer valor
            es el codigo de error o exito. El segundo y tercer valor
            son el minimo y el maximo respectivamente en caso de
            exito, o None y None en caso de error.
    """
    # Se valida que el parametro de entrada sea una lista
    if not isinstance(lista_numeros, list):
        return ERROR_NO_ES_LISTA, None, None

    # Se valida que todos los elementos sean numeros (int o float)
    # excluyendo booleanos, ya que bool es subclase de int en Python
    for elemento in lista_numeros:
        if isinstance(elemento, bool) or not isinstance(
            elemento, (int, float)
        ):
            return ERROR_ELEMENTOS_NO_NUMERICOS, None, None

    # Se valida que la lista no este vacia
    if len(lista_numeros) == 0:
        return ERROR_LISTA_VACIA, None, None

    # Se valida que la lista no tenga mas de 15 elementos
    if len(lista_numeros) > 15:
        return ERROR_LISTA_MUY_LARGA_EXTREMOS, None, None

    # Se calculan el minimo y el maximo de la lista
    valor_minimo = min(lista_numeros)
    valor_maximo = max(lista_numeros)

    return EXITO_ENCONTRAR_EXTREMOS, valor_minimo, valor_maximo


# =============================================================
# PARTE 3: operation_selector (evaluada por tarea_1_testing.py)
# =============================================================

# Codigos de error/exito para operation_selector
ERROR_OPERANDOS_NO_ENTEROS = -50
ERROR_OP_NO_STRING = -60
ERROR_OP_INVALIDO = -70

# Codigo de exito compartido con calculo_promedio
EXITO = 0


def operation_selector(num1, num2, op):
    """Realiza una operacion aritmetica entre num1 y num2 segun op.

    Parametros de entrada:
        num1 (int): Primer operando. Debe ser un numero entero
            (no se aceptan booleanos ni floats).
        num2 (int): Segundo operando. Debe ser un numero entero
            (no se aceptan booleanos ni floats).
        op (str): Operador a aplicar. Debe ser uno de los siguientes
            strings: "+", "-", "*", "&".

    Valores de retorno:
        tuple(int, int or None): El primer valor es el codigo de
            error/exito. El segundo valor es el resultado de la
            operacion en caso de exito, o None en caso de error.
    """
    # Se valida que num1 y num2 sean enteros
    # (se descartan booleanos porque bool es subclase de int)
    if (
        isinstance(num1, bool)
        or isinstance(num2, bool)
        or not isinstance(num1, int)
        or not isinstance(num2, int)
    ):
        return ERROR_OPERANDOS_NO_ENTEROS, None

    # Se valida que el operador sea un string
    if not isinstance(op, str):
        return ERROR_OP_NO_STRING, None

    # Se valida que el operador sea uno de los permitidos
    if op not in ("+", "-", "*", "&"):
        return ERROR_OP_INVALIDO, None

    # Se ejecuta la operacion correspondiente
    if op == "+":
        resultado = num1 + num2
    elif op == "-":
        resultado = num1 - num2
    elif op == "*":
        resultado = num1 * num2
    else:
        resultado = num1 & num2

    return EXITO, resultado


# =============================================================
# PARTE 4: calculo_promedio (evaluada por tarea_1_testing.py)
# =============================================================

# Codigos de error para calculo_promedio
ERROR_ELEMENTO_NO_NUMERO = -80
ERROR_LISTA_MUY_LARGA_PROMEDIO = -90


def calculo_promedio(lista_numeros):
    """Calcula el promedio de una lista de numeros.

    Parametros de entrada:
        lista_numeros (list): Lista de numeros (int o float). No
            puede contener elementos que no sean numericos ni tener
            mas de 10 elementos.

    Valores de retorno:
        tuple(int, float or None): El primer valor es el codigo de
            error/exito. El segundo valor es el promedio en caso de
            exito, o None en caso de error.
    """
    # Se valida que todos los elementos sean numeros (int o float)
    # excluyendo booleanos, ya que bool es subclase de int en Python
    for elemento in lista_numeros:
        if isinstance(elemento, bool) or not isinstance(
            elemento, (int, float)
        ):
            return ERROR_ELEMENTO_NO_NUMERO, None

    # Se valida que la lista no tenga mas de 10 elementos
    if len(lista_numeros) > 10:
        return ERROR_LISTA_MUY_LARGA_PROMEDIO, None

    # Se calcula el promedio de la lista
    promedio = sum(lista_numeros) / len(lista_numeros)

    return EXITO, promedio


# =============================================================
# Bloque de pruebas manuales
# =============================================================
# Este bloque solo se ejecuta si corres este archivo directamente
# (por ejemplo con "python tarea_1_example_solution.py"). No se
# ejecuta si el archivo es importado por pytest u otro modulo.
if __name__ == "__main__":
    print("--- Pruebas de filtrar_vocales ---")
    print(filtrar_vocales("HolaMundo", True))
    print(filtrar_vocales("HolaMundo", False))

    print("\n--- Pruebas de encontrar_extremos ---")
    print(encontrar_extremos([3, 1, 4, 1, 5, 9, 2, 6]))

    print("\n--- Pruebas de operation_selector ---")
    print(operation_selector(10, 5, "+"))

    print("\n--- Pruebas de calculo_promedio ---")
    print(calculo_promedio([1, 2, 3, 4, 5]))
