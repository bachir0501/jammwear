"""
===========================================
  JAMM Wear - Générateur de site web
  Script Python - generate_site.py
===========================================
  Ce script génère automatiquement le site
  complet de JAMM Wear en fichier HTML.

  Usage : python generate_site.py
===========================================
"""

# ─────────────────────────────────────────
# 1. DONNÉES DU SITE (modifiables facilement)
# ─────────────────────────────────────────

SITE_INFO = {
    "nom": "JAMM Wear",
    "slogan": "La paix dans son style",
    "description": "Douceur, Slow Life, faits mains avec amour. Des accessoires qui apportent calme, style et authenticité.",
    "telephone": "711447218",
    "email": "gaida1501@gmail.com",
    "adresse": "Castor, Université Bourgui Ba, Dakar",
    "horaires": "Lundi au Samedi, 09h – 17h",
    "fichier_sortie": "index.html",
}

PRODUITS = [
    {
        "categorie": "Couvre-chef",
        "nom": "Bonnets & Chapeaux",
        "description": "Des bonnets et chapeaux crochetés à la main, chauds et stylés, pour toutes les saisons.",
        "emoji": "🧶",
        "couleur_fond": "linear-gradient(135deg, #8B1A1A, #C0392B)",
        "public": ["Femme", "Homme", "Enfant"],
        "badge": "Populaire",
    },
    {
        "categorie": "Accessoire cheveux",
        "nom": "Chouchous",
        "description": "Des chouchous colorés et doux, faits main au crochet. Un peu de douceur dans vos cheveux.",
        "emoji": "🌸",
        "couleur_fond": "linear-gradient(135deg, #1A4A8B, #2980B9)",
        "public": ["Femme", "Enfant"],
        "badge": None,
    },
    {
        "categorie": "Maroquinerie",
        "nom": "Sacs",
        "description": "Des sacs artisanaux uniques, alliant esthétique naturelle et fonctionnalité. Chaque pièce raconte une histoire.",
        "emoji": "👜",
        "couleur_fond": "linear-gradient(135deg, #5C3A1A, #8B6914)",
        "public": ["Femme", "Homme"],
        "badge": "Nouveauté",
    },
    {
        "categorie": "Accessoire cheveux",
        "nom": "Bandeaux",
        "description": "Des bandeaux crochetés pour accessoiriser vos tenues avec style. Pratiques, doux et faits avec amour.",
        "emoji": "🌿",
        "couleur_fond": "linear-gradient(135deg, #0E7C4A, #1AAB6D)",
        "public": ["Femme", "Enfant"],
        "badge": None,
    },
]

VALEURS = [
    {"titre": "Fait main",  "texte": "Chaque pièce unique, créée avec soin"},
    {"titre": "Slow life",  "texte": "Authenticité et douceur avant tout"},
    {"titre": "Pour tous",  "texte": "Homme, Femme & Enfant"},
    {"titre": "Local",      "texte": "Basé à Dakar, Sénégal"},
]


# ─────────────────────────────────────────
# 2. FONCTIONS DE GÉNÉRATION HTML
# ─────────────────────────────────────────

