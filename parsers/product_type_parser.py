import re 
from data.product_types import PRODUCT_TYPES

def detect_product_type(raw_name: str) -> str | None:
 
    #Convert to lowercase for comparison
    name_lower = raw_name.lower()

    #Sorted by length longest first
    sorted_types = sorted(PRODUCT_TYPES, key=len, reverse=True)

    for product_type in sorted_types:
        pattern = r'\b' + re.escape(product_type) + r'\b'
        if re.search(pattern, name_lower):
            return product_type
        
    #Type not found in list
    return None 