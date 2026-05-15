import streamlit as st
import pandas as pd
import plotly.express as px
from streamlit.elements import write

# Configura a página para usar a tela inteira
st.set_page_config(layout="wide")
st.markdown("# :blue[Nordcraft]")
st.title("Kits")
st.markdown("### :gray[Para comprar kits, abra um ticket no Discord]")
st.markdown("### :red[Netherite] :grey[5,00]")
st.markdown("### :blue[Diamante] :grey[4,00]")
st.markdown("### :green[Farms] :grey[3,50]")
st.markdown("### :violet[Cristal] :grey[4,50]")
st.markdown("### :orange[Tnt] :grey[4,50]")
st.markdown("### :red[Redstone] :grey[3,50]")
import streamlit as st
if st.button('mostrar kits'):
    st.session_state["exibir"] = False , st.image("KITNETHERITE.png", caption=" :green[5,00R$]", width=300) , st.image("KITDIMA.png", caption=":green[4,00R$]", width=300) , st.image("KITTNT.png", caption=":green[4,50R$]", width=300) , st.image("KITCRISTAL.png", caption=":green[4,50R$]", width=300) , st.image("KITREDSTONE.png", caption=":green[3,50R$]", width=300) , st.image("KITZUMBI.png", caption=":green[3,50R$]", width=300) , st.image("KITESQUELETO.png", caption=":green[3,50R$]", width=300) , st.image("KITCREEPER.png", caption=":green[3,50R$]", width=300) , st.image("KITALDEAO.png", caption=":green[3,50R$]", width=300)
    if st.button("tirar kits da tela"):
        st.session_state["exibir"] = True

