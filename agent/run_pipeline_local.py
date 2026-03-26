from __future__ import annotations

import argparse
import json
import os
from datetime import datetime

from excel_reader import get_top_debtors
from sender import send_findings


SCRIPT_DIR = os.path.dirname(__file__)
REPO_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, "..", ".."))
DEFAULT_EXCEL = os.path.join(SCRIPT_DIR, "data", "cobranzas.xlsx")
DEFAULT_BACKEND_URL = "http://127.0.0.1:8000/findings"
OUTPUT_DIR = os.path.join(SCRIPT_DIR, "output")


def _resolve_path(path: str) -> str:
    if os.path.isabs(path):
        return path
    return os.path.abspath(os.path.join(REPO_ROOT, path))


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Pipeline local MVP: Excel -> hallazgos -> resumen backend -> Telegram."
    )
    parser.add_argument(
        "--excel",
        action="append",
        dest="excels",
        help="Ruta de Excel a procesar. Puede repetirse para varios archivos.",
    )
    parser.add_argument(
        "--backend-url",
        default=DEFAULT_BACKEND_URL,
        help=f"URL del backend /findings (default: {DEFAULT_BACKEND_URL})",
    )
    args = parser.parse_args()

    excel_paths = args.excels or [DEFAULT_EXCEL]
    excel_paths = [_resolve_path(p) for p in excel_paths]

    report_lines: list[str] = []
    report_lines.append("=== Ejecucion Pipeline Local MVP ===")
    report_lines.append(f"timestamp: {datetime.now().isoformat(timespec='seconds')}")
    report_lines.append(f"backend_url: {args.backend_url}")
    report_lines.append("")

    for excel_path in excel_paths:
        report_lines.append(f"[excel] {excel_path}")
        try:
            findings = get_top_debtors(excel_path)
            response = send_findings(args.backend_url, findings)
            warnings = findings.get("warnings", [])
            summary = ""
            try:
                summary = response.json().get("summary", "")
            except json.JSONDecodeError:
                summary = ""

            report_lines.append(f"status_code: {response.status_code}")
            if summary:
                report_lines.append("summary:")
                report_lines.append(summary)
            else:
                report_lines.append("summary:")
                report_lines.append(response.text.strip())
            if warnings:
                report_lines.append("warnings:")
                report_lines.append(json.dumps(warnings, ensure_ascii=False))
        except Exception as exc:
            report_lines.append("status_code: ERROR")
            report_lines.append(f"error: {exc}")
        report_lines.append("")

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    report_path = os.path.join(OUTPUT_DIR, "reporte_operativo.txt")
    report_text = "\n".join(report_lines).strip() + "\n"
    with open(report_path, "w", encoding="utf-8") as f:
        f.write(report_text)

    print(report_text)
    print(f"REPORTE_PATH={report_path}")


if __name__ == "__main__":
    main()
