import streamlit as st
import pandas as pd
import plotly.express as px


# Configuração da página (opcional, mas deixa o site com um nome na aba do navegador)
st.set_page_config(page_title="Portal de Dados Automotivos")

# Título Principal
st.header('Análise de Mercado de Veículos Usados')
st.write('Explore os principais fatores que influenciam o preço de revenda com base em dados reais do mercado americano.')

# --- CARREGAMENTO DE DADOS ---

@st.cache_data # Isso faz o app carregar mais rápido
def load_data():
    df = pd.read_csv('vehicles_us.csv')
    # Aplicando a limpeza anterioremente validada
    df = df.drop_duplicates().reset_index(drop=True)
    df = df.query('500 <= price <= 100000').copy()
    # Criando colunas auxiliares para os gráficos
    df['is_4wd_label'] = df['is_4wd'].map({1: '4WD', 0: '2WD/Other'})
    return df

df_limpo = load_data()

# --- SEÇÃO 1: DISTRIBUIÇÃO GERAL ---
st.subheader('Distribuição do Inventário')

# Criando um checkbox para o Histograma
build_histogram = st.checkbox('Mostrar Histograma de Preços por Tipo')

if build_histogram:
    st.write('Veja como os preços estão distribuídos entre os diferentes tipos de veículos.')
    fig_hist = px.histogram(df_limpo, x="price", color="type", 
                            labels={'price': 'Preço ($)', 'type': 'Tipo'})
    st.plotly_chart(fig_hist, use_container_width=True)


# --- SEÇÃO 2: PREÇO POR TIPO ---
st.subheader('Análise de Valor por Categoria')

# 1. Criando o checkbox para este gráfico
build_type_bar = st.checkbox('Mostrar Gráfico de Preço Médio por Tipo')

# 2. Lógica para exibir apenas se o checkbox estiver marcado
if build_type_bar:
    st.write('Confira quais tipos de veículos sustentam os maiores preços médios no mercado.')
    
    # Criando o gráfico de barras (usando a média de preço por tipo)
    df_type_price = df_limpo.groupby('type')['price'].mean().reset_index().sort_values(by='price', ascending=False)
    
    fig_tipo = px.bar(df_type_price, 
                      x='type', y='price', color='type',
                      title='Preço Médio por Tipo de Veículo',
                      labels={'price': 'Preço Médio ($)', 'type': 'Tipo de Veículo'})
    
    # Exibindo o gráfico de forma interativa
    st.plotly_chart(fig_tipo, use_container_width=True)

# --- SEÇÃO 3: RELAÇÃO DE PREÇO ---
st.subheader('Fatores de Depreciação')

# Criando um checkbox para o Gráfico de Dispersão
build_scatter = st.checkbox('Mostrar Gráfico de Dispersão: Preço vs. Quilometragem')

if build_scatter:
    st.write('Analisando o impacto do uso (milhas) no valor de revenda.')
    fig_scatter = px.scatter(df_limpo, x="odometer", y="price", opacity=0.3, 
                             trendline="ols", range_y=[0, 110000],
                             labels={'odometer': 'Milhas Percorridas', 'price': 'Preço ($)'})
    st.plotly_chart(fig_scatter, use_container_width=True)



# --- SEÇÃO 4: INSIGHTS DO ANALISTA ---
st.divider()
st.subheader('Principais Achados')

st.markdown("""
* **Depreciação:** A idade exerce uma pressão negativa mais agressiva que a quilometragem.
* **Segmentos:** Trucks e SUVs dominam o topo da pirâmide de valor.
* **Transmissão:** Automáticos são mais caros e, em média, 5 anos mais novos que os manuais.
* **Tração:** O diferencial 4WD eleva significativamente o patamar de preço.
""")

st.write("---")
st.caption("Projeto desenvolvido para o Bootcamp de Data Analytics - TripleTen.")

