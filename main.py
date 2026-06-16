from parsers.product_normalizer import normalize
from matchers.product_matcher import match_products

def test_normalizer():
    print("=" * 50)
    print("NORMALIZER TEST")
    print("=" * 50)

    test_products = [
        "Amul Taaza Toned Milk 500ml",
        "Britannia Brown Bread 400g",
        "Fortune Sunflower Oil 1 Litre",
        "Lays Classic Salted Chips 26g",
        "Aashirvaad Whole Wheat Atta 5kg",
        "Mother Dairy Full Cream Milk 1L",
    ]

    for name in test_products:
        p = normalize(name)
        print(f"\nInput: {name}")
        print(f"Output: {p}")

def test_matcher():
    print("\n")
    print("=" * 50)
    print("MATCHER TEST")
    print("=" * 50)

    pairs = [
        (
            "Amul Taaza Toned Milk 500ml",
            "Amul Toned Milk 1L",
            "Should NOT match - different qunatity (500ml vs 1000ml)"
        ),
        (
            "Amul Taaza Toned Milk 500ml",
            "Amul Taaza Toned Milk 1L",
            "Should NOT match — different quantity"
        ),
        (
            "Britannia Brown Bread 400g",
            "Britannia Whole Wheat Bread 400g",
            "Should NOT MATCH — same brand, type, quantity"
        ),
        (
            "Lays Classic Salted Chips 26g",
            "Lays Classic Chips 26g",
            "Should MATCH"
        ),
        (
            "Amul Taaza Toned Milk 500ml",
            "Britannia Brown Bread 400g",
            "Should NOT match — completely different"
        ),
        (
            "Mother Dairy Full Cream Milk 1L",
            "Mother Dairy Toned Milk 1L",
            "Should NOT match — different variant"
        ),
        (
            "Amul Full Cream Milk 1L",
            "Amul Toned Milk 1L",
            "Should NOT match — milk variant mismatch"
        ),
        (
            "Britannia Brown Bread 400g",
            "Britannia White Bread 400g",
            "Should NOT match — bread variant mismatch"
        ),
        (
            "Fortune Sunflower Oil 1L",
            "Fortune Mustard Oil 1L",
            "Should NOT match — oil variant mismatch"
        )
    ]

    for name_a, name_b, expectation in pairs:
        result = match_products(name_a, name_b)
        status = "✓" if result["match"] else "✗"
        print(f"\n{expectation}")
        print(f"  A: {name_a}")
        print(f"  B: {name_b}")
        print(f"  Result: {status} match={result['match']} confidence={result['confidence']} method={result['method']}")

if __name__ == "__main__":
    test_normalizer()
    test_matcher()