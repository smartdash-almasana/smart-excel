# Estado actual de poc-agente-pyme

## Alcance actual
Trabajar solo sobre este módulo local:
`E:\BuenosPasos\smartexcel\poc-agente-pyme`

No hay repositorio Git activo en este árbol.
Se trata de una copia suelta no versionada.

## Código a preservar
### agent
- excel_reader.py
- run_pipeline_local.py
- run_agent.py
- sender.py
- requirements.txt
- data/cobranzas.xlsx

### backend
- main.py
- schemas.py
- services.py
- requirements.txt

## Artefactos preservados por continuidad
### output
- output/reporte_operativo.txt
- output/campaign_pack_report.txt
- output/campaign_edge07_report.txt

## Limpieza ya consolidada
No hay `__pycache__` en `agent` ni en `backend`.
No hay archivos `.log` activos en `backend`.

## Criterio operativo actual
No reabrir teoría.
No mezclar otros repos.
No tocar infraestructura.
Prioridad actual: continuidad estricta, limpieza mínima, documentación mínima, preparación para reconstruir control del estado sin romper el hilo de trabajo.
