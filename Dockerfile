# Dockerfile para AI Interview Agent
# Usa Python 3.11 com suporte completo ao uvloop (Linux)

FROM python:3.11-slim

# Instalar dependências do sistema para áudio e processamento
RUN apt-get update && apt-get install -y \
    build-essential \
    libasound2-dev \
    portaudio19-dev \
    libavcodec-dev \
    libavformat-dev \
    libavutil-dev \
    libswresample-dev \
    libavfilter-dev \
    ffmpeg \
    && rm -rf /var/lib/apt/lists/*

# Definir diretório de trabalho
WORKDIR /app

# Copiar requirements primeiro (para cache do Docker)
# Usar requirements-docker.txt que inclui uvloop (funciona no Linux)
COPY requirements-docker.txt requirements.txt

# Instalar dependências Python (incluindo uvloop que funciona no Linux)
RUN pip install --no-cache-dir -r requirements.txt

# Copiar código fonte
COPY src/ ./src/

# Copiar arquivo .env se existir
COPY .env* ./

# Expor porta para MCP Server (se necessário)
EXPOSE 5050

# Comando padrão
CMD ["python", "src/main.py"]

