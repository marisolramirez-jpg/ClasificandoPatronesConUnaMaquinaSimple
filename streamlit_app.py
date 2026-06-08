import streamlit as st
import datos as dt
import clasificador as cl

st.set_page_config(page_title="Laboratorio 3: Clasificador", page_icon="🤖")

st.title("🤖 Evaluador Automático de Patrones Binarios")
st.caption("Desarrollado en Python puro para la materia de Tecnología - Semestre 4")

st.sidebar.markdown("### ⚙️ Ajuste de Parámetros")
umbral_corte = st.sidebar.number_input("Establecer Threshold:", min_value=-10.0, max_value=10.0, value=0.0, step=0.5)

st.sidebar.markdown("---")
st.sidebar.markdown("### 📊 Tuning de Pesos (Matriz 3x3)")

mis_pesos = []
for c in range(9):
    peso_individual = st.sidebar.slider(f"Peso W[{c}]:", min_value=-2.0, max_value=2.0, value=0.0, step=0.25, key=f"peso_{c}")
    mis_pesos.append(peso_individual)

st.write("### 🔍 Estado de Clasificación de Ejemplos")

for mapa_pixeles, etiqueta in dt.lista_ejemplos:
    with st.expander(f"Verificar: {etiqueta}", expanded=True):
        col_grafica, col_calculo = st.columns([1, 1])
        
        with col_grafica:
            st.text("Dibujo de la grilla:")
            fila1 = "".join(["🟩" if p == 1 else "⬜" for p in mapa_pixeles[0:3]])
            fila2 = "".join(["🟩" if p == 1 else "⬜" for p in mapa_pixeles[3:6]])
            fila3 = "".join(["🟩" if p == 1 else "⬜" for p in mapa_pixeles[6:9]])
            st.code(f"{fila1}\n{fila2}\n{fila3}", language="text")
            
        with col_calculo:
            puntos, veredicto = cl.evaluar_decision(mapa_pixeles, mis_pesos, umbral_corte)
            
            st.write(f"**Puntaje de entrada:** `{puntos}`")
            st.write(f"**Threshold actual:** `{umbral_corte}`")
            
            if veredicto == "Es una T":
                st.info(f"📢 Clasificación: {veredicto}")
            else:
                st.warning(f"📢 Clasificación: {veredicto}")