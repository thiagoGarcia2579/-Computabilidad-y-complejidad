# Máquina de Turing codificada
# (estado, símbolo) -> (nuevo_estado, símbolo_a_escribir, movimiento)

M = {
    ("q0", "1"): ("q0", "1", "R"),
    ("q0", "0"): ("q0", "0", "R"),
    ("q0", "□"): ("q1", "□", "S"),

    ("q1", "□"): ("q2", "0", "R"),

    ("q2", "□"): ("q3", "0", "R"),

    ("q3", "□"): ("q4", "□", "S"),

    ("q4", "1"): ("Reject", "1", "S"),
    ("q4", "0"): ("Reject", "0", "S"),
    ("q4", "□"): ("Accept", "□", "S")
}


def MTU(M, entrada):
    # Crear cinta
    cinta = list(entrada) + ["□"]

    # Estado inicial y posición del cabezal
    estado = "q0"
    posicion = 0

    paso = 0

    while estado not in ["Accept", "Reject"]:

        simbolo = cinta[posicion]

        print(f"Paso {paso}: {cinta}   Estado: {estado}")

        # Buscar la transición correspondiente
        if (estado, simbolo) not in M:
            print("No existe una transición para esta configuración.")
            return

        nuevo_estado, nuevo_simbolo, movimiento = M[(estado, simbolo)]

        # Escribir en la cinta
        cinta[posicion] = nuevo_simbolo

        # Cambiar estado
        estado = nuevo_estado

        # Mover el cabezal
        if movimiento == "R":
            posicion += 1

            # Si llegamos al final, agregamos un blanco
            if posicion == len(cinta):
                cinta.append("□")

        elif movimiento == "L":
            posicion -= 1

        paso += 1

    print(f"Paso {paso}: {cinta}   Estado: {estado}")

    if estado == "Accept":
        print("\nResultado: ACCEPT")
    else:
        print("\nResultado: REJECT")
    
    print(cinta)


# Entrada de ejemplo
entrada = input("Ingrese una cadena: ")

MTU(M, entrada)


# Codificación numérica de la Máquina de Turing

# Estados:
# q0 = 0
# q1 = 1
# q2 = 2
# q3 = 3
# q4 = 4
#
# Símbolos:
# 0 = 0
# 1 = 1
# □ = 2
#
# Movimientos:
# R = 0
# S = 1


# (estado, símbolo) -> (nuevo_estado, símbolo_a_escribir, movimiento)

M = {
    (0, 1): (0, 1, 0),   # q0, 1 -> q0, 1, R
    (0, 0): (0, 0, 0),   # q0, 0 -> q0, 0, R
    (0, 2): (1, 2, 1),   # q0, □ -> q1, □, S

    (1, 2): (2, 0, 0),   # q1, □ -> q2, 0, R

    (2, 2): (3, 0, 0),   # q2, □ -> q3, 0, R

    (3, 2): (4, 2, 1),   # q3, □ -> q4, □, S

    (4, 1): ("Reject", 1, 1),
    (4, 0): ("Reject", 0, 1),
    (4, 2): ("Accept", 2, 1)
}


def MTU(M, entrada):

    # Convertir la entrada a números
    cinta = [int(simbolo) for simbolo in entrada]

    # Agregar blanco al final
    cinta.append(2)

    estado = 0       # q0
    posicion = 0
    paso = 0

    while estado not in ["Accept", "Reject"]:

        simbolo = cinta[posicion]

        print(
            f"Paso {paso}: "
            f"Estado={estado}, "
            f"Cinta={cinta}, "
            f"Posición={posicion}"
        )

        # Buscar la transición
        if (estado, simbolo) not in M:
            print("No existe una transición.")
            return

        nuevo_estado, nuevo_simbolo, movimiento = M[(estado, simbolo)]

        # Escribir símbolo
        cinta[posicion] = nuevo_simbolo

        # Cambiar estado
        estado = nuevo_estado

        # Movimiento
        if movimiento == 0:       # R
            posicion += 1

            if posicion == len(cinta):
                cinta.append(2)

        elif movimiento == 1:     # S
            pass

        paso += 1

    print(
        f"Paso {paso}: "
        f"Estado={estado}, "
        f"Cinta={cinta}"
    )

    if estado == "Accept":
        print("\nResultado: ACCEPT")
    else:
        print("\nResultado: REJECT")
    
    print(cinta)


# Entrada
entrada = input("Ingrese una cadena de 0 y 1: ")

MTU(M, entrada)