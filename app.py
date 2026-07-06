import streamlit as st

st.set_page_config(page_title="Tapeçaria do Mauro Lopes", layout="wide")

# Estilização
st.markdown("""
    <style>
    .stApp {
        background-image: url('limpeza interna para fundo.webp');
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }
    .stApp::before {
        content: "";
        position: absolute;
        top: 0; left: 0; width: 100%; height: 100%;
        background-color: rgba(255, 255, 255, 0.7);
    }
    .content-box {
        background-color: rgba(255, 255, 255, 0.9);
        padding: 25px;
        border-radius: 15px;
        margin-bottom: 20px;
        color: #333333;
        position: relative;
    }
    h1, h2, h3, p, li { color: #2c3e50 !important; }
    </style>
""", unsafe_allow_html=True)

# Cabeçalho
col1, col2 = st.columns([1, 2])
with col1:
    st.image("logo.jpg", width=250)
with col2:
    st.markdown("<div class='content-box'><h1>Tapeçaria do Mauro Lopes</h1><p>Qualidade e tradição em tapeçaria automotiva há mais de 10 anos.</p></div>", unsafe_allow_html=True)

# História (Agora usando três aspas para aceitar quebras de linha)
st.markdown("""
<div class='content-box'>
    <h2>Tapeçaria do Mauro Lopes: Uma Década de Dedicação aos Detalhes</h2>
    <p>A história da Tapeçaria do Mauro Lopes começou há mais de 10 anos em Américo Brasiliense, movida por uma única missão: devolver o conforto e a originalidade aos veículos dos nossos clientes.</p>
    <p>Ao longo desses 10 anos, especializamo-nos em:</p>
    <ul>
        <li><b>Limpeza Profunda:</b> Higienização e revitalização de estofados.</li>
        <li><b>Reforma e Espumas:</b> Recuperação total do suporte e conforto.</li>
        <li><b>Costura de Precisão:</b> Padrões originais de fábrica.</li>
        <li><b>Ferragem Automotiva:</b> Segurança e firmeza nos ajustes.</li>
        <li><b>Forros de Porta:</b> Acabamento impecável.</li>
    </ul>
    <p>Acreditamos que um carro é seu espaço de convivência. Por isso, nosso maior orgulho é ver a satisfação de cada cliente ao reencontrar seu veículo como novo.</p>
</div>
""", unsafe_allow_html=True)

# Galeria
st.markdown("<div class='content-box'><h2>Resultados que Falam por Si</h2>", unsafe_allow_html=True)
c1, c2, c3 = st.columns(3)
with c1:
    st.image("antes 1.jpg", caption="Antes")
with c2:
    st.image("depois1.jpg", caption="Depois")
with c3:
    st.image("pronto e no carro.jpg", caption="Pronto para uso")
st.markdown("</div>", unsafe_allow_html=True)

# Contato
st.markdown("<div class='content-box'><h2>📍 Entre em Contato</h2><p>Estamos em <b>Américo Brasiliense, SP</b>.</p>", unsafe_allow_html=True)
st.link_button("Falar com o Mauro: (16) 99730-4548", "https://wa.me/5516997304548")
st.markdown("</div>", unsafe_allow_html=True)
