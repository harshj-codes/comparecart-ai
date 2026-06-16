from dataclasses import dataclass
from typing import Optional 

@dataclass
class Product:
    raw_name: str
    brand: Optional[str] = None
    product_type: Optional[str] = None
    variant: Optional[str] = None
    quantity: Optional[float] = None
    unit: Optional[str] = None

    def __str__(self):
        return (
            f"product("
            f"brand={self.brand}, "
            f"type={self.product_type}, "
            f"variant={self.variant}, "
            f"quantity={self.quantity}, "
            f"unit={self.unit})"
        )
