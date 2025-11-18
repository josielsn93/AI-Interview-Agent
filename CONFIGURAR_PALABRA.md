# 🎤 Configurar Palabra AI para Tradução em Tempo Real

## 📋 Passo 1: Obter Credenciais da API

1. Acesse: https://palabra.ai
2. Crie uma conta ou faça login
3. Obtenha suas credenciais:
   - `PALABRA_CLIENT_ID`
   - `PALABRA_CLIENT_SECRET`

## 📝 Passo 2: Configurar Variáveis de Ambiente

### Opção A: Arquivo .env (Recomendado)

Crie um arquivo `.env` na raiz do projeto:

```bash
PALABRA_CLIENT_ID=seu_client_id_aqui
PALABRA_CLIENT_SECRET=seu_client_secret_aqui
```

### Opção B: Variáveis de Ambiente do Sistema

**Windows (PowerShell):**
```powershell
$env:PALABRA_CLIENT_ID="seu_client_id"
$env:PALABRA_CLIENT_SECRET="seu_client_secret"
```

**Linux/Mac:**
```bash
export PALABRA_CLIENT_ID=seu_client_id
export PALABRA_CLIENT_SECRET=seu_client_secret
```

## 🐳 Passo 3: Configurar no Container Docker

### Se usar arquivo .env:

1. Certifique-se de que o `.env` está na raiz do projeto
2. O Dockerfile já copia arquivos `.env*` automaticamente

### Se usar variáveis de ambiente:

Adicione ao `docker-compose.yml`:
```yaml
environment:
  - PALABRA_CLIENT_ID=${PALABRA_CLIENT_ID}
  - PALABRA_CLIENT_SECRET=${PALABRA_CLIENT_SECRET}
```

## 🚀 Passo 4: Executar o Teste

### Dentro do Container:

```bash
# Entrar no container
docker exec -it ai-interview-agent bash

# Executar o teste
python src/test_palabra_translation.py
```

### Ou diretamente:

```bash
docker exec -it ai-interview-agent python src/test_palabra_translation.py
```

## 🎯 O que o Script Faz:

1. ✅ Verifica se as credenciais estão configuradas
2. ✅ Importa o SDK palabra_ai
3. ✅ Permite selecionar microfone e alto-falante
4. ✅ Configura tradução: **Inglês (EN) → Português Brasileiro (PT-BR)**
5. ✅ Inicia tradução em tempo real

## ⚠️ Notas Importantes:

- **Áudio no Docker:** O acesso a dispositivos de áudio do Windows no Docker é limitado
- **Alternativas:**
  - Use WSL2 + Docker (melhor suporte a áudio)
  - Configure PulseAudio
  - Teste diretamente no Windows (sem Docker)

## 🔧 Troubleshooting

### Erro: "Variáveis de ambiente não configuradas"
- Verifique se o `.env` existe e tem as credenciais corretas
- Ou configure as variáveis de ambiente manualmente

### Erro: "No audio devices found"
- O Docker pode não ter acesso aos dispositivos de áudio do Windows
- Tente rodar diretamente no Windows ou use WSL2

### Erro: "Authentication failed"
- Verifique se as credenciais estão corretas
- Confirme que a conta Palabra AI está ativa

