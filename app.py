from pathlib import Path

import streamlit as st

from modelo import DESTINOS, avaliar

ROOT = Path(__file__).resolve().parent
st.set_page_config(page_title="Defesa de rede residencial", page_icon="🏠", layout="wide")
st.title("Defesa de rede residencial")
st.write("Descubra por que o visitante pode alcançar o próprio gateway, mas deve ficar fora da rede da casa.")

diagrama, bancada = st.columns((1, 1), gap="large")
with diagrama:
    st.image(str(ROOT / "diagrama.svg"), caption="Topologia do laboratório no Packet Tracer.")
with bancada:
    origem = st.selectbox("Origem", ("Laptop visitante", "PC da casa"))
    destino = st.selectbox("Destino", DESTINOS, index=1)
    protocolo = st.radio("Protocolo", ("IPv4", "IPv6"), horizontal=True)
    enlace_ap = st.toggle("Cabo entre AP e switch conectado", value=True)
    resultado = avaliar(origem, destino, protocolo, enlace_ap)
    if resultado["estado"] == "Alcançável":
        st.success(resultado["estado"])
    else:
        st.warning(resultado["estado"])
    st.write(resultado["explicacao"])
    st.caption(
        f'{resultado["rede"]} · {resultado["configuracao"]} · '
        f'{resultado["endereco"]} · {resultado["camada"]}'
    )

with st.expander("Como validar no Packet Tracer"):
    st.write("Compare o ping ao gateway com o ping ao servidor, em IPv4 e IPv6. Em seguida, retire apenas o cabo do AP e tente novamente.")
    st.markdown((ROOT / "TESTES.md").read_text(encoding="utf-8"))
st.caption("O painel calcula o resultado previsto. O teste de rede é feito na topologia montada no Packet Tracer.")
