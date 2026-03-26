# API Spec

## GET /health

- Metodo: `GET`
- Path: `/health`
- Payload: ninguno
- Respuesta esperada: `{"status":"ok"}`
- Observacion: healthcheck local del backend.

## POST /findings

- Metodo: `POST`
- Path: `/findings`
- Payload esperado:

```json
{
  "top_deudores": [
    {
      "cliente": "Distribuidora Centro",
      "monto": 320000,
      "dias_vencido": 22,
      "chat_id": "opcional"
    }
  ],
  "warnings": [
    {
      "code": "mixed_amount_parsing_warning",
      "message": "texto",
      "details": {}
    }
  ]
}
```

- Respuesta esperada: `{"summary":"..."}`
- Observaciones:
  - Guarda `last_findings` en memoria.
  - Llama a `build_summary(payload)`.
  - Envia el summary a Telegram.

## POST /telegram/webhook

- Metodo: `POST`
- Path: `/telegram/webhook`
- Payload visible en el codigo:

```json
{
  "message": {
    "text": "preparar mensajes"
  }
}
```

- Respuesta esperada: `{"status":"ok"}`
- Observaciones:
  - Activa logica solo si `message.text` contiene alguna palabra clave visible en el codigo.
  - Usa `last_findings` ya cargados.
  - Si hay deudores, envia un mensaje por cliente.

## Notas importantes

- No hay otros endpoints visibles en `backend/main.py`.
- No se documentan endpoints inexistentes.
