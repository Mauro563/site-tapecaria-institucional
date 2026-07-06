import streamlit as st

# Configuração da página
st.set_page_config(page_title="Tapeçaria do Mauro Lopes", layout="wide")

# Estilização: Fundo com a imagem "imagem para site.jpg" e camadas de contraste
st.markdown("""
    <style>
    .stApp {
        background-image: url("imagem para site.jpg");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }
    .stApp::before {
        content: "";
        position: absolute;
        top: 0; left: 0; width: 100%; height: 100%;
        background-color: rgba(0, 0, 0, 0.65); 
    }
    h1, h2, h3, p, div {
        color: #ffffff !important;
    }
    .content-box {
        background-color: rgba(0, 0, 0, 0.5);
        padding: 25px;
        border-radius: 15px;
        margin-bottom: 20px;
    }
    </style>
""", unsafe_allow_html=True)

# Cabeçalho com Logotipo
col1, col2 = st.columns([1, 2])
with col1:
    st.image("465857321_470957182667982_4431541791233316071_n.jpg", width=250)

with col2:
    st.markdown("<div class='content-box'><h1>Tapeçaria do Mauro Lopes</h1><p>Qualidade e tradição em tapeçaria automotiva.</p></div>", unsafe_allow_html=True)

# História
st.markdown("<div class='content-box'><h2>Nossa História</h2><p>Há mais de 10 anos, a Tapeçaria do Mauro Lopes transforma o interior de veículos em Américo Brasiliense. Nosso compromisso é com o acabamento impecável e a satisfação total de nossos clientes, tratando cada veículo com a dedicação que ele merece.</p></div>", unsafe_allow_html=True)

# Galeria de Trabalhos
st.markdown("<div class='content-box'><h2>Resultados que Falam por Si</h2>", unsafe_allow_html=True)
c1, c2, c3 = st.columns(3)
with c1:
    st.image("465979737_470957049334662_2200190961562952086_n.jpg", caption="Estado original (Antes)")
with c2:
    st.image("466083695_470957192667981_7364504085189755464_n.jpg", caption="Processo de Restauração")
with c3:
    st.image("465896402_470957122667988_695339876090725263_n.jpg", caption="Resultado Final")
st.markdown("</div>", unsafe_allow_html=True)

# Contato
st.markdown("<div class='content-box'><h2>📍 Entre em Contato</h2><p>Estamos localizados em <b>Américo Brasiliense, SP</b>. Para orçamentos e dúvidas, fale direto conosco.</p>", unsafe_allow_html=True)
st.link_button("Fale com o Mauro pelo WhatsApp: (16) 99730-4548", "https://wa.me/5516997304548")
st.markdown("</div>", unsafe_allow_html=True)
