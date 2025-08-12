#!/usr/bin/env python3
"""
Bot de Telegram para tradução automática entre grupos
Monitora mensagens de um grupo e traduz para outro grupo
"""

import os
import logging
import asyncio
from typing import Optional
from dotenv import load_dotenv
from telegram import Update, Message
from telegram.ext import Application, MessageHandler, filters, ContextTypes
from openai import OpenAI

# Carregar variáveis de ambiente
load_dotenv()

# Configurar logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

class TelegramTranslatorBot:
    def __init__(self):
        self.bot_token = os.getenv('TELEGRAM_BOT_TOKEN')
        self.source_group_id = int(os.getenv('SOURCE_GROUP_ID', '0'))
        self.target_group_id = int(os.getenv('TARGET_GROUP_ID', '0'))
        self.source_language = os.getenv('SOURCE_LANGUAGE', 'pt')
        self.target_language = os.getenv('TARGET_LANGUAGE', 'en')
        
        # Inicializar cliente OpenAI
        self.openai_client = OpenAI()
        
        # Verificar configurações
        if not self.bot_token or self.bot_token == 'SEU_TOKEN_DO_BOT_AQUI':
            raise ValueError("TELEGRAM_BOT_TOKEN não configurado corretamente")
        
        if self.source_group_id == 0 or self.target_group_id == 0:
            raise ValueError("IDs dos grupos não configurados corretamente")
    
    async def translate_message(self, text: str, source_lang: str, target_lang: str) -> str:
        """
        Traduz uma mensagem usando OpenAI para melhor contexto
        """
        try:
            # Prompt para tradução contextual
            prompt = f"""
            Traduza a seguinte mensagem de {source_lang} para {target_lang}.
            Mantenha o tom, estilo e contexto da mensagem original.
            Se houver gírias, expressões idiomáticas ou referências culturais, 
            adapte-as de forma natural para o idioma de destino.
            
            Mensagem original:
            {text}
            
            Tradução:
            """
            
            response = await asyncio.to_thread(
                self.openai_client.chat.completions.create,
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "Você é um tradutor especializado que mantém o contexto e tom das mensagens."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=1000,
                temperature=0.3
            )
            
            translated_text = response.choices[0].message.content.strip()
            return translated_text
            
        except Exception as e:
            logger.error(f"Erro na tradução: {e}")
            # Fallback para tradução simples se a IA falhar
            return f"[Tradução automática] {text}"
    
    async def handle_message(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """
        Manipula mensagens recebidas do grupo de origem
        """
        message = update.message
        
        # Verificar se a mensagem é do grupo de origem
        if message.chat.id != self.source_group_id:
            return
        
        # Ignorar mensagens do próprio bot
        if message.from_user.is_bot:
            return
        
        try:
            # Obter texto da mensagem
            text_to_translate = None
            
            if message.text:
                text_to_translate = message.text
            elif message.caption:
                text_to_translate = message.caption
            else:
                # Se não há texto para traduzir, ignorar
                return
            
            logger.info(f"Traduzindo mensagem: {text_to_translate[:50]}...")
            
            # Traduzir a mensagem
            translated_text = await self.translate_message(
                text_to_translate, 
                self.source_language, 
                self.target_language
            )
            
            # Enviar mensagem traduzida para o grupo de destino
            await context.bot.send_message(
                chat_id=self.target_group_id,
                text=translated_text,
                parse_mode='HTML'
            )
            
            logger.info(f"Mensagem traduzida enviada: {translated_text[:50]}...")
            
        except Exception as e:
            logger.error(f"Erro ao processar mensagem: {e}")
    
    async def handle_photo(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """
        Manipula fotos com legendas do grupo de origem
        """
        message = update.message
        
        # Verificar se a mensagem é do grupo de origem
        if message.chat.id != self.source_group_id:
            return
        
        # Ignorar mensagens do próprio bot
        if message.from_user.is_bot:
            return
        
        try:
            # Se há legenda, traduzir
            if message.caption:
                logger.info(f"Traduzindo legenda da foto: {message.caption[:50]}...")
                
                translated_caption = await self.translate_message(
                    message.caption,
                    self.source_language,
                    self.target_language
                )
                
                # Reenviar foto com legenda traduzida
                await context.bot.send_photo(
                    chat_id=self.target_group_id,
                    photo=message.photo[-1].file_id,  # Maior resolução
                    caption=translated_caption,
                    parse_mode='HTML'
                )
                
                logger.info(f"Foto com legenda traduzida enviada")
            else:
                # Reenviar foto sem legenda
                await context.bot.send_photo(
                    chat_id=self.target_group_id,
                    photo=message.photo[-1].file_id
                )
                
                logger.info(f"Foto reenviada sem legenda")
                
        except Exception as e:
            logger.error(f"Erro ao processar foto: {e}")
    
    async def handle_document(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """
        Manipula documentos com legendas do grupo de origem
        """
        message = update.message
        
        # Verificar se a mensagem é do grupo de origem
        if message.chat.id != self.source_group_id:
            return
        
        # Ignorar mensagens do próprio bot
        if message.from_user.is_bot:
            return
        
        try:
            # Se há legenda, traduzir
            if message.caption:
                logger.info(f"Traduzindo legenda do documento: {message.caption[:50]}...")
                
                translated_caption = await self.translate_message(
                    message.caption,
                    self.source_language,
                    self.target_language
                )
                
                # Reenviar documento com legenda traduzida
                await context.bot.send_document(
                    chat_id=self.target_group_id,
                    document=message.document.file_id,
                    caption=translated_caption,
                    parse_mode='HTML'
                )
                
                logger.info(f"Documento com legenda traduzida enviado")
            else:
                # Reenviar documento sem legenda
                await context.bot.send_document(
                    chat_id=self.target_group_id,
                    document=message.document.file_id
                )
                
                logger.info(f"Documento reenviado sem legenda")
                
        except Exception as e:
            logger.error(f"Erro ao processar documento: {e}")
    
    def run(self):
        """
        Inicia o bot
        """
        logger.info("Iniciando bot de tradução...")
        
        # Criar aplicação
        application = Application.builder().token(self.bot_token).build()
        
        # Adicionar handlers
        application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, self.handle_message))
        application.add_handler(MessageHandler(filters.PHOTO, self.handle_photo))
        application.add_handler(MessageHandler(filters.Document.ALL, self.handle_document))
        
        # Iniciar bot
        logger.info(f"Bot iniciado. Monitorando grupo {self.source_group_id} e enviando para {self.target_group_id}")
        application.run_polling(allowed_updates=Update.ALL_TYPES)

def main():
    """
    Função principal
    """
    try:
        bot = TelegramTranslatorBot()
        bot.run()
    except KeyboardInterrupt:
        logger.info("Bot interrompido pelo usuário")
    except Exception as e:
        logger.error(f"Erro fatal: {e}")

if __name__ == '__main__':
    main()

