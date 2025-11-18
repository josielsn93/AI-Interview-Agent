#!/usr/bin/env python3
"""
Teste de Tradução em Tempo Real - Palabra AI
Traduz áudio do microfone de Português Brasileiro (PT-BR) para Inglês (EN)
Versão melhorada baseada na documentação oficial do GitHub
"""

import os
import sys
from pathlib import Path

# Carregar variáveis de ambiente do arquivo .env se existir
try:
    from dotenv import load_dotenv
    env_path = Path(__file__).parent.parent / ".env"
    if env_path.exists():
        load_dotenv(env_path)
        print(f"✅ Arquivo .env carregado: {env_path}")
    else:
        load_dotenv()
except ImportError:
    print("ℹ️  python-dotenv não encontrado, usando apenas variáveis de ambiente do sistema")

# Verificar variáveis de ambiente
PALABRA_CLIENT_ID = os.getenv("PALABRA_CLIENT_ID")
PALABRA_CLIENT_SECRET = os.getenv("PALABRA_CLIENT_SECRET")

if not PALABRA_CLIENT_ID or not PALABRA_CLIENT_SECRET:
    print("❌ Erro: Variáveis de ambiente não configuradas!")
    print("\nConfigure as credenciais da API Palabra:")
    print("  export PALABRA_CLIENT_ID=your_client_id")
    print("  export PALABRA_CLIENT_SECRET=your_client_secret")
    print("\nOu crie um arquivo .env com:")
    print("  PALABRA_CLIENT_ID=your_client_id")
    print("  PALABRA_CLIENT_SECRET=your_client_secret")
    sys.exit(1)

print("✅ Credenciais encontradas!")
print(f"   Client ID: {PALABRA_CLIENT_ID[:10]}...")
print()

# Importar palabra_ai
try:
    from palabra_ai import (
        PalabraAI,
        Config,
        SourceLang,
        TargetLang,
        EN,
        PT_BR,
        DeviceManager
    )
    print("✅ palabra_ai importado com sucesso!")
except ImportError as e:
    print(f"❌ Erro ao importar palabra_ai: {e}")
    print("   Certifique-se de que palabra-ai está instalado: pip install palabra-ai")
    sys.exit(1)

def list_devices(dm):
    """Lista dispositivos de áudio disponíveis"""
    print("\n📋 Listando dispositivos de áudio disponíveis...\n")
    
    try:
        # Usar métodos do DeviceManager (baseado na documentação do GitHub)
        input_devices = dm.get_input_devices()
        output_devices = dm.get_output_devices()
        
        if input_devices and len(input_devices) > 0:
            print("🎤 MICROFONES DISPONÍVEIS (Input devices):")
            for i, device in enumerate(input_devices):
                print(f"   [{i}] {device}")
            print()
        else:
            print("⚠️  Nenhum microfone encontrado")
            print()
        
        if output_devices and len(output_devices) > 0:
            print("🔊 ALTO-FALANTES DISPONÍVEIS (Output devices):")
            for i, device in enumerate(output_devices):
                print(f"   [{i}] {device}")
            print()
        else:
            print("⚠️  Nenhum alto-falante encontrado")
            print()
        
        return input_devices, output_devices
        
    except Exception as e:
        print(f"⚠️  Erro ao listar dispositivos: {e}")
        print("   Tentando método alternativo...\n")
        
        # Fallback: usar sounddevice diretamente
        try:
            import sounddevice as sd
            all_devices = sd.query_devices()
            input_devices = [d for d in all_devices if d['max_input_channels'] > 0]
            output_devices = [d for d in all_devices if d['max_output_channels'] > 0]
            
            if input_devices:
                print("🎤 MICROFONES (via sounddevice):")
                for i, device in enumerate(input_devices):
                    default = " ⭐ (Padrão)" if i == sd.default.device[0] else ""
                    print(f"   [{i}] {device['name']}{default}")
                print()
            
            if output_devices:
                print("🔊 ALTO-FALANTES (via sounddevice):")
                for i, device in enumerate(output_devices):
                    default = " ⭐ (Padrão)" if i == sd.default.device[1] else ""
                    print(f"   [{i}] {device['name']}{default}")
                print()
            
            return input_devices, output_devices
        except Exception as e2:
            print(f"❌ Erro ao usar sounddevice: {e2}")
            return [], []

