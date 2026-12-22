"""Single source for bilingual product-text fallback and corruption checks.

Fallback rule (generator and CI must agree):
  en = product_en or product
  zh = product_zh_tw or en
Corruption: effective English product must carry no CJK; a corrupted
product_en (e.g. CJK text in the English field) is a hard error.
"""
import re

CJK = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]")

def effective_product(meta):
    en = str(meta.get("product_en") or "").strip() or str(meta.get("product") or "").strip()
    zh = str(meta.get("product_zh_tw") or en).strip()
    return en, zh

def product_errors(entry_id, meta, catalog_product=None):
    en, zh = effective_product(meta)
    errors = []
    if CJK.search(en):
        errors.append(f"{entry_id}: product_en has CJK: {en!r}")
    if catalog_product is not None:
        if catalog_product.get("en") != en or catalog_product.get("zh-TW") != zh:
            errors.append(
                f"{entry_id}: catalog product {catalog_product!r} != "
                f"meta.yaml product_en/product_zh_tw "
                f"{{'en': {en!r}, 'zh-TW': {zh!r}}}")
    return errors
