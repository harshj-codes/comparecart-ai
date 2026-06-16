from data.variant_keywords import CATEGORY_VARIANTS

def detect_variant_group(product):

    if product.product_type is None:
        return None
    
    category_variants = CATEGORY_VARIANTS.get(
        product.product_type,
        []
    )

    if product.variant is None:
        return None
    
    variant_text = product.variant.lower()

    for keyword in category_variants:

        if keyword in variant_text:
            return keyword
        
    return None