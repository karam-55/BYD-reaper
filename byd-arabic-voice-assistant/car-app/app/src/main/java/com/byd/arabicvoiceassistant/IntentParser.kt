package com.byd.arabicvoiceassistant

/**
 * Parses Arabic voice commands (Fusha + Shami/Levantine dialect) into vehicle intents.
 *
 * Strategy:
 * 1. Normalize the input (remove tashkeel, convert Eastern-Arabic numerals, lowercase).
 * 2. Check for action verbs (on/off/open/close/increase/decrease/status).
 * 3. Check for target entities (AC, doors, windows, lights, sunroof, car status).
 * 4. Extract numeric parameters (temperature, fan level, window position).
 */
object IntentParser {

    data class Intent(
        val action: String,
        val parameter: String = ""
    ) {
        override fun toString(): String = "Intent(action=$action, parameter=$parameter)"
    }

    // ---- Synonym dictionaries ----

    private val ON_VERBS = setOf(
        "شغل", "اشعل", "افتح", "شغ", "شغلي", "فعل", "أفعل",
        "شغّل", "أشعل", "أفتح", "_enable", "on"
    )

    private val OFF_VERBS = setOf(
        "أقفل", "اقفل", "أطفئ", "اطفئ", "طفي", "أطفي", "طفئ", "أغلق", "اغلق",
        "أخفئ", "خفئ", "سكر", "أسكر", "سكري", "وقف", "أوقف", "إيقاف",
        "disable", "off", "stop"
    )

    private val AC_TARGETS = setOf(
        "مكيف", "مكيّف", "تكييف", "تبريد", "تهوئة", "هوا", "conditioning",
        "ac", "a/c", "air conditioning", "cooling", "برد", "دفاية"
    )

    private val DOOR_TARGETS = setOf(
        "أبواب", "ابواب", "باب", "ابواب", "قفل", "القفل", "الابواب"
    )

    private val WINDOW_TARGETS = setOf(
        "شبابيك", "شباك", "نوافذ", "نافذة", "زجاج", "الزجاج"
    )

    private val LIGHT_TARGETS = setOf(
        "مصابيح", "انوار", "أنوار", "ضوء", "أضواء", "نور", "lights"
    )

    private val SUNROOF_TARGETS = setOf(
        "سقف", "سقفة", "فتحة السقف", "sunroof", "moonroof"
    )

    private val STATUS_TARGETS = setOf(
        "حالة", "سيارة", "البطارية", "بطارية", "status", "state", "وين", "أين"
    )

    private val TEMP_WORDS = setOf(
        "حرارة", "درجة", "temp", "temperature", "دفاية"
    )

    private val FAN_WORDS = setOf(
        "مروحة", "هوا", "هواء", "fan", "wind"
    )

    // ---- Public API ----

    fun parse(text: String): Intent {
        val normalized = normalize(text)

        return when {
            // AC temperature: "خلي الحرارة 22" / "درجة الحرارة 25"
            TEMP_WORDS.any { normalized.contains(it) } && hasNumber(normalized) -> {
                val temp = extractTemperature(normalized)
                Intent("AC_TEMP", temp.toString())
            }

            // Fan level: "سرعة المروحة 3"
            FAN_WORDS.any { normalized.contains(it) } && hasNumber(normalized) -> {
                val level = extractFanLevel(normalized)
                Intent("AC_FAN", level.toString())
            }

            // Windows (must come before doors because "شبابيك" contains "باب")
            isActionFor(normalized, WINDOW_TARGETS) -> {
                if (hasOffVerb(normalized) || normalized.contains("طلع") || normalized.contains("أغلق")) {
                    Intent("WINDOWS_CLOSE")
                } else {
                    Intent("WINDOWS_OPEN")
                }
            }

            // AC on/off
            isActionFor(normalized, AC_TARGETS) -> {
                if (hasOffVerb(normalized)) Intent("AC_OFF")
                else Intent("AC_ON")
            }

            // Doors
            isActionFor(normalized, DOOR_TARGETS) -> {
                if (hasOffVerb(normalized) || normalized.contains("قفل")) Intent("DOORS_LOCK")
                else Intent("DOORS_UNLOCK")
            }

            // Lights
            isActionFor(normalized, LIGHT_TARGETS) -> {
                if (hasOffVerb(normalized)) Intent("LIGHTS_OFF")
                else Intent("LIGHTS_ON")
            }

            // Sunroof
            isActionFor(normalized, SUNROOF_TARGETS) -> {
                if (hasOffVerb(normalized) || normalized.contains("أغلق")) Intent("SUNROOF_CLOSE")
                else Intent("SUNROOF_OPEN")
            }

            // Status
            isActionFor(normalized, STATUS_TARGETS) -> {
                Intent("GET_STATUS")
            }

            // Generic on/off fallback
            hasOffVerb(normalized) -> Intent("UNKNOWN_OFF")
            hasOnVerb(normalized) -> Intent("UNKNOWN_ON")

            else -> Intent("UNKNOWN")
        }
    }

    // ---- Helpers ----

    private fun normalize(text: String): String {
        var result = text.trim().lowercase()

        // Remove Arabic diacritics (tashkeel)
        val tashkeel = listOf(
            '\u064B', '\u064C', '\u064D', '\u064E', '\u064F', '\u0650',
            '\u0651', '\u0652', '\u0653', '\u0654', '\u0655'
        )
        tashkeel.forEach { result = result.replace(it.toString(), "") }

        // Convert Eastern-Arabic numerals to Western
        result = result
            .replace('٠', '0').replace('١', '1').replace('٢', '2')
            .replace('٣', '3').replace('٤', '4').replace('٥', '5')
            .replace('٦', '6').replace('٧', '7').replace('٨', '8').replace('٩', '9')

        // Normalize alef variants
        result = result
            .replace('أ', 'ا').replace('إ', 'ا').replace('آ', 'ا').replace('ٱ', 'ا')

        // Normalize ya variants
        result = result.replace('ى', 'ي')

        // Replace common Shami dialect forms with normalized ones
        result = result
            .replace("شو", "ما")
            .replace("شوية", "قليل")

        return result
    }

    private fun hasOnVerb(text: String): Boolean = ON_VERBS.any { text.contains(it) }
    private fun hasOffVerb(text: String): Boolean = OFF_VERBS.any { text.contains(it) }

    private fun isActionFor(text: String, targets: Set<String>): Boolean {
        return targets.any { text.contains(it) }
    }

    private fun hasNumber(text: String): Boolean = extractNumber(text) != null

    private fun extractNumber(text: String): Int? {
        val regex = Regex("\\d{1,2}")
        return regex.find(text)?.value?.toIntOrNull()
    }

    private fun extractTemperature(text: String): Int {
        val num = extractNumber(text)
        return when {
            num == null -> 22
            num in 16..33 -> num
            num in 32..66 -> num / 2  // half-degree encoding used by BYD
            else -> 22
        }
    }

    private fun extractFanLevel(text: String): Int {
        val num = extractNumber(text)
        return when {
            num == null -> 2
            num in 0..7 -> num
            else -> 2
        }
    }
}
