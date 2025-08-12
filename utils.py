"""
Utilitários para o Bot de Tradução do Telegram
"""

import os
import json
import logging
from datetime import datetime
from typing import Dict, Any, Optional
from pathlib import Path

class Logger:
    """Classe para logging personalizado"""
    
    def __init__(self, name: str, log_dir: str = "logs"):
        self.logger = logging.getLogger(name)
        self.log_dir = Path(log_dir)
        self.log_dir.mkdir(exist_ok=True)
        
        # Configurar formatador
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        
        # Handler para arquivo
        file_handler = logging.FileHandler(
            self.log_dir / f"{name}_{datetime.now().strftime('%Y%m%d')}.log"
        )
        file_handler.setFormatter(formatter)
        
        # Handler para console
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)
        
        # Adicionar handlers
        self.logger.addHandler(file_handler)
        self.logger.addHandler(console_handler)
        self.logger.setLevel(logging.INFO)
    
    def info(self, message: str):
        self.logger.info(message)
    
    def error(self, message: str):
        self.logger.error(message)
    
    def warning(self, message: str):
        self.logger.warning(message)
    
    def debug(self, message: str):
        self.logger.debug(message)

class TranslationCache:
    """Cache para traduções para evitar retraduções desnecessárias"""
    
    def __init__(self, cache_file: str = "translation_cache.json"):
        self.cache_file = Path(cache_file)
        self.cache = self._load_cache()
    
    def _load_cache(self) -> Dict[str, str]:
        """Carrega o cache do arquivo"""
        if self.cache_file.exists():
            try:
                with open(self.cache_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception:
                return {}
        return {}
    
    def _save_cache(self):
        """Salva o cache no arquivo"""
        try:
            with open(self.cache_file, 'w', encoding='utf-8') as f:
                json.dump(self.cache, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"Erro ao salvar cache: {e}")
    
    def get_cache_key(self, text: str, source_lang: str, target_lang: str) -> str:
        """Gera uma chave única para o cache"""
        return f"{source_lang}_{target_lang}_{hash(text)}"
    
    def get_translation(self, text: str, source_lang: str, target_lang: str) -> Optional[str]:
        """Obtém uma tradução do cache"""
        key = self.get_cache_key(text, source_lang, target_lang)
        return self.cache.get(key)
    
    def set_translation(self, text: str, source_lang: str, target_lang: str, translation: str):
        """Armazena uma tradução no cache"""
        key = self.get_cache_key(text, source_lang, target_lang)
        self.cache[key] = translation
        self._save_cache()
    
    def clear_cache(self):
        """Limpa o cache"""
        self.cache = {}
        if self.cache_file.exists():
            self.cache_file.unlink()

class MessageStats:
    """Classe para estatísticas de mensagens"""
    
    def __init__(self, stats_file: str = "message_stats.json"):
        self.stats_file = Path(stats_file)
        self.stats = self._load_stats()
    
    def _load_stats(self) -> Dict[str, Any]:
        """Carrega as estatísticas do arquivo"""
        if self.stats_file.exists():
            try:
                with open(self.stats_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception:
                return self._get_default_stats()
        return self._get_default_stats()
    
    def _get_default_stats(self) -> Dict[str, Any]:
        """Retorna estatísticas padrão"""
        return {
            'total_messages': 0,
            'total_translations': 0,
            'total_photos': 0,
            'total_documents': 0,
            'total_errors': 0,
            'start_date': datetime.now().isoformat(),
            'last_activity': None
        }
    
    def _save_stats(self):
        """Salva as estatísticas no arquivo"""
        try:
            with open(self.stats_file, 'w', encoding='utf-8') as f:
                json.dump(self.stats, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"Erro ao salvar estatísticas: {e}")
    
    def increment_messages(self):
        """Incrementa contador de mensagens"""
        self.stats['total_messages'] += 1
        self.stats['last_activity'] = datetime.now().isoformat()
        self._save_stats()
    
    def increment_translations(self):
        """Incrementa contador de traduções"""
        self.stats['total_translations'] += 1
        self._save_stats()
    
    def increment_photos(self):
        """Incrementa contador de fotos"""
        self.stats['total_photos'] += 1
        self._save_stats()
    
    def increment_documents(self):
        """Incrementa contador de documentos"""
        self.stats['total_documents'] += 1
        self._save_stats()
    
    def increment_errors(self):
        """Incrementa contador de erros"""
        self.stats['total_errors'] += 1
        self._save_stats()
    
    def get_stats(self) -> Dict[str, Any]:
        """Retorna as estatísticas atuais"""
        return self.stats.copy()
    
    def print_stats(self):
        """Imprime as estatísticas"""
        print("\n=== Estatísticas do Bot ===")
        print(f"Total de mensagens: {self.stats['total_messages']}")
        print(f"Total de traduções: {self.stats['total_translations']}")
        print(f"Total de fotos: {self.stats['total_photos']}")
        print(f"Total de documentos: {self.stats['total_documents']}")
        print(f"Total de erros: {self.stats['total_errors']}")
        print(f"Iniciado em: {self.stats['start_date']}")
        print(f"Última atividade: {self.stats['last_activity']}")
        print("=" * 30)

def format_message_info(message) -> str:
    """Formata informações de uma mensagem para log"""
    user = message.from_user
    chat = message.chat
    
    return (
        f"Usuário: {user.first_name} {user.last_name or ''} (@{user.username or 'N/A'}) "
        f"| Chat: {chat.title or chat.first_name or 'N/A'} ({chat.id}) "
        f"| Tipo: {message.content_type}"
    )

def sanitize_text(text: str, max_length: int = 100) -> str:
    """Sanitiza texto para logs"""
    if not text:
        return "N/A"
    
    # Remover quebras de linha e espaços extras
    text = ' '.join(text.split())
    
    # Truncar se necessário
    if len(text) > max_length:
        text = text[:max_length] + "..."
    
    return text

def is_valid_group_id(group_id: int) -> bool:
    """Verifica se um ID de grupo é válido"""
    # IDs de grupos no Telegram são negativos e têm pelo menos 10 dígitos
    return group_id < 0 and len(str(abs(group_id))) >= 10

