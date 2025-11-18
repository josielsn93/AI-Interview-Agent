#!/usr/bin/env python3
"""
Versão simplificada - tenta usar dispositivos padrão automaticamente
"""

import os
import sys
from pathlib import Path

# Carregar .env
try:
    from dotenv import load_dotenv
    env_path = Path(__file__).parent.parent / ".env"
    if env_path.exists():
        load_dotenv(env_path)
except ImportError:
    pass

PALABRA_CLIENT_ID = os.getenv("PALABRA_CLIENT_ID")
PALABRA_CLIENT_SECRET = os.getenv("PALABRA_CLIENT_SECRET")

if not PALABRA_CLIENT_ID or not PALABRA_CLIENT_SECRET:
    print("❌ Configure PALABRA_CLIENT_ID e PALABRA_CLIENT_SECRET no .env")
    sys.exit(1)

from palabra_ai import PalabraAI, Config, SourceLang, TargetLang, EN, PT_BR, DeviceManager
import sounddevice as sd

print("🎤 Configurando tradução PT-BR -> EN...\n")

try:
    palabra = PalabraAI()
    dm = DeviceManager()
    
    # Tentar usar dispositivos padrão
    print("Tentando usar dispositivos padrão do sistema...")
    
    # Criar dispositivos usando sounddevice diretamente
    try:
        default_input = sd.default.device[0]
        default_output = sd.default.device[1]
        print(f"   Input device: {default_input}")
        print(f"   Output device: {default_output}")
        
        # Tentar criar configuração direta
        from palabra_ai.audio import DeviceReader, DeviceWriter
        
        reader = DeviceReader(default_input)
        writer = DeviceWriter(default_output)
        
        cfg = Config(
            SourceLang(PT_BR, reader),
            [TargetLang(EN, writer)]
        )
        
        print("\n🚀 Iniciando tradução...")
        print("   Fale em português e ouça em inglês!")
        print("   Ctrl+C para parar\n")
        
        palabra.run(cfg)
        
    except Exception as e:
        print(f"❌ Erro ao configurar dispositivos: {e}")
        print("\n💡 Tente:")
        print("   1. Pressionar Enter no prompt (usa padrão)")
        print("   2. Digitar 'default'")
        print("   3. Digitar '0' (primeiro dispositivo)")
        import traceback
        traceback.print_exc()
        
except KeyboardInterrupt:
    print("\n👋 Interrompido")
except Exception as e:
    print(f"\n❌ Erro: {e}")
    import traceback
    traceback.print_exc()

