from flask import Flask, render_template, request, redirect, url_for, Response
from urllib.parse import quote
import os

app = Flask(__name__, static_folder="static", template_folder="templates")

SITE_NAME = "Problema com Entupimento"
DOMAIN = "problemacomentupimento.com.br"
PHONE_DISPLAY = os.getenv("PHONE_DISPLAY", "(19) 99573-2860")
WHATSAPP_NUMBER = os.getenv("WHATSAPP_NUMBER", "5519995732860")
EMAIL = os.getenv("CONTACT_EMAIL", "contato@problemacomentupimento.com.br")

SERVICES = [
    {"slug": "desentupidora-de-pias", "name": "Desentupidora de Pias", "icon": "fa-sink", "short": "Desobstrução de pias de cozinha, lavanderia e áreas de serviço com diagnóstico cuidadoso."},
    {"slug": "desentupidora-de-vasos", "name": "Desentupidora de Vasos", "icon": "fa-toilet", "short": "Atendimento para vasos sanitários com escoamento lento, retorno ou obstrução total."},
    {"slug": "desentupidora-de-ralos", "name": "Desentupidora de Ralos", "icon": "fa-shower", "short": "Solução para ralos de banheiros, quintais, áreas técnicas, cozinhas e condomínios."},
    {"slug": "desentupidora-de-esgoto", "name": "Desentupidora de Esgoto", "icon": "fa-water", "short": "Desobstrução de redes de esgoto e ramais com equipamentos profissionais e atuação rápida."},
    {"slug": "desentupidora-de-caixa-de-gordura", "name": "Desentupidora de Caixa de Gordura", "icon": "fa-droplet", "short": "Limpeza e desobstrução de caixas de gordura para reduzir refluxo, mau cheiro e transbordamentos."},
    {"slug": "desentupidora-de-aguas-pluviais", "name": "Desentupidora de Águas Pluviais", "icon": "fa-cloud-showers-heavy", "short": "Limpeza de condutores, tubulações pluviais e pontos de drenagem para melhorar o escoamento."},
    {"slug": "desentupidora-de-canos-em-geral", "name": "Desentupidora de Canos em Geral", "icon": "fa-wrench", "short": "Atendimento em tubulações de diferentes diâmetros e aplicações, sem improvisos desnecessários."},
    {"slug": "hidrojateamento-alta-pressao", "name": "Hidrojateamento Alta Pressão", "icon": "fa-gauge-high", "short": "Limpeza técnica com jato de água em alta pressão para redes com incrustação e sujeira acumulada."},
]

CITIES = [
    ("desentupidora-em-americana", "Desentupidora em Americana"),
    ("desentupidora-no-alphaville-campinas", "Desentupidora no Alphaville Campinas"),
    ("desentupidora-em-araras", "Desentupidora em Araras"),
    ("desentupidora-em-artur-nogueira", "Desentupidora em Artur Nogueira"),
    ("desentupidora-no-barao-geraldo-campinas", "Desentupidora no Barão Geraldo Campinas"),
    ("desentupidora-no-cambui-campinas", "Desentupidora no Cambuí Campinas"),
    ("desentupidora-em-campinas", "Desentupidora em Campinas"),
    ("desentupidora-em-capivari", "Desentupidora em Capivari"),
    ("desentupidora-em-engenheiro-coelho", "Desentupidora em Engenheiro Coelho"),
    ("desentupidora-em-hortolandia", "Desentupidora em Hortolândia"),
    ("desentupidora-em-holambra", "Desentupidora em Holambra"),
    ("desentupidora-em-indaiatuba", "Desentupidora em Indaiatuba"),
    ("desentupidora-em-itu", "Desentupidora em Itu"),
    ("desentupidora-em-itupeva", "Desentupidora em Itupeva"),
    ("desentupidora-em-jaguariuna", "Desentupidora em Jaguariúna"),
    ("desentupidora-no-jardim-amanda-hortolandia", "Desentupidora no Jardim Amanda Hortolândia"),
    ("desentupidora-no-jardim-chapadao-campinas", "Desentupidora no Jardim Chapadão Campinas"),
    ("desentupidora-em-jundiai", "Desentupidora em Jundiaí"),
    ("desentupidora-em-leme", "Desentupidora em Leme"),
    ("desentupidora-em-limeira", "Desentupidora em Limeira"),
    ("desentupidora-em-louveira", "Desentupidora em Louveira"),
    ("desentupidora-em-mogi-guacu", "Desentupidora em Mogi Guaçu"),
    ("desentupidora-em-mogi-mirim", "Desentupidora em Mogi Mirim"),
    ("desentupidora-em-monte-mor", "Desentupidora em Monte Mor"),
    ("desentupidora-em-paulinia", "Desentupidora em Paulínia"),
    ("desentupidora-em-piracicaba", "Desentupidora em Piracicaba"),
    ("desentupidora-em-rio-claro", "Desentupidora em Rio Claro"),
    ("desentupidora-em-salto", "Desentupidora em Salto"),
    ("desentupidora-em-santa-barbara-doeste", "Desentupidora em Santa Bárbara d’Oeste"),
    ("desentupidora-em-sumare", "Desentupidora em Sumaré"),
    ("desentupidora-no-taquaral-campinas", "Desentupidora no Taquaral Campinas"),
    ("desentupidora-em-valinhos", "Desentupidora em Valinhos"),
    ("desentupidora-em-vinhedo", "Desentupidora em Vinhedo"),
]
CITIES = [{"slug": slug, "name": name} for slug, name in CITIES]
CITY_MAP = {c["slug"]: c for c in CITIES}
SERVICE_MAP = {s["slug"]: s for s in SERVICES}

