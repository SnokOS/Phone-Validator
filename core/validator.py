"""منطق التحقق من أرقام الهاتف."""

from dataclasses import dataclass

import phonenumbers
from phonenumbers import NumberParseException, carrier, geocoder


@dataclass
class ValidationResult:
    is_valid: bool
    message: str
    country: str | None = None
    operator: str | None = None
    formatted: str | None = None


def validate_phone(raw: str, region: str = "US", lang: str = "ar") -> ValidationResult:
    raw = (raw or "").strip()
    if not raw:
        return ValidationResult(False, "⚠️ الرقم فارغ")
    try:
        number = phonenumbers.parse(raw, region)
    except NumberParseException as e:
        return ValidationResult(False, f"❌ خطأ في التحليل: {e.error_type.name}")
    if not phonenumbers.is_valid_number(number):
        return ValidationResult(False, "❌ رقم غير صالح")
    country = geocoder.description_for_number(number, lang) or "غير معروف"
    operator = carrier.name_for_number(number, lang) or "غير معروف"
    formatted = phonenumbers.format_number(number, phonenumbers.PhoneNumberFormat.INTERNATIONAL)
    return ValidationResult(True, "✅ رقم صالح", country, operator, formatted)
