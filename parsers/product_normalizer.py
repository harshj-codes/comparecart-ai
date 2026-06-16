import re
from models.product import Product
from parsers.brand_detector import detect_brand
from parsers.quantity_parser import parse_quantity
from parsers.product_type_parser import detect_product_type

# These words describe a variant, not a product type
TYPE_PRIORITY = [
    "milk", "bread", "curd", "yogurt", "paneer",
    "butter", "ghee", "cheese", "eggs", "rice",
    "atta", "flour", "dal", "oil", "chips",
    "juice", "water", "tea", "coffee", "biscuit"
]

def normalize(raw_name: str) -> Product:

    product = Product(raw_name=raw_name)

    product.brand = detect_brand(raw_name)
    product.product_type = detect_product_type_smart(raw_name)

    quantity_result = parse_quantity(raw_name)
    if quantity_result is not None:
        product.quantity = quantity_result[0]
        product.unit = quantity_result[1]

    # Extract variant
    variant = raw_name.lower()

    if product.brand:
        pattern = r'\b' + re.escape(product.brand) + r'\b'
        variant = re.sub(pattern, '', variant)

    if product.product_type:
        pattern = r'\b' + re.escape(product.product_type) + r'\b'
        variant = re.sub(pattern, '', variant)

    if quantity_result is not None:
        qty = quantity_result[0]
        unit = quantity_result[1]
        qty_str = str(int(qty)) if qty == int(qty) else str(qty)

        # Remove combined format: "500ml", "1l", "26g"
        variant = re.sub(
            r'\b' + qty_str + r'\s*' + re.escape(unit) + r'\b',
            '', variant
        )

        # Remove standalone number
        variant = re.sub(r'\b' + qty_str + r'\b', '', variant)

        # Remove standalone unit
        variant = re.sub(r'\b' + re.escape(unit) + r'\b', '', variant)

    # Remove leftover unit words like "litre" that slipped through
    variant = re.sub(r'\b(litre|liter|ltr|millilitre|milliliter|kilogram|grams|gram)\b', '', variant)

    variant = " ".join(variant.split()).strip("-").strip()
    product.variant = variant if variant else None

    return product


def detect_product_type_smart(raw_name: str) -> str | None:
    name_lower = raw_name.lower()

    # Check priority types first
    for product_type in TYPE_PRIORITY:
        pattern = r'\b' + re.escape(product_type) + r'\b'
        if re.search(pattern, name_lower):
            return product_type

    # Fall back to full list for everything else
    return detect_product_type(raw_name)