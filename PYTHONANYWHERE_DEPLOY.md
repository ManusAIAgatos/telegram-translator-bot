# 🚀 Guia de Deploy no PythonAnywhere

Este guia detalha como configurar e rodar seu Bot de Tradução do Telegram no PythonAnywhere, uma plataforma de hospedagem de Python baseada em nuvem.

## Pré-requisitos

- Uma conta no [PythonAnywhere](https://www.pythonanywhere.com/). Uma conta 


gratuita (Hacker) é suficiente para começar.
- Seu token do bot do Telegram (obtido via @BotFather).
- A chave da API do OpenRouter (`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`).
- Os IDs dos grupos de origem e destino (que você configurará via comandos `/role source` e `/role target` no Telegram).

## Passo a Passo para o Deploy

### 1. Preparar o Ambiente no PythonAnywhere

1.  **Faça login** na sua conta PythonAnywhere.
2.  Vá para a aba **"Consoles"** e clique em **"Bash"** para abrir um novo console.

### 2. Clonar o Repositório do Bot

No console Bash, clone o repositório do GitHub:

```bash
git clone https://github.com/ManusAIAgatos/telegram-translator-bot.git
cd telegram-translator-bot
```

### 3. Criar e Ativar um Ambiente Virtual

É uma boa prática usar um ambiente virtual para isolar as dependências do seu projeto.

```bash
mkdir ~/.virtualenvs
python3.9 -m venv ~/.virtualenvs/telegram_bot_env
source ~/.virtualenvs/telegram_bot_env/bin/activate
```

Você verá `(telegram_bot_env)` no início da linha de comando, indicando que o ambiente virtual está ativo.

### 4. Instalar as Dependências

Com o ambiente virtual ativo, instale as bibliotecas necessárias:

```bash
pip install -r requirements.txt
```

### 5. Configurar as Variáveis de Ambiente (.env)

O PythonAnywhere não permite que você crie um arquivo `.env` diretamente na raiz do seu diretório de usuário para fins de segurança em contas gratuitas. No entanto, você pode criar o arquivo `.env` dentro do diretório do seu projeto (`telegram-translator-bot/`).

No console Bash, navegue até o diretório do bot e crie o arquivo `.env`:

```bash
cd telegram-translator-bot
nano .env
```

Cole o seguinte conteúdo no arquivo `nano` (substitua `SEU_TOKEN_DO_BOT_AQUI` pelo seu token real do Telegram):

```env
TELEGRAM_BOT_TOKEN=SEU_TOKEN_DO_BOT_AQUI

# IDs dos grupos (serão configurados via comandos /role source e /role target)
SOURCE_GROUP_ID=0
TARGET_GROUP_ID=0

# Configurações de idioma
SOURCE_LANGUAGE=pt
TARGET_LANGUAGE=en

# Configurações avançadas (opcional)
OPENAI_MODEL=deepseek/deepseek-chat-v3-0324:free
OPENAI_MAX_TOKENS=1000
OPENAI_TEMPERATURE=0.3
LOG_LEVEL=INFO

# OpenRouter API
OPENROUTER_API_KEY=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
OPENROUTER_BASE_URL=https://openrouter.ai/api/v1
```

Para salvar e sair do `nano`:
1. Pressione `Ctrl + O` (para Write Out)
2. Pressione `Enter`
3. Pressione `Ctrl + X` (para Exit)

### 6. Configurar os IDs dos Grupos via Telegram

Agora que o bot tem seu token, você pode configurá-lo usando os comandos no Telegram:

1.  **Adicione o bot** aos grupos que você deseja usar como origem e destino.
2.  No grupo que será a **origem**, envie: `/role source`
3.  No grupo que será o **destino**, envie: `/role target`
4.  O bot responderá confirmando a configuração de cada grupo.

### 7. Rodar o Bot como um Always-on Task

Para que o bot funcione continuamente, você precisa configurá-lo como uma "Always-on task" no PythonAnywhere.

1.  Vá para a aba **"Tasks"** no seu dashboard do PythonAnywhere.
2.  Role para baixo até a seção **"Always-on tasks"**.
3.  Clique em **"Add a new always-on task"**.
4.  No campo **"Command"**, insira o seguinte:
    ```bash
    /home/SEU_USUARIO/.virtualenvs/telegram_bot_env/bin/python /home/SEU_USUARIO/telegram-translator-bot/run_bot.py
    ```
    **Substitua `SEU_USUARIO` pelo seu nome de usuário do PythonAnywhere.**
5.  Clique em **"Create"**.

O PythonAnywhere iniciará seu bot e o manterá rodando. Você pode verificar os logs da tarefa na mesma página para ver se há erros.

### 8. Verificar os Logs

Para verificar se o bot está funcionando corretamente e ver as mensagens de log:

1.  Vá para a aba **"Tasks"**.
2.  Ao lado da sua tarefa Always-on, você verá um link para o **"Log file"**.
3.  Clique nele para ver a saída do seu bot.

### 9. Testar o Bot

Envie uma mensagem no seu grupo de origem no Telegram e verifique se a tradução aparece no grupo de destino.

## Solução de Problemas Comuns

-   **Bot não inicia na tarefa Always-on:** Verifique o caminho para o interpretador Python e para o script `run_bot.py` no comando da tarefa. Certifique-se de que o ambiente virtual está correto.
-   **Erros de dependência:** Verifique se todas as dependências foram instaladas corretamente (`pip install -r requirements.txt`).
-   **Erros de API (Telegram ou OpenRouter):** Verifique se seus tokens e chaves estão corretos no arquivo `.env`.
-   **Bot não traduz:** Verifique se os IDs dos grupos de origem e destino foram configurados corretamente usando os comandos `/role` no Telegram. Certifique-se de que o bot é administrador em ambos os grupos.
-   **Logs vazios:** Certifique-se de que o bot está realmente rodando. Se o comando da tarefa estiver incorreto, ele pode não iniciar.

---

Com este guia, você deve ser capaz de colocar seu bot de tradução no ar no PythonAnywhere com sucesso!