SERVICE_IMAGES = {
    "desentupidora-de-pias": "img/ai/pia.webp",
    "desentupidora-de-vasos": "img/ai/vaso.webp",
    "desentupidora-de-ralos": "img/ai/ralo.webp",
    "desentupidora-de-esgoto": "img/ai/esgoto.webp",
    "desentupidora-de-caixa-de-gordura": "img/ai/caixa-gordura.webp",
    "desentupidora-de-aguas-pluviais": "img/ai/outdoor-drain-service.webp",
    "desentupidora-de-canos-em-geral": "img/ai/camera-inspection.webp",
    "hidrojateamento-alta-pressao": "img/ai/hidrojateamento.webp",
}
SERVICE_CARD_IMAGES = {
    "desentupidora-de-pias": "img/ai/pia-square.webp",
    "desentupidora-de-vasos": "img/ai/vaso-square.webp",
    "desentupidora-de-ralos": "img/ai/ralo-square.webp",
    "desentupidora-de-esgoto": "img/ai/esgoto-square.webp",
    "desentupidora-de-caixa-de-gordura": "img/ai/caixa-gordura-square.webp",
    "desentupidora-de-aguas-pluviais": "img/ai/outdoor-drain-service-square.webp",
    "desentupidora-de-canos-em-geral": "img/ai/camera-inspection-square.webp",
    "hidrojateamento-alta-pressao": "img/ai/hidrojateamento-square.webp",
}

CITY_GALLERY = [
    "img/ai/hero-24h.webp",
    "img/ai/residencial.webp",
    "img/ai/comercial.webp",
    "img/ai/pia.webp",
    "img/ai/vaso.webp",
    "img/ai/ralo.webp",
    "img/ai/esgoto.webp",
    "img/ai/caixa-gordura.webp",
    "img/ai/hidrojateamento.webp",
    "img/ai/equipe-24h.webp",
    "img/ai/sunset-arrival.webp",
    "img/ai/bathroom-homeowner.webp",
    "img/ai/camera-inspection.webp",
    "img/ai/outdoor-drain-service.webp",
    "img/ai/commercial-restroom.webp",
    "img/ai/family-kitchen-service.webp",
]
HOME_GALLERY = [
    "img/ai/hero-24h.webp",
    "img/ai/pia.webp",
    "img/ai/vaso.webp",
    "img/ai/esgoto.webp",
    "img/ai/hidrojateamento.webp",
    "img/ai/sunset-arrival.webp",
    "img/ai/bathroom-homeowner.webp",
    "img/ai/camera-inspection.webp",
    "img/ai/outdoor-drain-service.webp",
    "img/ai/commercial-restroom.webp",
    "img/ai/family-kitchen-service.webp",
    "img/ai/pipe-cutaway.webp",
]
CITY_IMAGE_MAP = {c["slug"]: CITY_GALLERY[i % len(CITY_GALLERY)] for i, c in enumerate(CITIES)}
PAGE_VISUALS = {
    "hero": "img/ai/hero-24h.webp",
    "services": "img/ai/commercial-restroom.webp",
    "contact": "img/ai/sunset-arrival.webp",
    "why": "img/ai/pipe-cutaway.webp",
    "cities": "img/ai/outdoor-drain-service.webp",
}

