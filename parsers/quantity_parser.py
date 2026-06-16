import re
from data.product_types import UNIT_NORMALIZATIONS

def parse_quantity(raw_name: str) -> tuple[float, str] | None:

    #Converts to lowercase
    name_lower = raw_name.lower()

    #Pattern: finds a number followed by a unit 
    pattern = r'(\d+\.?\d*)\s*(ml|milliliter|millilitre|ltr|lts|litre|liter|kg|kgs|kilogram|gms|gm|gram|grams|pcs|pc|piece|pieces|pack|pck|packet|dozen|doz|l|g)'

    match = re.search(pattern, name_lower)

    if not match:
        return None
    
    #Extract number and units from the match
    quantity = float(match.group(1))
    raw_unit = match.group(2).strip()

    #Normalize the unit using our dictionary
    normalized_unit = UNIT_NORMALIZATIONS.get(raw_unit, raw_unit)

    return quantity, normalized_unit