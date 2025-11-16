"""
Aplicação Flask para site de clínica de estética
Desenvolvido por K4du Dev
"""

from flask import Flask, render_template

app = Flask(__name__)

# Configurações da clínica
CLINIC = {
    "nome": "MF.Esteticista",
    "nome_img": "images/logo_estetica.jpg",
    "slogan": "Beleza, bem-estar e confiança.",
    "whatsapp": "+55 21 973497153",
    "whatsapp_msg": "Olá! Quero agendar um atendimento.",
    "endereco": "Estrada General Mena Barreto, Novo Horizonte-RJ",
    "email": "michelleferreiradesigner@gmail.com",
    "instagram": "https://www.instagram.com/michellef.r_tecestetica/",
    "horario": "Seg a Sex: 8h às 17h · Sáb: 8h às 14h"
}

# Serviços oferecidos
SERVICOS = [
    {
        "titulo": "Limpeza de Pele",
        "desc": "Protocolo completo para revitalização e viço.",
        "preco": "a partir de R$ 120"
    },
    {
        "titulo": "Peeling Químico",
        "desc": "Renovação celular e uniformização da pele.",
        "preco": "a partir de R$ 180"
    },
    {
        "titulo": "Microagulhamento",
        "desc": "Estímulo de colágeno para textura e firmeza.",
        "preco": "a partir de R$ 250"
    },
    {
        "titulo": "Botox®",
        "desc": "Suavização de linhas de expressão com naturalidade.",
        "preco": "sob consulta"
    },
    {
        "titulo": "Preenchimento",
        "desc": "Harmonização com ácido hialurônico.",
        "preco": "sob consulta"
    },
    {
        "titulo": "Depilação",
        "desc": "Tecnologia para resultados duradouros.",
        "preco": "planos mensais"
    },
]

# Galeria de imagens
GALERIA = [
    {"src": "sala.jpg", "alt": "Ambiente clean de clínica"},
    {"src": "tratamento.jpg", "alt": "Tratamento facial relaxante"},
    {"src": "pele.jpg", "alt": "Cuidados com a pele"},
    {"src": "produtos.jpg", "alt": "Produtos profissionais"},
    {"src": "procedimentos.jpg", "alt": "Sala de procedimentos"},
    {"src": "pedras.jpg", "alt": "Relax e bem-estar"},
]

# Depoimentos de clientes
DEPOIMENTOS = [
    {
        "nome": "Mariana S.",
        "texto": "Ambiente acolhedor e equipe super atenciosa. Minha pele mudou muito!"
    },
    {
        "nome": "Bianca A.",
        "texto": "Serviço impecável, resultados naturais. Recomendo demais!"
    },
    {
        "nome": "Juliana R.",
        "texto": "Agendamento rápido e profissionais experientes. Amei a experiência!"
    },
]

# Rotas
@app.route("/")
def index():
    """Página principal"""
    return render_template("index.html",
                           clinic=CLINIC,
                           servicos=SERVICOS,
                           galeria=GALERIA,
                           depoimentos=DEPOIMENTOS)

@app.route("/obrigado")
def obrigado():
    """Página de agradecimento"""
    return render_template("obrigado.html", clinic=CLINIC)

@app.route("/erro")
def erro():
    """Página de erro"""
    return render_template("erro.html", clinic=CLINIC)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)