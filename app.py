%%writefile app.py
import streamlit as st

# Título e Estilo
st.set_page_config(page_title="Pit Blasting Lite", layout="centered")
st.title("🚀 Calculadora Pit Blasting Lite")
st.markdown("---")

# Entradas de dados (Interface para celular)
st.sidebar.header("Parâmetros de Campo")
d_pol = st.sidebar.number_input("Diâmetro do furo (pol)", value=2.5, format="%.2f")
h_bancada = st.sidebar.number_input("Altura da bancada (m)", value=10.0, format="%.1f")
dens_exp = st.sidebar.number_input("Densidade do Explosivo (g/cm³)", value=0.8, format="%.2f")

# --- Lógica de Cálculo ---
d_m = d_pol * 0.0254
b_min, b_max = 25 * d_m, 40 * d_m
b_medio = (b_min + b_max) / 2
e_min, e_max = 1.1 * b_min, 1.5 * b_max
sub_p = 0.3 * b_medio
t_min, t_max = 0.7 * b_medio, 1.3 * b_medio

# Carga e Consumo
comprimento_furo = h_bancada + sub_p
t_medio = (t_min + t_max) / 2
comp_carga = comprimento_furo - t_medio
# Cálculo da carga em kg: Área do furo * comprimento da carga * densidade (convertida para kg/m³)
carga_por_furo = (3.1415 * (d_m/2)**2) * comp_carga * (dens_exp * 1000)

# --- Exibição no App ---
st.subheader("📐 Geometria do Plano")
c1, c2 = st.columns(2)
with c1:
    st.metric("Afastamento Mín/Máx", f"{b_min:.2f}m", f"{b_max:.2f}m", delta_color="off")
    st.metric("Subperfuração (J)", f"{sub_p:.2f}m")
with c2:
    st.metric("Espaçamento Mín/Máx", f"{e_min:.2f}m", f"{e_max:.2f}m", delta_color="off")
    st.metric("Tampão Mín/Máx", f"{t_min:.2f}m", f"{t_max:.2f}m", delta_color="off")

st.markdown("---")
st.subheader("🧨 Estimativa de Materiais")
st.success(f"**Carga de Explosivo:** {carga_por_furo:.2f} kg / furo")
st.warning(f"**Consumo p/ 10 furos:** {carga_por_furo*10:.1f} kg | 10 espoletas | 10 boosters")

st.markdown("---")
st.subheader("⚠️ Segurança")
st.error("**Raio de Exclusão:** 500 metros (Mínimo recomendado)")