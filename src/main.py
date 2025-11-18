#!/usr/bin/env python3
"""
AI Interview Agent - Main Entry Point
Sistema de entrevista com IA que traduz, processa e responde em tempo real
"""

import asyncio
import sys
from pathlib import Path

# Tentar usar uvloop se disponível (funciona no Linux/Docker)
try:
    import uvloop
    asyncio.set_event_loop_policy(uvloop.EventLoopPolicy())
    print("✅ uvloop ativado (melhor performance)")
except ImportError:
    print("ℹ️  uvloop não disponível, usando asyncio padrão")

from loguru import logger

# Configurar logger
logger.add(
    "logs/ai_interview_agent.log",
    rotation="10 MB",
    retention="7 days",
    level="INFO"
)

async def main():
    """Função principal do agente"""
    logger.info("🚀 Iniciando AI Interview Agent...")
    logger.info("📦 Verificando dependências...")
    
    # Verificar se palabra-ai está instalado
    try:
        import palabra_ai
        logger.info("✅ palabra-ai instalado e disponível")
    except ImportError:
        try:
            # Tentar nome alternativo
            import palabra
            logger.info("✅ palabra-ai instalado e disponível (como 'palabra')")
        except ImportError:
            logger.error("❌ palabra-ai não encontrado! Instale com: pip install palabra-ai")
            sys.exit(1)
    
    # Verificar outras dependências
    try:
        import openai
        logger.info("✅ openai instalado")
    except ImportError:
        logger.warning("⚠️  openai não encontrado (opcional)")
    
    try:
        import elevenlabs
        logger.info("✅ elevenlabs instalado")
    except ImportError:
        logger.warning("⚠️  elevenlabs não encontrado (opcional)")
    
    logger.info("🎯 Sistema pronto! Implemente os módulos:")
    logger.info("   - palabra_bridge.py (captura e tradução de áudio)")
    logger.info("   - mcp_server.py (middleware cognitivo)")
    logger.info("   - llm.py (integração com LLM)")
    logger.info("   - tts_elevenlabs.py (text-to-speech)")
    
    # TODO: Implementar o fluxo completo
    # 1. Inicializar Palabra AI
    # 2. Configurar MCP Server
    # 3. Conectar LLM
    # 4. Configurar ElevenLabs TTS
    # 5. Iniciar loop de processamento
    
    logger.info("⏳ Aguardando implementação dos módulos...")
    logger.info("💤 Mantendo container ativo (pressione Ctrl+C para sair)...")
    
    # Manter o processo rodando até receber sinal de interrupção
    try:
        # Criar um evento que nunca será setado, mantendo o loop vivo
        keep_alive = asyncio.Event()
        await keep_alive.wait()  # Espera indefinidamente
    except asyncio.CancelledError:
        logger.info("👋 Recebido sinal de cancelamento, encerrando...")
        raise

if __name__ == "__main__":
    # Criar diretório de logs se não existir
    Path("logs").mkdir(exist_ok=True)
    
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("👋 Encerrando AI Interview Agent...")
    except Exception as e:
        logger.exception(f"❌ Erro fatal: {e}")
        sys.exit(1)

