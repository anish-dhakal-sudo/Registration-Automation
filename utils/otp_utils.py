import re


def extract_otp(text: str, digits: int = 6) -> str:
    match = re.search(rf"\b(\d{{{digits}}})\b", text or "")
    if not match:
        raise AssertionError(f"OTP ({digits} digits) not found in email content.")
    return match.group(1)