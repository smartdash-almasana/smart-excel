from excel_reader import get_top_debtors
from sender import send_findings

import os
EXCEL_PATH = os.path.join(os.path.dirname(__file__), "data/cobranzas.xlsx")
BACKEND_URL = "http://localhost:8000/findings"


def main() -> None:
    data = get_top_debtors(EXCEL_PATH)
    send_findings(BACKEND_URL, data)


if __name__ == "__main__":
    main()
