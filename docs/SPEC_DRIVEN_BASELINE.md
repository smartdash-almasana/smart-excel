# Spec Driven Baseline

## Alcance funcional actual confirmado

- Leer Excel locales de cobranzas.
- Identificar top deudores.
- Publicar hallazgos al backend.
- Generar resumen operativo.
- Enviar mensaje a Telegram.
- Emitir warnings estructuradas sin romper el flujo.

## Invariantes actuales

- `backend/main.py` conserva `/health`, `/findings` y `/telegram/webhook`.
- `agent/run_pipeline_local.py` sigue siendo el orquestador local.
- `agent/excel_reader.py` sigue siendo el lector real.
- `FindingsInput` acepta `warnings`.
- `DebtItem` acepta `chat_id` opcional.

## Comportamientos esperados visibles

- `cobranzas.xlsx` produce summary normal.
- `07_formulas_ocultos.xlsx` produce summary normal con warnings.
- `05_color_como_dato.xlsx` produce summary de limitacion.
- `08_montos_mixtos_signos.xlsx` usa solo montos interpretables y agrega warning.

## Comportamientos no garantizados

- Interpretacion universal de cualquier Excel.
- Lectura perfecta de semantica por color.
- Evaluacion de formulas sin motor Excel.
- Subida automatica a nube.

## Riesgos y ambiguedades

- Estructuras de encabezado muy distintas pueden seguir requiriendo ajuste.
- Los archivos con formulas ocultas dependen de metadatos del libro y no de calculo de Excel.
- Los montos ambiguos pueden excluirse del ranking.

## Deuda documental y tecnica detectada

- No existe un contrato externo formal fuera de los archivos del repo.
- No hay CI ni suite de tests visible para validar el pipeline completo.
- La evidencia operativa vive en `agent/output/*.txt`.

## Decisiones ya implicitas

- El backend es local y recibe payloads por HTTP.
- Telegram se resuelve via `TELEGRAM_CHAT_ID` con override opcional por item.
- Las warnings forman parte del payload y pueden cambiar el summary.
- El baseline se conserva como branch `main` con remote `origin`.

## Que debe preservarse si continua el desarrollo

- Los endpoints actuales del backend.
- El contrato `FindingsInput`.
- El lector con normalizacion de encabezados.
- Las warnings estructuradas ya implementadas.
- Los outputs de continuidad en `agent/output/`.
