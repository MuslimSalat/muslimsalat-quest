package com.muslimsalat.quest.ui

import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.Slider
import androidx.compose.material3.Switch
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp

/** A page with a title and a back arrow, centred in a column so it reads well in a wide window. */
@Composable
fun Page(title: String, onBack: (() -> Unit)?, foot: (@Composable () -> Unit)? = null, content: @Composable () -> Unit) {
    val p = palette
    Box(Modifier.fillMaxSize().background(p.bg), contentAlignment = Alignment.TopCenter) {
        Column(Modifier.widthIn(max = 560.dp).fillMaxSize()) {
            Row(Modifier.fillMaxWidth().heightIn(min = 64.dp).padding(horizontal = 8.dp), verticalAlignment = Alignment.CenterVertically) {
                if (onBack != null) Text("‹", Modifier.clickable(onClick = onBack).padding(horizontal = 14.dp, vertical = 6.dp), color = p.ink, fontSize = 30.sp)
                Text(title, style = Title, color = p.ink)
            }
            Column(Modifier.weight(1f).verticalScroll(rememberScrollState()).padding(horizontal = 16.dp), verticalArrangement = Arrangement.spacedBy(10.dp)) {
                content()
                Spacer(Modifier.height(8.dp))
            }
            if (foot != null) Box(Modifier.padding(16.dp)) { foot() }
        }
    }
}

@Composable
@Composable
fun Card(content: @Composable () -> Unit) {
    val p = palette
    Column(Modifier.fillMaxWidth().clip(RoundedCornerShape(16.dp)).background(p.card).border(BorderStroke(1.dp, p.line), RoundedCornerShape(16.dp))) { content() }
}

@Composable
fun Item(label: String, value: String = "", sub: String = "", selected: Boolean? = null, chevron: Boolean = selected == null, onClick: (() -> Unit)? = null) {
    val p = palette
    Row(
        Modifier.fillMaxWidth().heightIn(min = 56.dp).then(if (onClick != null) Modifier.clickable(onClick = onClick) else Modifier)
            .background(if (selected == true) p.gold.copy(alpha = .16f) else Color.Transparent).padding(horizontal = 16.dp, vertical = 8.dp),
        verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(12.dp),
    ) {
        if (selected != null) Box(Modifier.size(20.dp).border(2.dp, if (selected) p.gold else p.muted, CircleShape).padding(4.dp).background(if (selected) p.gold else Color.Transparent, CircleShape))
        Column(Modifier.weight(1f)) {
            Text(label, color = p.ink, fontWeight = FontWeight.SemiBold, fontSize = 16.sp)
            if (sub.isNotEmpty()) Text(sub, color = p.muted, fontSize = 13.sp)
        }
        if (value.isNotEmpty()) Text(value, color = p.muted, fontSize = 15.sp)
        if (chevron) Text("›", color = p.muted, fontSize = 22.sp)
    }
}

@Composable
fun SwitchItem(label: String, on: Boolean, sub: String = "", onChange: (Boolean) -> Unit) {
    val p = palette
    Row(Modifier.fillMaxWidth().heightIn(min = 56.dp).padding(horizontal = 16.dp, vertical = 8.dp), verticalAlignment = Alignment.CenterVertically) {
        Column(Modifier.weight(1f)) {
            Text(label, color = p.ink, fontWeight = FontWeight.SemiBold, fontSize = 16.sp)
            if (sub.isNotEmpty()) Text(sub, color = p.muted, fontSize = 13.sp)
        }
        Switch(on, onChange)
    }
}

@Composable
fun Group(title: String) {
    Text(title, color = palette.muted, fontWeight = FontWeight.SemiBold, fontSize = 13.sp, modifier = Modifier.padding(start = 4.dp, top = 6.dp))
}

@Composable
fun Note(text: String, warn: Boolean = false) {
    val p = palette
    Row(
        Modifier.fillMaxWidth().clip(RoundedCornerShape(14.dp)).background(p.card).border(1.dp, if (warn) p.danger else p.line, RoundedCornerShape(14.dp)).padding(12.dp),
        horizontalArrangement = Arrangement.spacedBy(10.dp),
    ) { Text(text, color = if (warn) p.danger else p.muted, fontSize = 14.sp) }
}

@Composable
fun Segmented(options: List<String>, selected: Int, onSelect: (Int) -> Unit) {
    val p = palette
    Row(Modifier.fillMaxWidth().clip(RoundedCornerShape(26.dp)).background(p.card).border(1.dp, p.line, RoundedCornerShape(26.dp)).padding(4.dp)) {
        options.forEachIndexed { i, label ->
            Box(
                Modifier.weight(1f).heightIn(min = 44.dp).clip(RoundedCornerShape(22.dp)).background(if (i == selected) p.gold else Color.Transparent).clickable { onSelect(i) },
                contentAlignment = Alignment.Center,
            ) { Text(label, color = if (i == selected) p.onGold else p.muted, fontWeight = FontWeight.SemiBold, fontSize = 14.sp) }
        }
    }
}

@Composable
fun GoldButton(text: String, enabled: Boolean = true, onClick: () -> Unit) {
    val p = palette
    Box(
        Modifier.fillMaxWidth().heightIn(min = 52.dp).clip(RoundedCornerShape(26.dp)).background(if (enabled) p.gold else p.line)
            .then(if (enabled) Modifier.clickable(onClick = onClick) else Modifier),
        contentAlignment = Alignment.Center,
    ) { Text(text, color = if (enabled) p.onGold else p.muted, fontWeight = FontWeight.SemiBold, fontSize = 16.sp) }
}

@Composable
fun OutlineButton(text: String, onClick: () -> Unit) {
    val p = palette
    Box(
        Modifier.fillMaxWidth().heightIn(min = 52.dp).clip(RoundedCornerShape(26.dp)).border(1.5.dp, p.gold, RoundedCornerShape(26.dp)).clickable(onClick = onClick),
        contentAlignment = Alignment.Center,
    ) { Text(text, color = p.goldText, fontWeight = FontWeight.SemiBold, fontSize = 16.sp) }
}

@Composable
fun TextLink(text: String, onClick: () -> Unit) {
    Box(Modifier.fillMaxWidth().heightIn(min = 44.dp).clickable(onClick = onClick), contentAlignment = Alignment.Center) {
        Text(text, color = palette.muted, fontWeight = FontWeight.SemiBold, textAlign = TextAlign.Center)
    }
}

@Composable
fun VolumeSlider(value: Float, onChange: (Float) -> Unit) = Slider(value, onChange, Modifier.padding(horizontal = 16.dp))
