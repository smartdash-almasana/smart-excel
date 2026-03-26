import os
import requests
from fastapi import FastAPI, Request
from dotenv import load_dotenv

from schemas import FindingsInput
from services import build_summary

env_path = os.path.join(os.path.dirname(__file__), "..", "..", ".env.local")
load_dotenv(dotenv_path=env_path)

app = FastAPI()

last_findings = None

def send_to_telegram(text: str, chat_id: str | None = None) -> None:
    bot_token = os.getenv("TELEGRAM_BOT_TOKEN")
    chat_id_final = chat_id or os.getenv("TELEGRAM_CHAT_ID")
    
    if not bot_token or not chat_id_final:
        print("WARNING: TELEGRAM_BOT_TOKEN o TELEGRAM_CHAT_ID no están definidos. Omitiendo envío a Telegram.")
        return
        
    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    payload = {
        "chat_id": chat_id_final,
        "text": text
    }
    
    try:
        response = requests.post(url, json=payload, timeout=10)
        response.raise_for_status()
        print("Mensaje enviado a Telegram correctamente.")
        print(f"Telegram API Response: {response.status_code}")
    except Exception as e:
        print(f"WARNING: Error al enviar mensaje a Telegram: {e}")

@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/findings")
def receive_findings(payload: FindingsInput) -> dict:
    global last_findings
    last_findings = payload
    summary = build_summary(payload)
    print(summary)
    send_to_telegram(summary)
    return {"summary": summary}

@app.post("/telegram/webhook")
async def telegram_webhook(request: Request):
    try:
        data = await request.json()
        if "message" in data and "text" in data["message"]:
            text = data["message"]["text"].lower().strip()
            keywords = ["preparar mensajes", "prepara mensajes", "cobrar", "generar borradores"]
            if any(k in text for k in keywords):
                global last_findings
                if last_findings is None or not hasattr(last_findings, 'top_deudores') or not last_findings.top_deudores:
                    send_to_telegram("No tengo deudas recientes cargadas para preparar borradores.")
                else:
                    for item in last_findings.top_deudores:
                        monto = getattr(item, 'monto', 0)
                        cliente = getattr(item, 'cliente', 'Desconocido')
                        chat_id = getattr(item, 'chat_id', None)
                        msg = f"Cliente: {cliente}\nMensaje:\nHola, te escribo por la factura pendiente de ${monto:.0f} que figura vencida. ¿Podés confirmarme fecha de pago?"
                        send_to_telegram(msg, chat_id=chat_id)
    except Exception as e:
        print(f"Error procesando webhook: {e}")
    return {"status": "ok"}
