# Problema com Entupimento

Site Flask para `problemacomentupimento.com.br`.

## Rodar localmente

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Abra `http://127.0.0.1:5000`.

## Configurações opcionais

Variáveis de ambiente:

- `PHONE_DISPLAY` — telefone exibido no site.
- `WHATSAPP_NUMBER` — número do WhatsApp somente com dígitos e DDI (padrão: `5519995782860`).
- `CONTACT_EMAIL` — e-mail de contato.
- `PORT` — porta da aplicação.

O formulário de orçamento redireciona a solicitação preenchida para o WhatsApp.
