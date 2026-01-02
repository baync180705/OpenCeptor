from pydantic import BaseModel
from typing import Optional

class ItemInput(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    quantity: int

class ProcessingResult(BaseModel):
    item_name: str
    total_cost: float
    status: str
    message: str