def generer_css() -> str:
    """Retourne le bloc CSS complet du site."""
    return """
    *, *::before, *::after { margin: 0; padding: 0; box-sizing: border-box; }
    :root {
      --gold: #B8860B; --gold-light: #D4A520; --gold-pale: #F5E6C0;
      --brown-dark: #3B1F0A; --brown-mid: #6B3A1F; --cream: #FAF5EC;
      --teal: #0E7C8C; --text-dark: #1A0E05; --text-mid: #4A3020;
    }
    html { scroll-behavior: smooth; }
    body { font-family: 'Nunito', sans-serif; background: var(--cream); color: var(--text-dark); overflow-x: hidden; }

    /* NAV */
    nav { position: fixed; top: 0; width: 100%; z-index: 100; background: rgba(59,31,10,0.95);
      backdrop-filter: blur(8px); display: flex; align-items: center; justify-content: space-between;
      padding: 1rem 2rem; border-bottom: 1px solid var(--gold); }
    .nav-logo { font-family: 'Cormorant Garamond', serif; font-size: 1.6rem; color: var(--gold-light);
      letter-spacing: 2px; text-decoration: none; }
    .nav-links { display: flex; gap: 2rem; list-style: none; }
    .nav-links a { color: var(--gold-pale); text-decoration: none; font-size: 0.85rem;
      font-weight: 600; letter-spacing: 1.5px; text-transform: uppercase; transition: color 0.3s; }
    .nav-links a:hover { color: var(--gold-light); }
    .nav-toggle { display: none; flex-direction: column; gap: 5px; cursor: pointer; }
    .nav-toggle span { width: 24px; height: 2px; background: var(--gold-pale); display: block; }

    /* HERO */
    .hero { min-height: 100vh; background: linear-gradient(135deg, var(--brown-dark) 0%, #5C3A1A 50%, #2A1505 100%);
      display: flex; align-items: center; justify-content: center; text-align: center;
      padding: 6rem 2rem 4rem; position: relative; overflow: hidden; }
    .hero::before { content: ''; position: absolute; inset: 0;
      background: radial-gradient(circle at 70% 40%, rgba(184,134,11,0.15) 0%, transparent 60%); }
    .hero-content { position: relative; z-index: 1; max-width: 700px; }
    .hero-badge { display: inline-block; border: 1px solid var(--gold); color: var(--gold-light);
      font-size: 0.7rem; letter-spacing: 3px; text-transform: uppercase; padding: 6px 18px;
      border-radius: 20px; margin-bottom: 1.5rem; }
    .hero h1 { font-family: 'Cormorant Garamond', serif; font-size: clamp(3.5rem, 10vw, 7rem);
      color: var(--gold-light); line-height: 1; margin-bottom: 0.5rem; }
    .hero-sub { font-family: 'Cormorant Garamond', serif; font-size: clamp(1.1rem, 3vw, 1.6rem);
      color: var(--gold-pale); font-style: italic; margin-bottom: 2rem; }
    .hero-desc { color: rgba(245,230,192,0.8); font-size: 1rem; line-height: 1.8;
      max-width: 480px; margin: 0 auto 2.5rem; }
    .btn-primary { display: inline-block; background: var(--gold); color: var(--brown-dark);
      padding: 14px 36px; font-weight: 600; font-size: 0.85rem; letter-spacing: 2px;
      text-transform: uppercase; text-decoration: none; border-radius: 2px; transition: 0.3s; }
    .btn-primary:hover { background: var(--gold-light); transform: translateY(-2px); }
    .btn-outline { display: inline-block; border: 1px solid var(--gold); color: var(--gold-pale);
      padding: 13px 30px; font-weight: 600; font-size: 0.85rem; letter-spacing: 2px;
      text-transform: uppercase; text-decoration: none; border-radius: 2px; margin-left: 1rem; transition: 0.3s; }
    .btn-outline:hover { background: rgba(184,134,11,0.15); }

    /* SECTIONS */
    section { padding: 5rem 2rem; }
    .section-label { font-size: 0.7rem; letter-spacing: 4px; text-transform: uppercase; color: var(--gold); margin-bottom: 0.5rem; }
    .section-title { font-family: 'Cormorant Garamond', serif; font-size: clamp(2rem, 5vw, 3.2rem); color: var(--brown-dark); margin-bottom: 1rem; }
    .divider { width: 60px; height: 2px; background: linear-gradient(to right, var(--gold), transparent); margin: 1rem 0 2rem; }

    /* ABOUT */
    .about { background: #fff; display: grid; grid-template-columns: 1fr 1fr; gap: 4rem;
      align-items: center; max-width: 1100px; margin: 0 auto; padding: 5rem 2rem; }
    .about-text p { color: var(--text-mid); line-height: 1.9; margin-bottom: 1rem; }
    .about-values { display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; margin-top: 1.5rem; }
    .value-card { background: var(--cream); border-left: 3px solid var(--gold);
      padding: 1rem 1.2rem; border-radius: 0 4px 4px 0; }
    .value-card h4 { font-size: 0.85rem; font-weight: 600; color: var(--brown-mid); margin-bottom: 4px; }
    .value-card p { font-size: 0.8rem; color: var(--text-mid); margin: 0; }
    .about-visual { background: linear-gradient(135deg, var(--brown-dark), var(--brown-mid));
      border-radius: 8px; padding: 3rem; text-align: center; }
    .about-big-text { font-family: 'Cormorant Garamond', serif; font-size: 5rem;
      color: rgba(212,165,32,0.3); line-height: 1; }
    .about-tagline { font-family: 'Cormorant Garamond', serif; font-style: italic;
      font-size: 1.4rem; color: var(--gold-pale); }

    /* CATALOGUE */
    .catalogue { background: var(--cream); padding: 5rem 2rem; }
    .catalogue-header { text-align: center; margin-bottom: 3rem; }
    .products-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
      gap: 1.5rem; max-width: 1100px; margin: 0 auto; }
    .product-card { background: #fff; border-radius: 6px; overflow: hidden;
      border: 1px solid rgba(184,134,11,0.15); transition: transform 0.3s, box-shadow 0.3s; }
    .product-card:hover { transform: translateY(-6px); box-shadow: 0 20px 40px rgba(59,31,10,0.12); }
    .product-image { height: 200px; display: flex; align-items: center; justify-content: center;
      font-size: 4rem; position: relative; }
    .product-badge { position: absolute; top: 12px; right: 12px; background: var(--gold);
      color: var(--brown-dark); font-size: 0.65rem; font-weight: 600; letter-spacing: 1px;
      text-transform: uppercase; padding: 4px 10px; border-radius: 20px; }
    .product-info { padding: 1.2rem 1.5rem; }
    .product-category { font-size: 0.7rem; letter-spacing: 2px; text-transform: uppercase; color: var(--gold); margin-bottom: 6px; }
    .product-name { font-family: 'Cormorant Garamond', serif; font-size: 1.4rem; color: var(--brown-dark); margin-bottom: 8px; }
    .product-desc { font-size: 0.85rem; color: var(--text-mid); line-height: 1.7; margin-bottom: 1rem; }
    .product-audience { display: flex; gap: 6px; flex-wrap: wrap; }
    .audience-tag { background: var(--cream); border: 1px solid rgba(184,134,11,0.3);
      color: var(--brown-mid); font-size: 0.7rem; padding: 3px 10px; border-radius: 20px; }

    /* CONTACT */
    .contact-section { background: linear-gradient(135deg, var(--brown-dark) 0%, #4A2810 100%);
      padding: 5rem 2rem; text-align: center; }
    .contact-inner { max-width: 700px; margin: 0 auto; }
    .contact-section .section-title { color: var(--gold-pale); }
    .contact-section p { color: rgba(245,230,192,0.8); margin-bottom: 2rem; line-height: 1.8; }
    .contact-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
      gap: 1rem; margin-top: 2rem; }
    .contact-card { background: rgba(255,255,255,0.06); border: 1px solid rgba(184,134,11,0.3);
      border-radius: 6px; padding: 1.5rem 1rem; transition: background 0.3s; }
    .contact-card:hover { background: rgba(184,134,11,0.1); }
    .contact-icon { font-size: 1.8rem; margin-bottom: 0.5rem; }
    .contact-label { font-size: 0.65rem; letter-spacing: 2px; text-transform: uppercase; color: var(--gold); margin-bottom: 6px; }
    .contact-value { font-size: 0.9rem; color: var(--gold-pale); }
    .contact-value a { color: var(--gold-pale); text-decoration: none; }
    .hours-box { background: rgba(184,134,11,0.1); border: 1px solid rgba(184,134,11,0.4);
      border-radius: 6px; padding: 1.2rem 2rem; display: inline-block; margin-top: 2rem; }
    .hours-box p { color: var(--gold-pale); margin: 0; }
    .hours-box strong { color: var(--gold-light); }

    /* FOOTER */
    footer { background: var(--brown-dark); border-top: 1px solid rgba(184,134,11,0.3);
      padding: 2rem; text-align: center; }
    footer p { color: rgba(245,230,192,0.4); font-size: 0.8rem; }
    .footer-logo { font-family: 'Cormorant Garamond', serif; font-size: 1.8rem; color: var(--gold); margin-bottom: 0.5rem; }

    /* WHATSAPP */
    .whatsapp-fab { position: fixed; bottom: 2rem; right: 2rem; z-index: 99;
      width: 56px; height: 56px; background: #25D366; border-radius: 50%;
      display: flex; align-items: center; justify-content: center; text-decoration: none;
      box-shadow: 0 4px 16px rgba(37,211,102,0.4); transition: transform 0.2s; }
    .whatsapp-fab:hover { transform: scale(1.1); }
    .whatsapp-fab svg { width: 28px; height: 28px; fill: white; }

    /* FADE ANIMATION */
    .fade-up { opacity: 0; transform: translateY(30px); transition: opacity 0.7s ease, transform 0.7s ease; }
    .fade-up.visible { opacity: 1; transform: translateY(0); }

    @media (max-width: 768px) {
      .nav-links { display: none; flex-direction: column; position: absolute; top: 100%; left: 0; right: 0;
        background: rgba(59,31,10,0.98); padding: 1rem 2rem; }
      .nav-links.open { display: flex; }
      .nav-toggle { display: flex; }
      .about { grid-template-columns: 1fr; }
      .about-visual { display: none; }
      .about-values { grid-template-columns: 1fr; }
    }
    """


