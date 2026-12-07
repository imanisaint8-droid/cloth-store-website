<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Azure Bistro | Fine Dining & Coastal Grill</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700;800&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
  <style>
    :root {
      --blue-deep: #06122B;
      --blue-navy: #0B204A;
      --blue-bold: #0047FF;
      --blue-vivid: #1E64FF;
      --blue-sky: #38BDF8;
      --blue-ice: #EFF5FF;
      --blue-border: #D6E4FF;
      --white: #FFFFFF;
      --text-dark: #0A162E;
      --text-muted: #4A5B7C;
        --radius: 14px      --shadow: 0 14px 36px rgba(0, 42, 138, 0.10);
      --transition: all 0.25s ease;
    }

    {
      margin: 0;
      padding: 0;
      box-sizing: border-box;
    }

    body {
      font-family: 'Plus Jakarta Sans', system-ui, -apple-system, sans-serif;
      color: var(--text-dark);
      background-color: var(--white);
      line-height: 1.6;
      overflow-x: hidden;
    }

    h1, h2, h3, .brand-font {
      font-family: 'Playfair Display', Georgia, serif;
    }

    a {
      text-decoration: none;
      color: inherit;
    }

    .container {
      width: 90%;
      max-width: 1180px;
      margin: 0 auto;
    }

    /* Buttons */
    .btn {
      display: inline-block;
      padding: 0.9rem 1.8rem;
      border-radius: 50px;
      font-weight: 700;
      font-size: 0.95rem;
      cursor: pointer;
      border: 2px solid transparent;
      transition: var(--transition);
      text-align: center;
    }

    .btn-primary {
      background: var(--blue-bold);
      color: var(--white);
      box-shadow: 0 8px 20px rgba(0, 71, 255, 0.30);
    }

    .btn-primary:hover {
      background: var(--blue-vivid);
      transform: translateY(-2px);
    }

    .btn-outline-white {
      border-color: var(--white);
      color: var(--white);
      background: transparent;
    }

    .btn-outline-white:hover {
      background: var(--white);
      color: var(--blue-deep);
    }

    .btn-outline-blue {
      border-color: var(--blue-bold);
      color: var(--blue-bold);
      background: transparent;
    }

    .btn-outline-blue:hover {
      background: var(--blue-bold);
      color: var(--white);
    }

    /* Header & Navigation */
    header {
      position: sticky;
      top: 0;
      z-index: 1000;
      background: rgba(6, 18, 43, 0.96);
      backdrop-filter: blur(10px);
      border-bottom: 1px solid rgba(255, 255, 255, 0.1);
    }

    .nav-wrap {
      display: flex;
      align-items: center;
      justify-content: space-between;
      height: 78px;
    }

    .logo {
      display: flex;
      align-items: center;
      gap: 10px;
      color: var(--white);
      font-size: 1.55rem;
      font-weight: 800;
      letter-spacing: 0.5px;
      cursor: pointer;
    }

    .logo-badge {
      width: 38px;
      height: 38px;
      border-radius: 10px;
      background: linear-gradient(135deg, var(--blue-bold), var(--blue-sky));
      display: grid;
      place-items: center;
      font-family: 'Playfair Display', serif;
      font-size: 1.2rem;
      color: var(--white);
    }

    nav ul {
      display: flex;
      list-style: none;
      gap: 1.8rem;
      align-items: center;
    }

    .nav-link {
      color: rgba(255, 255, 255, 0.85);
      font-weight: 600;
      font-size: 0.95rem;
      padding: 0.4rem 0;
      position: relative;
      cursor: pointer;
      transition: var(--transition);
    }

    .nav-link:hover,
    .nav-link.active {
      color: var(--white);
    }

    .nav-link.active::after {
      content: '';
      position: absolute;
      left: 0;
      bottom: -4px;
      width: 100%;
      height: 3px;
      background: var(--blue-sky);
      border-radius: 2px;
    }

    .nav-cta {
      padding: 0.65rem 1.35rem;
      font-size: 0.9rem;
    }

    .hamburger {
      display: none;
      background: none;
      border: none;
      color: var(--white);
      font-size: 1.8rem;
      cursor: pointer;
    }

    /* Page Switching */
    .page {
      display: none;
      animation: fadeIn 0.35s ease;
    }

    .page.active {
      display: block;
    }

    @keyframes fadeIn {
      from { opacity: 0; transform: translateY(8px); }
      to { opacity: 1; transform: translateY(0); }
    }

    /* Shared Page Banner */
    .page-hero {
      background: linear-gradient(135deg, var(--blue-deep) 0%, var(--blue-bold) 100%);
      color: var(--white);
      padding: 5rem 0 4.2rem;
      text-align: center;
      position: relative;
      overflow: hidden;
    }

    .page-hero::before {
      content: '';
      position: absolute;
      inset: 0;
      background-image: radial-gradient(rgba(255,255,255,0.12) 1px, transparent 1px);
      background-size: 24px 24px;
      opacity: 0.45;
    }

    .page-hero .container {
      position: relative;
      z-index: 1;
    }

    .page-hero h1 {
      font-size: clamp(2.2rem, 5vw, 3.4rem);
      margin-bottom: 0.75rem;
    }

    .page-hero p {
      max-width: 620px;
      margin: 0 auto;
      color: rgba(255, 255, 255, 0.88);
      font-size: 1.08rem;
    }

    .section {
      padding: 4.5rem 0;
    }

    .section-ice {
      background: var(--blue-ice);
    }

    .section-header {
      text-align: center;
      margin-bottom: 3rem;
    }

    .eyebrow {
      display: inline-block;
      text-transform: uppercase;
      letter-spacing: 2px;
      font-size: 0.78rem;
      font-weight: 800;
      color: var(--blue-bold);
      background: var(--blue-ice);
      padding: 0.4rem 0.9rem;
      border-radius: 50px;
      margin-bottom: 0.75rem;
    }

    .section-header h2 {
      font-size: clamp(1.9rem, 4vw, 2.7rem);
      color: var(--blue-deep);
      margin-bottom: 0.6rem;
    }

    .section-header p {
      color: var(--text-muted);
      max-width: 600px;
      margin: 0 auto;
    }

    /* HOME PAGE */
    .hero-home {
      background: radial-gradient(circle at top right, #0055FF 0%, var(--blue-navy) 48%, var(--blue-deep) 100%);
      color: var(--white);
      padding: 6.5rem 0;
      position: relative;
      overflow: hidden;
    }

    .hero-grid {
      display: grid;
      grid-template-columns: 1.2fr 0.8fr;
      gap: 3rem;
      align-items: center;
    }

    .hero-home .eyebrow {
      background: rgba(56, 189, 248, 0.16);
      color: var(--blue-sky);
      border: 1px solid rgba(56, 189, 248, 0.35);
    }

    .hero-home h1 {
      font-size: clamp(2.6rem, 5.5vw, 4.2rem);
      line-height: 1.1;
      margin-bottom: 1.2rem;
    }

    .hero-home h1 span {
      color: var(--blue-sky);
    }

    .hero-home p {
      font-size: 1.12rem;
      color: rgba(255, 255, 255, 0.85);
      margin-bottom: 2rem;
      max-width: 540px;
    }

    .hero-actions {
      display: flex;
      gap: 1rem;
      flex-wrap: wrap;
    }

    .hero-card {
      background: rgba(255, 255, 255, 0.08);
      border: 1px solid rgba(255, 255, 255, 0.18);
      border-radius: 20px;
      padding: 2.2rem;
      backdrop-filter: blur(12px);
    }

    .hero-card h3 {
      font-size: 1.5rem;
      margin-bottom: 1rem;
      color: var(--blue-sky);
    }

    .special-item {
      display: flex;
      justify-content: space-between;
      padding: 0.9rem 0;
      border-bottom: 1px solid rgba(255, 255, 255, 0.12);
    }

    .special-item:last-of-type {
      border-bottom: none;
    }

    .special-item strong {
      display: block;
      font-size: 1rem;
    }

    .special-item small {
      color: rgba(255, 255, 255, 0.72);
    }

    .price-tag {
      font-weight: 800;
      color: var(--blue-sky);
      font-size: 1.05rem;
    }

    .cards-3 {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(270px, 1fr));
      gap: 1.8rem;
    }

    .feature-card {
      background: var(--white);
      border: 1px solid var(--blue-border);
      border-radius: var(--radius);
      padding: 2rem;
      box-shadow: var(--shadow);
      transition: var(--transition);
    }

    .feature-card:hover {
      transform: translateY(-5px);
      border-color: var(--blue-bold);
    }

    .icon-box {
      width: 54px;
      height: 54px;
      border-radius: 12px;
      background: var(--blue-bold);
      color: var(--white);
      display: grid;
      place-items: center;
      font-size: 1.5rem;
      margin-bottom: 1.2rem;
    }

    .feature-card h3 {
      font-size: 1.35rem;
      margin-bottom: 0.6rem;
      color: var(--blue-deep);
    }

    .feature-card p {
      color: var(--text-muted);
      font-size: 0.96rem;
    }

    .cta-banner {
      background: linear-gradient(120deg, var(--blue-bold), var(--blue-deep));
      color: var(--white);
      border-radius: 22px;
      padding: 3.5rem 2.5rem;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 2rem;
      flex-wrap: wrap;
    }

    .cta-banner h2 {
      font-size: clamp(1.7rem, 3.5vw, 2.4rem);
      margin-bottom: 0.4rem;
    }

    .cta-banner p {
      color: rgba(255, 255, 255, 0.85);
    }

    /* MENU PAGE */
    .filter-bar {
      display: flex;
      justify-content: center;
      gap: 0.75rem;
      flex-wrap: wrap;
      margin-bottom: 2.5rem;
    }

    .filter-btn {
      padding: 0.65rem 1.35rem;
      border-radius: 50px;
      border: 2px solid var(--blue-border);
      background: var(--white);
      color: var(--blue-deep);
      font-weight: 700;
      cursor: pointer;
      transition: var(--transition);
    }

    .filter-btn:hover,
    .filter-btn.active {
      background: var(--blue-bold);
      color: var(--white);
      border-color: var(--blue-bold);
    }

    .menu-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
      gap: 1.5rem;
    }

    .menu-card {
      background: var(--white);
      border: 1px solid var(--blue-border);
      border-radius: var(--radius);
      padding: 1.6rem;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      transition: var(--transition);
    }

    .menu-card:hover {
      box-shadow: var(--shadow);
      border-color: var(--blue-vivid);
    }

    .menu-card-top {
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      gap: 1rem;
      margin-bottom: 0.6rem;
    }

    .menu-card h3 {
      font-size: 1.25rem;
      color: var(--blue-deep);
    }

    .menu-price {
      font-weight: 800;
      font-size: 1.15rem;
      color: var(--blue-bold);
      white-space: nowrap;
    }

    .menu-desc {
      color: var(--text-muted);
      font-size: 0.94rem;
      margin-bottom: 1rem;
    }

    .menu-tags {
      display: flex;
      gap: 0.5rem;
      flex-wrap: wrap;
    }

    .tag {
      font-size: 0.75rem;
      font-weight: 700;
      padding: 0.25rem 0.65rem;
      border-radius: 50px;
      background: var(--blue-ice);
      color: var(--blue-bold);
    }

    /* ABOUT PAGE */
    .about-split {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 3rem;
      align-items: center;
    }

    .about-visual {
      background: linear-gradient(135deg, var(--blue-bold), var(--blue-deep));
      color: var(--white);
      border-radius: 22px;
      padding: 3rem;
      min-height: 360px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      box-shadow: var(--shadow);
    }

    .stats-row {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 1rem;
      margin-top: 2rem;
      padding-top: 2rem;
      border-top: 1px solid rgba(255, 255, 255, 0.2);
    }

    .stat strong {
      display: block;
      font-size: 1.9rem;
      color: var(--blue-sky);
      font-family: 'Playfair Display', serif;
    }

    .stat span {
      font-size: 0.85rem;
      color: rgba(255, 255, 255, 0.8);
    }

    /* FORMS (Reservations & Contact) */
    .split-panel {
      display: grid;
      grid-template-columns: 1.15fr 0.85fr;
      gap: 2.5rem;
      align-items: start;
    }

    .form-card {
      background: var(--white);
      border: 1px solid var(--blue-border);
      border-radius: 18px;
      padding: 2.3rem;
      box-shadow: var(--shadow);
    }

    .form-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 1.1rem;
    }

    .form-group {
      margin-bottom: 1.1rem;
    }

    .form-group.full {
      grid-column: 1 / -1;
    }

    label {
      display: block;
      font-weight: 700;
      font-size: 0.88rem;
      margin-bottom: 0.45rem;
      color: var(--blue-deep);
    }

    input, select, textarea {
      width: 100%;
      padding: 0.85rem 1rem;
      border: 1.5px solid var(--blue-border);
      border-radius: 10px;
      font-family: inherit;
      font-size: 0.96rem;
      color: var(--text-dark);
      background: #FAFCFF;
      transition: var(--transition);
    }

    input:focus, select:focus, textarea:focus {
      outline: none;
      border-color: var(--blue-bold);
      background: var(--white);
      box-shadow: 0 0 0 4px rgba(0, 71, 255, 0.10);
    }

    .info-box {
      background: var(--blue-deep);
      color: var(--white);
      border-radius: 18px;
      padding: 2.2rem;
    }

    .info-box h3 {
      font-size: 1.5rem;
      color: var(--blue-sky);
      margin-bottom: 1rem;
    }

    .info-list {
      list-style: none;
    }

    .info-list li {
      padding: 0.85rem 0;
      border-bottom: 1px solid rgba(255, 255, 255, 0.12);
      display: flex;
      justify-content: space-between;
      gap: 1rem;
      font-size: 0.95rem;
    }

    .info-list li:last-child {
      border-bottom: none;
    }

    .alert-success {
      display: none;
      margin-top: 1.2rem;
      padding: 1.1rem 1.3rem;
      border-radius: 12px;
      background: #E0F2FE;
      border: 1px solid var(--blue-bold);
      color: var(--blue-deep);
      font-weight: 600;
    }

    /* FOOTER */
    footer {
      background: var(--blue-deep);
      color: rgba(255, 255, 255, 0.8);
      padding: 4rem 0 2rem;
      margin-top: 2rem;
    }

    .footer-grid {
      display: grid;
      grid-template-columns: 1.5fr 1fr 1fr 1.2fr;
      gap: 2.5rem;
      padding-bottom: 2.5rem;
      border-bottom: 1px solid rgba(255, 255, 255, 0.12);
    }

    .footer-title {
      color: var(--white);
      font-weight: 700;
      margin-bottom: 1rem;
      font-size: 1.05rem;
    }

    .footer-links {
      list-style: none;
    }

    .footer-links li {
      margin-bottom: 0.55rem;
    }

    .footer-links a {
      cursor: pointer;
      transition: var(--transition);
    }

    .footer-links a:hover {
      color: var(--blue-sky);
    }

    .footer-bottom {
      padding-top: 1.5rem;
      text-align: center;
      font-size: 0.88rem;
      color: rgba(255, 255, 255, 0.6);
    }

    /* Responsive */
    @media (max-width: 900px) {
      .hero-grid, .about-split, .split-panel, .footer-grid {
        grid-template-columns: 1fr;
      }
    }

    @media (max-width: 768px) {
      .hamburger {
        display: block;
      }

      nav ul {
        position: fixed;
        top: 78px;
        left: 0;
        right: 0;
        background: var(--blue-deep);
        flex-direction: column;
        padding: 2rem;
        gap: 1.4rem;
        border-bottom: 2px solid var(--blue-bold);
        display: none;
      }

      nav ul.open {
        display: flex;
      }

      .form-grid {
        grid-template-columns: 1fr;
      }
    }
  </style>
