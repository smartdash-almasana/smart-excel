# poc-agente-pyme

## Backend

Crear un archivo `.env.local` en la raíz del proyecto (smartexcel) con las siguientes variables (opcional para recibir alertas en Telegram):

```env
TELEGRAM_BOT_TOKEN=tu_token_aqui
TELEGRAM_CHAT_ID=tu_chat_id_aqui
```

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

## Agente

```bash
cd agent
pip install -r requirements.txt
python run_agent.py
```

## Telegram Webhook

Para que Telegram pueda enviar mensajes al webhook local, necesitas exponer el puerto 8000 a internet.

1. Instalar y ejecutar ngrok: `ngrok http 8000`
2. Configurar el webhook de tu bot usando la URL de ngrok:
   `curl "https://api.telegram.org/bot<TELEGRAM_BOT_TOKEN>/setWebhook?url=<NGROK_URL>/telegram/webhook"`
3. Enviar "preparar mensajes" al bot en Telegram.
