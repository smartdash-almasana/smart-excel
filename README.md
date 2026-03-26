# poc-agente-pyme

PoC local de cobranzas con dos piezas:
- `agent`: lee Excel locales, normaliza hallazgos y arma el payload de salida.
- `backend`: recibe hallazgos, arma el resumen operativo y lo manda a Telegram.

Documentacion de continuidad:
- [ESTADO_ACTUAL.md](./ESTADO_ACTUAL.md)
- [INVENTARIO_OPERATIVO.md](./INVENTARIO_OPERATIVO.md)
- [COMANDOS_OPERATIVOS.md](./COMANDOS_OPERATIVOS.md)
- [docs/PRODUCT_INTENT.md](./docs/PRODUCT_INTENT.md)
- [docs/ARCHITECTURE.md](./docs/ARCHITECTURE.md)
- [docs/API_SPEC.md](./docs/API_SPEC.md)
- [docs/OPERATIONAL_RUNBOOK.md](./docs/OPERATIONAL_RUNBOOK.md)
- [docs/SPEC_DRIVEN_BASELINE.md](./docs/SPEC_DRIVEN_BASELINE.md)
- [docs/FILE_MANIFEST.md](./docs/FILE_MANIFEST.md)

## Gobernanza documental

- [Antigravity Index](../.antigravity/README.md)
- [Rules Index](../.antigravity/rules/README.md)
- [Knowledge Index](../.antigravity/knowledge/README.md)
- [Specs Index](../.antigravity/specs/README.md)

## Que es poc-agente-pyme

Es un modulo local de prueba para cargar Excel de cobranzas, sacar deudores prioritarios y enviar un resumen por Telegram. El flujo real visible en el repo conecta:
- archivos Excel locales,
- un lector en `agent/`,
- un backend FastAPI en `backend/`,
- salida por Telegram via API HTTP.

## Alcance exacto actual

Confirmado por codigo y ejecuciones:
- No usa Google Drive.
- No usa Gmail.
- No usa OneDrive.
- No agrega IA.
- No reestructura el pipeline.
- Trabaja con Excel locales del repo y con el backend local.
- El caso `05_color_como_dato.xlsx` queda fuera de alcance del MVP actual y devuelve un summary de limitacion.
- El caso `07_formulas_ocultos.xlsx` queda operativo con warnings.

## Estructura del proyecto

```text
poc-agente-pyme/
├─ agent/
│  ├─ excel_reader.py
│  ├─ run_agent.py
│  ├─ run_pipeline_local.py
│  ├─ sender.py
│  ├─ requirements.txt
│  ├─ data/cobranzas.xlsx
│  └─ output/
├─ backend/
│  ├─ main.py
│  ├─ schemas.py
│  ├─ services.py
│  └─ requirements.txt
├─ docs/
├─ ESTADO_ACTUAL.md
├─ INVENTARIO_OPERATIVO.md
├─ COMANDOS_OPERATIVOS.md
└─ README.md
```

## Flujo operativo real

Flujo principal confirmado:
1. Un Excel local se procesa con `agent/excel_reader.py`.
2. `agent/run_pipeline_local.py` toma uno o varios Excel y llama a `agent/sender.py`.
3. `sender.py` hace `POST /findings` al backend.
4. `backend/main.py` recibe el payload en `receive_findings`.
5. `backend/services.py` arma el `summary`.
6. `backend/main.py` manda ese resumen por Telegram con `send_to_telegram`.
7. El pipeline local guarda un reporte operativo en `agent/output/reporte_operativo.txt`.

Flujo alterno confirmado:
- `POST /telegram/webhook` acepta un mensaje de Telegram con `message.text`.
- Si el texto contiene `preparar mensajes`, `prepara mensajes`, `cobrar` o `generar borradores`, usa `last_findings` y genera mensajes por cliente.

## Backend: endpoints y proposito

| Metodo | Path | Proposito |
| --- | --- | --- |
| `GET` | `/health` | Healthcheck local. |
| `POST` | `/findings` | Recibe `FindingsInput`, arma summary y lo envia a Telegram. |
| `POST` | `/telegram/webhook` | Recibe eventos de Telegram y dispara mensajes por cliente cuando detecta palabras clave. |

## Agent: scripts y proposito

| Archivo | Proposito |
| --- | --- |
| `agent/excel_reader.py` | Lee Excel, normaliza encabezados, calcula top deudores y emite warnings estructuradas. |
| `agent/run_agent.py` | Runner simple sobre `agent/data/cobranzas.xlsx` que publica al backend. |
| `agent/run_pipeline_local.py` | Runner operativo local para uno o varios Excel; genera `agent/output/reporte_operativo.txt`. |
| `agent/sender.py` | Envia el dict de hallazgos al backend por HTTP. |

## Como ejecutar backend

```bash
cd /d E:\BuenosPasos\smartexcel\poc-agente-pyme\backend
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

## Como ejecutar pipeline local

```bash
cd /d E:\BuenosPasos\smartexcel\poc-agente-pyme\agent
python run_pipeline_local.py --excel data/cobranzas.xlsx
```

Para probar varios archivos:

```bash
python run_pipeline_local.py --excel data/cobranzas.xlsx --excel ..\..\test_pack_excel_poc\07_formulas_ocultos.xlsx --excel ..\..\test_pack_excel_poc\05_color_como_dato.xlsx
```

## Archivos clave a preservar

- `agent/excel_reader.py`
- `agent/run_pipeline_local.py`
- `agent/run_agent.py`
- `agent/sender.py`
- `agent/data/cobranzas.xlsx`
- `backend/main.py`
- `backend/schemas.py`
- `backend/services.py`
- `ESTADO_ACTUAL.md`
- `INVENTARIO_OPERATIVO.md`
- `COMANDOS_OPERATIVOS.md`
- `docs/*`
- `agent/output/reporte_operativo.txt`
- `agent/output/campaign_pack_report.txt`
- `agent/output/campaign_edge07_report.txt`

## Limitaciones y lo que no esta resuelto

- `05_color_como_dato.xlsx` depende de semantica por color y el MVP lo trata como fuera de alcance.
- `07_formulas_ocultos.xlsx` puede emitir warnings por filas ocultas y formulas no relevantes.
- Los montos ambiguos se marcan con warning y el lector usa solo valores interpretables.
- El flujo no integra Drive, Gmail ni subida automatica a nube.
- `POST /telegram/webhook` no reemplaza el backend principal; solo actua sobre `last_findings` ya cargados.

## Estado actual del repositorio y baseline

- Repo Git inicializado localmente.
- Branch actual: `main`.
- Remote: `origin` apuntando a `https://github.com/smartdash-almasana/smart-excel.git`.
- Baseline confirmado: `c90be39`.
- Estado local verificado: limpio.

## Regla de trabajo

- No reabrir teoria.
- No mezclar otros repos.
- No tocar infraestructura sin instruccion explicita.
