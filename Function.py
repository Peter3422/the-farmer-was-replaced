# Function.py — The Farmer Was Replaced
# Funções de cultivo usadas pela matriz (MATRIZ.py).
# Reconstruído a partir da transcrição visual do vídeo do Gabriel
# (Google Fotos, 25/05/2026). Linguagem do jogo, quase idêntica a Python.

aguamx = 0.8


def n():
    # Nada plantado de propósito: só colhe o que nasceu sozinho
    # e ara o solo se ainda não for terra arada.
    if can_harvest():
        harvest()
    if get_ground_type() != Grounds.Soil:
        till()


def cenoura():
    if get_ground_type() != Grounds.Soil:
        till()
    if can_harvest():
        harvest()
    plant(Entities.Carrot)
    if get_water() <= aguamx:
        use_item(Items.Water)


def grama():
    if get_ground_type() != Grounds.Soil:
        till()
    if can_harvest():
        harvest()
    plant(Entities.Grass)
    if get_water() <= aguamx:
        use_item(Items.Water)


def arvore():
    if get_ground_type() != Grounds.Soil:
        till()
    if can_harvest():
        harvest()
    plant(Entities.Tree)
    if get_water() <= aguamx:
        use_item(Items.Water)


def abobora():
    if get_ground_type() != Grounds.Soil:
        till()
    if can_harvest():
        harvest()
    plant(Entities.Pumpkin)
    if get_water() <= aguamx:
        use_item(Items.Water)