</head>
<body>

  <!-- HEADER -->
  <header>
    <div class="container nav-wrap">
      <div class="logo" onclick="navigateTo('home')">
        <div class="logo-badge">A</div>
        <span>Cocha Store</span>
      </div>

      <button class="hamburger" id="menuToggle" aria-label="Toggle Menu">&#9776;</button>

      <nav>
        <ul id="navMenu">
          <li><a class="nav-link active" data-page="home" onclick="navigateTo('home')">Home</a></li>
          <li><a class="nav-link" data-page="menu" onclick="navigateTo('menu')">Menu</a></li>
          <li><a class="nav-link" data-page="about" onclick="navigateTo('about')">About</a></li>
          <li><a class="nav-link" data-page="reservations" onclick="navigateTo('reservations')">Reservations</a></li>
          <li><a class="nav-link" data-page="contact" onclick="navigateTo('contact')">Contact</a></li>
          <li><a class="btn btn-primary nav-cta" onclick="navigateTo('reservations')">Book a Table</a></li>
        </ul>
      </nav>
    </div>
  </header>

  <main>
    <!-- ================= 1. HOME PAGE ================= -->
    <section id="home" class="page active">
      <div class="hero-home">
        <div class="container hero-grid">
          <div>
            <span class="eyebrow">Coastal Fire &amp; Fine Dining</span>
            <h1>Bold Flavors.<br><span>Unforgettable</span> Nights.</h1>
            <p>Experience wood-fired seafood, prime cuts, and handcrafted cocktails in an electric, modern setting.</p>
            <div class="hero-actions">
              <a class="btn btn-primary" onclick="navigateTo('reservations')">Reserve Your Table</a>
              <a class="btn btn-outline-white" onclick="navigateTo('menu')">Explore Menu</a>
            </div>
          </div>

          <div class="hero-card">
            <h3>Tonight's Chef Specials</h3>
            <div class="special-item">
              <div>
                <strong>Charred Octopus &amp; Saffron Aioli</strong>
                <small>Crispy capers, smoked paprika oil</small>
              </div>
              <span class="price-tag">$24</span>
            </div>
            <div class="special-item">
              <div>
                <strong>Cobalt Bluefin Crudo</strong>
                <small>Yuzu citrus, jalapeño, sesame crisp</small>
              </div>
              <span class="price-tag">$22</span>
            </div>
            <div class="special-item">
              <div>
                <strong>Wagyu Ribeye (12oz)</strong>
                <small>Black garlic butter, truffle mash</small>
              </div>
              <span class="price-tag">$58</span>
            </div>
          </div>
        </div>
      </div>

      <div class="section">
        <div class="container">
          <div class="section-header">
            <span class="eyebrow">Why Dine With Us</span>
            <h2>Crafted for Every Occasion</h2>
            <p>From casual sunset cocktails to milestone celebrations, we bring together fresh ingredients and warm hospitality.</p>
          </div>

          <div class="cards-3">
            <div class="feature-card">
              <div class="icon-box">&#127869;</div>
              <h3>Daily Fresh Catch</h3>
              <p>Our seafood is sourced every morning from local coastal fisheries and prepared over an open oak grill.</p>
            </div>
            <div class="feature-card">
              <div class="icon-box">&#127864;</div>
              <h3>Signature Bar</h3>
              <p>Enjoy curated wines and bold house cocktails infused with botanicals, fresh citrus, and smoked spices.</p>
            </div>
            <div class="feature-card">
              <div class="icon-box">&#10024;</div>
              <h3>Private Dining</h3>
              <p>Host birthdays, business dinners, or intimate gatherings in our blue-lit private mezzanine lounge.</p>
            </div>
          </div>
        </div>
      </div>

      <div class="section section-ice">
        <div class="container">
          <div class="cta-banner">
            <div>
              <h2>Ready for Dinner Tonight?</h2>
              <p>Tables fill quickly on weekends. Lock in your preferred time in seconds.</p>
            </div>
            <a class="btn btn-outline-white" onclick="navigateTo('reservations')">Book a Table Now</a>
          </div>
        </div>
      </div>
    </section>

    <!-- ================= 2. MENU PAGE ================= -->
    <section id="menu" class="page">
      <div class="page-hero">
        <div class="container">
          <h1>Our Menu</h1>
          <p>Seasonal dishes crafted from scratch daily. Filter by category below.</p>
        </div>
      </div>

      <div class="section">
        <div class="container">
          <div class="filter-bar">
            <button class="filter-btn active" onclick="filterMenu('all', this)">All Dishes</button>
            <button class="filter-btn" onclick="filterMenu('starters', this)">Starters</button>
            <button class="filter-btn" onclick="filterMenu('mains', this)">Mains &amp; Grill</button>
            <button class="filter-btn" onclick="filterMenu('desserts', this)">Desserts</button>
            <button class="filter-btn" onclick="filterMenu('drinks', this)">Drinks</button>
          </div>

          <div class="menu-grid" id="menuGrid">
            <!-- Starters -->
            <div class="menu-card" data-category="starters">
              <div>
                <div class="menu-card-top">
                  <h3>Crispy Calamari &amp; Chili Lime</h3>
                  <span class="menu-price">$16</span>
                </div>
                <p class="menu-desc">Lightly dusted squid served with roasted garlic aioli and charred lemon.</p>
              </div>
              <div class="menu-tags"><span class="tag">Starter</span><span class="tag">House Favorite</span></div>
            </div>

            <div class="menu-card" data-category="starters">
              <div>
                <div class="menu-card-top">
                  <h3>Heirloom Burrata Salad</h3>
                  <span class="menu-price">$18</span>
                </div>
                <p class="menu-desc">Creamy burrata, marinated tomatoes, basil oil, and toasted sourdough.</p>
              </div>
              <div class="menu-tags"><span class="tag">Starter</span><span class="tag">Vegetarian</span></div>
            </div>

            <!-- Mains -->
            <div class="menu-card" data-category="mains">
              <div>
                <div class="menu-card-top">
                  <h3>Pan-Seared Wild Salmon</h3>
                  <span class="menu-price">$34</span>
                </div>
                <p class="menu-desc">Crispy-skin Atlantic salmon with lemon herb risotto and blistered asparagus.</p>
              </div>
              <div class="menu-tags"><span class="tag">Main</span><span class="tag">Gluten-Free</span></div>
            </div>

            <div class="menu-card" data-category="mains">
              <div>
                <div class="menu-card-top">
                  <h3>Oak-Grilled Prime Ribeye</h3>
                  <span class="menu-price">$52</span>
                </div>
                <p class="menu-desc">12oz prime cut with roasted bone marrow butter, baby potatoes, and broccolini.</p>
              </div>
              <div class="menu-tags"><span class="tag">Main</span><span class="tag">Chef's Pick</span></div>
            </div>

            <div class="menu-card" data-category="mains">
              <div>
                <div class="menu-card-top">
                  <h3>Lobster &amp; Saffron Tagliatelle</h3>
                  <span class="menu-price">$42</span>
                </div>
                <p class="menu-desc">Handmade ribbon pasta tossed with butter-poached lobster, cherry tomatoes, and white wine.</p>
              </div>
              <div class="menu-tags"><span class="tag">Main</span></div>
            </div>

            <div class="menu-card" data-category="mains">
              <div>
                <div class="menu-card-top">
                  <h3>Roasted Mushroom Risotto</h3>
                  <span class="menu-price">$27</span>
                </div>
                <p class="menu-desc">Arborio rice simmered with wild mushrooms, aged parmesan, and white truffle oil.</p>
              </div>
              <div class="menu-tags"><span class="tag">Main</span><span class="tag">Vegetarian</span></div>
            </div>

            <!-- Desserts -->
            <div class="menu-card" data-category="desserts">
              <div>
                <div class="menu-card-top">
                  <h3>Blueberry &amp; Mascarpone Tart</h3>
                  <span class="menu-price">$13</span>
                </div>
                <p class="menu-desc">Crisp almond crust filled with whipped mascarpone and glazed wild blueberries.</p>
              </div>
              <div class="menu-tags"><span class="tag">Dessert</span></div>
            </div>

            <div class="menu-card" data-category="desserts">
              <div>
                <div class="menu-card-top">
                  <h3>Warm Dark Chocolate Fondant</h3>
                  <span class="menu-price">$14</span>
                </div>
                <p class="menu-desc">Molten Belgian chocolate cake paired with Madagascar vanilla bean gelato.</p>
              </div>
              <div class="menu-tags"><span class="tag">Dessert</span><span class="tag">House Favorite</span></div>
            </div>

            <!-- Drinks -->
            <div class="menu-card" data-category="drinks">
              <div>
                <div class="menu-card-top">
                  <h3>The Azure Spritz</h3>
                  <span class="menu-price">$15</span>
                </div>
                <p class="menu-desc">Botanical gin, butterfly pea blossom, elderflower, fresh lemon, and prosecco.</p>
              </div>
              <div class="menu-tags"><span class="tag">Cocktail</span><span class="tag">Signature</span></div>
            </div>

            <div class="menu-card" data-category="drinks">
              <div>
                <div class="menu-card-top">
                  <h3>Sparkling Ginger Berry Mocktail</h3>
                  <span class="menu-price">$9</span>
                </div>
                <p class="menu-desc">Crushed blackberries, fresh ginger syrup, mint, and sparkling mineral water.</p>
              </div>
              <div class="menu-tags"><span class="tag">Zero-Proof</span></div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- ================= 3. ABOUT PAGE ================= -->
    <section id="about" class="page">
      <div class="page-hero">
        <div class="container">
          <h1>Our Story</h1>
          <p>Rooted in coastal tradition, elevated by bold modern cooking.</p>
        </div>
      </div>

      <div class="section">
        <div class="container about-split">
          <div>
            <span class="eyebrow">Since 2018</span>
            <h2 style="font-size: 2.3rem; color: var(--blue-deep); margin-bottom: 1rem;">Where Passion Meets the Flame</h2>
            <p style="color: var(--text-muted); margin-bottom: 1rem;">
              Azure Bistro was founded with one clear goal: create a vibrant gathering place where bold flavors and unforgettable hospitality feel effortless.
            </p>
            <p style="color: var(--text-muted); margin-bottom: 1.8rem;">
              Our kitchen works directly with local fishermen, artisan bakers, and organic farms to ensure every plate tells a story of freshness and craft.
            </p>
            <a class="btn btn-outline-blue" onclick="navigateTo('menu')">Browse Our Dishes</a>
          </div>

          <div class="about-visual">
            <div>
              <span class="eyebrow" style="background: rgba(255,255,255,0.15); color: #fff;">Chef's Philosophy</span>
              <h3 style="font-size: 1.8rem; margin-top: 0.5rem;">"Great food starts with respect for the ingredient and ends with a full table."</h3>
              <p style="margin-top: 0.8rem; color: rgba(255,255,255,0.8);">— Chef Elena Vance, Executive Chef</p>
            </div>

            <div class="stats-row">
              <div class="stat">
                <strong>8+</strong>
                <span>Years Serving</span>
              </div>
              <div class="stat">
                <strong>45+</strong>
                <span>Craft Dishes</span>
              </div>
              <div class="stat">
                <strong>4.9&#9733;</strong>
                <span>Guest Rating</span>
              </div>
            </div>
          </div>
        </div>
      </div>

      <div class="section section-ice">
        <div class="container">
          <div class="section-header">
            <span class="eyebrow">The Culinary Team</span>
            <h2>Meet Our Leaders</h2>
          </div>
          <div class="cards-3">
            <div class="feature-card">
              <h3>Elena Vance</h3>
              <p style="color: var(--blue-bold); font-weight: 700; margin-bottom: 0.5rem;">Executive Chef</p>
              <p>Trained in coastal Mediterranean kitchens, Elena leads our menu creation and wood-fire grill program.</p>
            </div>
            <div class="feature-card">
              <h3>Marcus Cole</h3>
              <p style="color: var(--blue-bold); font-weight: 700; margin-bottom: 0.5rem;">Head Sommelier &amp; Bar Director</p>
              <p>Curates our 180-bottle wine cellar and creates seasonal house cocktails.</p>
            </div>
            <div class="feature-card">
              <h3>Sofia Lin</h3>
              <p style="color: var(--blue-bold); font-weight: 700; margin-bottom: 0.5rem;">General Manager</p>
              <p>Ensures every guest receives warm, seamless service from arrival to dessert.</p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- ================= 4. RESERVATIONS PAGE ================= -->
    <section id="reservations" class="page">
      <div class="page-hero">
        <div class="container">
          <h1>Book a Table</h1>
          <p>Reserve your spot for lunch, dinner, or weekend brunch.</p>
        </div>
      </div>

      <div class="section">
        <div class="container split-panel">
          <div class="form-card">
            <h2 style="color: var(--blue-deep); margin-bottom: 1.5rem;">Reservation Details</h2>
            <form id="reservationForm">
              <div class="form-grid">
                <div class="form-group">
                  <label for="resName">Full Name *</label>
                  <input type="text" id="resName" placeholder="e.g. Jordan Taylor" required />
                </div>
                <div class="form-group">
                  <label for="resPhone">Phone Number *</label>
                  <input type="tel" id="resPhone" placeholder="+1 (555) 234-5678" required />
                </div>
                <div class="form-group">
                  <label for="resEmail">Email Address *</label>
                  <input type="email" id="resEmail" placeholder="you@example.com" required />
                </div>
                <div class="form-group">
                  <label for="resGuests">Number of Guests *</label>
                  <select id="resGuests" required>
                    <option value="2 Guests">2 Guests</option>
                    <option value="3 Guests">3 Guests</option>
                    <option value="4 Guests">4 Guests</option>
                    <option value="5 Guests">5 Guests</option>
                    <option value="6+ Guests">6+ Guests (Group)</option>
                  </select>
                </div>
                <div class="form-group">
                  <label for="resDate">Date *</label>
                  <input type="date" id="resDate" required />
                </div>
                <div class="form-group">
                  <label for="resTime">Time *</label>
                  <select id="resTime" required>
                    <option value="12:30 PM">12:30 PM</option>
                    <option value="2:00 PM">2:00 PM</option>
                    <option value="6:00 PM">6:00 PM</option>
                    <option value="7:30 PM" selected>7:30 PM</option>
                    <option value="8:30 PM">8:30 PM</option>
                    <option value="9:30 PM">9:30 PM</option>
                  </select>
                </div>
                <div class="form-group full">
                  <label for="resNotes">Special Requests / Allergies</label>
                  <textarea id="resNotes" rows="3" placeholder="Birthday celebration, patio seating, dietary notes..."></textarea>
                </div>
              </div>
              <button type="submit" class="btn btn-primary" style="width: 100%;">Confirm Reservation</button>
              <div class="alert-success" id="resSuccess"></div>
            </form>
          </div>

          <div class="info-box">
            <h3>Opening Hours</h3>
            <ul class="info-list">
              <li><span>Tuesday – Thursday</span><strong>12:00 PM – 10:00 PM</strong></li>
              <li><span>Friday – Saturday</span><strong>12:00 PM – 11:30 PM</strong></li>
              <li><span>Sunday Brunch &amp; Dinner</span><strong>11:00 AM – 9:30 PM</strong></li>
              <li><span>Monday</span><strong>Closed</strong></li>
            </ul>
            <div style="margin-top: 1.8rem; padding-top: 1.4rem; border-top: 1px solid rgba(255,255,255,0.15);">
              <p style="font-size: 0.92rem; color: rgba(255,255,255,0.85);">
                <strong>Large Parties (8+):</strong> Please call us directly at <strong>(555) 890-4422</strong> for private dining arrangements.
              </p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- ================= 5. CONTACT PAGE ================= -->
    <section id="contact" class="page">
      <div class="page-hero">
        <div class="container">
          <h1>Contact Us</h1>
          <p>Questions about private events, catering, or dietary needs? Reach out anytime.</p>
        </div>
      </div>

      <div class="section">
        <div class="container split-panel">
          <div class="form-card">
            <h2 style="color: var(--blue-deep); margin-bottom: 1.5rem;">Send Us a Message</h2>
            <form id="contactForm">
              <div class="form-group">
                <label for="conName">Your Name *</label>
                <input type="text" id="conName" placeholder="Your full name" required />
              </div>
              <div class="form-group">
                <label for="conEmail">Email Address *</label>
                <input type="email" id="conEmail" placeholder="you@example.com" required />
              </div>
              <div class="form-group">
                <label for="conSubject">Subject</label>
                <select id="conSubject">
                  <option>General Inquiry</option>
                  <option>Private Event / Catering</option>
                  <option>Feedback</option>
                  <option>Careers</option>
                </select>
              </div>
              <div class="form-group">
                <label for="conMsg">Message *</label>
                <textarea id="conMsg" rows="4" placeholder="How can we help you?" required></textarea>
              </div>
              <button type="submit" class="btn btn-primary" style="width: 100%;">Send Message</button>
              <div class="alert-success" id="conSuccess"></div>
            </form>
          </div>

          <div class="info-box">
            <h3>Visit Azure Bistro</h3>
            <ul class="info-list">
              <li><span>Address</span><strong>450 Harbor Boulevard, Suite 100</strong></li>
              <li><span>Phone</span><strong>(555) 890-4422</strong></li>
              <li><span>Email</span><strong>hello@azurebistro.com</strong></li>
              <li><span>Valet Parking</span><strong>Available Evening Daily</strong></li>
            </ul>
            <div style="margin-top: 2rem; background: rgba(255,255,255,0.08); border-radius: 12px; padding: 1.4rem; text-align: center;">
              <p style="color: var(--blue-sky); font-weight: 700; margin-bottom: 0.3rem;">Waterfront District</p>
              <p style="font-size: 0.88rem; color: rgba(255,255,255,0.8);">Located two blocks east of the Harbor Pier with outdoor terrace seating.</p>
            </div>
          </div>
        </div>
      </div>
    </section>
  </main>

  <!-- FOOTER -->
  <footer>
    <div class="container">
      <div class="footer-grid">
        <div>
          <div class="logo" style="margin-bottom: 0.9rem;">
            <div class="logo-badge">A</div>
            <span>Azure Bistro</span>
          </div>
          <p style="font-size: 0.92rem;">Bold coastal flavors, wood-fired classics, and crafted cocktails served nightly.</p>
        </div>

        <div>
          <div class="footer-title">Pages</div>
          <ul class="footer-links">
            <li><a onclick="navigateTo('home')">Home</a></li>
            <li><a onclick="navigateTo('menu')">Menu</a></li>
            <li><a onclick="navigateTo('about')">About Us</a></li>
            <li><a onclick="navigateTo('reservations')">Reservations</a></li>
            <li><a onclick="navigateTo('contact')">Contact</a></li>
          </ul>
        </div>

        <div>
          <div class="footer-title">Hours</div>
          <ul class="footer-links">
            <li>Tue–Thu: 12pm – 10pm</li>
            <li>Fri–Sat: 12pm – 11:30pm</li>
            <li>Sun: 11am – 9:30pm</li>
            <li>Mon: Closed</li>
          </ul>
        </div>

        <div>
          <div class="footer-title">Contact</div>
          <ul class="footer-links">
            <li>450 Harbor Boulevard</li>
            <li>(555) 890-4422</li>
            <li>hello@azurebistro.com</li>
          </ul>
        </div>
      </div>

      <div class="footer-bottom">
        &copy; 2026 Azure Bistro. All rights reserved.
      </div>
    </div>
  </footer>

  <script>
    // Page Navigation
    function navigateTo(pageId) {
      document.querySelectorAll('.page').forEach(p => p.classList.remove('active'));
      const target = document.getElementById(pageId);
      if (target) target.classList.add('active');

      document.querySelectorAll('.nav-link').forEach(link => {
        link.classList.toggle('active', link.dataset.page === pageId);
      });

      // Close mobile menu if open
      document.getElementById('navMenu').classList.remove('open');
      window.scrollTo({ top: 0, behavior: 'smooth' });
      history.replaceState(null, '', '#' + pageId);
    }

    // Load page from URL hash if present
    window.addEventListener('DOMContentLoaded', () => {
      const hash = window.location.hash.replace('#', '');
      if (hash && document.getElementById(hash)) {
        navigateTo(hash);
      }
      // Set minimum reservation date to today
      const dateInput = document.getElementById('resDate');
      if (dateInput) {
        const today = new Date().toISOString().split('T')[0];
        dateInput.min = today;
        dateInput.value = today;
      }
    });

    // Mobile Hamburger Menu
    document.getElementById('menuToggle').addEventListener('click', () => {
      document.getElementById('navMenu').classList.toggle('open');
    });

    // Menu Category Filter
    function filterMenu(category, btn) {
      document.querySelectorAll('.filter-btn').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');

      document.querySelectorAll('.menu-card').forEach(card => {
        if (category === 'all' || card.dataset.category === category) {
          card.style.display = 'flex';
        } else {
          card.style.display = 'none';
        }
      });
    }

    // Reservation Form Handler
    document.getElementById('reservationForm').addEventListener('submit', function(e) {
      e.preventDefault();
      const name = document.getElementById('resName').value;
      const guests = document.getElementById('resGuests').value;
      const date = document.getElementById('resDate').value;
      const time = document.getElementById('resTime').value;

      const box = document.getElementById('resSuccess');
      box.style.display = 'block';
      box.innerHTML = `Thank you, <strong>${name}</strong>! Your table for <strong>${guests}</strong> on <strong>${date}</strong> at <strong>${time}</strong> has been requested. A confirmation has been sent to your email.`;
      this.reset();
    });

    // Contact Form Handler
    document.getElementById('contactForm').addEventListener('submit', function(e) {
      e.preventDefault();
      const name = document.getElementById('conName').value;
      const box = document.getElementById('conSuccess');
      box.style.display = 'block';
      box.innerHTML = `Thank you, <strong>${name}</strong>! Your message has been received. Our team will get back to you shortly.`;
      this.reset();
    });
  </script>
</body>
</html>