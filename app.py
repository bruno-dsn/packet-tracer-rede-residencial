from pathlib import Path

import streamlit as st

from modelo import DESTINOS, avaliar

ROOT = Path(__file__).resolve().parent
st.set_page_config(page_title="Defesa de rede residencial", page_icon="🏠", layout="wide")
st.markdown("""<style>
.block-container{max-width:1190px;padding:3.2rem 2.8rem 3.3rem}
[data-testid=stHeader]{background:#fff}
[data-testid=stMetric]{border:1px solid #dce3ee;background:#f6f8fc;border-radius:6px;padding:12px 18px}
[data-testid=stMetricValue]{color:#204abc;letter-spacing:-.035em}
[data-testid=stCaptionContainer]{color:#535e72}
[data-testid=stMain] h1{color:white;background:url(data:image/svg+xml;base64,PHN2ZyB2aWV3Qm94PSIwIDAgNDYwIDI3MCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj48ZGVmcz48bGluZWFyR3JhZGllbnQgaWQ9ImciIHgyPSIwLjgiIHkyPSIxIj48c3RvcCBzdG9wLWNvbG9yPSIjZDVlNmZmIi8+PHN0b3Agb2Zmc2V0PSIuMzUiIHN0b3AtY29sb3I9IiM3NmJhZmYiLz48c3RvcCBvZmZzZXQ9Ii43IiBzdG9wLWNvbG9yPSIjNDc3OWZmIi8+PHN0b3Agb2Zmc2V0PSIxIiBzdG9wLWNvbG9yPSIjZDJmNGZmIi8+PC9saW5lYXJHcmFkaWVudD48L2RlZnM+PGcgZmlsbD0ibm9uZSIgc3Ryb2tlPSJ1cmwoI2cpIiBzdHJva2Utd2lkdGg9IjEuMTUiPjxlbGxpcHNlIHJ4PSIxMzQuMyIgcnk9IjQ0LjAiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDIwNy4wIDExMC4wKSByb3RhdGUoLTEwLjApIiBvcGFjaXR5PSIwLjUzIi8+PGVsbGlwc2Ugcng9IjEzNC4zIiByeT0iNDUuNSIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjA5LjAgMTExLjUpIHJvdGF0ZSgtOC41KSIgb3BhY2l0eT0iMC41NCIvPjxlbGxpcHNlIHJ4PSIxMzQuMyIgcnk9IjQ3LjAiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDIxMS4wIDExMy4xKSByb3RhdGUoLTYuOSkiIG9wYWNpdHk9IjAuNTUiLz48ZWxsaXBzZSByeD0iMTM0LjMiIHJ5PSI0OC41IiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyMTMuMCAxMTQuNikgcm90YXRlKC01LjQpIiBvcGFjaXR5PSIwLjU2Ii8+PGVsbGlwc2Ugcng9IjEzNC4zIiByeT0iNTAuMCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjE1LjAgMTE2LjEpIHJvdGF0ZSgtMy45KSIgb3BhY2l0eT0iMC41NyIvPjxlbGxpcHNlIHJ4PSIxMzQuMyIgcnk9IjUxLjUiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDIxNy4wIDExNy42KSByb3RhdGUoLTIuNCkiIG9wYWNpdHk9IjAuNTgiLz48ZWxsaXBzZSByeD0iMTM0LjMiIHJ5PSI1My4wIiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyMTkuMCAxMTkuMikgcm90YXRlKC0wLjgpIiBvcGFjaXR5PSIwLjU5Ii8+PGVsbGlwc2Ugcng9IjEzNC4zIiByeT0iNTQuNSIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjIxLjAgMTIwLjcpIHJvdGF0ZSgwLjcpIiBvcGFjaXR5PSIwLjYwIi8+PGVsbGlwc2Ugcng9IjEzNC4zIiByeT0iNTYuMCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjIzLjAgMTIyLjIpIHJvdGF0ZSgyLjIpIiBvcGFjaXR5PSIwLjYxIi8+PGVsbGlwc2Ugcng9IjEzNC4zIiByeT0iNTcuNSIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjI1LjAgMTIzLjgpIHJvdGF0ZSgzLjgpIiBvcGFjaXR5PSIwLjYzIi8+PGVsbGlwc2Ugcng9IjEzNC4zIiByeT0iNTkuMCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjI3LjAgMTI1LjMpIHJvdGF0ZSg1LjMpIiBvcGFjaXR5PSIwLjY0Ii8+PGVsbGlwc2Ugcng9IjEzNC4zIiByeT0iNjAuNSIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjI5LjAgMTI2LjgpIHJvdGF0ZSg2LjgpIiBvcGFjaXR5PSIwLjY1Ii8+PGVsbGlwc2Ugcng9IjEzNC4zIiByeT0iNjIuMCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjMxLjAgMTI4LjQpIHJvdGF0ZSg4LjQpIiBvcGFjaXR5PSIwLjY2Ii8+PGVsbGlwc2Ugcng9IjEzNC4zIiByeT0iNjMuNSIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjMzLjAgMTI5LjkpIHJvdGF0ZSg5LjkpIiBvcGFjaXR5PSIwLjY3Ii8+PGVsbGlwc2Ugcng9IjEzNC4zIiByeT0iNjUuMCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjM1LjAgMTMxLjQpIHJvdGF0ZSgxMS40KSIgb3BhY2l0eT0iMC42OCIvPjxlbGxpcHNlIHJ4PSIxMzQuMyIgcnk9IjY2LjUiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDIzNy4wIDEzMi45KSByb3RhdGUoMTIuOSkiIG9wYWNpdHk9IjAuNjkiLz48ZWxsaXBzZSByeD0iMTM0LjMiIHJ5PSI2OC4wIiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyMzkuMCAxMzQuNSkgcm90YXRlKDE0LjUpIiBvcGFjaXR5PSIwLjcwIi8+PGVsbGlwc2Ugcng9IjEzNC4zIiByeT0iNjkuNSIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjQxLjAgMTM2LjApIHJvdGF0ZSgxNi4wKSIgb3BhY2l0eT0iMC43MSIvPjxlbGxpcHNlIHJ4PSIxMzQuMyIgcnk9IjcxLjAiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDI0My4wIDEzNy41KSByb3RhdGUoMTcuNSkiIG9wYWNpdHk9IjAuNzIiLz48ZWxsaXBzZSByeD0iMTM0LjMiIHJ5PSI3Mi41IiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyNDUuMCAxMzkuMSkgcm90YXRlKDE5LjEpIiBvcGFjaXR5PSIwLjczIi8+PGVsbGlwc2Ugcng9IjEzNC4zIiByeT0iNzQuMCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjQ3LjAgMTQwLjYpIHJvdGF0ZSgyMC42KSIgb3BhY2l0eT0iMC43NCIvPjxlbGxpcHNlIHJ4PSIxMzQuMyIgcnk9Ijc1LjUiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDI0OS4wIDE0Mi4xKSByb3RhdGUoMjIuMSkiIG9wYWNpdHk9IjAuNzUiLz48ZWxsaXBzZSByeD0iMTM0LjMiIHJ5PSI3Ny4wIiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyNTEuMCAxNDMuNikgcm90YXRlKDIzLjYpIiBvcGFjaXR5PSIwLjc2Ii8+PGVsbGlwc2Ugcng9IjEzNC4zIiByeT0iNzguNSIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjUzLjAgMTQ1LjIpIHJvdGF0ZSgyNS4yKSIgb3BhY2l0eT0iMC43NyIvPjxlbGxpcHNlIHJ4PSIxMzQuMyIgcnk9IjgwLjAiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDI1NS4wIDE0Ni43KSByb3RhdGUoMjYuNykiIG9wYWNpdHk9IjAuNzgiLz48ZWxsaXBzZSByeD0iMTM0LjMiIHJ5PSI4MS41IiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyNTcuMCAxNDguMikgcm90YXRlKDI4LjIpIiBvcGFjaXR5PSIwLjc5Ii8+PGVsbGlwc2Ugcng9IjEzNC4zIiByeT0iODMuMCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjU5LjAgMTQ5LjgpIHJvdGF0ZSgyOS44KSIgb3BhY2l0eT0iMC44MSIvPjxlbGxpcHNlIHJ4PSIxMzQuMyIgcnk9Ijg0LjUiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDI2MS4wIDE1MS4zKSByb3RhdGUoMzEuMykiIG9wYWNpdHk9IjAuODIiLz48ZWxsaXBzZSByeD0iMTM0LjMiIHJ5PSI4Ni4wIiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyNjMuMCAxNTIuOCkgcm90YXRlKDMyLjgpIiBvcGFjaXR5PSIwLjgzIi8+PGVsbGlwc2Ugcng9IjEzNC4zIiByeT0iODcuNSIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjY1LjAgMTU0LjQpIHJvdGF0ZSgzNC40KSIgb3BhY2l0eT0iMC44NCIvPjxlbGxpcHNlIHJ4PSIxMzQuMyIgcnk9Ijg5LjAiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDI2Ny4wIDE1NS45KSByb3RhdGUoMzUuOSkiIG9wYWNpdHk9IjAuODUiLz48ZWxsaXBzZSByeD0iMTM0LjMiIHJ5PSI5MC41IiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyNjkuMCAxNTcuNCkgcm90YXRlKDM3LjQpIiBvcGFjaXR5PSIwLjg2Ii8+PGVsbGlwc2Ugcng9IjEzNC4zIiByeT0iOTIuMCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjcxLjAgMTU4LjkpIHJvdGF0ZSgzOC45KSIgb3BhY2l0eT0iMC44NyIvPjxlbGxpcHNlIHJ4PSIxMzQuMyIgcnk9IjkzLjUiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDI3My4wIDE2MC41KSByb3RhdGUoNDAuNSkiIG9wYWNpdHk9IjAuODgiLz48ZWxsaXBzZSByeD0iMTM0LjMiIHJ5PSI5NS4wIiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyNzUuMCAxNjIuMCkgcm90YXRlKDQyLjApIiBvcGFjaXR5PSIwLjg5Ii8+PC9nPjwvc3ZnPg==) right -3% center / auto 124% no-repeat,radial-gradient(ellipse at 84% 110%,#204eb8,transparent 47%),linear-gradient(116deg,#101217,#141e30 60%,#112955);padding:32px 32% 38px 38px;font-size:clamp(34px,3.7vw,48px);letter-spacing:-.045em;line-height:1.07;border-radius:6px;text-wrap:balance}
[data-testid=stMain] h1:before{content:"CASA    /    MODELO DE REDE";color:#d0e2ff;display:block;font:600 12px Arial;letter-spacing:.17em;margin-bottom:19px}
h2,h3{letter-spacing:-.03em}
[data-testid=stDownloadButton] button{background:#345ee5;color:white;border-color:#345ee5}
@media(max-width:850px){.block-container{padding:3.7rem 1rem 2rem}[data-testid=stMain] h1{font-size:30px;padding:24px 18px;background:linear-gradient(110deg,#0c1422,#224c9c)}}
</style>""", unsafe_allow_html=True)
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
