from data.brands import BRANDS

def detect_brand(raw_name: str) -> str | None:

    #Convert to lowercase for comparison
    name_lower = raw_name.lower()

    #Check multi-word brands first
    sorted_brands = sorted(BRANDS, key=len, reverse=True)

    for brand in sorted_brands:
        if brand in name_lower:
            return brand

    #Brand not found in list
    return None 