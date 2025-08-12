"""
Configurações do Bot de Tradução do Telegram
"""

import os
from typing import Dict, Any

class Config:
    """Classe de configuração do bot"""
    
    # Configurações do Telegram
    TELEGRAM_BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
    SOURCE_GROUP_ID = int(os.getenv('SOURCE_GROUP_ID', '0'))
    TARGET_GROUP_ID = int(os.getenv('TARGET_GROUP_ID', '0'))
    
    # Configurações de idioma
    SOURCE_LANGUAGE = os.getenv('SOURCE_LANGUAGE', 'pt')
    TARGET_LANGUAGE = os.getenv('TARGET_LANGUAGE', 'en')
    
    # Mapeamento de códigos de idioma para nomes
    LANGUAGE_NAMES = {
        'pt': 'português',
        'en': 'inglês',
        'es': 'espanhol',
        'fr': 'francês',
        'de': 'alemão',
        'it': 'italiano',
        'ru': 'russo',
        'ja': 'japonês',
        'ko': 'coreano',
        'zh': 'chinês'
    }
    
    # Configurações de logging
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    LOG_FORMAT = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    
    # Configurações da OpenAI
    OPENAI_MODEL = os.getenv("OPENAI_MODEL", "deepseek/deepseek-chat-v3-0324:free")
    OPENAI_MAX_TOKENS = int(os.getenv('OPENAI_MAX_TOKENS', '1000'))
    OPENAI_TEMPERATURE = float(os.getenv('OPENAI_TEMPERATURE', '0.3'))
    
    # Configurações do OpenRouter
    OPENROUTER_API_KEY = os.getenv('OPENROUTER_API_KEY')
    OPENROUTER_BASE_URL = os.getenv('OPENROUTER_BASE_URL', 'https://openrouter.ai/api/v1')
    
    @classmethod
    def validate(cls) -> Dict[str, Any]:
        """
        Valida as configurações e retorna um dicionário com os erros encontrados
        """
        errors = {}
        
        if not cls.TELEGRAM_BOT_TOKEN:
            errors["TELEGRAM_BOT_TOKEN"] = "Token do bot não configurado"
        
        if cls.SOURCE_GROUP_ID == 0 and cls.TARGET_GROUP_ID == 0:
            errors['GROUP_IDS'] = 'Pelo menos um ID de grupo (origem ou destino) deve ser configurado.'
        
        if cls.SOURCE_GROUP_ID != 0 and cls.TARGET_GROUP_ID != 0 and cls.SOURCE_GROUP_ID == cls.TARGET_GROUP_ID:
            errors['GROUP_IDS'] = 'Os grupos de origem e destino não podem ser iguais'
        
        if cls.SOURCE_LANGUAGE not in cls.LANGUAGE_NAMES:
            errors['SOURCE_LANGUAGE'] = f'Idioma de origem não suportado: {cls.SOURCE_LANGUAGE}'
        
        if cls.TARGET_LANGUAGE not in cls.LANGUAGE_NAMES:
            errors['TARGET_LANGUAGE'] = f'Idioma de destino não suportado: {cls.TARGET_LANGUAGE}'
        
        return errors
    
    @classmethod
    def get_language_name(cls, code: str) -> str:
        """
        Retorna o nome do idioma pelo código
        """
        return cls.LANGUAGE_NAMES.get(code, code)
    
    @classmethod
    def print_config(cls):
        """
        Imprime a configuração atual
        """
        print("=== Configuração do Bot ===")
        print(f"Token do Bot: {'✓ Configurado' if cls.TELEGRAM_BOT_TOKEN and cls.TELEGRAM_BOT_TOKEN != 'SEU_TOKEN_DO_BOT_AQUI' else '✗ Não configurado'}")
        print(f"Grupo de Origem: {cls.SOURCE_GROUP_ID}")
        print(f"Grupo de Destino: {cls.TARGET_GROUP_ID}")
        print(f"Idioma de Origem: {cls.get_language_name(cls.SOURCE_LANGUAGE)} ({cls.SOURCE_LANGUAGE})")
        print(f"Idioma de Destino: {cls.get_language_name(cls.TARGET_LANGUAGE)} ({cls.TARGET_LANGUAGE})")
        print(f"Modelo OpenAI: {cls.OPENAI_MODEL}")
        print("=" * 30)

