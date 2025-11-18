# 🧪 Guia de Testes - Palabra AI

## 📋 Scripts Disponíveis

Agora você tem 3 scripts de teste diferentes:

### 1. `test_palabra_api.py` - Teste Básico (Sem Áudio) ✅

**O que faz:**
- Verifica se a API está funcionando
- Testa inicialização do PalabraAI
- Lista dispositivos disponíveis (sem usar)
- **NÃO precisa de microfone/alto-falante**

**Como usar:**
```bash
# No Docker
docker exec ai-interview-agent python src/test_palabra_api.py

# Ou no Windows
python src/test_palabra_api.py
```

**Quando usar:**
- ✅ Primeiro teste para verificar se tudo está configurado
- ✅ Verificar se as credenciais estão corretas
- ✅ Ver quantos dispositivos de áudio estão disponíveis

---

### 2. `test_palabra_file.py` - Teste com Arquivos de Áudio 📁

**O que faz:**
- Traduz áudio de um arquivo (PT-BR → EN)
- **NÃO precisa de microfone/alto-falante**
- Usa `FileReader` e `FileWriter`

**Como usar:**
```bash
# 1. Coloque um arquivo de áudio em português na pasta src/
#    Nome: test_audio_pt.wav (ou .mp3, .m4a, etc.)

# 2. Execute
docker exec ai-interview-agent python src/test_palabra_file.py

# 3. O arquivo traduzido será salvo como: translated_audio_en.wav
```

**Quando usar:**
- ✅ Testar tradução sem precisar de microfone
- ✅ Testar no Docker (que não tem acesso a dispositivos)
- ✅ Validar que a tradução funciona corretamente

---

### 3. `test_palabra_translation.py` - Tradução em Tempo Real 🎤

**O que faz:**
- Tradução em tempo real do microfone (PT-BR → EN)
- Lista dispositivos disponíveis antes de pedir seleção
- **PRECISA de microfone e alto-falante**

**Como usar:**
```bash
# No Docker (pode não funcionar por falta de acesso a dispositivos)
docker exec -it ai-interview-agent python src/test_palabra_translation.py

# No Windows diretamente (recomendado)
python src/test_palabra_translation.py
```

**Quando usar:**
- ✅ Quando tiver acesso a dispositivos de áudio
- ✅ Para testar tradução em tempo real
- ✅ Para uso final do sistema

---

## 🎯 Ordem Recomendada de Testes

### Passo 1: Teste Básico da API
```bash
docker exec ai-interview-agent python src/test_palabra_api.py
```
**Objetivo:** Verificar se tudo está configurado corretamente

### Passo 2: Teste com Arquivo (se Passo 1 funcionou)
```bash
# Coloque um arquivo test_audio_pt.wav na pasta src/
docker exec ai-interview-agent python src/test_palabra_file.py
```
**Objetivo:** Validar que a tradução funciona

### Passo 3: Teste em Tempo Real (quando tiver dispositivos)
```bash
# No Windows diretamente
python src/test_palabra_translation.py
```
**Objetivo:** Testar tradução em tempo real

---

## ✨ Melhorias Implementadas

### 1. Listagem Melhorada de Dispositivos
- Usa `get_input_devices()` e `get_output_devices()` do DeviceManager
- Fallback para `sounddevice` se necessário
- Mostra dispositivos antes de pedir seleção

### 2. Tratamento de Erros Melhorado
- Detecta quando não há dispositivos disponíveis
- Oferece alternativas (teste com arquivos)
- Mensagens de erro mais claras

### 3. Opção de Teste sem Áudio
- Script de teste básico (só API)
- Script de teste com arquivos
- Permite desenvolvimento sem microfone

### 4. Baseado na Documentação Oficial
- Usa métodos documentados no GitHub
- Segue padrões do SDK oficial
- Compatível com versão mais recente

---

## 🚀 Próximos Passos

1. **Teste a API primeiro:**
   ```bash
   docker exec ai-interview-agent python src/test_palabra_api.py
   ```

2. **Se funcionar, teste com arquivo:**
   - Grave um áudio em português
   - Salve como `src/test_audio_pt.wav`
   - Execute: `docker exec ai-interview-agent python src/test_palabra_file.py`

3. **Depois integre ao sistema principal:**
   - Use o código testado no `main.py`
   - Conecte com MCP Server
   - Adicione LLM e TTS

---

## 📝 Notas Importantes

- ✅ Todos os scripts carregam `.env` automaticamente
- ✅ Todos verificam credenciais antes de executar
- ✅ Mensagens de erro são claras e oferecem soluções
- ✅ Funcionam no Docker e no Windows

