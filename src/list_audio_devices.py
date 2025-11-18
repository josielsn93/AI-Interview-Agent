#!/usr/bin/env python3
"""
Lista dispositivos de áudio disponíveis
Útil para descobrir os nomes dos seus dispositivos antes de usar o script de tradução
"""

try:
    from palabra_ai import DeviceManager
    import sounddevice as sd
    
    print("🎤 Dispositivos de Áudio Disponíveis\n")
    
    # Listar usando sounddevice (mais detalhado)
    print("=" * 60)
    print("INPUT DEVICES (MICROFONES):")
    print("=" * 60)
    input_devices = sd.query_devices(kind='input')
    for i, device in enumerate(input_devices):
        print(f"  [{i}] {device['name']}")
        print(f"      Channels: {device['channels']}, Sample Rate: {device['default_samplerate']} Hz")
        if device['name'] == sd.query_devices(sd.default.device[0])['name']:
            print(f"      ⭐ (Padrão)")
        print()
    
    print("=" * 60)
    print("OUTPUT DEVICES (ALTO-FALANTES):")
    print("=" * 60)
    output_devices = sd.query_devices(kind='output')
    for i, device in enumerate(output_devices):
        print(f"  [{i}] {device['name']}")
        print(f"      Channels: {device['channels']}, Sample Rate: {device['default_samplerate']} Hz")
        if device['name'] == sd.query_devices(sd.default.device[1])['name']:
            print(f"      ⭐ (Padrão)")
        print()
    
    print("=" * 60)
    print("💡 DICAS:")
    print("=" * 60)
    print("1. Input device = MICROFONE (onde você fala)")
    print("2. Output device = ALTO-FALANTE (onde você ouve)")
    print("3. Você pode usar o número [0], [1], etc. ou o nome completo")
    print("4. Pressione Enter para usar o dispositivo padrão")
    print()
    
except ImportError as e:
    print(f"❌ Erro: {e}")
    print("   Certifique-se de que palabra-ai e sounddevice estão instalados")
except Exception as e:
    print(f"❌ Erro: {e}")
    import traceback
    traceback.print_exc()

