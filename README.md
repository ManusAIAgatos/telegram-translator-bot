# 🤖 Bot de Tradução do Telegram

Um bot inteligente que monitora mensagens de um grupo do Telegram e traduz automaticamente para outro grupo usando IA (OpenAI GPT-4) para manter o contexto e naturalidade das traduções.

## ✨ Funcionalidades

- **Tradução Inteligente**: Usa OpenAI GPT-4 para traduções contextuais e naturais
- **Suporte a Múltiplos Tipos de Mídia**: Texto, fotos, documentos e vídeos com legendas
- **Cache de Traduções**: Evita retraduções desnecessárias
- **Sistema de Logs**: Registro detalhado de todas as atividades
- **Estatísticas**: Acompanhe o desempenho do bot
- **Configuração Simples**: Scripts automatizados para configuração
- **Detecção Automática de Grupos**: Ferramenta para obter IDs dos grupos facilmente

## 🚀 Instalação Rápida

### Pré-requisitos

- Python 3.9 ou superior
- Conta no Telegram
- Token de bot do Telegram (obtido via @BotFather)
- Chave da API OpenAI (já configurada no ambiente)

### Passo a Passo

1. **Clone ou baixe o projeto**
   ```bash
   # Se você tem o código, navegue até a pasta
   cd telegram_translator_bot
   ```

2. **Instale as dependências**
   ```bash
   pip3 install -r requirements.txt
   ```

3. **Configure o bot**
   ```bash
   python3 run_bot.py setup
   ```

4. **Configure os IDs dos grupos via comandos no Telegram**
   - Adicione o bot aos grupos de origem e destino.
   - No grupo que será a **origem**, envie: `/role source`
   - No grupo que será o **destino**, envie: `/role target`
   - O bot confirmará a configuração.

5. **Teste a configuração**
   ```bash
   python3 run_bot.py test
   ```

6. **Inicie o bot**
   ```bash
   python3 run_bot.py
   ```

## 📋 Configuração Detalhada

### 1. Criando o Bot no Telegram

1. Abra o Telegram e procure por `@BotFather`
2. Digite `/newbot` e siga as instruções
3. Escolha um nome e username para seu bot
4. Copie o token fornecido

### 2. Configurando o Arquivo .env

O arquivo `.env` contém as configurações essenciais do bot. Ele será criado e preenchido parcialmente pelo script `setup.py`.

```env
# Token do bot (obrigatório)
TELEGRAM_BOT_TOKEN=SEU_TOKEN_DO_BOT_AQUI

# IDs dos grupos (serão configurados via comandos /role source e /role target)
SOURCE_GROUP_ID=0
TARGET_GROUP_ID=0

# Configurações de idioma
SOURCE_LANGUAGE=pt  # Idioma de origem
TARGET_LANGUAGE=en  # Idioma de destino

# Configurações avançadas (opcional)
OPENAI_MODEL=deepseek/deepseek-chat-v3-0324:free
OPENAI_MAX_TOKENS=1000
OPENAI_TEMPERATURE=0.3
LOG_LEVEL=INFO


```

### 3. Idiomas Suportados

| Código | Idioma |
|--------|--------|
| pt | Português |
| en | Inglês |
| es | Espanhol |
| fr | Francês |
| de | Alemão |
| it | Italiano |
| ru | Russo |
| ja | Japonês |
| ko | Coreano |
| zh | Chinês |

## 🎯 Como Usar

### Comandos Disponíveis

```bash
# Iniciar o bot
python3 run_bot.py

# Configurar o bot
python3 run_bot.py setup

# Testar configuração
python3 run_bot.py test

# Obter IDs dos grupos
python3 run_bot.py getids

# Ver estatísticas
python3 run_bot.py stats

# Limpar cache de traduções
python3 run_bot.py clear-cache

# Mostrar ajuda
python3 run_bot.py help
```

### Funcionamento

1. **Monitoramento**: O bot monitora todas as mensagens do grupo de origem
2. **Tradução**: Cada mensagem é traduzida usando IA para manter contexto
3. **Reenvio**: A tradução é enviada para o grupo de destino
4. **Tipos Suportados**:
   - Mensagens de texto
   - Fotos com legendas
   - Documentos com legendas
   - Vídeos com legendas

