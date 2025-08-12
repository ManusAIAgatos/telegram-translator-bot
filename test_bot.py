#!/usr/bin/env python3
"""
Script de teste para o Bot de Tradução do Telegram
Testa as funcionalidades básicas do bot
"""

import os
import asyncio
from dotenv import load_dotenv
from telegram import Bot
from openai import OpenAI
from config import Config
from utils import Logger, TranslationCache

# Carregar variáveis de ambiente
load_dotenv()

class BotTester:
    def __init__(self):
        self.config = Config()
        self.logger = Logger("bot_tester")
        self.cache = TranslationCache()
        
    async def test_telegram_connection(self):
        """Testa a conexão com o Telegram"""
        print("\n🔗 Testando conexão com Telegram...")
        
        try:
            bot = Bot(token=self.config.TELEGRAM_BOT_TOKEN)
            bot_info = await bot.get_me()
            
            print(f"✅ Conexão bem-sucedida!")
            print(f"   Bot: @{bot_info.username}")
            print(f"   Nome: {bot_info.first_name}")
            print(f"   ID: {bot_info.id}")
            
            return True
            
        except Exception as e:
            print(f"❌ Erro na conexão: {e}")
            return False
    
    async def test_openai_connection(self):
        """Testa a conexão com OpenAI"""
        print("\n🤖 Testando conexão com OpenAI...")
        
        try:
            client = OpenAI(
                base_url=self.config.OPENROUTER_BASE_URL,
                api_key=self.config.OPENROUTER_API_KEY
            )
            
            # Teste simples de tradução
            response = await asyncio.to_thread(
                client.chat.completions.create,
                model="gpt-4",
                messages=[
                    {"role": "user", "content": "Traduza 'Olá mundo' para inglês"}
                ],
                max_tokens=50
            )
            
            translation = response.choices[0].message.content.strip()
            
            print(f"✅ Conexão bem-sucedida!")
            print(f"   Teste de tradução: 'Olá mundo' -> '{translation}'")
            
            return True
            
        except Exception as e:
            print(f"❌ Erro na conexão: {e}")
            return False
    
    async def test_group_access(self):
        """Testa o acesso aos grupos"""
        print("\n👥 Testando acesso aos grupos...")
        
        try:
            bot = Bot(token=self.config.TELEGRAM_BOT_TOKEN)
            
            # Testar grupo de origem
            try:
                source_chat = await bot.get_chat(self.config.SOURCE_GROUP_ID)
                print(f"✅ Grupo de origem acessível:")
                print(f"   ID: {source_chat.id}")
                print(f"   Título: {source_chat.title}")
                print(f"   Tipo: {source_chat.type}")
            except Exception as e:
                print(f"❌ Erro no grupo de origem: {e}")
                return False
            
            # Testar grupo de destino
            try:
                target_chat = await bot.get_chat(self.config.TARGET_GROUP_ID)
                print(f"✅ Grupo de destino acessível:")
                print(f"   ID: {target_chat.id}")
                print(f"   Título: {target_chat.title}")
                print(f"   Tipo: {target_chat.type}")
            except Exception as e:
                print(f"❌ Erro no grupo de destino: {e}")
                return False
            
            return True
            
        except Exception as e:
            print(f"❌ Erro geral: {e}")
            return False
    
    def test_configuration(self):
        """Testa a configuração do bot"""
        print("\n⚙️ Testando configuração...")
        
        errors = self.config.validate()
        
        if not errors:
            print("✅ Configuração válida!")
            self.config.print_config()
            return True
        else:
            print("❌ Erros de configuração encontrados:")
            for key, error in errors.items():
                print(f"   - {key}: {error}")
            return False
    
    def test_cache(self):
        """Testa o sistema de cache"""
        print("\n💾 Testando sistema de cache...")
        
        try:
            # Testar operações de cache
            test_text = "Olá, mundo!"
            test_translation = "Hello, world!"
            
            # Salvar no cache
            self.cache.set_translation(test_text, "pt", "en", test_translation)
            
            # Recuperar do cache
            cached = self.cache.get_translation(test_text, "pt", "en")
            
            if cached == test_translation:
                print("✅ Sistema de cache funcionando!")
                return True
            else:
                print("❌ Erro no sistema de cache")
                return False
                
        except Exception as e:
            print(f"❌ Erro no cache: {e}")
            return False
    
    async def run_all_tests(self):
        """Executa todos os testes"""
        print("🧪 Iniciando testes do Bot de Tradução")
        print("=" * 50)
        
        tests = [
            ("Configuração", self.test_configuration),
            ("Cache", self.test_cache),
            ("Conexão Telegram", self.test_telegram_connection),
            ("Conexão OpenAI", self.test_openai_connection),
            ("Acesso aos Grupos", self.test_group_access),
        ]
        
        results = []
        
        for test_name, test_func in tests:
            try:
                if asyncio.iscoroutinefunction(test_func):
                    result = await test_func()
                else:
                    result = test_func()
                results.append((test_name, result))
            except Exception as e:
                print(f"❌ Erro no teste {test_name}: {e}")
                results.append((test_name, False))
        
        # Resumo dos resultados
        print("\n" + "=" * 50)
        print("📋 RESUMO DOS TESTES")
        print("=" * 50)
        
        passed = 0
        total = len(results)
        
        for test_name, result in results:
            status = "✅ PASSOU" if result else "❌ FALHOU"
            print(f"{test_name}: {status}")
            if result:
                passed += 1
        
        print(f"\nResultado: {passed}/{total} testes passaram")
        
        if passed == total:
            print("\n🎉 Todos os testes passaram! O bot está pronto para uso.")
            print("\nPara iniciar o bot:")
            print("python3 enhanced_translator_bot.py")
        else:
            print(f"\n⚠️ {total - passed} teste(s) falharam. Verifique a configuração.")
            print("\nPara reconfigurar:")
            print("python3 setup.py")
        
        return passed == total

def main():
    """Função principal"""
    tester = BotTester()
    asyncio.run(tester.run_all_tests())

if __name__ == '__main__':
    main()

