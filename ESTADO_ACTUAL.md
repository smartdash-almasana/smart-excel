# Estado actual de poc-agente-pyme

## Alcance actual
Trabajar solo sobre este modulo local:
`E:\BuenosPasos\smartexcel\poc-agente-pyme`

Repositorio Git activo sobre este modulo.
Branch actual: `main`.
Remote: `origin` -> `https://github.com/smartdash-almasana/smart-excel.git`.
Baseline confirmado: `c90be39`.
Estado local verificado: limpio.

## Codigo a preservar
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

## Documentacion local a preservar
- README.md
- ESTADO_ACTUAL.md
- INVENTARIO_OPERATIVO.md
- COMANDOS_OPERATIVOS.md
- docs/

## Artefactos preservados por continuidad
### output
- output/reporte_operativo.txt
- output/campaign_pack_report.txt
- output/campaign_edge07_report.txt

## Limpieza ya consolidada
No hay `__pycache__` en `agent` ni en `backend`.
No hay archivos `.log` activos en `backend`.

## Criterio operativo actual
No reabrir teoria.
No mezclar otros repos.
No tocar infraestructura.
Prioridad actual: continuidad estricta, limpieza minima, documentacion minima, preparacion para reconstruir control del estado sin romper el hilo de trabajo.
