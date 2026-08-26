import streamlit as st

# =========================================================
# CONFIGURAÇÃO
# =========================================================

st.set_page_config(
    page_title="Pantanal Vivo | Turismo e Natureza",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =========================================================
# ESTILO
# =========================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');

/* =========================
   ESCONDER BARRAS DO STREAMLIT
========================= */

header[data-testid="stHeader"] {
    display: none !important;
}

[data-testid="stToolbar"] {
    display: none !important;
}

#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

/* =========================
   GERAL
========================= */

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: #F5F1E8;
    color: #26382B;
}

.block-container {
    padding-top: 1rem;
    padding-bottom: 0rem;
    max-width: 1250px;
}

h1, h2, h3 {
    font-family: 'Playfair Display', serif !important;
    color: #193A2A !important;
}

h1 {
    font-size: 48px !important;
}

h2 {
    font-size: 34px !important;
}

p {
    color: #3E4D42;
}

/* =========================
   MENU
========================= */

.menu {
    background: #193A2A;
    padding: 18px 30px;
    border-radius: 18px;
    margin-bottom: 25px;
}

.logo {
    color: #F3D58A;
    font-family: 'Playfair Display', serif;
    font-size: 26px;
    font-weight: 700;
}

/* =========================
   HERO
========================= */

.hero {
    background:
        linear-gradient(
            rgba(18, 48, 32, 0.62),
            rgba(18, 48, 32, 0.62)
        ),
        url("https://commons.wikimedia.org/wiki/Special:Redirect/file/Pantanal%2C_Mato_Grosso%2C_Brasil.jpg");

    background-size: cover;
    background-position: center;
    min-height: 500px;

    border-radius: 25px;

    display: flex;
    flex-direction: column;
    justify-content: center;

    padding: 60px;
    margin-bottom: 45px;
}

.hero h1 {
    color: white !important;
    font-size: 62px !important;
    max-width: 800px;
    margin-bottom: 15px;
}

.hero p {
    color: #FFFFFF !important;
    font-size: 20px;
    max-width: 700px;
    line-height: 1.7;
}

/* =========================
   BOTÕES
========================= */

.stButton > button {
    background: #D39B38;
    color: #172B20;
    border: none;
    border-radius: 12px;
    padding: 12px 25px;
    font-weight: 700;
    min-height: 45px;
}

.stButton > button:hover {
    background: #E6B653;
    color: #172B20;
}

/* =========================
   CARDS
========================= */

.card {
    background: #FFFFFF;
    padding: 25px;
    border-radius: 20px;
    border: 1px solid #E5E0D5;
    box-shadow: 0 8px 25px rgba(32, 54, 39, 0.08);
    height: 100%;
}

.card h3 {
    font-size: 23px !important;
}

.card p {
    line-height: 1.6;
}

/* =========================
   ANIMAIS
========================= */

.animal-card {
    background: #FFFFFF;
    border-radius: 20px;
    overflow: hidden;
    border: 1px solid #E2DED4;
    box-shadow: 0 7px 22px rgba(0,0,0,0.08);
    padding-bottom: 20px;
    height: 100%;
}

.animal-card img {
    width: 100%;
    height: 220px;
    object-fit: cover;
}

.animal-card h3 {
    padding: 10px 20px 0 20px;
}

.animal-card p {
    padding: 0 20px;
    line-height: 1.6;
}

/* =========================
   PACOTES
========================= */

.package {
    background: #193A2A;
    color: white;
    padding: 28px;
    border-radius: 20px;
    height: 100%;
}

.package h3 {
    color: #F3D58A !important;
}

.package p {
    color: #FFFFFF !important;
}

.price {
    color: #F3D58A;
    font-size: 30px;
    font-weight: 700;
}

/* =========================
   DESTAQUE
========================= */

.highlight {
    background: #E5D6A8;
    padding: 40px;
    border-radius: 25px;
    margin: 35px 0;
}

.highlight h2 {
    color: #193A2A !important;
}

.highlight p {
    color: #26382B !important;
    font-size: 17px;
    line-height: 1.7;
}

/* =========================
   RODAPÉ
========================= */

.footer {
    background: #193A2A;
    padding: 40px;
    border-radius: 25px;
    text-align: center;
    margin-top: 50px;
}

.footer h2 {
    color: #F3D58A !important;
}