def generer_nav(info: dict) -> str:
    """Génère la barre de navigation."""
    return f"""
  <nav>
    <a href="#" class="nav-logo">{info['nom']}</a>
    <ul class="nav-links" id="navLinks">
      <li><a href="#about">À propos</a></li>
      <li><a href="#catalogue">Catalogue</a></li>
      <li><a href="#contact">Contact</a></li>
    </ul>
    <div class="nav-toggle" onclick="document.getElementById('navLinks').classList.toggle('open')">
      <span></span><span></span><span></span>
    </div>
  </nav>"""


def generer_hero(info: dict) -> str:
    """Génère la section Hero (bannière principale)."""
    return f"""
  <section class="hero" id="home">
    <div class="hero-content">
      <div class="hero-badge">Fait main avec amour ✦ Dakar</div>
      <h1>{info['nom']}</h1>
      <p class="hero-sub">{info['slogan']}</p>
      <p class="hero-desc">{info['description']}</p>
      <a href="#catalogue" class="btn-primary">Voir la collection</a>
      <a href="#contact" class="btn-outline">Nous contacter</a>
    </div>
  </section>"""


def generer_about(valeurs: list) -> str:
    """Génère la section À propos avec les valeurs."""
    # Génère les cartes de valeurs dynamiquement
    cartes_html = ""
    for v in valeurs:
        cartes_html += f"""
        <div class="value-card">
          <h4>{v['titre']}</h4>
          <p>{v['texte']}</p>
        </div>"""

    return f"""
  <div id="about" style="background:#fff;">
    <div class="about">
      <div class="about-text fade-up">
        <p class="section-label">Notre histoire</p>
        <h2 class="section-title">L'artisanat au service du style</h2>
        <div class="divider"></div>
        <p>Chez JAMM Wear, chaque pièce est créée avec une intention : vous apporter la paix dans votre quotidien. Nos accessoires sont faits à la main, un à un, avec soin et authenticité.</p>
        <p>Inspiré par le <em>slow life</em>, notre univers célèbre la douceur, l'originalité et l'amour du travail bien fait.</p>
        <div class="about-values">{cartes_html}
        </div>
      </div>
      <div class="about-visual fade-up">
        <div class="about-big-text">JAMM</div>
        <p class="about-tagline">La paix dans son style</p>
      </div>
    </div>
  </div>"""


