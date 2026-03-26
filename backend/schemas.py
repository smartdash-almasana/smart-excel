from pydantic import BaseModel, Field
from typing import Any, List


class DebtItem(BaseModel):
    cliente: str
    monto: float
    dias_vencido: int
    chat_id: str | None = None


class WarningItem(BaseModel):
    code: str
    message: str
    details: Any = None


class FindingsInput(BaseModel):
    top_deudores: List[DebtItem]
    warnings: List[WarningItem] = Field(default_factory=list)
