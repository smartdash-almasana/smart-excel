# Comandos operativos mínimos

## Backend

cd /d E:\BuenosPasos\smartexcel\poc-agente-pyme\backend
python -m uvicorn main:app --host 127.0.0.1 --port 8000

## Pipeline local

cd /d E:\BuenosPasos\smartexcel\poc-agente-pyme\agent
python run_pipeline_local.py --excel data/cobranzas.xlsx

## Archivos de continuidad a verificar
- agent/excel_reader.py
- agent/run_pipeline_local.py
- backend/main.py
- backend/schemas.py
- backend/services.py
- agent/data/cobranzas.xlsx
- agent/output/reporte_operativo.txt
- agent/output/campaign_pack_report.txt
- agent/output/campaign_edge07_report.txt

## Regla actual
No reabrir teoría.
No mezclar otros repos.
No tocar infraestructura sin instrucción explícita.
