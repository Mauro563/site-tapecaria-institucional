import streamlit as st

st.set_page_config(page_title="Tapeçaria do Mauro Lopes", layout="wide")

# Estilização: Fundo com a imagem solicitada e camada de contraste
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
        background-color: rgba(255, 255, 255, 0.7); /* Fundo claro sobre a imagem */
    }
    .content-box {
        background-color: rgba(255, 255, 255, 0.9);
        padding: 25px;
        border-radius: 15px;
        margin-bottom: 20px;
        color: #333333;
        position: relative;
    }
    h1, h2, h3, p { color: #2c3e50 !important; }
    </style>
""", unsafe_allow_html=True)

# Cabeçalho com Logotipo
col1, col2 = st.columns([1, 2])
with col1:
    st.image("logo.jpg", width=250) # Usando o arquivo logo.jpg

with col2:
    st.markdown("<div class='content-box'><h1>Tapeçaria do Mauro Lopes</h1><p>Qualidade e tradição em tapeçaria automotiva há mais de 10 anos.</p></div>", unsafe_allow_html=True)

# História
st.markdown("<div class='content-box'><h2>Tapeçaria do Mauro Lopes: Uma Década de Dedicação aos Detalhes
A história da Tapeçaria do Mauro Lopes começou há mais de 10 anos em Américo Brasiliense, movida por uma única missão: devolver o conforto e a originalidade aos veículos dos nossos clientes. O que nasceu de um trabalho minucioso e apaixonado tornou-se, ao longo dessa década, uma referência em qualidade e confiança na região.

Ao longo desses 10 anos, especializamo-nos em transformar o interior de carros, tratando cada estofado não apenas como um serviço, mas como um projeto de renovação. Nossa expertise abrange um ciclo completo de cuidados:

Limpeza Profunda: Utilizamos técnicas avançadas para higienizar bancos, eliminando sujeiras e revitalizando o aspecto do estofamento.

Reforma e Espumas: Corrigimos o desgaste do tempo, substituindo e recuperando espumas para que o banco volte a oferecer o suporte e o conforto de um carro novo.

Costura de Precisão: Realizamos costuras impecáveis, respeitando os padrões originais de cada fabricante, unindo durabilidade e acabamento estético.

Ferragem Automotiva: Realizamos ajustes e reparos na estrutura metálica dos bancos, garantindo que o seu assento esteja não apenas bonito, mas seguro e firme.

Forros de Porta: Aplicamos o mesmo rigor no cuidado com o tapeçamento dos forros de portas, garantindo que o acabamento interno do seu veículo seja harmônico e impecável.

Acreditamos que um carro vai muito além de ser um meio de transporte; ele é o seu espaço de convivência no dia a dia. Por isso, nestes 10 anos, o nosso maior orgulho tem sido ver a satisfação de cada cliente ao reencontrar o interior do seu veículo impecável, pronto para novos quilômetros com total conforto.</h2><p>Localizados em Américo Brasiliense, SP, trabalhamos com dedicação para restaurar a beleza e o conforto do seu veículo.</p></div>", unsafe_allow_html=True)

# Galeria de Resultados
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
st.link_button("Fale com o Mauro pelo WhatsApp: (16) 99730-4548", "https://wa.me/5516997304548")
st.markdown("</div>", unsafe_allow_html=True)