SERVICE_DETAILS = {
    "desentupidora-de-pias": {
        "lead": "Pia com água parada, escoamento lento ou retorno? Atuamos na identificação e remoção da obstrução com técnica adequada ao tipo de tubulação.",
        "bullets": ["Atendimento residencial, comercial e condominial", "Remoção de gordura e resíduos acumulados", "Orientação para reduzir novos entupimentos", "Atendimento 24 horas para urgências"],
    },
    "desentupidora-de-vasos": {
        "lead": "Vaso sanitário entupido exige cuidado para não danificar a louça, a vedação ou a tubulação. Nossa equipe utiliza equipamentos apropriados para cada situação.",
        "bullets": ["Diagnóstico antes do procedimento", "Técnicas não destrutivas sempre que possível", "Atendimento em casas, empresas e condomínios", "Agilidade para situações emergenciais"],
    },
    "desentupidora-de-ralos": {
        "lead": "Ralos com refluxo, mau cheiro ou drenagem lenta podem indicar acúmulo de cabelos, sabão, areia, gordura ou obstruções na linha.",
        "bullets": ["Ralos de banheiro, quintal, cozinha e áreas técnicas", "Limpeza e desobstrução da linha", "Identificação de sinais de obstruções recorrentes", "Atendimento rápido e organizado"],
    },
    "desentupidora-de-esgoto": {
        "lead": "Problemas na rede de esgoto podem causar refluxo, mau cheiro e transbordamentos. Trabalhamos com equipamentos profissionais para localizar e remover bloqueios.",
        "bullets": ["Redes residenciais, comerciais e condominiais", "Equipamentos mecânicos e técnicas de alta pressão", "Avaliação do ponto de obstrução", "Atendimento emergencial 24h"],
    },
    "desentupidora-de-caixa-de-gordura": {
        "lead": "A caixa de gordura precisa de limpeza periódica para evitar acúmulo, odores e retorno de água. Fazemos limpeza e desobstrução de forma técnica.",
        "bullets": ["Retirada de resíduos acumulados", "Desobstrução de entrada e saída", "Atendimento em cozinhas residenciais e comerciais", "Orientação preventiva"],
    },
    "desentupidora-de-aguas-pluviais": {
        "lead": "Calhas, condutores e tubulações pluviais obstruídos podem provocar alagamentos e infiltrações. Realizamos limpeza e desobstrução de pontos de drenagem.",
        "bullets": ["Tubulações pluviais e condutores", "Remoção de folhas, areia e sedimentos", "Atendimento em residências, galpões e condomínios", "Avaliação de pontos críticos de escoamento"],
    },
    "desentupidora-de-canos-em-geral": {
        "lead": "Canos entupidos podem ter causas diferentes. Por isso, avaliamos o cenário antes de definir o procedimento mais eficiente e seguro.",
        "bullets": ["Tubulações de diferentes diâmetros", "Soluções para redes internas e externas", "Equipamentos adequados ao tipo de obstrução", "Serviço limpo e organizado"],
    },
    "hidrojateamento-alta-pressao": {
        "lead": "O hidrojateamento utiliza água em alta pressão para remover incrustações, gordura e resíduos aderidos às paredes internas das tubulações.",
        "bullets": ["Limpeza profunda de tubulações", "Indicado para redes com gordura e sedimentos", "Aplicação técnica conforme diâmetro e condição da linha", "Solução para manutenção preventiva e corretiva"],
    },
}

