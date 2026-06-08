patron_t_normal = [
    1, 1, 1,
    0, 1, 0,
    0, 1, 0
]

patron_t_rodada = [
    0, 1, 0,
    1, 1, 1,
    0, 0, 0
]

patron_cuadrado = [
    1, 1, 1,
    1, 0, 1,
    1, 1, 1
]

patron_linea_v = [
    0, 1, 0,
    0, 1, 0,
    0, 1, 0
]

lista_ejemplos = [
    (patron_t_normal, "T Estándar (Positivo)"),
    (patron_t_rodada, "T Incorrecta/Rotada (Caso Difícil)"),
    (patron_cuadrado, "Figura Cuadrada (Negativo)"),
    (patron_linea_v, "Línea Vertical Solo (Negativo)")
]