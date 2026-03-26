# File Manifest

## Codigo

| Archivo | Que hace |
| --- | --- |
| `agent/excel_reader.py` | Lector real de Excel, ranking de deudores y warnings. |
| `agent/run_agent.py` | Runner simple sobre `agent/data/cobranzas.xlsx`. |
| `agent/run_pipeline_local.py` | Orquestador local para uno o varios Excel. |
| `agent/sender.py` | HTTP client hacia el backend. |
| `backend/main.py` | API FastAPI y envio a Telegram. |
| `backend/schemas.py` | Modelos `DebtItem`, `WarningItem`, `FindingsInput`. |
| `backend/services.py` | Construccion del summary final. |

## Configuracion

| Archivo | Que hace |
| --- | --- |
| `agent/requirements.txt` | Dependencias Python del agent. |
| `backend/requirements.txt` | Dependencias Python del backend. |
| `.gitignore` | Higiene operativa local. |

## Datos de prueba

| Archivo | Que hace |
| --- | --- |
| `agent/data/cobranzas.xlsx` | Excel base de cobranzas confirmado. |
| `test_pack_excel_poc/*.xlsx` | Pack de pruebas borde del MVP. |

## Artefactos de salida

| Archivo | Que hace |
| --- | --- |
| `agent/output/reporte_operativo.txt` | Reporte operativo del pipeline local. |
| `agent/output/campaign_pack_report.txt` | Evidencia consolidada de campaña. |
| `agent/output/campaign_edge07_report.txt` | Evidencia consolidada del caso 07. |

## Documentacion

| Archivo | Para que sirve |
| --- | --- |
| `README.md` | Documento principal del proyecto. |
| `ESTADO_ACTUAL.md` | Estado vivo y baseline operativo. |
| `INVENTARIO_OPERATIVO.md` | Inventario minimo de continuidad. |
| `COMANDOS_OPERATIVOS.md` | Comandos de arranque y verificacion. |
| `docs/PRODUCT_INTENT.md` | Proposito y limites del PoC. |
| `docs/ARCHITECTURE.md` | Mapa de componentes y flujo real. |
| `docs/API_SPEC.md` | Contrato visible de la API. |
| `docs/OPERATIONAL_RUNBOOK.md` | Guia de ejecucion y verificacion. |
| `docs/SPEC_DRIVEN_BASELINE.md` | Baseline funcional y decisiones implicitas. |
| `docs/FILE_MANIFEST.md` | Inventario de archivos utiles. |
