# 🐳 Guia de Uso com Docker

## Por que usar Docker?

✅ **uvloop funciona perfeitamente** - Docker roda Linux, então todas as dependências funcionam  
✅ **Ambiente isolado** - Não polui seu sistema Windows  
✅ **Fácil de configurar** - Uma linha de comando e está pronto  
✅ **Reproduzível** - Mesmo ambiente em qualquer máquina  

## 📋 Pré-requisitos

- Docker Desktop instalado e rodando
- Arquivo `.env` configurado (veja `.env.example`)

## 🚀 Como Usar

### 1. Configurar variáveis de ambiente

Copie o arquivo de exemplo e preencha com suas chaves:

```bash
cp .env.example .env
```

Edite o `.env` com suas chaves de API:
- `PALABRA_API_KEY`
- `OPENAI_API_KEY` (ou configure Ollama)
- `ELEVENLABS_API_KEY`

### 2. Build da imagem Docker

```bash
docker-compose build
```

Ou usando Docker diretamente:

```bash
docker build -t ai-interview-agent .
```

### 3. Executar o container

```bash
docker-compose up
```

Ou em modo detached (background):

```bash
docker-compose up -d
```

### 4. Ver logs

```bash
docker-compose logs -f
```

### 5. Parar o container

```bash
docker-compose down
```

## 🎤 Configuração de Áudio no Windows

Para usar microfone e alto-falante do Windows dentro do Docker, você tem algumas opções:

### Opção 1: Usar PulseAudio (Recomendado)

1. Instale PulseAudio no Windows ou use WSL
2. Configure o Docker para usar o servidor PulseAudio do host

### Opção 2: Usar API de áudio via rede

Configure o Palabra AI para usar streaming de áudio via rede em vez de dispositivos locais.

### Opção 3: Usar WSL2 + Docker

Se você tem WSL2, pode rodar o Docker dentro do WSL2 que tem melhor suporte a áudio.

## 🔧 Comandos Úteis

### Rebuild após mudanças no código

```bash
docker-compose up --build
```

### Executar comandos dentro do container

```bash
docker-compose exec ai-interview-agent bash
```

### Ver status dos containers

```bash
docker-compose ps
```

### Limpar tudo (containers, volumes, imagens)

```bash
docker-compose down -v --rmi all
```

## 📁 Estrutura de Arquivos

```
/ai_interview_agent
 ├── Dockerfile              # Configuração da imagem
 ├── docker-compose.yml      # Orquestração dos serviços
 ├── requirements-docker.txt # Dependências (com uvloop)
 ├── .dockerignore          # Arquivos ignorados no build
 ├── .env                   # Variáveis de ambiente (não commitado)
 └── src/                   # Código fonte
```

## 🐛 Troubleshooting

### Erro: "Cannot connect to Docker daemon"

Certifique-se de que o Docker Desktop está rodando.

### Erro: "Port already in use"

Altere a porta no `docker-compose.yml` ou `.env`.

### Áudio não funciona

No Windows, o acesso direto a dispositivos de áudio do Docker é limitado. Considere usar streaming de áudio ou WSL2.

### Container para de funcionar

Verifique os logs:
```bash
docker-compose logs ai-interview-agent
```

## 🎯 Próximos Passos

1. Crie a estrutura de pastas `src/` com os arquivos do projeto
2. Configure o `.env` com suas chaves de API
3. Execute `docker-compose up` e comece a desenvolver!

