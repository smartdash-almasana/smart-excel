# Operational Runbook

## Prerequisitos minimos

- Python instalado.
- Dependencias instaladas en `agent/requirements.txt` y `backend/requirements.txt`.
- `.env.local` en la raiz del repo con variables de Telegram si se quiere envio real.

## Comandos exactos de arranque

Backend:

```bash
cd /d E:\BuenosPasos\smartexcel\poc-agente-pyme\backend
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

Pipeline local:

```bash
cd /d E:\BuenosPasos\smartexcel\poc-agente-pyme\agent
python run_pipeline_local.py --excel data/cobranzas.xlsx
```

## Orden recomendado

1. Levantar backend.
2. Verificar `Application startup complete`.
3. Ejecutar pipeline local.
4. Revisar `agent/output/reporte_operativo.txt`.

## Archivos de entrada usados

- `agent/data/cobranzas.xlsx`
- archivos del pack `test_pack_excel_poc/*.xlsx`

## Outputs generados

- stdout del pipeline.
- `agent/output/reporte_operativo.txt`
- `agent/output/campaign_pack_report.txt`
- `agent/output/campaign_edge07_report.txt`

## Verificacion minima

- `GET /health` responde `{"status":"ok"}`.
- `POST /findings` responde `200` con `summary`.
- `POST /telegram/webhook` responde `200` con `{"status":"ok"}`.

## Errores operativos previsibles

- Puerto `8000` ocupado por un uvicorn previo.
- Falta de `.env.local` o de variables de Telegram.
- Excel con encabezados no reconocibles.
- Excel con semantica por color fuera del alcance.
- Montos ambiguos o no parseables.

## Checklist de continuidad

- [ ] Backend levantado en `127.0.0.1:8000`
- [ ] `agent/data/cobranzas.xlsx` procesado
- [ ] `agent/output/reporte_operativo.txt` actualizado
- [ ] `warnings` visibles cuando corresponda
- [ ] Telegram sin romperse por cambios de payload
