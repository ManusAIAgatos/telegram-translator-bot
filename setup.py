#!/usr/bin/env python3
"""
Script de configuração do Bot de Tradução do Telegram
Ajuda a configurar o bot e obter informações necessárias
"""

import os
import asyncio
from dotenv import load_dotenv, set_key
from config import Config

class BotSetup:
    def __init__(self):
        load_dotenv()
        self.env_file = ".env"
    
    def update_env_var(self, key: str, value: str):
        """Atualiza uma variável no arquivo .env"""
        set_key(self.env_file, key, value)
        print(f"✓ {key} atualizado no arquivo .env")
    
    def setup_bot_token(self):
        """Configura o token do bot"""
        print("\n=== Configuração do Token do Bot ===")
        print("1. Acesse @BotFather no Telegram")
        print("2. Digite /newbot e siga as instruções")
        print("3. Copie o token fornecido")
        print()
        
        token = input("Cole o token do bot aqui: ").strip()
        if token:
            self.update_env_var("TELEGRAM_BOT_TOKEN", token)
            return token
        return None
    
    def setup_languages(self):
        """Configura os idiomas"""
        print("\n=== Configuração dos Idiomas ===")
        print("Idiomas suportados:")
        for code, name in Config.LANGUAGE_NAMES.items():
            print(f"  {code}: {name}")
        print()
        
        source_lang = input("Código do idioma de origem (ex: pt): ").strip().lower()
        if source_lang in Config.LANGUAGE_NAMES:
            self.update_env_var("SOURCE_LANGUAGE", source_lang)
        else:
            print(f"Idioma \'{source_lang}\' não suportado.")
            return False
        
        target_lang = input("Código do idioma de destino (ex: en): ").strip().lower()
        if target_lang in Config.LANGUAGE_NAMES:
            self.update_env_var("TARGET_LANGUAGE", target_lang)
        else:
            print(f"Idioma \'{target_lang}\' não suportado.")
            return False
        
        return True
    
    async def run_setup(self):
        """
        Executa o processo de configuração
        """
        print("🤖 Configuração do Bot de Tradução do Telegram")
        print("=" * 50)
        
        # Configurar token
        token = self.setup_bot_token()
        if not token:
            print("Token é obrigatório. Configuração cancelada.")
            return
        
        # Configurar idiomas
        if not self.setup_languages():
            print("Configuração dos idiomas cancelada.")
            return
        
        print("\n✅ Configuração concluída!")
        print("\nPara configurar os IDs dos grupos, adicione o bot aos grupos e use os comandos:")
        print("  /role source - no grupo de origem")
        print("  /role target - no grupo de destino")
        print("\nPara iniciar o bot:")
        print("python3 run_bot.py")

def main():
    setup = BotSetup()
    asyncio.run(setup.run_setup())

if __name__ == '__main__':
    main()