.footer p {
    color: #FFFFFF !important;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# MENU
# =========================================================

st.markdown("""
<div class="menu">
    <span class="logo">🌿 PANTANAL VIVO</span>
</div>
""", unsafe_allow_html=True)


# =========================================================
# HERO
# =========================================================

st.markdown("""
<div class="hero">

<h1>Onde a natureza vive em seu estado mais selvagem.</h1>

<p>
Explore paisagens incríveis, rios, áreas alagadas,
animais selvagens e experiências inesquecíveis
no coração do Pantanal brasileiro.
</p>

</div>
""", unsafe_allow_html=True)

if st.button("🌿 Explorar o Pantanal"):
    st.success(
        "Prepare-se para conhecer um dos lugares mais incríveis do Brasil!"
    )


# =========================================================
# SOBRE
# =========================================================

st.markdown("## 🌎 Conheça o Pantanal")

col1, col2 = st.columns([1.2, 1])

with col1:

    st.markdown("""
    <div class="card">

    <h3>Uma experiência diferente de tudo</h3>

    <p>
    O Pantanal é uma das maiores áreas úmidas do planeta
    e abriga uma enorme diversidade de animais, plantas
    e paisagens.
    </p>

    <p>
    Durante a viagem, é possível observar rios, campos,
    florestas, aves e animais que fazem parte de um dos
    ecossistemas mais importantes do Brasil.
    </p>

    <p>
    Mais do que visitar um lugar bonito, conhecer o Pantanal
    é uma oportunidade de entrar em contato com a natureza
    e entender a importância de preservá-la.
    </p>

    </div>
    """, unsafe_allow_html=True)

with col2:

    st.markdown("""
    <div class="highlight">

    <h2>🌱 Natureza em todos os cantos</h2>

    <p>
    Grandes áreas verdes, rios, lagoas, árvores,
    flores e uma enorme variedade de animais fazem
    do Pantanal um destino único para quem gosta
    de natureza e aventura.
    </p>

    </div>
    """, unsafe_allow_html=True)


# =========================================================
# EXPERIÊNCIAS
# =========================================================
  
  
st.markdown("## 🛶 Experiências no Pantanal")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="card">
    <h2>🛶</h2>
    <h3>Passeio de barco</h3>
    <p>
    Navegue pelos rios do Pantanal e observe aves,
    jacarés e outros animais em seu habitat natural.
    </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="card">
    <h2>📸</h2>
    <h3>Safári fotográfico</h3>
    <p>
    Explore áreas naturais procurando animais e
    registre momentos incríveis durante a viagem.
    </p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="card">
    <h2>🥾</h2>
    <h3>Trilhas ecológicas</h3>
    <p>
    Caminhe por áreas naturais e descubra plantas,
    árvores e paisagens do Pantanal.
    </p>
    </div>
    """, unsafe_allow_html=True)


# =========================================================
# ANIMAIS - FOTOS REAIS DO PANTANAL
# =========================================================

st.markdown("## 🐾 Conheça a vida selvagem")

st.write(
    "Algumas das espécies que podem ser encontradas no Pantanal brasileiro."
)

col1, col2, col3 = st.columns(3)

# ONÇA
with col1:

    st.markdown("""
    <div class="animal-card">

    <img src="https://commons.wikimedia.org/wiki/Special:Redirect/file/On%C3%A7a_do_Pantanal.jpg">

    <h3>🐆 Onça-pintada</h3>

    <p>
    Um dos maiores símbolos da fauna pantaneira.
    É um grande predador e possui papel importante
    no equilíbrio do ecossistema.
    </p>

    </div>
    """, unsafe_allow_html=True)


# TUIUIÚ
with col2:

    st.markdown("""
    <div class="animal-card">

    <img src="https://commons.wikimedia.org/wiki/Special:Redirect/file/Tuiuiu_ou_Jabiru_%28Jabiru_mycteria%29.jpg">

    <h3>🦩 Tuiuiú</h3>

    <p>
    Considerado uma das aves mais características
    do Pantanal, o tuiuiú pode ser observado em
    áreas próximas a rios e regiões alagadas.
    </p>

    </div>
    """, unsafe_allow_html=True)


# JACARÉ
with col3:

    st.markdown("""
    <div class="animal-card">

    <img src="https://commons.wikimedia.org/wiki/Special:Redirect/file/Caiman_yacare_do_pantanal.jpg">

    <h3>🐊 Jacaré-do-Pantanal</h3>

    <p>
    Também conhecido como jacaré-do-Paraguai,
    vive principalmente em rios, lagoas e
    áreas alagadas.
    </p>

    </div>
    """, unsafe_allow_html=True)


# =========================================================
# OUTROS ANIMAIS
# =========================================================

col1, col2, col3 = st.columns(3)

# ARARA
with col1:

    st.markdown("""
    <div class="animal-card">

    <img src="https://commons.wikimedia.org/wiki/Special:Redirect/file/Arara_Azul_no_Pantanal.jpg">

    <h3>🦜 Arara-azul</h3>

    <p>
    Uma das aves mais impressionantes do Pantanal,
    conhecida por sua intensa coloração azul.
    </p>

    </div>
    """, unsafe_allow_html=True)


# CAPIVARA
with col2:

    st.markdown("""
    <div class="animal-card">

    <img src="https://commons.wikimedia.org/wiki/Special:Redirect/file/Pantanal_capybara_JF5.jpg">

    <h3>🦫 Capivara</h3>

    <p>
    O maior roedor do mundo é muito comum próximo
    a rios e áreas alagadas do Pantanal.
    </p>

    </div>
    """, unsafe_allow_html=True)


# ARIRANHA
with col3:

    st.markdown("""
    <div class="animal-card">

    <img src="https://commons.wikimedia.org/wiki/Special:Redirect/file/Giant_otters_%28Pteronura_brasiliensis%29.jpg">

    <h3>🦦 Ariranha</h3>

    <p>
    Mamífero semiaquático que vive em rios e
    áreas úmidas. É uma excelente nadadora.
    </p>

    </div>
    """, unsafe_allow_html=True)


# =========================================================
# VEGETAÇÃO
# =========================================================

st.markdown("## 🌱 A vegetação do Pantanal")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="card">
    <h3>🌳 Árvores</h3>
    <p>
    Diferentes espécies de árvores formam áreas
    de mata e oferecem abrigo e alimento para
    diversos animais.
    </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="card">
    <h3>🌾 Campos</h3>
    <p>
    Grandes áreas abertas fazem parte da paisagem
    pantaneira e mudam bastante durante os períodos
    de cheia e seca.
    </p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="card">
    <h3>🌺 Plantas aquáticas</h3>
    <p>
    Rios, lagoas e áreas alagadas possuem diversas
    plantas adaptadas à presença da água.
    </p>
    </div>
    """, unsafe_allow_html=True)