def generer_carte_produit(produit: dict) -> str:
    """Génère une carte produit HTML à partir d'un dictionnaire produit."""
    # Badge optionnel
    badge_html = ""
    if produit.get("badge"):
        badge_html = f'<span class="product-badge">{produit["badge"]}</span>'

    # Tags du public cible
    tags_html = "".join(
        f'<span class="audience-tag">{p}</span>' for p in produit["public"]
    )

    return f"""
      <div class="product-card fade-up">
        <div class="product-image" style="background:{produit['couleur_fond']};">
          {produit['emoji']}
          {badge_html}
        </div>
        <div class="product-info">
          <p class="product-category">{produit['categorie']}</p>
          <h3 class="product-name">{produit['nom']}</h3>
          <p class="product-desc">{produit['description']}</p>
          <div class="product-audience">{tags_html}</div>
        </div>
      </div>"""


def generer_catalogue(produits: list) -> str:
    """Génère la section catalogue avec toutes les cartes produits."""
    cartes = "".join(generer_carte_produit(p) for p in produits)

    return f"""
  <section class="catalogue" id="catalogue">
    <div class="catalogue-header fade-up">
      <p class="section-label">Nos créations</p>
      <h2 class="section-title" style="color:var(--brown-dark);">La collection</h2>
      <div class="divider" style="margin:1rem auto 2rem;"></div>
    </div>
    <div class="products-grid">{cartes}
    </div>
  </section>"""


