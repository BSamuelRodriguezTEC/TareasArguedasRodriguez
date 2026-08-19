# Tarea 1 Christopher Arguedas Maroto - Bryam Samuel Rodriguez Mora
# Microprocesadores y microcontroladores

"""Modulo con las funciones solicitadas en la Tarea 1.
Contiene 4 funciones principales:
    - filtrar_vocales      (parte 1 del enunciado)
    - encontrar_extremos   (parte 2 del enunciado)
    - operation_selector   (evaluada por tarea_1_testing.py)
    - calculo_promedio     (evaluada por tarea_1_testing.py)
"""

import ast


# =============================================================
# PARTE 1: filtrar_vocales
# =============================================================

# Definicion de codigos de error y exito para la funcion filtrar_vocales
ERROR_CADENA_NO_STRING = -1
ERROR_CADENA_NO_ALFABETICA = -2
ERROR_CADENA_VACIA = -3
ERROR_CADENA_MUY_LARGA = -4
ERROR_BANDERA_NO_BOOLEANA = -5
EXITO_FILTRAR_VOCALES = 1


def filtrar_vocales(cadena, bandera):
    """Filtra las vocales o consonantes de una cadena de texto.

    Parametros:
        cadena (str): Texto a evaluar (debe estar entre comillas).
        bandera (bool): True para vocales, False para consonantes.

    Retorno:
        tuple: (codigo_estado, resultado_string_o_none)
    """
    # 1. Se valida que el parametro 'cadena' sea de tipo string
    if not isinstance(cadena, str):
        return ERROR_CADENA_NO_STRING, None

    # 2. Se valida que la cadena no este vacia
    if len(cadena) == 0:
        return ERROR_CADENA_VACIA, None

    # 3. Se valida que la cadena contenga solo caracteres alfabeticos
    if not cadena.isalpha():
        return ERROR_CADENA_NO_ALFABETICA, None

    # 4. Se valida que la longitud no supere los 30 caracteres
    if len(cadena) > 30:
        return ERROR_CADENA_MUY_LARGA, None

    # 5. Se valida que el parametro 'bandera' sea estrictamente booleano
    if not isinstance(bandera, bool):
        return ERROR_BANDERA_NO_BOOLEANA, None

    # Definicion del conjunto de vocales aceptadas (mayusculas y minusculas)
    vocales = "aeiouAEIOU"

    # Filtrado segun el valor de la bandera
    if bandera:
        # Se conservan unicamente las vocales presentes en la cadena
        resultado = "".join(letra for letra in cadena if letra in vocales)
    else:
        # Se conservan unicamente las consonantes
        resultado = "".join(
            letra for letra in cadena if letra not in vocales
        )

    # Retorno exitoso con el codigo 1
    return EXITO_FILTRAR_VOCALES, resultado


# =============================================================
# PARTE 2: encontrar_extremos
# =============================================================

# Definicion de codigos de error y exito para la funcion encontrar_extremos
ERROR_NO_ES_LISTA = -10
ERROR_ELEMENTOS_NO_NUMERICOS = -11
ERROR_LISTA_VACIA = -12
ERROR_LISTA_MUY_LARGA_EXTREMOS = -13
EXITO_ENCONTRAR_EXTREMOS = 2


def encontrar_extremos(lista_numeros):
    """Encuentra el valor minimo y maximo de una lista de numeros.

    Parametros:
        lista_numeros (list): Lista de enteros o flotantes.

    Retorno:
        tuple: (codigo_estado, valor_minimo, valor_maximo)
    """
    # 1. Se valida que el parametro de entrada sea de tipo lista
    if not isinstance(lista_numeros, list):
        return ERROR_NO_ES_LISTA, None, None

    # 2. Se valida que cada elemento de la lista sea int o float (no bool)
    for elemento in lista_numeros:
        if isinstance(elemento, bool) or not isinstance(
            elemento, (int, float)
        ):
            return ERROR_ELEMENTOS_NO_NUMERICOS, None, None

    # 3. Se valida que la lista no este vacia
    if len(lista_numeros) == 0:
        return ERROR_LISTA_VACIA, None, None

    # 4. Se valida que la lista no contenga mas de 15 elementos
    if len(lista_numeros) > 15:
        return ERROR_LISTA_MUY_LARGA_EXTREMOS, None, None

    # Calculo de los valores extremos
    valor_minimo = min(lista_numeros)
    valor_maximo = max(lista_numeros)

    # Retorno exitoso con el codigo 2
    return EXITO_ENCONTRAR_EXTREMOS, valor_minimo, valor_maximo


# =============================================================
# PARTE 3: operation_selector (evaluada por tarea_1_testing.py)
# =============================================================

# Definicion de codigos de error/exito para operation_selector
ERROR_OPERANDOS_NO_ENTEROS = -50
ERROR_OP_NO_STRING = -60
ERROR_OP_INVALIDO = -70
EXITO = 0


