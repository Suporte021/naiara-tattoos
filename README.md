# Naiara Tattoo

Site do estúdio com agendamento e painel administrativo.

## Variáveis de ambiente

No Render (Environment) e no computador, defina:

- `SECRET_KEY` — chave longa e aleatória para as sessões
- `ADMIN_PASSWORD` — senha do painel `/login`
- `DATABASE_URL` — URL do Postgres (recomendado no Render). Sem ela, o site usa SQLite local.

Não coloque senha nem chave secreta no código.

## Comandos no Render

- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `gunicorn --bind 0.0.0.0:$PORT --workers 1 --threads 2 --timeout 30 app:app`

O arquivo `gunicorn.conf.py` também faz o Gunicorn escutar em `0.0.0.0:$PORT`, mesmo se o Start Command continuar `gunicorn app:app`.

## Rodar no computador

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export SECRET_KEY="uma-chave-local"
export ADMIN_PASSWORD="uma-senha-local"
python app.py
```

Abra `http://127.0.0.1:5000`. O painel fica em `/login`.
