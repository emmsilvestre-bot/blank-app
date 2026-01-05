import streamlit as st

st.title("🧠 Diário Emocional")

emocao = st.text_input("Como você está se sentindo hoje?")
energia = st.slider("Nível de energia", 0, 10)
sobrecarga = st.slider("Nível de sobrecarga", 0, 10)

if st.button("Salvar"):
    st.success("Registro salvo!")
    st.write("Emoção:", emocao)
    st.write("Energia:", energia)
    st.write("Sobrecarga:", sobrecarga)
