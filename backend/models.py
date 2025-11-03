from pydantic import BaseModel
from typing import Optional

class Item(BaseModel):
    id: Optional[int]
    name: str
    value: str
