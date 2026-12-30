# MATRIZ.py — The Farmer Was Replaced
# Automação da fazenda inteira com uma matriz de funções.
# Reconstruído a partir da transcrição visual do vídeo do Gabriel
# (Google Fotos, 25/05/2026). Linguagem do jogo, quase idêntica a Python.

import Function

ab = Function.abobora
ar = Function.arvore
gr = Function.grama
ce = Function.cenoura
n = Function.n

# Mapa da fazenda 12x12: cada célula guarda a FUNÇÃO que deve rodar
# naquele quadrado. Trocar o cultivo de um quadrado = trocar uma letra.
matriz = [
    [n, n, n, n, n, n, n, n, n, n, n, n],
    [n, n, n, n, n, n, n, n, n, n, n, n],
    [n, n, n, n, n, n, n, n, n, n, n, n],
    [n, n, n, n, n, ab, ab, n, n, n, n, n],
    [n, n, n, n, n, ab, ab, n, n, n, n, n],
    [n, n, n, n, n, n, n, n, n, n, n, n],
    [n, n, n, n, n, n, n, n, n, n, n, n],
    [n, n, n, n, n, n, n, n, n, n, n, n],
    [n, n, n, n, n, n, n, n, n, n, n, n],
    [n, n, n, n, n, n, n, n, n, n, n, n],
    [n, n, n, n, n, n, n, n, n, n, n, n],
    [n, n, n, n, n, n, n, n, n, n, n, n],
]

# Volta para a origem (0, 0) antes de começar.
while get_pos_x() > 0:
    move(West)
while get_pos_y() > 0:
    move(North)

# Loop infinito: executa a função da célula atual e anda em serpentina.
while True:
    x = get_pos_x()
    y = get_pos_y()
    matriz[y][x]()

    if y % 2 == 1:
        # Linha ímpar: anda para leste; na borda, desce.
        if x < 11:
            move(East)
        else:
            move(South)
    else:
        # Linha par: anda para oeste; na borda, desce.
        if x > 0:
            move(West)
        else:
            move(South)