### Comandos do Bot

Dentro do Telegram, você pode usar:

- `/stats` - Mostra estatísticas do bot (mensagens traduzidas, erros, etc.)

## 📁 Estrutura do Projeto

```
telegram_translator_bot/
├── .env                        # Configurações (você precisa criar)
├── requirements.txt            # Dependências Python
├── README.md                  # Esta documentação
├── run_bot.py                 # Script principal de execução
├── setup.py                   # Script de configuração
├── get_group_ids.py          # Script para obter IDs dos grupos
├── test_bot.py               # Script de testes
├── config.py                 # Configurações do bot
├── utils.py                  # Utilitários (cache, logs, estatísticas)
├── translator_bot.py         # Bot básico
├── enhanced_translator_bot.py # Bot com funcionalidades avançadas
├── logs/                     # Pasta de logs (criada automaticamente)
├── translation_cache.json    # Cache de traduções (criado automaticamente)
└── message_stats.json        # Estatísticas (criado automaticamente)
```

## 🔧 Configuração Avançada

### Personalizando a Tradução

Você pode ajustar o comportamento da tradução editando as configurações no arquivo `.env`:

- `OPENAI_MODEL`: Modelo da OpenAI (gpt-4, gpt-3.5-turbo)
- `OPENAI_MAX_TOKENS`: Máximo de tokens por tradução
- `OPENAI_TEMPERATURE`: Criatividade da tradução (0.0-1.0)

### Logs

Os logs são salvos na pasta `logs/` com o formato:
- `translator_bot_YYYYMMDD.log`

### Cache

O sistema de cache evita retraduções desnecessárias:
- Arquivo: `translation_cache.json`
- Para limpar: `python3 run_bot.py clear-cache`

### Estatísticas

As estatísticas são salvas em `message_stats.json` e incluem:
- Total de mensagens processadas
- Total de traduções realizadas
- Total de fotos e documentos
- Total de erros
- Data de início e última atividade

## 🛠️ Solução de Problemas

### Problemas Comuns

1. **"Token não configurado"**
   - Execute `python3 run_bot.py setup`
   - Verifique se o token está correto no arquivo `.env`

2. **"Grupo não acessível"**
   - Certifique-se de que o bot foi adicionado aos grupos
   - Verifique se os IDs dos grupos estão corretos
   - Use `python3 run_bot.py getids` para obter os IDs corretos

3. **"Erro na tradução"**
   - Verifique sua conexão com a internet
   - Verifique se a chave da OpenAI está funcionando

4. **Bot não responde**
   - Execute `python3 run_bot.py test` para diagnosticar
   - Verifique os logs na pasta `logs/`

### Testando o Bot

Execute os testes para verificar se tudo está funcionando:

```bash
python3 run_bot.py test
```

Este comando verifica:
- ✅ Configuração válida
- ✅ Conexão com Telegram
- ✅ Conexão com OpenAI
- ✅ Acesso aos grupos
- ✅ Sistema de cache

## 📊 Monitoramento

### Visualizando Estatísticas

```bash
python3 run_bot.py stats
```

### Logs em Tempo Real

```bash
tail -f logs/translator_bot_$(date +%Y%m%d).log
```

## 🔒 Segurança

- **Nunca compartilhe** seu token do bot
- **Mantenha seguro** o arquivo `.env`
- **Use grupos privados** para maior segurança
- **Monitore os logs** regularmente

## 🤝 Contribuindo

Este bot foi criado para ser simples e eficaz. Sugestões de melhorias:

1. Suporte a mais tipos de mídia
2. Interface web para configuração
3. Suporte a múltiplos grupos
4. Tradução bidirecional
5. Integração com outros serviços de tradução

## 📄 Licença

Este projeto é fornecido como está, para uso educacional e pessoal.

## 🆘 Suporte

Se você encontrar problemas:

1. Execute `python3 run_bot.py test` para diagnóstico
2. Verifique os logs na pasta `logs/`
3. Consulte a seção "Solução de Problemas" acima
4. Verifique se todas as dependências estão instaladas

---

**Desenvolvido com ❤️ para facilitar a comunicação entre idiomas!**

