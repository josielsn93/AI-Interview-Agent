#!/usr/bin/env python3
"""
Teste Palabra AI com Arquivos de Áudio
Permite testar tradução sem precisar de microfone/alto-falante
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
    print("❌ Configure PALABRA_CLIENT_ID e PALABRA_CLIENT_SECRET no .env")
    sys.exit(1)

from palabra_ai import (
    PalabraAI, Config, SourceLang, TargetLang, EN, PT_BR,
    FileReader, FileWriter
)

def main():
    print("🎤 Teste de Tradução com Arquivos de Áudio")
    print("   Traduz PT-BR → EN usando arquivos\n")
    
    # Caminhos dos arquivos
    input_audio = "test_audio_pt.wav"  # Arquivo de entrada (português)
    output_audio = "translated_audio_en.wav"  # Arquivo de saída (inglês)
    
    # Verificar se o arquivo de entrada existe
    if not Path(input_audio).exists():
        print(f"❌ Arquivo de entrada não encontrado: {input_audio}")
        print("\n💡 Para usar este teste:")
        print(f"   1. Coloque um arquivo de áudio em português chamado '{input_audio}'")
        print("      na mesma pasta deste script")
        print("   2. Formatos suportados: WAV, MP3, M4A, etc.")
        print("   3. Execute novamente este script")
        print("\n   Exemplo de criação de arquivo de teste:")
        print("   - Grave um áudio em português")
        print("   - Salve como 'test_audio_pt.wav' na pasta src/")
        print()
        return
    
    print(f"📁 Arquivo de entrada: {input_audio}")
    print(f"📁 Arquivo de saída: {output_audio}")
    print()
    
    try:
        print("1️⃣  Inicializando Palabra AI...")
        palabra = PalabraAI()
        
        print("2️⃣  Configurando leitor e escritor de arquivos...")
        reader = FileReader(input_audio)
        writer = FileWriter(output_audio)
        
        print("3️⃣  Configurando tradução PT-BR → EN...")
        cfg = Config(
            SourceLang(PT_BR, reader),
            [TargetLang(EN, writer)]
        )
        
        print("\n🚀 Processando tradução...")
        print("   Isso pode levar alguns segundos dependendo do tamanho do arquivo...")
        print()
        
        palabra.run(cfg)
        
        print(f"\n✅ Tradução concluída com sucesso!")
        print(f"   📁 Arquivo traduzido salvo em: {output_audio}")
        print(f"   🎵 Você pode reproduzir o arquivo para ouvir a tradução em inglês")
        print()
        
    except FileNotFoundError:
        print(f"❌ Arquivo não encontrado: {input_audio}")
        print("   Certifique-se de que o arquivo existe na pasta src/")
    except Exception as e:
        print(f"❌ Erro durante a tradução: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()

