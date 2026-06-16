def normalize_quantity(quantity, unit):
    
    unit = unit.lower()

    if unit == "l":
        return quantity * 1000, "ml"
    
    if unit == "kg":
        return quantity * 1000, "g"
    
    return quantity, unit 