

<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">

  <title>Barber Man | Barbearia Premium</title>

  <style>
    * {
      margin: 0;
      padding: 0;
      box-sizing: border-box;
      scroll-behavior: smooth;
    }

    body {
      font-family: Arial, Helvetica, sans-serif;
      background: #111;
      color: white;
    }

    /* SCROLLBAR */

    ::-webkit-scrollbar {
      width: 10px;
    }

    ::-webkit-scrollbar-track {
      background: #111;
    }

    ::-webkit-scrollbar-thumb {
      background: #c99b3b;
      border-radius: 10px;
    }

    /* HEADER */

    header {
      position: fixed;
      width: 100%;
      top: 0;
      left: 0;
      z-index: 1000;

      display: flex;
      justify-content: space-between;
      align-items: center;

      padding: 20px 8%;

      background: rgba(10, 10, 10, 0.95);
      border-bottom: 1px solid #292929;
    }

    .logo {
      font-size: 28px;
      font-weight: bold;
      letter-spacing: 2px;
    }

    .logo span {
      color: #c99b3b;
    }

    nav ul {
      display: flex;
      list-style: none;
      gap: 30px;
    }

    nav a {
      color: white;
      text-decoration: none;
      font-size: 15px;
      transition: 0.3s;
    }

    nav a:hover {
      color: #c99b3b;
    }

    .btn {
      display: inline-block;
      padding: 14px 28px;

      background: #c99b3b;
      color: #111;

      text-decoration: none;
      font-weight: bold;

      border-radius: 5px;

      transition: 0.3s;
    }

    .btn:hover {
      background: white;
      transform: translateY(-3px);
    }

    /* HERO */

    .hero {
      min-height: 100vh;

      display: flex;
      align-items: center;

      padding: 120px 8% 60px;

      background:
        linear-gradient(
          90deg,
          rgba(0,0,0,0.9),
          rgba(0,0,0,0.5)
        ),
        url("https://images.unsplash.com/photo-1621605815971-fbc98d665033?auto=format&fit=crop&w=1600&q=80");

      background-size: cover;
      background-position: center;
    }

    .hero-content {
      max-width: 650px;
    }

    .hero h1 {
      font-size: 70px;
      margin-bottom: 20px;
      line-height: 1.1;
    }

    .hero h1 span {
      color: #c99b3b;
    }

    .hero p {
      color: #ccc;
      font-size: 18px;
      line-height: 1.7;
      margin-bottom: 30px;
    }

    .hero-buttons {
      display: flex;
      gap: 15px;
      flex-wrap: wrap;
    }

    .btn-outline {
      display: inline-block;
      padding: 14px 28px;

      border: 2px solid #c99b3b;
      color: #c99b3b;

      text-decoration: none;
      font-weight: bold;
      border-radius: 5px;

      transition: 0.3s;
    }

    .btn-outline:hover {
      background: #c99b3b;
      color: #111;
    }

    /* SEÇÕES */

    section {
      padding: 100px 8%;
    }

    .section-title {
      text-align: center;
      margin-bottom: 60px;
    }

    .section-title h2 {
      font-size: 40px;
      margin-bottom: 10px;
    }

    .section-title span {
      color: #c99b3b;
    }

    .section-title p {
      color: #999;
    }

    /* SOBRE */

    .about {
      background: #171717;

      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 60px;

      align-items: center;
    }

    .about img {
      width: 100%;
      height: 450px;

      object-fit: cover;

      border-radius: 10px;

      filter: grayscale(20%);
    }

    .about-text h2 {
      font-size: 42px;
      margin-bottom: 20px;
    }

    .about-text h2 span {
      color: #c99b3b;
    }

    .about-text p {
      color: #aaa;
      line-height: 1.8;
      margin-bottom: 20px;
    }

    .stats {
      display: flex;
      gap: 30px;
      margin-top: 30px;
    }

    .stat h3 {
      color: #c99b3b;
      font-size: 30px;
    }

    .stat p {
      font-size: 13px;
      margin: 0;
    }

    /* SERVIÇOS */

    .services {
      background: #111;
    }

    .services-grid {
      display: grid;

      grid-template-columns:
        repeat(auto-fit, minmax(240px, 1fr));

      gap: 25px;
    }

    .service-card {
      background: #1b1b1b;

      padding: 35px 25px;

      border: 1px solid #292929;
      border-radius: 10px;

      transition: 0.3s;
    }

    .service-card:hover {
      transform: translateY(-10px);
      border-color: #c99b3b;
    }

    .service-icon {
      font-size: 40px;
      margin-bottom: 20px;
    }

    .service-card h3 {
      font-size: 22px;
      margin-bottom: 15px;
    }

    .service-card p {
      color: #999;
      line-height: 1.6;
      margin-bottom: 20px;
    }

    .price {
      color: #c99b3b;
      font-size: 22px;
      font-weight: bold;
    }

    /* GALERIA */

    .gallery {
      background: #171717;
    }

    .gallery-grid {
      display: grid;

      grid-template-columns:
        repeat(auto-fit, minmax(250px, 1fr));

      gap: 20px;
    }

    .gallery-item {
      overflow: hidden;
      border-radius: 10px;
      height: 280px;
    }

    .gallery-item img {
      width: 100%;
      height: 100%;

      object-fit: cover;

      transition: 0.5s;
    }

    .gallery-item:hover img {
      transform: scale(1.1);
    }

    /* DEPOIMENTOS */

    .testimonials {
      background: #111;
    }

    .testimonial-grid {
      display: grid;

      grid-template-columns:
        repeat(auto-fit, minmax(280px, 1fr));

      gap: 25px;
    }

    .testimonial {
      background: #1b1b1b;

      padding: 30px;

      border-radius: 10px;

      border-left: 4px solid #c99b3b;
    }

    .testimonial p {
      color: #bbb;
      line-height: 1.7;
      font-style: italic;

      margin-bottom: 20px;
    }

    .testimonial h4 {
      color: #c99b3b;
    }

    /* AGENDAMENTO */

    .booking {
      background:
        linear-gradient(
          rgba(0,0,0,0.85),
          rgba(0,0,0,0.9)
        ),
        url("https://images.unsplash.com/photo-1503951914875-452162b0f3f1?auto=format&fit=crop&w=1600&q=80");

      background-size: cover;
      background-position: center;
    }

    .booking-container {
      max-width: 700px;
      margin: auto;

      background: rgba(20,20,20,0.95);

      padding: 40px;

      border-radius: 10px;
    }

    form {
      display: grid;
      gap: 18px;
    }

    input,
    select,
    textarea {
      width: 100%;

      padding: 15px;

      background: #111;

      border: 1px solid #333;

      color: white;

      border-radius: 5px;

      outline: none;
    }

    input:focus,
    select:focus,
    textarea:focus {
      border-color: #c99b3b;
    }

    textarea {
      resize: vertical;
      min-height: 120px;
    }

    button {
      padding: 15px;

      background: #c99b3b;

      border: none;

      font-size: 16px;
      font-weight: bold;

      cursor: pointer;

      border-radius: 5px;

      transition: 0.3s;
    }

    button:hover {
      background: white;
    }

    /* FOOTER */

    footer {
      background: #080808;

      padding: 60px 8% 20px;
    }

    .footer-grid {
      display: grid;

      grid-template-columns:
        repeat(auto-fit, minmax(220px, 1fr));

      gap: 40px;

      margin-bottom: 40px;
    }

    .footer-column h3 {
      color: #c99b3b;
      margin-bottom: 20px;
    }

    .footer-column p,
    .footer-column a {
      color: #999;

      text-decoration: none;

      line-height: 2;
    }

    .footer-column a:hover {
      color: white;
    }

    .copyright {
      text-align: center;

      padding-top: 20px;

      border-top: 1px solid #222;

      color: #666;
      font-size: 14px;
    }

    /* WHATSAPP */

    .whatsapp {
      position: fixed;

      bottom: 25px;
      right: 25px;

      width: 60px;
      height: 60px;

      background: #25d366;

      border-radius: 50%;

      display: flex;
      align-items: center;
      justify-content: center;

      font-size: 28px;

      text-decoration: none;

      box-shadow: 0 5px 20px rgba(0,0,0,0.4);

      z-index: 1000;

      transition: 0.3s;
    }

    .whatsapp:hover {
      transform: scale(1.1);
    }

    /* RESPONSIVIDADE */

    @media (max-width: 800px) {

      header {
        padding: 15px 5%;
      }

      nav {
        display: none;
      }

      .hero h1 {
        font-size: 48px;
      }

      section {
        padding: 80px 6%;
      }

      .about {
        grid-template-columns: 1fr;
      }

      .about img {
        height: 350px;
      }

      .stats {
        flex-wrap: wrap;
      }

    }

    @media (max-width: 500px) {

      .hero h1 {
        font-size: 38px;
      }

      .hero p {
        font-size: 16px;
      }

      .section-title h2 {
        font-size: 32px;
      }

      .about-text h2 {
        font-size: 32px;
      }

      .booking-container {
        padding: 25px;
      }

    }

  </style>
