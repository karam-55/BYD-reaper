package com.byd.arabicvoiceassistant

import org.junit.Assert.assertEquals
import org.junit.Test

class IntentParserTest {

    @Test
    fun testAcOn() {
        assertEquals("AC_ON", IntentParser.parse("شغل المكيف").action)
        assertEquals("AC_ON", IntentParser.parse("افتح التكييف").action)
        assertEquals("AC_ON", IntentParser.parse("مكيف on").action)
    }

    @Test
    fun testAcOff() {
        assertEquals("AC_OFF", IntentParser.parse("أطفئ التكييف").action)
        assertEquals("AC_OFF", IntentParser.parse("طفي المكيف").action)
        assertEquals("AC_OFF", IntentParser.parse("مكيف off").action)
    }

    @Test
    fun testAcTemp() {
        assertEquals("AC_TEMP", IntentParser.parse("خلي الحرارة 22").action)
        assertEquals("22", IntentParser.parse("خلي الحرارة 22").parameter)
        assertEquals("25", IntentParser.parse("درجة الحرارة 25").parameter)
    }

    @Test
    fun testFanLevel() {
        assertEquals("AC_FAN", IntentParser.parse("المروحة 3").action)
        assertEquals("3", IntentParser.parse("المروحة 3").parameter)
    }

    @Test
    fun testDoors() {
        assertEquals("DOORS_UNLOCK", IntentParser.parse("افتح الأبواب").action)
        assertEquals("DOORS_LOCK", IntentParser.parse("اقفل الأبواب").action)
    }

    @Test
    fun testWindowsShami() {
        assertEquals("WINDOWS_OPEN", IntentParser.parse("افتح الشبابيك").action)
        assertEquals("WINDOWS_CLOSE", IntentParser.parse("اقفل الشبابيك").action)
        assertEquals("WINDOWS_OPEN", IntentParser.parse("نزل الشبابيك").action)
        assertEquals("WINDOWS_CLOSE", IntentParser.parse("طلع الشبابيك").action)
    }

    @Test
    fun testLights() {
        assertEquals("LIGHTS_ON", IntentParser.parse("شغل الأنوار").action)
        assertEquals("LIGHTS_OFF", IntentParser.parse("طفي المصابيح").action)
    }

    @Test
    fun testSunroof() {
        assertEquals("SUNROOF_OPEN", IntentParser.parse("افتح فتحة السقف").action)
        assertEquals("SUNROOF_CLOSE", IntentParser.parse("اقفل فتحة السقف").action)
    }

    @Test
    fun testStatus() {
        assertEquals("GET_STATUS", IntentParser.parse("حالة السيارة").action)
    }

    @Test
    fun testShamiDialect() {
        assertEquals("AC_ON", IntentParser.parse("شغلي المكيّف").action)
        assertEquals("WINDOWS_CLOSE", IntentParser.parse("سكري الشبابيك").action)
        assertEquals("AC_ON", IntentParser.parse("برد شوي").action)
    }
}
