#!/usr/bin/env python3
"""
Script principal para executar o Bot de Tradução do Telegram
"""

import sys
import os
from pathlib import Path

def main():
    """Função principal"""
    
    print("🤖 Bot de Tradução do Telegram")
    print("=" * 40)
    
    # Verificar se o arquivo .env existe
    if not Path('.env').exists():
        print("❌ Arquivo .env não encontrado!")
        print("\nExecute primeiro:")
        print("python3 setup.py")
        return
    
    # Verificar argumentos
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "setup":
            print("🔧 Executando configuração...")
            os.system("python3 setup.py")
            
        elif command == "test":
            print("🧪 Executando testes...")
            os.system("python3 test_bot.py")
            
        elif command == "getids":
            print("🔍 Executando detector de IDs...")
            os.system("python3 get_group_ids.py")
            
        elif command == "stats":
            print("📊 Mostrando estatísticas...")
            try:
                from utils import MessageStats
                stats = MessageStats()
                stats.print_stats()
            except Exception as e:
                print(f"Erro ao carregar estatísticas: {e}")
                
        elif command == "clear-cache":
            print("🗑️ Limpando cache...")
            try:
                from utils import TranslationCache
                cache = TranslationCache()
                cache.clear_cache()
                print("✅ Cache limpo!")
            except Exception as e:
                print(f"Erro ao limpar cache: {e}")
                
        elif command == "help":
            show_help()
            
        else:
            print(f"❌ Comando desconhecido: {command}")
            show_help()
    else:
        # Executar bot principal
        print("🚀 Iniciando bot de tradução...")
        print("Pressione Ctrl+C para parar")
        print("-" * 40)
        
        try:
            os.system("python3 enhanced_translator_bot.py")
        except KeyboardInterrupt:
            print("\n✅ Bot parado pelo usuário")

def show_help():
    """Mostra ajuda dos comandos"""
    print("\n📖 Comandos disponíveis:")
    print("  python3 run_bot.py          - Iniciar o bot")
    print("  python3 run_bot.py setup    - Configurar o bot")
    print("  python3 run_bot.py test     - Testar configuração")
    print("  python3 run_bot.py getids   - Obter IDs dos grupos")
    print("  python3 run_bot.py stats    - Mostrar estatísticas")
    print("  python3 run_bot.py clear-cache - Limpar cache")
    print("  python3 run_bot.py help     - Mostrar esta ajuda")

if __name__ == '__main__':
    main()