def operation_selector(num1, num2, op):
    """Realiza una operacion aritmetica entre num1 y num2 segun op.

    Parametros:
        num1 (int): Primer operando entero.
        num2 (int): Segundo operando entero.
        op (str): Operador ("+", "-", "*", "&").

    Retorno:
        tuple: (codigo_estado, resultado)
    """
    # Validacion de que ambos operandos sean enteros no booleanos
    if (
        isinstance(num1, bool)
        or isinstance(num2, bool)
        or not isinstance(num1, int)
        or not isinstance(num2, int)
    ):
        return ERROR_OPERANDOS_NO_ENTEROS, None

    # Validacion de que el operador sea de tipo string
    if not isinstance(op, str):
        return ERROR_OP_NO_STRING, None

    # Validacion de operador valido
    if op not in ("+", "-", "*", "&"):
        return ERROR_OP_INVALIDO, None

    # Ejecucion de la operacion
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

# Definicion de codigos de error para calculo_promedio
ERROR_ELEMENTO_NO_NUMERO = -80
ERROR_LISTA_MUY_LARGA_PROMEDIO = -90


def calculo_promedio(lista_numeros):
    """Calcula el promedio de una lista de numeros.

    Parametros:
        lista_numeros (list): Lista de enteros o flotantes.

    Retorno:
        tuple: (codigo_estado, promedio)
    """
    # Validacion de elementos numericos (excluyendo booleanos)
    for elemento in lista_numeros:
        if isinstance(elemento, bool) or not isinstance(
            elemento, (int, float)
        ):
            return ERROR_ELEMENTO_NO_NUMERO, None

    # Validacion de longitud maxima de 10 elementos
    if len(lista_numeros) > 10:
        return ERROR_LISTA_MUY_LARGA_PROMEDIO, None

    # Calculo del promedio
    promedio = sum(lista_numeros) / len(lista_numeros)

    return EXITO, promedio


# =============================================================
# Funciones auxiliares para la interaccion por consola (Menu)
# =============================================================

def _parsear_cadena(entrada):
    """Evalua la entrada exigiendo comillas para que sea un string."""
    try:
        return ast.literal_eval(entrada)
    except (ValueError, SyntaxError):
        # Devuelve un entero arbitrario si no tiene sintaxis
        # valida con comillas
        return -999


def _pedir_bandera():
    """Solicita y procesa la entrada de la bandera booleana.

    Convierte 'True'/'False' a booleano puro. Si se ingresan numeros
    o cadenas con comillas, los parsea como tipos nativos para
    permitir probar el codigo de error -5.
    """
    msg = "Ingrese la bandera (True para vocales, False: consonantes): "
    entrada = input(msg).strip()

    if entrada.lower() == "true":
        return True
    if entrada.lower() == "false":
        return False

    try:
        return ast.literal_eval(entrada)
    except (ValueError, SyntaxError):
        return entrada


def _pedir_lista_numeros():
    """Solicita y parsea la lista de numeros ingresada por consola."""
    msg = (
        "Ingrese la lista en formato [1, 2, 3] "
        "o elementos separados por espacio: "
    )
    entrada = input(msg).strip()

    try:
        # Evalua directamente si el usuario escribio estilo
        # Python: [], [1, 2], etc.
        return ast.literal_eval(entrada)
    except (ValueError, SyntaxError):
        # Si se ingresaron elementos sin corchetes, procesa
        # elemento por elemento
        partes = entrada.split()
        lista_convertida = []
        for item in partes:
            try:
                if "." in item:
                    lista_convertida.append(float(item))
                else:
                    lista_convertida.append(int(item))
            except ValueError:
                lista_convertida.append(item)
        return lista_convertida


def opcion_filtrar_vocales():
    """Pide los datos por consola y ejecuta filtrar_vocales."""
    msg = (
        "Ingrese la cadena de texto, "
        "para que sea String tiene que estar entre comillas: "
    )
    entrada_cadena = input(msg).strip()
    cadena = _parsear_cadena(entrada_cadena)

    bandera = _pedir_bandera()

    codigo, resultado = filtrar_vocales(cadena, bandera)

    # Imprime el codigo de respuesta y resultado
    if codigo == EXITO_FILTRAR_VOCALES:
        print(f"Exito (codigo {codigo}) | Resultado: {resultado}")
    else:
        print(f"Ocurrio un error (codigo {codigo}).")


def opcion_encontrar_extremos():
    """Pide los datos por consola y ejecuta encontrar_extremos."""
    lista_numeros = _pedir_lista_numeros()

    codigo, val_min, val_max = encontrar_extremos(lista_numeros)

    # Imprime el codigo de respuesta y resultado
    if codigo == EXITO_ENCONTRAR_EXTREMOS:
        print(
            f"Exito (codigo {codigo}) | Minimo: {val_min} | "
            f"Maximo: {val_max}"
        )
    else:
        print(f"Ocurrio un error (codigo {codigo}).")


def mostrar_menu():
    """Muestra las opciones del menu principal en consola."""
    print("\n" + "=" * 45)
    print(" MENU PRINCIPAL - Tarea 1")
    print("=" * 45)
    print(" 1. Filtrar vocales / consonantes")
    print(" 2. Encontrar extremos (minimo y maximo)")
    print(" 3. Salir")
    print("=" * 45)


# =============================================================
# Bloque de ejecucion principal
# =============================================================

if __name__ == "__main__":
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opcion (1-3): ").strip()

        if opcion == "1":
            opcion_filtrar_vocales()
        elif opcion == "2":
            opcion_encontrar_extremos()
        elif opcion == "3":
            print("Saliendo del programa...")
            break
        else:
            print("Opcion invalida. Por favor elija 1, 2 o 3.")