# =========================================================
# PACOTES
# =========================================================

st.markdown("##  Escolha sua experiência")

col1, col2, col3 = st.columns(3)

with col1:

    st.markdown("""
    <div class="package">

    <h3>🌿 Aventura Pantaneira</h3>

    <p>3 dias de contato com a natureza.</p>

    <p>✔ Hospedagem</p>
    <p>✔ Passeio de barco</p>
    <p>✔ Trilha ecológica</p>

    <div class="price">R$ 899</div>

    </div>
    """, unsafe_allow_html=True)

with col2:

    st.markdown("""
    <div class="package">

    <h3>🐆 Expedição Selvagem</h3>

    <p>5 dias explorando a vida selvagem.</p>

    <p>✔ Hospedagem</p>
    <p>✔ Safári fotográfico</p>
    <p>✔ Passeios guiados</p>

    <div class="price">R$ 1.499</div>

    </div>
    """, unsafe_allow_html=True)

with col3:

    st.markdown("""
    <div class="package">

    <h3>🌎 Pantanal Completo</h3>

    <p>7 dias para conhecer a região.</p>

    <p>✔ Hospedagem</p>
    <p>✔ Passeios de barco</p>
    <p>✔ Trilhas e observação de animais</p>

    <div class="price">R$ 2.199</div>

    </div>
    """, unsafe_allow_html=True)

st.caption("Valores meramente ilustrativos para projeto escolar.")


# =========================================================
# TURISMO SUSTENTÁVEL
# =========================================================

st.markdown("## 🌱 Viajar também é preservar")

st.markdown("""
<div class="highlight">

<h2>Turismo responsável</h2>

<p>
O turismo em áreas naturais deve respeitar os animais,
as plantas, os rios e as comunidades locais.
</p>

<p>
Ao conhecer o Pantanal de maneira responsável,
ajudamos a valorizar a natureza e a importância
da sua preservação para as próximas gerações.
</p>

</div>
""", unsafe_allow_html=True)


# =========================================================
# CONTATO
# =========================================================

st.markdown("##  Planeje sua aventura")

col1, col2 = st.columns(2)

with col1:

    st.markdown("""
    <div class="card">

    <h3>Vamos explorar o Pantanal?</h3>

    <p>
    Preencha o formulário e imagine como seria
    sua próxima aventura em meio à natureza.
    </p>

    <p>📍 Pantanal — Brasil</p>
    <p>📱 (11) 98890-5699</p>
    <p>📧 PantanalVivo@gmail.com</p>

    </div>
    """, unsafe_allow_html=True)

with col2:

    nome = st.text_input("Nome")
    email = st.text_input("E-mail")

    pacote = st.selectbox(
        "Experiência desejada",
        [
            "Aventura Pantaneira",
            "Expedição Selvagem",
            "Pantanal Completo"
        ]
    )

    mensagem = st.text_area("Mensagem")

    if st.button("🌿 Enviar mensagem"):

        if nome and email:

            st.success(
                f"Obrigado, {nome}! Sua solicitação para "
                f"'{pacote}' foi registrada."
            )

        else:

            st.warning(
                "Preencha pelo menos seu nome e e-mail."
            )


# =========================================================
# RODAPÉ
# =========================================================

st.markdown("""
<div class="footer">

<h2>🌿 PANTANAL VIVO</h2>

<p>
Turismo • Natureza • Aventura • Preservação
</p>

<p>
Descubra. Explore. Preserve.
</p>

<p>
© 2026 Pantanal Vivo — Projeto escolar fictício
</p>

</div>
""", unsafe_allow_html=True)