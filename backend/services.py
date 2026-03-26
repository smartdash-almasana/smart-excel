from schemas import FindingsInput


def build_summary(payload: FindingsInput) -> str:
    if any(w.code == "color_semantics_out_of_scope" for w in payload.warnings):
        return "No pude construir un hallazgo confiable porque este archivo depende de semántica por color, fuera del alcance del MVP actual."

    lines = ["Hoy tenés deudas vencidas relevantes:"]

    for item in payload.top_deudores:
        lines.append(f"- {item.cliente} — ${item.monto:.0f} — {item.dias_vencido} días")

    lines.append("¿Querés que prepare mensajes de cobro?")
    return "\n".join(lines)
