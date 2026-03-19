import streamlit as st
import requests

st.title("Minha primeira aplicação em Python 🚀")
st.write("Digite um nome e descubra a idade média!")

nome = st.text_input("Digite um nome:")

if st.button("Buscar idade"):
    if nome:
        url = f"https://api.agify.io/?name={nome}"
        resposta = requests.get(url)
        dados = resposta.json()

        idade = dados.get("age")
        quantidade = dados.get("count")

        if idade:
            st.success(f"{nome} provavelmente tem cerca de {idade} anos 👀 (baseado em {quantidade} pessoas)")

            if quantidade < 10:
                st.warning("Poucos dados encontrados, resultado pode não ser confiável.")
        else:
            st.error("Não foi possível estimar a idade.")
    else:
        st.warning("Digite um nome primeiro.")