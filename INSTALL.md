# 🚀 Guia de Instalação Rápida

## ⚡ Instalação em 5 Minutos

### 1. Preparar o Bot no Telegram (2 min)

1. Abra o Telegram
2. Procure por `@BotFather`
3. Digite `/newbot`
4. Escolha um nome: `Meu Bot Tradutor`
5. Escolha um username: `meu_bot_tradutor_bot`
6. **COPIE O TOKEN** que aparece (algo como `1234567890:ABCdefGHI...`)

### 2. Instalar Dependências (1 min)

```bash
pip3 install python-telegram-bot openai python-dotenv
```

### 3. Configurar o Bot (1 min)

```bash
python3 run_bot.py setup
```

Quando solicitado:
- Cole o token do bot
- Deixe os IDs dos grupos como estão por enquanto
- Escolha os idiomas (ex: `pt` para português, `en` para inglês)

### 4. Configurar IDs dos Grupos via Comandos (1 min)

1. **Adicione o bot aos seus grupos** (tanto origem quanto destino)
2. No grupo que será a **origem**, envie: `/role source`
3. No grupo que será o **destino**, envie: `/role target`
4. O bot confirmará a configuração.

### 5. Iniciar o Bot (30 seg)

```bash
python3 run_bot.py
```

## ✅ Teste Rápido

1. Envie uma mensagem no grupo de origem
2. Verifique se a tradução aparece no grupo de destino
3. Digite `/stats` em qualquer grupo para ver estatísticas

## 🆘 Se Algo Der Errado

```bash
python3 run_bot.py test
```

Este comando mostra exatamente o que está funcionando e o que precisa ser corrigido.

## 📱 Exemplo Prático

**Cenário**: Você tem um grupo em português e quer traduzir tudo para inglês

1. **Grupo de Origem**: "Família Brasil" (português)
2. **Grupo de Destino**: "Family International" (inglês)
3. **Configuração**:
   ```env
   SOURCE_LANGUAGE=pt
   TARGET_LANGUAGE=en
   SOURCE_GROUP_ID=-1001111111111  # ID do "Família Brasil"
   TARGET_GROUP_ID=-1002222222222  # ID do "Family International"
   ```

**Resultado**: Toda mensagem enviada em "Família Brasil" será traduzida e enviada para "Family International"

## 🎯 Dicas Importantes

- ✅ **Adicione o bot como ADMINISTRADOR** nos grupos
- ✅ **Use grupos privados** para maior segurança
- ✅ **Teste primeiro** com grupos pequenos
- ✅ **Monitore os logs** para ver se está funcionando

## 🔄 Comandos Úteis

```bash
# Ver se está tudo funcionando
python3 run_bot.py test

# Ver estatísticas
python3 run_bot.py stats

# Reconfigurar tudo
python3 run_bot.py setup

# Parar o bot
Ctrl + C
```

---

**🎉 Pronto! Seu bot está traduzindo automaticamente entre grupos!**

