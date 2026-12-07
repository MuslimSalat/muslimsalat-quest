package com.muslimsalat.quest

import com.muslimsalat.quest.core.CountdownFit
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test

class CountdownFitTest {
    private val dial = 506f

    @Test fun textAlwaysFitsInsideTheRings() {
        for (text in listOf("0:07", "6:16", "11:59", "23:59", "12:00:07")) {
            val width = CountdownFit.widthInEm(text) * CountdownFit.fontSize(dial, text)
            assertTrue("$text is $width wide", width <= dial * 0.46f + 0.01f)
        }
    }

    @Test fun shortTextKeepsTheRoomySize() {
        assertEquals(dial * 0.235f, CountdownFit.fontSize(dial, "0"), 0.001f)
    }

    @Test fun longerTextIsNeverLargerThanShorterText() {
        assertTrue(CountdownFit.fontSize(dial, "11:59") <= CountdownFit.fontSize(dial, "6:16"))
    }
}