</head>

<body>

  <!-- MENU -->

  <header>

    <div class="logo">
      BARBER <span>MAN</span>
    </div>

    <nav>
      <ul>
        <li><a href="#inicio">Início</a></li>
        <li><a href="#sobre">Sobre</a></li>
        <li><a href="#servicos">Serviços</a></li>
        <li><a href="#galeria">Galeria</a></li>
        <li><a href="#agendamento">Agendar</a></li>
      </ul>
    </nav>

    <a href="#agendamento" class="btn">
      Agendar
    </a>

  </header>


  <!-- INÍCIO -->

  <section class="hero" id="inicio">

    <div class="hero-content">

      <h1>
        Seu estilo.<br>
        Sua identidade.<br>
        <span>Seu momento.</span>
      </h1>

      <p>
        Na Barber Man, cada corte é pensado para combinar
        com o seu estilo. Tradição, técnica e atitude
        em uma experiência premium.
      </p>

      <div class="hero-buttons">

        <a href="#agendamento" class="btn">
          Agendar horário
        </a>

        <a href="#servicos" class="btn-outline">
          Ver serviços
        </a>

      </div>

    </div>

  </section>


  <!-- SOBRE -->

  <section class="about" id="sobre">

    <img
      src="https://images.unsplash.com/photo-1503951914875-452162b0f3f1?auto=format&fit=crop&w=900&q=80"
      alt="Barbearia Barber Man"
    >

    <div class="about-text">

      <h2>
        Muito mais que um <span>corte.</span>
      </h2>

      <p>
        A Barber Man nasceu para criar uma experiência
        diferente. Um espaço moderno, confortável e feito
        para quem gosta de sair da barbearia se sentindo
        uma versão melhor de si mesmo.
      </p>

      <p>
        Nossa equipe combina técnicas clássicas e modernas
        para entregar cortes, barbas e estilos únicos.
      </p>

      <div class="stats">

        <div class="stat">
          <h3>10+</h3>
          <p>Anos de experiência</p>
        </div>

        <div class="stat">
          <h3>5k+</h3>
          <p>Clientes atendidos</p>
        </div>

        <div class="stat">
          <h3>4.9★</h3>
          <p>Avaliação fictícia</p>
        </div>

      </div>

    </div>

  </section>


  <!-- SERVIÇOS -->

  <section class="services" id="servicos">

    <div class="section-title">

      <h2>
        Nossos <span>Serviços</span>
      </h2>

      <p>
        Escolha o seu estilo. O resto é com a gente.
      </p>

    </div>


    <div class="services-grid">

      <div class="service-card">

        <div class="service-icon">✂️</div>

        <h3>Corte Masculino</h3>

        <p>
          Corte personalizado de acordo com o seu estilo
          e formato de rosto.
        </p>

        <div class="price">
          R$ 45
        </div>

      </div>


      <div class="service-card">

        <div class="service-icon">🧔</div>

        <h3>Barba</h3>

        <p>
          Modelagem completa com acabamento,
          toalha quente e cuidados especiais.
        </p>

        <div class="price">
          R$ 35
        </div>

      </div>


      <div class="service-card">

        <div class="service-icon">🔥</div>

        <h3>Corte + Barba</h3>

        <p>
          O pacote completo para renovar
          completamente o seu visual.
        </p>

        <div class="price">
          R$ 70
        </div>

      </div>


      <div class="service-card">

        <div class="service-icon">💈</div>

        <h3>Pezinho</h3>

        <p>
          Acabamento rápido e preciso para manter
          o corte sempre alinhado.
        </p>

        <div class="price">
          R$ 20
        </div>

      </div>

    </div>

  </section>


  <!-- GALERIA -->

  <section class="gallery" id="galeria">

    <div class="section-title">

      <h2>
        Nosso <span>Estilo</span>
      </h2>

      <p>
        Alguns resultados que representam a Barber Man.
      </p>

    </div>


    <div class="gallery-grid">

      <div class="gallery-item">
        <img src="https://images.unsplash.com/photo-1621605815971-fbc98d665033?auto=format&fit=crop&w=600&q=80">
      </div>

      <div class="gallery-item">
        <img src="https://images.unsplash.com/photo-1593702288056-fd5a7c3d08c5?auto=format&fit=crop&w=600&q=80">
      </div>

      <div class="gallery-item">
        <img src="https://images.unsplash.com/photo-1512690459411-b9245aed614b?auto=format&fit=crop&w=600&q=80">
      </div>

      <div class="gallery-item">
        <img src="https://images.unsplash.com/photo-1503951914875-452162b0f3f1?auto=format&fit=crop&w=600&q=80">
      </div>

      <div class="gallery-item">
        <img src="https://images.unsplash.com/photo-1622286342621-4bd786c2447c?auto=format&fit=crop&w=600&q=80">
      </div>

      <div class="gallery-item">
        <img src="https://images.unsplash.com/photo-1585747860715-2ba37e788b70?auto=format&fit=crop&w=600&q=80">
      </div>

    </div>

  </section>


  <!-- DEPOIMENTOS -->

  <section class="testimonials">

    <div class="section-title">

      <h2>
        O que nossos <span>clientes dizem</span>
      </h2>

      <p>
        Depoimentos fictícios para demonstrar o layout.
      </p>

    </div>


    <div class="testimonial-grid">

      <div class="testimonial">

        <p>
          "Melhor experiência que já tive em uma barbearia.
          O corte ficou exatamente como eu queria."
        </p>

        <h4>— Lucas M.</h4>

      </div>


      <div class="testimonial">

        <p>
          "Ambiente incrível, atendimento excelente
          e barbeiros muito profissionais."
        </p>

        <h4>— Gabriel R.</h4>

      </div>


      <div class="testimonial">

        <p>
          "Depois que conheci a Barber Man,
          não consigo mais cortar em outro lugar."
        </p>

        <h4>— João V.</h4>

      </div>

    </div>

  </section>


  <!-- AGENDAMENTO -->

  <section class="booking" id="agendamento">

    <div class="section-title">

      <h2>
        Agende seu <span>horário</span>
      </h2>

      <p>
        Preencha os dados abaixo e entraremos em contato.
      </p>

    </div>


    <div class="booking-container">

      <form id="bookingForm">

        <input
          type="text"
          placeholder="Seu nome"
          required
        >

        <input
          type="tel"
          placeholder="Seu WhatsApp"
          required
        >

        <select required>

          <option value="">
            Escolha um serviço
          </option>

          <option>Corte Masculino</option>
          <option>Barba</option>
          <option>Corte + Barba</option>
          <option>Pezinho</option>

        </select>

        <input
          type="date"
          required
        >

        <input
          type="time"
          required
        >

        <textarea
          placeholder="Alguma observação?"
        ></textarea>

        <button type="submit">
          Solicitar agendamento
        </button>

      </form>

    </div>

  </section>


  <!-- RODAPÉ -->

  <footer>

    <div class="footer-grid">

      <div class="footer-column">

        <h3>BARBER MAN</h3>

        <p>
          Estilo, atitude e precisão em cada detalhe.
        </p>

      </div>


      <div class="footer-column">

        <h3>Horários</h3>

        <p>Segunda - Sexta</p>
        <p>09:00 - 20:00</p>

        <p>Sábado</p>
        <p>09:00 - 18:00</p>

      </div>


      <div class="footer-column">

        <h3>Contato</h3>

        <p>📞 (11) 99999-9999</p>
        <p>📍 Rua Fictícia, 123</p>
        <p>São Paulo - SP</p>

      </div>


      <div class="footer-column">

        <h3>Redes sociais</h3>

        <p>
          <a href="#">Instagram</a>
        </p>

        <p>
          <a href="#">Facebook</a>
        </p>

        <p>
          <a href="#">TikTok</a>
        </p>

      </div>

    </div>


    <div class="copyright">

      © 2026 Barber Man — Site fictício criado para demonstração.

    </div>

  </footer>


  <!-- WHATSAPP -->

  <a
    href="https://wa.me/5511999999999"
    class="whatsapp"
    target="_blank"
  >
    💬
  </a>


  <!-- JAVASCRIPT -->

  <script>

    const form = document.getElementById("bookingForm");

    form.addEventListener("submit", function(event) {

      event.preventDefault();

      alert(
        "Agendamento enviado! (Demonstração fictícia 😎)"
      );

      form.reset();

    });

  </script>

</body>
</html>
