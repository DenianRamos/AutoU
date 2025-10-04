FROM python:3.11-slim

LABEL maintainer="AutoU Email Classifier - Teste"
LABEL version="1.0.0"
LABEL description="Sistema de classificação inteligente de emails usando IA"

WORKDIR /app

RUN apt-get update && apt-get install -y curl && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .
COPY backend/ backend/
COPY frontend/ frontend/

RUN useradd --create-home --shell /bin/bash app && chown -R app:app /app
USER app

EXPOSE 8000

# Health check - verifica se a aplicação está respondendo :D
HEALTHCHECK --interval=30s --timeout=30s --start-period=5s --retries=3 \
  CMD curl -f http://localhost:8000/api/health || exit 1

CMD ["python", "app.py"]