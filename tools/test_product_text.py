"""Regression: product fallback + corrupted product_en negative case.

Synthetic entries only; nothing here enters the catalog.
Run: python3 -m pytest tools/test_product_text.py  (or plain python3)
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from product_text import effective_product, product_errors

def test_fallback_product_only():
    assert effective_product({"product": "Acme Widget"}) == ("Acme Widget", "Acme Widget")

def test_fallback_product_en_overrides():
    meta = {"product": "Acme", "product_en": "Acme Widget Pro"}
    assert effective_product(meta) == ("Acme Widget Pro", "Acme Widget Pro")

def test_fallback_zh_tw_overrides():
    meta = {"product": "Acme", "product_en": "Acme Widget", "product_zh_tw": "Acme 小工具"}
    assert effective_product(meta) == ("Acme Widget", "Acme 小工具")

def test_fallback_empty_en_falls_back():
    # whitespace-only overrides fall back, matching gen_catalog.py
    assert effective_product({"product": "Acme Widget", "product_en": "  ",
                              "product_zh_tw": ""}) == ("Acme Widget", "Acme Widget")

def test_corrupted_product_en_is_red():
    # Negative case kept from the 2026-12-22 migration audit: CJK text in
    # the English field must fail, not silently pass.
    meta = {"product": "Acme", "product_en": "損壞的產品文案"}
    errs = product_errors("CVE-SYNTH-1", meta)
    assert errs and "product_en has CJK" in errs[0]

def test_catalog_mismatch_is_red():
    meta = {"product": "Acme Widget"}
    errs = product_errors("CVE-SYNTH-2", meta, {"en": "Other", "zh-TW": "Other"})
    assert errs and "catalog product" in errs[0]

def test_synthetic_entry_consistent():
    meta = {"product": "SynthDB", "product_en": "SynthDB Server",
            "product_zh_tw": "SynthDB 伺服器"}
    en, zh = effective_product(meta)
    assert product_errors("CVE-SYNTH-3", meta, {"en": en, "zh-TW": zh}) == []

if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_"):
            fn(); print("ok", name)