def generer_contact(info: dict) -> str:
    """Génère la section contact."""
    return f"""
  <section class="contact-section" id="contact">
    <div class="contact-inner">
      <p class="section-label" style="color:var(--gold);">Nous trouver</p>
      <h2 class="section-title fade-up">Venez nous voir</h2>
      <div class="divider fade-up" style="margin:1rem auto 2rem;"></div>
      <p class="fade-up">Nous sommes disponibles du lundi au samedi pour vous accueillir. N'hésitez pas à nous contacter !</p>
      <div class="contact-cards fade-up">
        <div class="contact-card">
          <div class="contact-icon">📞</div>
          <p class="contact-label">Téléphone</p>
          <p class="contact-value"><a href="tel:+221{info['telephone']}">{info['telephone']}</a></p>
        </div>
        <div class="contact-card">
          <div class="contact-icon">✉️</div>
          <p class="contact-label">Email</p>
          <p class="contact-value"><a href="mailto:{info['email']}">{info['email']}</a></p>
        </div>
        <div class="contact-card">
          <div class="contact-icon">📍</div>
          <p class="contact-label">Adresse</p>
          <p class="contact-value">{info['adresse']}</p>
        </div>
      </div>
      <div class="hours-box fade-up">
        <p>🕘 Ouvert du <strong>{info['horaires']}</strong></p>
      </div>
    </div>
  </section>"""


def generer_footer(info: dict) -> str:
    """Génère le pied de page."""
    return f"""
  <footer>
    <p class="footer-logo">{info['nom']}</p>
    <p>{info['slogan']} &nbsp;•&nbsp; Fait main avec amour &nbsp;•&nbsp; Dakar, Sénégal</p>
    <p style="margin-top:0.5rem;">© 2025 {info['nom']}. Tous droits réservés.</p>
  </footer>"""


def generer_whatsapp_fab(telephone: str) -> str:
    """Génère le bouton flottant WhatsApp."""
    return f"""
  <a href="https://wa.me/221{telephone}" class="whatsapp-fab" target="_blank" title="WhatsApp">
    <svg viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
      <path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"/>
    </svg>
  </a>"""


def generer_javascript() -> str:
    """Génère le JavaScript pour les animations."""
    return """
  <script>
    // Animation fade-in au scroll
    const observer = new IntersectionObserver((entries) => {
      entries.forEach(e => {
        if (e.isIntersecting) e.target.classList.add('visible');
      });
    }, { threshold: 0.1 });

    document.querySelectorAll('.fade-up').forEach(el => observer.observe(el));
  </script>"""


# ─────────────────────────────────────────
# 3. ASSEMBLAGE FINAL DU SITE
# ─────────────────────────────────────────

def generer_site(info: dict, produits: list, valeurs: list) -> str:
    """
    Assemble toutes les sections en un fichier HTML complet.
    Retourne le HTML sous forme de chaîne de caractères.
    """
    css      = generer_css()
    nav      = generer_nav(info)
    hero     = generer_hero(info)
    about    = generer_about(valeurs)
    catalogue = generer_catalogue(produits)
    contact  = generer_contact(info)
    footer   = generer_footer(info)
    whatsapp = generer_whatsapp_fab(info["telephone"])
    js       = generer_javascript()

    html = f"""<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="{info['nom']} – {info['slogan']}. {info['description']}">
  <meta name="keywords" content="JAMM Wear, accessoires, fait main, crochet, Dakar, Sénégal">
  <title>{info['nom']} – {info['slogan']}</title>
  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,600;1,400&family=Nunito:wght@300;400;600&display=swap" rel="stylesheet">
  <style>{css}</style>
</head>
<body>
{nav}
{hero}
{about}
{catalogue}
{contact}
{footer}
{whatsapp}
{js}
</body>
</html>"""

    return html


# ─────────────────────────────────────────
# 4. ÉCRITURE DU FICHIER HTML
# ─────────────────────────────────────────

def sauvegarder_site(html: str, nom_fichier: str) -> None:
    """Écrit le HTML généré dans un fichier."""
    with open(nom_fichier, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"✅ Site généré avec succès : {nom_fichier}")
    print(f"📁 Taille du fichier : {len(html):,} caractères")
    print(f"🌐 Ouvre ce fichier dans ton navigateur pour voir le résultat !")


# ─────────────────────────────────────────
# 5. POINT D'ENTRÉE PRINCIPAL
# ─────────────────────────────────────────

if __name__ == "__main__":
    print("=" * 50)
    print("  🧶 Générateur de site JAMM Wear")
    print("=" * 50)

    # Génération du HTML complet
    html_complet = generer_site(SITE_INFO, PRODUITS, VALEURS)

    # Sauvegarde dans le fichier
    sauvegarder_site(html_complet, SITE_INFO["fichier_sortie"])

    print("=" * 50)
