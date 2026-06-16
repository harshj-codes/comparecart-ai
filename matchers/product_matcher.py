from rapidfuzz import fuzz
from models.product import Product
from parsers.product_normalizer import normalize
from utils.unit_convertor import normalize_quantity
from utils.variant_detector import detect_variant_group


def match_products(name_a: str, name_b: str) -> dict:

    product_a = normalize(name_a)
    product_b = normalize(name_b)

    rule_result = rule_based_match(product_a, product_b)

    if rule_result["method"] in ("hard_constraint", "variant_constraint"):
        return rule_result

    if rule_result["confidence"] >= 0.90:
        return rule_result

    return fuzzy_match(name_a, name_b, rule_result["confidence"])


def rule_based_match(a: Product, b: Product) -> dict:

    # Hard constraint 1 — quantity mismatch
    if a.quantity and b.quantity and a.unit and b.unit:
        qty_a, unit_a = normalize_quantity(a.quantity, a.unit)
        qty_b, unit_b = normalize_quantity(b.quantity, b.unit)

        if unit_a == unit_b and qty_a != qty_b:
            return {
                "match": False,
                "confidence": 0.0,
                "method": "hard_constraint",
                "reason": "quantity_mismatch"
            }

    # Hard constraint 2 — variant group mismatch
    variant_a = detect_variant_group(a)
    variant_b = detect_variant_group(b)

    if variant_a is not None and variant_b is not None and variant_a != variant_b:
        return {
            "match": False,
            "confidence": 0.0,
            "method": "variant_constraint",
            "reason": f"{variant_a} vs {variant_b}"
        }

    # Scoring
    score = 0.0

    if a.brand and b.brand and a.brand == b.brand:
        score += 0.40

    if a.product_type and b.product_type and a.product_type == b.product_type:
        score += 0.30

    if a.quantity and b.quantity and a.unit and b.unit:
        if a.quantity == b.quantity and a.unit == b.unit:
            score += 0.20

    if a.variant and b.variant:
        words_a = set(a.variant.split())
        words_b = set(b.variant.split())
        if words_a and words_b:
            overlap = len(words_a & words_b) / len(words_a | words_b)
            score += 0.10 * overlap

    return {
        "match": score >= 0.70,
        "confidence": round(score, 2),
        "method": "rules"
    }


def fuzzy_match(name_a: str, name_b: str, rule_score: float) -> dict:

    simple = fuzz.ratio(name_a.lower(), name_b.lower()) / 100
    token_sort = fuzz.token_sort_ratio(name_a.lower(), name_b.lower()) / 100
    token_set = fuzz.token_set_ratio(name_a.lower(), name_b.lower()) / 100

    best_fuzzy = max(simple, token_sort, token_set)
    combined = round((rule_score * 0.60) + (best_fuzzy * 0.40), 2)

    return {
        "match": combined >= 0.70,
        "confidence": combined,
        "method": "fuzzy",
        "fuzzy_score": round(best_fuzzy, 2),
        "rule_score": rule_score
    }