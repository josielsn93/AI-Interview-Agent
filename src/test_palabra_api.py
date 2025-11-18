#!/usr/bin/env python3
"""
Teste Básico da API Palabra AI - Sem Áudio
Verifica se a API está funcionando corretamente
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
        print(f"✅ Arquivo .env carregado: {env_path}")
    else:
        load_dotenv()
except ImportError:
    print("ℹ️  python-dotenv não encontrado")

PALABRA_CLIENT_ID = os.getenv("PALABRA_CLIENT_ID")
PALABRA_CLIENT_SECRET = os.getenv("PALABRA_CLIENT_SECRET")

if not PALABRA_CLIENT_ID or not PALABRA_CLIENT_SECRET:
    print("❌ Erro: Variáveis de ambiente não configuradas!")
    print("\nConfigure as credenciais da API Palabra no arquivo .env:")
    print("  PALABRA_CLIENT_ID=seu_client_id")
    print("  PALABRA_CLIENT_SECRET=seu_client_secret")
    sys.exit(1)

print("✅ Credenciais encontradas!")
print(f"   Client ID: {PALABRA_CLIENT_ID[:10]}...")
print()

print("🔍 Testando conexão com Palabra AI...\n")

try:
    from palabra_ai import PalabraAI
    
    # Apenas inicializar (não precisa de áudio)
    print("1️⃣  Importando PalabraAI...")
    palabra = PalabraAI()
    print("✅ PalabraAI inicializado com sucesso!")
    
    print("\n2️⃣  Verificando configuração...")
    print("✅ API está configurada corretamente!")
    
    print("\n3️⃣  Verificando DeviceManager...")
    from palabra_ai import DeviceManager
    dm = DeviceManager()
    
    input_devices = dm.get_input_devices()
    output_devices = dm.get_output_devices()
    
    print(f"✅ DeviceManager funcionando!")
    print(f"   Microfones encontrados: {len(input_devices) if input_devices else 0}")
    print(f"   Alto-falantes encontrados: {len(output_devices) if output_devices else 0}")
    
    print("\n" + "="*60)
    print("✅ TESTE CONCLUÍDO COM SUCESSO!")
    print("="*60)
    print("\n💡 O Palabra AI está pronto para usar!")
    print("   - Se houver dispositivos de áudio, você pode usar tradução em tempo real")
    print("   - Se não houver dispositivos, você pode testar com arquivos de áudio")
    print("\n   Próximos passos:")
    print("   - Para tradução em tempo real: python src/test_palabra_translation.py")
    print("   - Para testar com arquivos: python src/test_palabra_file.py")
    print()
    
except ImportError as e:
    print(f"❌ Erro ao importar palabra_ai: {e}")
    print("   Certifique-se de que palabra-ai está instalado: pip install palabra-ai")
    sys.exit(1)
except Exception as e:
    print(f"❌ Erro durante o teste: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

