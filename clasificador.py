def obtener_puntaje_total(vector_img, vector_pesos):
    suma_puntos = 0.0
    for indice, valor_pixel in enumerate(vector_img):
        suma_puntos += valor_pixel * vector_pesos[indice]
    return suma_puntos

def evaluar_decision(vector_img, vector_pesos, limite_threshold):
    score_final = obtener_puntaje_total(vector_img, vector_pesos)
    
    # Condicional estricto pedido en la guía
    if score_final > limite_threshold:
        resultado = "Es una T"
    else:
        resultado = "No es una T"
        
    return score_final, resultado