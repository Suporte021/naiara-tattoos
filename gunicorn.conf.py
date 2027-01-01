import os

# Render envia o tráfego para 0.0.0.0:$PORT. Sem isso o serviço pode dar 503.
bind = "0.0.0.0:" + os.environ.get("PORT", "10000")
workers = 1
threads = 2
timeout = 30
