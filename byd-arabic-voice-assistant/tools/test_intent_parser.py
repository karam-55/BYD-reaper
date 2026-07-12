#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Quick test script for Arabic voice command parsing logic.
This mirrors the Kotlin IntentParser behavior for rapid iteration.
"""

import re

ON_VERBS = {"شغل", "اشعل", "افتح", "شغ", "شغلي", "فعل", "أفعل", "شغّل", "أشعل", "أفتح", "enable", "on", "stop"}
OFF_VERBS = {"أقفل", "اقفل", "أطفئ", "اطفئ", "طفي", "أطفي", "طفئ", "أغلق", "اغلق",
             "أخفئ", "خفئ", "سكر", "أسكر", "سكري", "وقف", "أوقف", "إيقاف", "disable", "off"}
AC_TARGETS = {"مكيف", "مكيّف", "تكييف", "تبريد", "تهوئة", "هوا", "conditioning", "ac", "a/c", "air conditioning", "cooling", "برد", "دفاية"}
DOOR_TARGETS = {"أبواب", "ابواب", "باب", "ابواب", "قفل", "القفل", "الابواب"}
WINDOW_TARGETS = {"شبابيك", "شباك", "نوافذ", "نافذة", "زجاج", "الزجاج"}
LIGHT_TARGETS = {"مصابيح", "انوار", "أنوار", "ضوء", "أضواء", "نور", "lights"}
SUNROOF_TARGETS = {"سقف", "سقفة", "فتحة السقف", "sunroof", "moonroof"}
STATUS_TARGETS = {"حالة", "سيارة", "البطارية", "بطارية", "status", "state", "وين", "أين"}
TEMP_WORDS = {"حرارة", "درجة", "temp", "temperature", "دفاية"}
FAN_WORDS = {"مروحة", "هوا", "هواء", "fan", "wind"}


def normalize(text):
    result = text.strip().lower()
    tashkeel = ["\u064B", "\u064C", "\u064D", "\u064E", "\u064F", "\u0650",
                "\u0651", "\u0652", "\u0653", "\u0654", "\u0655"]
    for t in tashkeel:
        result = result.replace(t, "")
    result = result.replace('٠', '0').replace('١', '1').replace('٢', '2')
    result = result.replace('٣', '3').replace('٤', '4').replace('٥', '5')
    result = result.replace('٦', '6').replace('٧', '7').replace('٨', '8').replace('٩', '9')
    result = result.replace('أ', 'ا').replace('إ', 'ا').replace('آ', 'ا').replace('ٱ', 'ا')
    result = result.replace('ى', 'ي')
    result = result.replace("شو", "ما").replace("شوية", "قليل")
    return result


def has_on_verb(text):
    return any(v in text for v in ON_VERBS)


def has_off_verb(text):
    return any(v in text for v in OFF_VERBS)


def is_action_for(text, targets):
    return any(t in text for t in targets)


def extract_number(text):
    m = re.search(r"\d{1,2}", text)
    return int(m.group()) if m else None


def parse(text):
    n = normalize(text)

    if any(w in n for w in TEMP_WORDS) and extract_number(n) is not None:
        num = extract_number(n)
        if 16 <= num <= 33:
            return ("AC_TEMP", str(num))
        elif 32 <= num <= 66:
            return ("AC_TEMP", str(num // 2))
        return ("AC_TEMP", "22")

    if any(w in n for w in FAN_WORDS) and extract_number(n) is not None:
        num = extract_number(n)
        level = num if 0 <= num <= 7 else 2
        return ("AC_FAN", str(level))

    # Windows first (because "شبابيك" contains "باب")
    if is_action_for(n, WINDOW_TARGETS):
        if has_off_verb(n) or "طلع" in n or "أغلق" in n:
            return ("WINDOWS_CLOSE", "")
        return ("WINDOWS_OPEN", "")

    if is_action_for(n, AC_TARGETS):
        return ("AC_OFF", "") if has_off_verb(n) else ("AC_ON", "")

    if is_action_for(n, DOOR_TARGETS):
        return ("DOORS_LOCK", "") if has_off_verb(n) or "قفل" in n else ("DOORS_UNLOCK", "")

    if is_action_for(n, LIGHT_TARGETS):
        return ("LIGHTS_OFF", "") if has_off_verb(n) else ("LIGHTS_ON", "")

    if is_action_for(n, SUNROOF_TARGETS):
        return ("SUNROOF_CLOSE", "") if has_off_verb(n) or "أغلق" in n else ("SUNROOF_OPEN", "")

    if is_action_for(n, STATUS_TARGETS):
        return ("GET_STATUS", "")

    if has_off_verb(n):
        return ("UNKNOWN_OFF", "")
    if has_on_verb(n):
        return ("UNKNOWN_ON", "")

    return ("UNKNOWN", "")


TEST_CASES = [
    # Fusha commands
    ("شغل المكيف", "AC_ON"),
    ("أطفئ التكييف", "AC_OFF"),
    ("خلي الحرارة 22", "AC_TEMP", "22"),
    ("درجة الحرارة 25", "AC_TEMP", "25"),
    ("افتح الأبواب", "DOORS_UNLOCK"),
    ("اقفل الأبواب", "DOORS_LOCK"),
    ("افتح الشبابيك", "WINDOWS_OPEN"),
    ("اقفل الشبابيك", "WINDOWS_CLOSE"),
    ("شغل الأنوار", "LIGHTS_ON"),
    ("طفي المصابيح", "LIGHTS_OFF"),
    ("افتح فتحة السقف", "SUNROOF_OPEN"),
    ("حالة السيارة", "GET_STATUS"),

    # Shami dialect
    ("شغلي المكيّف", "AC_ON"),
    ("طفي المكيّف", "AC_OFF"),
    ("نزل الشبابيك", "WINDOWS_OPEN"),
    ("طلع الشبابيك", "WINDOWS_CLOSE"),
    ("سكري الأبواب", "DOORS_LOCK"),
    ("افتحي الأبواب", "DOORS_UNLOCK"),
    ("خلي الهوا بارد", "AC_ON"),
    ("برد شوي", "AC_ON"),  # fallback to AC_ON because cold + a bit
    ("شغل الأنوار", "LIGHTS_ON"),

    # Edge cases
    ("مكيف on", "AC_ON"),
    ("مكيف off", "AC_OFF"),
    ("المروحة ٣", "AC_FAN", "3"),
    ("speed fan 5", "AC_FAN", "5"),
]


def run_tests():
    passed = 0
    failed = 0
    results = []
    for case in TEST_CASES:
        text, expected_action = case[0], case[1]
        expected_param = case[2] if len(case) > 2 else ""
        action, param = parse(text)

        if action == expected_action and param == expected_param:
            results.append(f"OK: {text} -> {action} {param}")
            passed += 1
        else:
            results.append(f"FAIL: {text} -> got ({action}, {param}), expected ({expected_action}, {expected_param})")
            failed += 1

    results.append(f"\nPassed: {passed}/{len(TEST_CASES)}")
    if failed:
        results.append(f"Failed: {failed}")

    out_path = r"C:\Users\FIX 11\Desktop\BYD reaper\byd-arabic-voice-assistant\tools\test_intent_parser_results.txt"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(results))
    print("Results written to", out_path)
    return 1 if failed else 0


if __name__ == "__main__":
    exit(run_tests())
