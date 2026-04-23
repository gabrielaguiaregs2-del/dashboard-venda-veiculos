import pandas as pd
import plotly.express as px
import streamlit as st

# Lendo os dados
df = pd.read_csv('vehicles.csv')

# Cabeçalho do site
st.header('Dashboard de Vendas de Veículos')

# Criando um botão para o histograma
hist_button = st.button('Criar histograma')

if hist_button: # se o botão for clicado
    st.write('Criando um histograma para o conjunto de dados de anúncios de vendas de carros')
    
    # criar um histograma
    fig = px.histogram(df, x="odometer")
    
    # exibir um gráfico Plotly interativo
    st.plotly_chart(fig, use_container_width=True)

# Criando um botão para o gráfico de dispersão
scatter_button = st.button('Criar gráfico de dispersão')

if scatter_button:
    st.write('Criando um gráfico de dispersão para o conjunto de dados')
    fig_scatter = px.scatter(df, x="odometer", y="price")
    st.plotly_chart(fig_scatter, use_container_width=True)