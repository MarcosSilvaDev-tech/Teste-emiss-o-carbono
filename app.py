import streamlit as st
import pandas as pd
import plotly.express as px

# --- CONFIGURAÇÃO DA PÁGINA ---
st.set_page_config(page_title="Carbon Zero Dashboard", page_icon="🌍", layout="wide")

# --- ESTILO CSS PERSONALIZADO ---
st.markdown("""
    <style>
    .stApp {
        background-color: #f0f2f6;
    }
    div[data-testid="stVerticalBlock"] > div:has(div.stMetric) {
        background-color: #ffffff;
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.1);
    }
    h1, h2, h3 {
        color: #1E3A8A;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    </style>
    """, unsafe_allow_html=True)

# --- BANCO DE DADOS ---
data_fatores = {
    "Fonte": ["Eletricidade", "Gasolina", "Diesel", "GLP (Gás)", "Etanol", "Voo Doméstico"],
    "Unidade": ["kWh", "Litro", "Litro", "kg", "Litro", "km"],
    "Fator": [0.126, 2.27, 2.67, 2.97, 0.44, 0.15]
}
df_fatores = pd.DataFrame(data_fatores)

# --- HEADER ---
st.title("🌍 Carbon Zero Dashboard")
st.markdown("#### Monitore e compense suas emissões de CO2 de forma inteligente.")
st.divider()

# --- LAYOUT PRINCIPAL ---
col1, col2 = st.columns([1, 2], gap="large")

with col1:
    st.subheader("📥 Calculadora de Emissões")
    
    fonte = st.selectbox("Selecione a Fonte Geradora", df_fatores["Fonte"])
    unidade = df_fatores.loc[df_fatores["Fonte"] == fonte, "Unidade"].values[0]
    fator = df_fatores.loc[df_fatores["Fonte"] == fonte, "Fator"].values[0]
    
    consumo = st.number_input(f"Quantidade de Consumo ({unidade})", min_value=0.0, step=0.1, value=1.0)
    emissao = consumo * fator

    st.divider()
    st.metric(label="Total de Emissões Geradas", value=f"{emissao:.2f} kgCO2e")
    
    if emissao > 0:
        st.success(f"Para compensar essa emissão, seriam necessários aproximadamente {max(1, int(emissao/7))} dias de uma árvore adulta crescendo.")

with col2:
    st.subheader("📊 Comparativo de Intensidade")
    fig = px.bar(
        df_fatores, 
        x="Fonte", 
        y="Fator", 
        color="Fator",
        color_continuous_scale="RdYlGn_r",
        labels={'Fator': 'Fator de Emissão (kgCO2e por Unidade)'},
        text_auto='.2f'
    )
    fig.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig, use_container_width=True)

# --- SEÇÃO EXPLICATIVA ---
st.divider()
st.subheader("📖 Entenda o Cálculo")

col_text, col_img = st.columns([1, 1])

with col_text:
    st.markdown(f"""
    O cálculo segue a metodologia do **Protocolo GHG**.
    
    **Fórmula aplicada:**
    > `Emissão = Consumo × Fator de Emissão`
    
    **Seu cálculo atual:**
    * **Consumo:** {consumo} {unidade}
    * **Fator:** {fator} (para {fonte})
    * **Resultado:** **{emissao:.2f} kg de CO2 equivalente.**
    """)

with col_img:
    # IMAGEM ATUALIZADA E FUNCIONAL
    st.image("https://www.iberdrola.com/documents/20125/40388/Infografico_Pegada_Carbono_PT.jpg", 
             caption="Infográfico: O que compõe a Pegada de Carbono", 
             use_container_width=True)

st.markdown("---")
st.caption("Carbon Zero Dashboard © 2024 - Sustentabilidade em Foco")
