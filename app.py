st.markdown("""
    <style>
    .stApp {
        background-image: url("imagem para site.jpg");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }
    /* Camada para escurecer a imagem e garantir leitura */
    .stApp::before {
        content: "";
        position: absolute;
        top: 0; left: 0; width: 100%; height: 100%;
        background-color: rgba(0, 0, 0, 0.6); /* 60% de opacidade preta */
    }
    /* Ajuste para textos ficarem brancos */
    h1, h2, h3, p, div {
        color: #ffffff !important;
    }
    .content-box {
        background-color: rgba(0, 0, 0, 0.5); /* Fundo dos blocos levemente transparente */
        padding: 20px;
        border-radius: 15px;
    }
    </style>
""", unsafe_allow_html=True)
