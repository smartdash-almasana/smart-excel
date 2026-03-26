# Product Intent

## Proposito del modulo

`poc-agente-pyme` es un PoC local para convertir Excel de cobranzas en hallazgos operativos simples y enviar resenias accionables por Telegram.

## Problema que intenta resolver

Reducir el trabajo manual de revisar Excel desordenados de cobranzas para identificar deudores prioritarios y preparar mensajes de cobro.

## Usuario u operador implicito

El operador implicito es quien mantiene el proceso de cobranzas en una PyME y ejecuta el flujo local para revisar archivos, obtener resenias y publicar mensajes.

## Inputs

- Excel locales del repo.
- Variables de entorno para Telegram en `.env.local`.
- Comando local de ejecucion del backend.
- Comando local de ejecucion del pipeline.

## Outputs

- `summary` de cobranzas desde el backend.
- mensajes por Telegram.
- warnings estructuradas para casos borde.
- reporte operativo en `agent/output/reporte_operativo.txt`.

## Criterio de valor del PoC

Hay valor si el modulo:
- lee el Excel local,
- identifica deudores prioritarios,
- emite warnings utiles sin romper el flujo,
- publica un resumen entendible,
- mantiene continuidad operativa con el backend y Telegram.

## Limites del modulo

- No usa Google Drive, Gmail ni OneDrive.
- No calcula inteligencia de negocio fuera de lo visible en el codigo.
- No resuelve semantica por color.
- No garantiza interpretacion perfecta de cualquier Excel posible.

## Relacion con SmartExcel

Solo se puede afirmar lo visible en el repositorio: este PoC vive dentro de `smartexcel` y se integra como un modulo local. No hay en este repo evidencia suficiente para describir una arquitectura mayor.
