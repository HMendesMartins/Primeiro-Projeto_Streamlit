import streamlit as st
st.set_page_config(
    page_title="Cavalo supremo dos projetos!",
    page_icon="🐴",
    layout="wide"
)
st.title("🐴Cavalo vai rir das tuas desgraças!!!🐴")
st.subheader("🤣Hora de rir da tua desgraça!🤣")

st.sidebar.header("Desgraças!")
st.sidebar.checkbox("Fez GringeKKKKSKDK")
st.sidebar.slider("NIvel de GrinGe KSDK", 0, 100, 100)

st.metric("Cringe", "1000", "-Sigma")
st.metric("Mogar", "1000", "+Sigma")

coluna1, coluna2, coluna3 = st.columns(3)

with coluna1:
    st.header("Desgraça!")
    st.success("Grossa!")
    st.button("Cavalo sem uso!")
with coluna2:
    st.header("Oi?")
    st.warning("No grossa!")
    st.radio("Escolha: ", ["Morte!","Falecimento!","Sacrificio!"])
with coluna3:
    st.header("Tchau?")
    st.info("O cavalho te escolheu!")
    st.selectbox("Aceitas? ", ["Sim","Com certesza"," Morro"])

with st.expander("Mais do melhor cavalo!"):
    st.write("Cagai na minha boca!")
    st.checkbox("Aceitas o cavalo?!")
    st.text_input("O quanto amas o teu cavalo?(não salvarei sua resposta)")
st.markdown("Acabou????")
st.markdown("Vacalo montanhesco!")