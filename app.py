import streamlit as st

# Configuração de Estilo (Fundo com gotas de água/limpeza)
st.set_page_config(page_title="Tapeçaria do Mauro Lopes", layout="wide")

st.markdown("""
    <style>
    .stApp {
        background-image: url("https://images.unsplash.com/photo-1584622650111-993a426fbf0a?q=80&w=2070&auto=format&fit=crop");
        background-size: cover;
        background-attachment: fixed;
    }
    .content-box {
        background-color: rgba(255, 255, 255, 0.9);
        padding: 20px;
        border-radius: 15px;
    }
    </style>
""", unsafe_allow_html=True)

# Cabeçalho com Logotipo
col1, col2 = st.columns([1, 2])
with col1:
    st.image("465857321_470957182667982_4431541791233316071_n.jpg", width=250) # O logo que você enviou

with col2:
    st.markdown("<div class='content-box'><h1>Tapeçaria do Mauro Lopes</h1><p>Excelência em tapeçaria automotiva.</p></div>", unsafe_allow_html=True)

# História
st.markdown("<div class='content-box'><h2>Nossa História</h2><p>Há mais de 10 anos, a Tapeçaria do Mauro Lopes transforma o interior de veículos em Américo Brasiliense. Começamos com uma paixão pelo detalhe e pelo acabamento perfeito, e hoje somos referência em restauração de estofados.</p></div>", unsafe_allow_html=True)

# Galeria Antes e Depois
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
st.markdown("<div class='content-box'><h2>📍 Entre em Contato</h2><p>Estamos localizados em <b>Américo Brasiliense, SP</b>.</p>", unsafe_allow_html=True)
st.link_button("Fale com o Mauro pelo WhatsApp: (16) 99730-4548", "https://wa.me/5516997304548")
st.markdown("</div>", unsafe_allow_html=True)
