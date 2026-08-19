# Archivo con exactamente 3 errores para Flake 8

import os, sys  # Error 1 (E401)

os.name
sys.platform


def multiplicar(a,b):  # Error 2 (E231)
    resultado = a * b
    return resultado


variable =  10  # Error 3 (E222)
