# Architecture

## Mapa de componentes

- `agent/excel_reader.py`
  - lee Excel,
  - normaliza columnas,
  - calcula top deudores,
  - agrega warnings estructuradas.
- `agent/run_pipeline_local.py`
  - orquesta uno o varios Excel,
  - llama al backend,
  - guarda `agent/output/reporte_operativo.txt`.
- `agent/sender.py`
  - publica el dict de hallazgos con `requests.post`.
- `backend/main.py`
  - expone `/health`, `/findings` y `/telegram/webhook`.
  - guarda `last_findings` en memoria.
  - envia Telegram via HTTP.
- `backend/services.py`
  - construye el summary final.
- `backend/schemas.py`
  - define `DebtItem`, `WarningItem` y `FindingsInput`.

## Relacion agent <-> backend

`agent` prepara el payload y `backend` decide el texto final que se manda a Telegram. El backend no lee Excel directamente.

## Flujo de datos real observado

1. Excel local.
2. `get_top_debtors(...)`.
3. `send_findings(...)` a `POST /findings`.
4. `build_summary(...)`.
5. `send_to_telegram(...)`.
6. `agent/output/reporte_operativo.txt`.

Flujo alterno:
1. Telegram manda `message.text`.
2. `POST /telegram/webhook`.
3. `last_findings`.
4. Mensajes por cliente.

## Archivos y scripts involucrados

- `agent/run_agent.py`
- `agent/run_pipeline_local.py`
- `agent/excel_reader.py`
- `agent/sender.py`
- `backend/main.py`
- `backend/services.py`
- `backend/schemas.py`

## Supuestos operativos visibles

- El backend corre localmente en `127.0.0.1:8000`.
- `main.py` carga `.env.local` desde la raiz del repo.
- Telegram usa `TELEGRAM_BOT_TOKEN` y `TELEGRAM_CHAT_ID`.
- `chat_id` puede venir por item o caer en el fallback global.
- `warnings` viajan dentro del payload de `FindingsInput`.

## Dependencias Python

Agent:
- `pandas`
- `requests`
- `openpyxl`
- `python-dotenv`

Backend:
- `fastapi`
- `uvicorn`
- `pydantic`
- `python-dotenv`
- `requests`

## Diagrama ASCII

```text
Excel local
  -> agent/excel_reader.py
  -> agent/run_pipeline_local.py
  -> agent/sender.py
  -> POST /findings
  -> backend/main.py
  -> backend/services.py
  -> summary
  -> send_to_telegram
  -> Telegram API

Telegram message
  -> POST /telegram/webhook
  -> backend/main.py
  -> last_findings
  -> send_to_telegram por cliente
  -> Telegram API
```
