# 🌸 Clínica de Estética - Site em Flask

Este é um site institucional simples para uma **clínica de estética**, desenvolvido em **Python (Flask)** com **HTML, CSS e Bootstrap**.  
O projeto pode ser facilmente adaptado para qualquer clínica ou consultório de beleza.

---

## 🚀 Funcionalidades

- Página inicial com:
  - Hero/banner principal
  - Seção de **serviços**
  - **Galeria de fotos**
  - **Depoimentos de clientes**
  - Botão de contato via **WhatsApp**
- Página de **Obrigado** (após formulários ou agendamentos).
- Página de **Erro 404** personalizada.
- Estrutura modular (templates e arquivos estáticos separados).
- Fácil de personalizar (cores, imagens, textos e ícones).

---

## 📂 Estrutura do Projeto

```
clinica_estetica_site/
│── app.py                # Código principal Flask
│── requirements.txt      # Dependências do projeto
│── README.md             # Documentação
│
├── templates/            # Páginas HTML
│   │── base.html
│   │── index.html
│   │── obrigado.html
│   └── erro.html
│
├── static/
│   ├── style.css         # Estilos personalizados
│   └── images/           # Imagens da galeria e logo
```

---

## ⚙️ Instalação e Execução

1. Clone ou baixe este repositório.
2. Crie um ambiente virtual (opcional, mas recomendado):
   ```bash
   python -m venv venv
   source venv/bin/activate   # Linux/Mac
   venv\Scripts\activate      # Windows
   ```
3. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```
4. Execute o servidor Flask:
   ```bash
   python app.py
   ```
5. Abra no navegador:
   ```
   http://localhost:5000
   ```

---

## 🎨 Personalização

- **Nome da clínica e serviços** → editar em `app.py`.
- **Cores e estilos** → alterar em `static/style.css`.
- **Imagens** → trocar em `static/images/`.
- **Links do WhatsApp ou redes sociais** → ajustar no `index.html`.

---

## 📌 Tecnologias Usadas

- Python 3.x
- Flask
- HTML5
- CSS3
- Bootstrap 5

---

## 📄 Licença

Este projeto é livre para uso pessoal e educacional.  
Sinta-se à vontade para modificar conforme suas necessidades. ✨
