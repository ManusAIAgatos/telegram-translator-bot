#!/usr/bin/env python3
"""
Script para obter IDs dos grupos do Telegram
Execute este script e adicione o bot aos grupos para obter os IDs
"""

import os
import logging
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes

# Carregar variáveis de ambiente
load_dotenv()

# Configurar logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

class GroupIDFinder:
    def __init__(self):
        self.bot_token = os.getenv('TELEGRAM_BOT_TOKEN')
        
        if not self.bot_token or self.bot_token == 'SEU_TOKEN_DO_BOT_AQUI':
            raise ValueError("TELEGRAM_BOT_TOKEN não configurado. Execute setup.py primeiro.")
    
    async def handle_message(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """
        Manipula mensagens e mostra informações do chat
        """
        message = update.message
        chat = message.chat
        user = message.from_user
        
        # Informações do chat
        chat_info = f"""
📍 INFORMAÇÕES DO CHAT:
Chat ID: {chat.id}
Tipo: {chat.type}
Título: {chat.title if chat.title else 'N/A'}

👤 USUÁRIO:
ID: {user.id}
Nome: {user.first_name} {user.last_name if user.last_name else ''}
Username: @{user.username if user.username else 'N/A'}

💬 MENSAGEM:
Texto: {message.text if message.text else 'N/A'}
Data: {message.date}
        """
        
        print("=" * 50)
        print(chat_info)
        print("=" * 50)
        
        # Se for um grupo, mostrar instruções
        if chat.type in ['group', 'supergroup']:
            instructions = f"""
✅ GRUPO DETECTADO!

Para usar este grupo no bot de tradução:
1. Copie o Chat ID: {chat.id}
2. Abra o arquivo .env
3. Cole o ID em SOURCE_GROUP_ID ou TARGET_GROUP_ID

Exemplo no arquivo .env:
SOURCE_GROUP_ID={chat.id}  # Para grupo de origem
TARGET_GROUP_ID={chat.id}  # Para grupo de destino
            """
            print(instructions)
            
            # Responder no grupo
            await message.reply_text(
                f"🤖 Bot detectou este grupo!\n\n"
                f"📋 Chat ID: `{chat.id}`\n\n"
                f"Use este ID no arquivo .env para configurar o bot.",
                parse_mode='Markdown'
            )
    
    def run(self):
        """
        Inicia o bot para detectar grupos
        """
        print("🔍 Detector de IDs de Grupos do Telegram (para depuração ou verificação)")
        print("=" * 50)
        print("1. Adicione este bot aos grupos que você quer usar")
        print("2. Envie uma mensagem em cada grupo")
        print("3. O bot mostrará o ID do grupo (use /role para configurar)")
        print("4. Pressione Ctrl+C para parar")
        print("=" * 50)
        
        # Criar aplicação
        application = Application.builder().token(self.bot_token).build()
        
        # Adicionar handler para todas as mensagens
        application.add_handler(MessageHandler(filters.ALL, self.handle_message))
        
        # Iniciar bot
        logger.info("Bot iniciado. Aguardando mensagens...")
        application.run_polling(allowed_updates=Update.ALL_TYPES)

def main():
    """
    Função principal
    """
    try:
        finder = GroupIDFinder()
        finder.run()
    except KeyboardInterrupt:
        print("\n\n✅ Detector parado. Use os IDs encontrados no arquivo .env")
    except Exception as e:
        print(f"\n❌ Erro: {e}")
        print("Execute 'python3 setup.py' primeiro para configurar o token.")

if __name__ == '__main__':
    main()

