package com.muslimsalat.quest.core

/**
 * Font size for the big countdown at the heart of the dial. It is normally a fifth and a bit of the dial, but a long
 * time such as "11:59" is wider than the space inside the rings, so the size shrinks until the text fits on one line.
 * Digits are about 0.62 em wide in the display font and the colon about 0.3 em.
 */
object CountdownFit {
    private const val DIGIT_EM = 0.62f
    private const val OTHER_EM = 0.30f
    private const val ROOMY = 0.235f
    private const val INNER_WIDTH = 0.46f

    fun widthInEm(text: String): Float = text.sumOf { (if (it.isDigit()) DIGIT_EM else OTHER_EM).toDouble() }.toFloat()

    fun fontSize(dial: Float, text: String): Float {
        val em = widthInEm(text).coerceAtLeast(DIGIT_EM)
        return minOf(dial * ROOMY, dial * INNER_WIDTH / em)
    }
}