@app.context_processor
def inject_globals():
    return dict(
        site_name=SITE_NAME,
        domain=DOMAIN,
        phone=PHONE_DISPLAY,
        whatsapp_number=WHATSAPP_NUMBER,
        email=EMAIL,
        services=SERVICES,
        cities=CITIES,
        service_images=SERVICE_IMAGES,
        service_card_images=SERVICE_CARD_IMAGES,
        city_images=CITY_IMAGE_MAP,
        home_gallery=HOME_GALLERY,
        page_visuals=PAGE_VISUALS,
    )

@app.route("/")
def home():
    return render_template("home.html", title="Desentupidora 24 Horas no Interior de São Paulo")

@app.route("/desentupimento/")
def services_index():
    return render_template("services.html", title="Serviços de Desentupimento")

@app.route("/servicos/<slug>/")
def service_page(slug):
    service = SERVICE_MAP.get(slug)
    if not service:
        return render_template("404.html", title="Página não encontrada"), 404
    detail = SERVICE_DETAILS[slug]
    return render_template("service_detail.html", service=service, detail=detail, title=service["name"])

@app.route("/<slug>/")
def legacy_or_city(slug):
    if slug in CITY_MAP:
        city = CITY_MAP[slug]
        return render_template("city_detail.html", city=city, title=f"{city['name']} 24 Horas")
    if slug in SERVICE_MAP:
        return redirect(url_for("service_page", slug=slug), code=301)
    if slug == "regioes":
        return redirect(url_for("cities_index"), code=301)
    if slug == "fale-conosco":
        return redirect(url_for("contact"), code=301)
    return render_template("404.html", title="Página não encontrada"), 404

@app.route("/cidades/")
def cities_index():
    return render_template("cities.html", title="Cidades Atendidas")

@app.route("/blog/")
def blog():
    posts = [
        {"title": "5 sinais de que o esgoto está começando a entupir", "excerpt": "Aprenda a reconhecer os sinais antes que o problema vire uma emergência.", "icon": "fa-triangle-exclamation"},
        {"title": "Como evitar entupimento de pia na cozinha", "excerpt": "Hábitos simples ajudam a reduzir o acúmulo de gordura e resíduos na tubulação.", "icon": "fa-kitchen-set"},
        {"title": "Quando o hidrojateamento é indicado?", "excerpt": "Entenda em quais situações a limpeza com alta pressão pode ser a melhor alternativa.", "icon": "fa-water"},
    ]
    return render_template("blog.html", posts=posts, title="Dicas e Informações")

@app.route("/fale-conosco/")
def contact():
    return render_template("contact.html", title="Fale Conosco")

@app.route("/politica-de-privacidade/")
def privacy():
    return render_template("privacy.html", title="Política de Privacidade")

@app.route("/orcamento", methods=["POST"])
def quote():
    name = request.form.get("nome", "").strip()
    phone = request.form.get("telefone", "").strip()
    city = request.form.get("cidade", "").strip()
    service = request.form.get("servico", "").strip()
    message = request.form.get("mensagem", "").strip()
    text = (
        f"Olá, quero solicitar um orçamento de desentupimento.\n"
        f"Nome: {name or '-'}\nTelefone: {phone or '-'}\nCidade/Bairro: {city or '-'}\n"
        f"Serviço: {service or '-'}\nDetalhes: {message or '-'}"
    )
    return redirect(f"https://wa.me/{WHATSAPP_NUMBER}?text={quote(text)}")

@app.route("/sitemap.xml")
def sitemap():
    base = f"https://{DOMAIN}"
    urls = [
        "/", "/desentupimento/", "/cidades/", "/blog/", "/fale-conosco/", "/politica-de-privacidade/"
    ]
    urls += [f"/{c['slug']}/" for c in CITIES]
    urls += [f"/servicos/{s['slug']}/" for s in SERVICES]
    xml = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    xml.extend([f"<url><loc>{base}{u}</loc></url>" for u in urls])
    xml.append("</urlset>")
    return Response("\n".join(xml), mimetype="application/xml")

@app.route("/robots.txt")
def robots():
    body = f"User-agent: *\nAllow: /\nSitemap: https://{DOMAIN}/sitemap.xml\n"
    return Response(body, mimetype="text/plain")

@app.errorhandler(404)
def not_found(e):
    return render_template("404.html", title="Página não encontrada"), 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 5000)), debug=True)