def test_with_files():
    """Oferece opção de testar com arquivos de áudio"""
    print("\n💡 OPÇÃO: Testar com arquivos de áudio (sem microfone)")
    print("   Isso permite testar a tradução mesmo sem dispositivos de áudio")
    print("\n   Para usar esta opção, você precisa:")
    print("   1. Um arquivo de áudio em português (ex: audio_pt.wav)")
    print("   2. O script criará um arquivo traduzido em inglês")
    print("\n   Execute: python src/test_palabra_file.py")
    print()

def main():
    """Função principal de tradução"""
    print("\n🎤 Configurando tradução em tempo real...")
    print("   Idioma origem: Português Brasileiro (PT-BR)")
    print("   Idioma destino: Inglês (EN)")
    print()
    
    try:
        # Inicializar Palabra AI
        print("1️⃣  Inicializando Palabra AI...")
        palabra = PalabraAI()
        
        # Gerenciador de dispositivos
        print("2️⃣  Configurando dispositivos de áudio...")
        dm = DeviceManager()
        
        # Listar dispositivos disponíveis
        input_devices, output_devices = list_devices(dm)
        
        # Verificar se há dispositivos disponíveis
        if not input_devices or not output_devices:
            print("❌ PROBLEMA: Nenhum dispositivo de áudio disponível!")
            print("\n💡 SOLUÇÕES:")
            print("   1. Testar com arquivos de áudio (sem microfone)")
            print("      Execute: python src/test_palabra_file.py")
            print("   2. Se estiver no Docker, execute no Windows diretamente")
            print("   3. Configure WSL2 para melhor acesso a dispositivos")
            print()
            test_with_files()
            sys.exit(1)
        
        # Selecionar microfone e alto-falante interativamente
        print("3️⃣  Selecione seus dispositivos de áudio:")
        print("   📝 INSTRUÇÕES:")
        print("   - Digite o NÚMERO do dispositivo da lista acima")
        print("   - Ou pressione Enter para usar o padrão")
        print("   - Input device = MICROFONE (onde você vai falar em português)")
        print("   - Output device = ALTO-FALANTE (onde vai sair a tradução em inglês)")
        print()
        
        try:
            mic, speaker = dm.select_devices_interactive()
        except (KeyboardInterrupt, SystemExit):
            print("\n👋 Operação cancelada pelo usuário")
            sys.exit(0)
        except Exception as e:
            print(f"\n❌ Erro ao selecionar dispositivos: {e}")
            print("\n💡 Tentando usar dispositivos padrão...")
            
            # Tentar usar métodos alternativos
            try:
                # Tentar obter dispositivo padrão por índice
                if input_devices and len(input_devices) > 0:
                    mic = input_devices[0]
                if output_devices and len(output_devices) > 0:
                    speaker = output_devices[0]
                
                if not mic or not speaker:
                    raise Exception("Não foi possível obter dispositivos padrão")
            except Exception as e2:
                print(f"❌ Não foi possível configurar dispositivos: {e2}")
                test_with_files()
                sys.exit(1)
        
        print(f"\n✅ Dispositivos selecionados:")
        print(f"   🎤 Microfone: {mic}")
        print(f"   🔊 Alto-falante: {speaker}")
        print()
        
        # Configurar tradução: PT-BR -> EN
        print("4️⃣  Configurando tradução PT-BR -> EN...")
        cfg = Config(
            SourceLang(PT_BR, mic),
            [TargetLang(EN, speaker)]
        )
        
        print("\n🚀 Iniciando tradução em tempo real...")
        print("   Fale em português no microfone e ouça a tradução em inglês!")
        print("   Pressione Ctrl+C para parar\n")
        
        # Executar tradução
        palabra.run(cfg)
        
    except KeyboardInterrupt:
        print("\n\n👋 Tradução interrompida pelo usuário")
    except Exception as e:
        print(f"\n❌ Erro durante a tradução: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()
