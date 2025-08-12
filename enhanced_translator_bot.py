#!/usr/bin/env python3
"""
Bot de Telegram para tradução automática entre grupos - Versão Melhorada
Monitora mensagens de um grupo e traduz para outro grupo com funcionalidades avançadas
"""

import os
import asyncio
from typing import Optional
from dotenv import load_dotenv, set_key
from telegram import Update, Message
from telegram.ext import Application, MessageHandler, filters, ContextTypes, CommandHandler
from openai import OpenAI

from config import Config
from utils import Logger, TranslationCache, MessageStats, format_message_info, sanitize_text

# Carregar variáveis de ambiente
load_dotenv()

class EnhancedTelegramTranslatorBot:
    def __init__(self):
        # Configurações
        self.config = Config()
        
        # Validar configurações
        errors = self.config.validate()
        if errors:
            error_msg = "Erros de configuração encontrados:\n"
            for key, error in errors.items():
                error_msg += f"- {key}: {error}\n"
            raise ValueError(error_msg)
        
        # Inicializar componentes
        self.logger = Logger("translator_bot")
        self.cache = TranslationCache()
        self.stats = MessageStats()
        self.openai_client = OpenAI(
            base_url=self.config.OPENROUTER_BASE_URL,
            api_key=self.config.OPENROUTER_API_KEY
        )
        
        self.logger.info("Bot inicializado com sucesso")
        self.config.print_config()
    
    async def translate_message(self, text: str, source_lang: str, target_lang: str) -> str:
        """
        Traduz uma mensagem usando OpenAI com cache
        """
        # Verificar cache primeiro
        cached_translation = self.cache.get_translation(text, source_lang, target_lang)
        if cached_translation:
            self.logger.info(f"Tradução encontrada no cache: {sanitize_text(text)}")
            return cached_translation
        
        try:
            source_name = self.config.get_language_name(source_lang)
            target_name = self.config.get_language_name(target_lang)
            
            # Prompt melhorado para tradução contextual
            prompt = f"""
            Você é um tradutor especializado que traduz mensagens mantendo o contexto, tom e estilo originais.
            
            Tarefa: Traduzir de {source_name} para {target_name}
            
            Instruções:
            1. Mantenha o tom e estilo da mensagem original
            2. Adapte gírias e expressões idiomáticas naturalmente
            3. Preserve emojis e formatação
            4. Se houver referências culturais, adapte-as adequadamente
            5. Mantenha a naturalidade da linguagem
            
            Mensagem original:
            {text}
            
            Tradução:
            """
            
            response = await asyncio.to_thread(
                self.openai_client.chat.completions.create,
                model=self.config.OPENAI_MODEL,
                messages=[
                    {
                        "role": "system", 
                        "content": f"Você é um tradutor especializado de {source_name} para {target_name}. Mantenha sempre o contexto e tom das mensagens."
                    },
                    {"role": "user", "content": prompt}
                ],
                max_tokens=self.config.OPENAI_MAX_TOKENS,
                temperature=self.config.OPENAI_TEMPERATURE
            )
            
            translated_text = response.choices[0].message.content.strip()
            
            # Salvar no cache
            self.cache.set_translation(text, source_lang, target_lang, translated_text)
            
            self.logger.info(f"Tradução realizada: {sanitize_text(text)} -> {sanitize_text(translated_text)}")
            return translated_text
            
        except Exception as e:
            self.logger.error(f"Erro na tradução: {e}")
            self.stats.increment_errors()
            # Fallback para tradução simples
            return f"[Tradução automática] {text}"
    
    async def handle_text_message(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """
        Manipula mensagens de texto do grupo de origem
        """
        message = update.message
        
        # Verificar se a mensagem é do grupo de origem
        if message.chat.id != self.config.SOURCE_GROUP_ID:
            return
        
        # Ignorar mensagens do próprio bot
        if message.from_user.is_bot:
            return
        
        # Atualizar estatísticas
        self.stats.increment_messages()
        
        try:
            text_to_translate = message.text
            
            self.logger.info(f"Nova mensagem de texto: {format_message_info(message)}")
            self.logger.info(f"Conteúdo: {sanitize_text(text_to_translate)}")
            
            # Traduzir a mensagem
            translated_text = await self.translate_message(
                text_to_translate, 
                self.config.SOURCE_LANGUAGE, 
                self.config.TARGET_LANGUAGE
            )
            
            # Enviar mensagem traduzida para o grupo de destino
            await context.bot.send_message(
                chat_id=self.config.TARGET_GROUP_ID,
                text=translated_text,
                parse_mode='HTML'
            )
            
            self.stats.increment_translations()
            self.logger.info(f"Mensagem traduzida enviada com sucesso")
            
        except Exception as e:
            self.logger.error(f"Erro ao processar mensagem de texto: {e}")
            self.stats.increment_errors()
    
    async def handle_photo(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """
        Manipula fotos com legendas do grupo de origem
        """
        message = update.message
        
        # Verificar se a mensagem é do grupo de origem
        if message.chat.id != self.config.SOURCE_GROUP_ID:
            return
        
        # Ignorar mensagens do próprio bot
        if message.from_user.is_bot:
            return
        
        # Atualizar estatísticas
        self.stats.increment_messages()
        self.stats.increment_photos()
        
        try:
            self.logger.info(f"Nova foto: {format_message_info(message)}")
            
            # Se há legenda, traduzir
            if message.caption:
                self.logger.info(f"Legenda da foto: {sanitize_text(message.caption)}")
                
                translated_caption = await self.translate_message(
                    message.caption,
                    self.config.SOURCE_LANGUAGE,
                    self.config.TARGET_LANGUAGE
                )
                
                # Reenviar foto com legenda traduzida
                await context.bot.send_photo(
                    chat_id=self.config.TARGET_GROUP_ID,
                    photo=message.photo[-1].file_id,  # Maior resolução
                    caption=translated_caption,
                    parse_mode='HTML'
                )
                
                self.stats.increment_translations()
                self.logger.info(f"Foto com legenda traduzida enviada")
            else:
                # Reenviar foto sem legenda
                await context.bot.send_photo(
                    chat_id=self.config.TARGET_GROUP_ID,
                    photo=message.photo[-1].file_id
                )
                
                self.logger.info(f"Foto reenviada sem legenda")
                
        except Exception as e:
            self.logger.error(f"Erro ao processar foto: {e}")
            self.stats.increment_errors()
    
    async def handle_document(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """
        Manipula documentos com legendas do grupo de origem
        """
        message = update.message
        
        # Verificar se a mensagem é do grupo de origem
        if message.chat.id != self.config.SOURCE_GROUP_ID:
            return
        
        # Ignorar mensagens do próprio bot
        if message.from_user.is_bot:
            return
        
        # Atualizar estatísticas
        self.stats.increment_messages()
        self.stats.increment_documents()
        
        try:
            self.logger.info(f"Novo documento: {format_message_info(message)}")
            
            # Se há legenda, traduzir
            if message.caption:
                self.logger.info(f"Legenda do documento: {sanitize_text(message.caption)}")
                
                translated_caption = await self.translate_message(
                    message.caption,
                    self.config.SOURCE_LANGUAGE,
                    self.config.TARGET_LANGUAGE
                )
                
                # Reenviar documento com legenda traduzida
                await context.bot.send_document(
                    chat_id=self.config.TARGET_GROUP_ID,
                    document=message.document.file_id,
                    caption=translated_caption,
                    parse_mode='HTML'
                )
                
                self.stats.increment_translations()
                self.logger.info(f"Documento com legenda traduzida enviado")
            else:
                # Reenviar documento sem legenda
                await context.bot.send_document(
                    chat_id=self.config.TARGET_GROUP_ID,
                    document=message.document.file_id
                )
                
                self.logger.info(f"Documento reenviado sem legenda")
                
        except Exception as e:
            self.logger.error(f"Erro ao processar documento: {e}")
            self.stats.increment_errors()
    
    async def handle_video(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """
        Manipula vídeos com legendas do grupo de origem
        """
        message = update.message
        
        # Verificar se a mensagem é do grupo de origem
        if message.chat.id != self.config.SOURCE_GROUP_ID:
            return
        
        # Ignorar mensagens do próprio bot
        if message.from_user.is_bot:
            return
        
        # Atualizar estatísticas
        self.stats.increment_messages()
        
        try:
            self.logger.info(f"Novo vídeo: {format_message_info(message)}")
            
            # Se há legenda, traduzir
            if message.caption:
                self.logger.info(f"Legenda do vídeo: {sanitize_text(message.caption)}")
                
                translated_caption = await self.translate_message(
                    message.caption,
                    self.config.SOURCE_LANGUAGE,
                    self.config.TARGET_LANGUAGE
                )
                
                # Reenviar vídeo com legenda traduzida
                await context.bot.send_video(
                    chat_id=self.config.TARGET_GROUP_ID,
                    video=message.video.file_id,
                    caption=translated_caption,
                    parse_mode='HTML'
                )
                
                self.stats.increment_translations()
                self.logger.info(f"Vídeo com legenda traduzida enviado")
            else:
                # Reenviar vídeo sem legenda
                await context.bot.send_video(
                    chat_id=self.config.TARGET_GROUP_ID,
                    video=message.video.file_id
                )
                
                self.logger.info(f"Vídeo reenviado sem legenda")
                
        except Exception as e:
            self.logger.error(f"Erro ao processar vídeo: {e}")
            self.stats.increment_errors()
    
    async def handle_stats_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """
        Comando para mostrar estatísticas do bot
        """
        if update.message.from_user.is_bot:
            return
        
        stats = self.stats.get_stats()
        
        stats_text = f"""
📊 **Estatísticas do Bot de Tradução**

📝 Total de mensagens: {stats['total_messages']}
🔄 Total de traduções: {stats['total_translations']}
📷 Total de fotos: {stats['total_photos']}
📄 Total de documentos: {stats['total_documents']}
❌ Total de erros: {stats['total_errors']}

🚀 Iniciado em: {stats['start_date'][:19]}
⏰ Última atividade: {stats['last_activity'][:19] if stats['last_activity'] else 'N/A'}

🌐 Traduzindo de {self.config.get_language_name(self.config.SOURCE_LANGUAGE)} para {self.config.get_language_name(self.config.TARGET_LANGUAGE)}
        """
        
        await update.message.reply_text(stats_text, parse_mode='Markdown')
    
    async def handle_role_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """
        Comando para definir o papel do grupo (origem ou destino)
        """
        message = update.message
        chat_id = message.chat.id
        args = context.args

        if not args or args[0] not in ["source", "target"]:
            await message.reply_text("Uso: /role [source|target] - Define este grupo como origem ou destino.")
            return

        role = args[0]

        try:
            # Atualizar .env com o novo ID do grupo
            load_dotenv() # Recarregar para garantir que estamos trabalhando com o estado mais recente
            env_path = os.path.join(os.getcwd(), ".env")

            if role == "source":
                set_key(env_path, "SOURCE_GROUP_ID", str(chat_id))
                self.config.SOURCE_GROUP_ID = chat_id
                await message.reply_text(f"✅ Este grupo ({chat_id}) foi definido como o **grupo de origem**.")
                self.logger.info(f"Grupo {chat_id} definido como ORIGEM.")
            elif role == "target":
                set_key(env_path, "TARGET_GROUP_ID", str(chat_id))
                self.config.TARGET_GROUP_ID = chat_id
                await message.reply_text(f"✅ Este grupo ({chat_id}) foi definido como o **grupo de destino**.")
                self.logger.info(f"Grupo {chat_id} definido como DESTINO.")

            # Verificar se ambos os grupos estão configurados e são diferentes
            if self.config.SOURCE_GROUP_ID != 0 and self.config.TARGET_GROUP_ID != 0:
                if self.config.SOURCE_GROUP_ID == self.config.TARGET_GROUP_ID:
                    await message.reply_text("⚠️ Atenção: Os grupos de origem e destino não podem ser os mesmos. Por favor, defina grupos diferentes.")
                else:
                    await message.reply_text("🎉 Ambos os grupos (origem e destino) estão configurados! O bot está pronto para traduzir.")

        except Exception as e:
            self.logger.error(f"Erro ao definir papel do grupo: {e}")
            await message.reply_text(f"❌ Ocorreu um erro ao tentar definir o papel do grupo: {e}")



    def run(self):
        """
        Inicia o bot
        """
        self.logger.info("Iniciando bot de tradução melhorado...")
        
        # Criar aplicação
        application = Application.builder().token(self.config.TELEGRAM_BOT_TOKEN).build()
        
        # Adicionar handlers
        application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, self.handle_text_message))
        application.add_handler(MessageHandler(filters.PHOTO, self.handle_photo))
        application.add_handler(MessageHandler(filters.Document.ALL, self.handle_document))
        application.add_handler(MessageHandler(filters.VIDEO, self.handle_video))
        application.add_handler(CommandHandler("stats", self.handle_stats_command))
        application.add_handler(CommandHandler("role", self.handle_role_command))
        
        # Iniciar bot
        self.logger.info(f"Bot iniciado. Monitorando grupo {self.config.SOURCE_GROUP_ID} e enviando para {self.config.TARGET_GROUP_ID}")
        application.run_polling(allowed_updates=Update.ALL_TYPES)

def main():
    """
    Função principal
    """
    try:
        bot = EnhancedTelegramTranslatorBot()
        bot.run()
    except KeyboardInterrupt:
        print("\n✅ Bot interrompido pelo usuário")
    except Exception as e:
        print(f"\n❌ Erro fatal: {e}")
        print("\nVerifique:")
        print("1. Se o arquivo .env está configurado corretamente")
        print("2. Se o token do bot é válido")
        print("3. Se os IDs dos grupos estão corretos")
        print("\nExecute \'python3 setup.py\' para reconfigurar")

if __name__ == '__main__':
    main()

