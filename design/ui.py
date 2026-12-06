"""Pieces of the Quest app UI, drawn as static markup. 1 CSS px = 1 dp on the panel."""
import astro

ICONS = {
    "adhan": '<path d="M4 9h3l5-4v14l-5-4H4z"/><path d="M15.5 9a4 4 0 0 1 0 6"/><path d="M18.5 6.5a8 8 0 0 1 0 11"/>',
    "chime": '<path d="M6 16V11a6 6 0 0 1 12 0v5l1.5 2h-15z"/><path d="M10 21h4"/>',
    "silent": '<rect x="3" y="6" width="18" height="12" rx="3"/><path d="M7 11h10M7 14h6"/>',
    "off": '<path d="M6 16V11a6 6 0 0 1 9-5.2M18 11v5l1.5 2H8"/><path d="M10 21h4M3 3l18 18"/>',
    "pin": '<path d="M12 21s-6.5-6-6.5-11.2a6.5 6.5 0 0 1 13 0C18.5 15 12 21 12 21z"/><circle cx="12" cy="9.8" r="2.3"/>',
    "search": '<circle cx="11" cy="11" r="6.5"/><path d="M16 16l5 5"/>',
    "right": '<path d="M9 5l7 7-7 7"/>',
    "back": '<path d="M15 5l-7 7 7 7"/>',
    "check": '<path d="M4 12.5l5 5L20 6.5"/>',
    "qibla": '<path d="M12 3l8 4v10l-8 4-8-4V7z"/><path d="M4 7l8 4 8-4M4 11l8 4 8-4"/>',
    "sliders": '<path d="M4 7h9M17 7h3M4 17h3M11 17h9"/><circle cx="15" cy="7" r="2.2"/><circle cx="9" cy="17" r="2.2"/>',
    "moon": '<path d="M19 14.5A8 8 0 0 1 9.5 5a8 8 0 1 0 9.5 9.5z"/>',
    "wifioff": '<path d="M3 3l18 18M5 11.5a11 11 0 0 1 4-2.5M2 8a15 15 0 0 1 4.5-2.8M12 5a15 15 0 0 1 10 3M14.5 9.6a11 11 0 0 1 4.5 1.9M8.5 15a6 6 0 0 1 6.5-.5"/><path d="M12 19h.01"/>',
    "warn": '<path d="M12 4l9 16H3z"/><path d="M12 10v4M12 17h.01"/>',
    "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5h.01"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2"/>',
    "stop": '<rect x="6" y="6" width="12" height="12" rx="2" fill="currentColor"/>',
    "close": '<path d="M6 6l12 12M18 6L6 18"/>',
    "download": '<path d="M12 4v11M7 10.5l5 5 5-5M5 20h14"/>',
    "headset": '<path d="M3 11a4 4 0 0 1 4-4h10a4 4 0 0 1 4 4v3a3 3 0 0 1-3 3h-2.5L13 14.5h-2L8.500 17H6a3 3 0 0 1-3-3z"/>',
    "sun": '<circle cx="12" cy="12" r="5"/><path d="M12 2.5a9.500 9.500 0 0 1 9.500 9.500M12 21.500A9.500 9.500 0 0 1 2.500 12"/>',
    "compass": '<circle cx="12" cy="12" r="9"/><path d="M12 6.500l3 5.500-3 5.500-3-5.500z"/>',
    "heart": '<path d="M12 20s-7.5-4.6-7.5-10.2A4.3 4.3 0 0 1 12 7a4.3 4.3 0 0 1 7.5 2.8C19.5 15.4 12 20 12 20z"/>',
    "hand": '<path d="M9 12V5.500a1.500 1.500 0 0 1 3 0V11m0-1.500a1.500 1.500 0 0 1 3 0V12m0-1a1.500 1.500 0 0 1 3 0v4a6 6 0 0 1-6 6h-1c-2 0-3-.8-4.200-2.400L4 15.500a1.500 1.500 0 0 1 2.300-1.900L9 16"/>',
}


def ic(name, size=22, sw=1.8):
    return (f'<svg class="ic" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>')


def panel(w, h, body, theme="dark", cls="", style=""):
    return f'<div class="app {theme} {cls}" style="width:{w}px;height:{h}px;{style}">{body}</div>'


def btn(name, label):
    return f'<span class="ib" title="{label}">{ic(name, 22)}</span>'


# ---------- the clock ----------

LONDON = "Regent's Park Mosque (London Central Mosque)"

# (key, name, time, state, alert)  state: past / now / next / ""
DAY = [("fajr", "Fajr", "6:05", "past", "adhan"), ("rise", "Sunrise", "7:47", "past", "off"),
       ("dhuhr", "Dhuhr", "11:57", "now", "adhan"), ("asr", "Asr", "1:37", "next", "adhan"),
       ("maghrib", "Maghrib", "3:55", "", "adhan"), ("isha", "Isha", "5:33", "", "adhan")]

# Jakarta, Friday 19 February 2027 (12 Ramadan 1448): Imsak 10 minutes before Fajr.
JKT_EVE = [("fajr", "Fajr", "4:41", "past", "adhan"), ("rise", "Sunrise", "5:55", "past", "off"),
           ("dhuhr", "Jumu'ah", "12:10", "past", "adhan"), ("asr", "Asr", "3:20", "now", "adhan"),
           ("maghrib", "Iftar · Maghrib", "6:18", "next", "adhan"), ("isha", "Isha", "7:28", "", "adhan")]
JKT_DAWN = [("suhoor", "Suhoor reminder", "4:01", "next", "chime"), ("imsak", "Imsak", "4:31", "", "chime"),
            ("fajr", "Fajr", "4:41", "", "adhan"), ("dhuhr", "Jumu'ah", "12:10", "", "adhan"),
            ("asr", "Asr", "3:20", "", "adhan"), ("maghrib", "Iftar · Maghrib", "6:18", "", "adhan"),
            ("isha", "Isha", "7:28", "", "adhan")]
# London, same day: the API gives Imsak equal to Fajr, so one row.
LDN_DAWN = [("suhoor", "Suhoor reminder", "4:57", "next", "chime"), ("fajr", "Fajr · suhoor ends", "5:27", "", "adhan"),
            ("rise", "Sunrise", "7:04", "", "off"), ("dhuhr", "Jumu'ah", "12:19", "", "adhan"),
            ("asr", "Asr", "2:53", "", "adhan"), ("maghrib", "Iftar · Maghrib", "5:25", "", "adhan"),
            ("isha", "Isha", "6:54", "", "adhan")]


def rows(data, alerts=True):
    out = []
    for key, name, time, state, mode in data:
        mark = f'<span class="am">{ic(mode, 16)}</span>' if alerts else ""
        out.append(f'<div class="row {state} k-{key}"><span class="nm">{name}</span>{mark}<span class="tm">{time}</span></div>')
    return "".join(out)


def count(big, small):
    return f'<div class="count"><b>{big}</b><i>{small}</i></div>'


def banner(kind, icon, title, sub="", action="", close=False):
    s = f'<small>{sub}</small>' if sub else ""
    a = f'<span class="act">{action}</span>' if action else ""
    c = f'<span class="x">{ic("close", 16)}</span>' if close else ""
    return f'<div class="ban {kind}">{ic(icon, 20)}<span class="bt"><b>{title}</b>{s}</span>{a}{c}</div>'


def compact_simple(data=DAY, label="Asr in", big="0:38", small=":12", sub="Asr at 1:37 pm", place="London",
            times=LONDON, ramadan="", top="", foot="", theme="dark", w=320, h=500, cls=""):
    ram = f'<div class="ram">{ic("moon", 15)}<span>{ramadan}</span></div>' if ramadan else ""
    many = " many" if len(data) > 6 else ""
    tight = " tight" if top else ""
    foot = foot or f'Times: {times}'
    body = f'''<div class="chead"><span class="place">{place}</span><span class="tools">{btn("qibla", "Qibla")}{btn("sliders", "Settings")}</span></div>
{top}{ram}<div class="hero"><span class="lab">{label}</span>{count(big, small)}<span class="sub">{sub}</span></div>
<div class="rows">{rows(data)}</div>
<div class="foot">{foot}</div>'''
    return panel(w, h, body, theme, f"clock compact{many}{tight} {cls}")


def large_simple(data=DAY, label="Next prayer", name="Asr", big="0:38", small=":12", sub="at 1:37 pm",
          date="Sunday 6 December", hijri="26 Jumada II 1448", place="London", times=LONDON, ramadan="",
          top="", theme="dark", w=1024, h=640):
    ram = f'<div class="ram">{ic("moon", 18)}<span>{ramadan}</span></div>' if ramadan else ""
    many = " many" if len(data) > 6 else ""
    body = f'''<div class="lleft">{ram}<span class="lab">{label}</span><span class="pname">{name}</span>{count(big, small)}<span class="sub">{sub}</span>
<div class="times">{ic("pin", 18)}<span>Times: {times}</span></div></div>
<div class="lright"><div class="chead"><span class="date"><b>{date}</b><small>{hijri} · {place}</small></span><span class="tools">{btn("qibla", "Qibla")}{btn("sliders", "Settings")}</span></div>
{top}<div class="rows">{rows(data)}</div>
<div class="awake">{ic("headset", 16)}<span>Alerts sound while your Quest is awake</span></div></div>'''
    return panel(w, h, body, theme, "clock large" + many)


# ---------- the astrolabe face (default) ----------

def _now(data, big, small):
    """Present time, worked back from the next row and the countdown shown."""
    nxt = next(d for d in data if d[3] == "next")
    h, m = (int(x) for x in big.split(":"))
    return astro.minutes(nxt[0], nxt[2]) - (h * 60 + m + int(small.strip(":")) / 60)


def _arabic(key, name):
    return astro.ARABIC["jumuah"] if name.startswith("Jumu") else astro.ARABIC[key]


def compact(data=DAY, label="Asr in", big="0:38", small=":12", sub="at 1:37 pm", place="London",
            times=LONDON, ramadan="", top="", foot="", theme="dark", w=320, h=500, cls="", rise=None):
    many = len(data) > 6
    size = 214 if top else (254 if many else 270)
    short = {"Suhoor reminder": "Suhoor rem.", "Iftar · Maghrib": "Iftar", "Fajr · suhoor ends": "Fajr"}
    cells = "".join(f'<div class="c {s}"><i></i><span>{short.get(n, n)}</span><b>{t}</b></div>' for _, n, t, s, _ in data)
    foot = foot or f'Times: {times}'
    ram = f'<small>{ramadan}</small>' if ramadan else ""
    label = label.replace("Suhoor reminder", "Suhoor alert")
    body = f"""<div class="chead"><span class="place">{place}{ram}</span><span class="tools">{btn("qibla", "Qibla")}{btn("sliders", "Settings")}</span></div>
{top}{astro.clock(data, _now(data, big, small), size, label, big, small, sub, rise)}
<div class="agrid" style="grid-template-rows:repeat({(len(data) + 1) // 2},auto)">{cells}</div>
<div class="foot">{foot}</div>"""
    return panel(w, h, body, theme, f"clock acompact{' many' if many else ''} {cls}")


def large(data=DAY, label="Asr in", name="", big="0:38", small=":12", sub="at 1:37 pm",
          date="Sunday 6 December", hijri="26 Jumada II 1448", place="London", times=LONDON, ramadan="",
          top="", theme="dark", w=1024, h=640, hijri_ar="٢٦ جمادى الآخرة ١٤٤٨", rise=None):
    ram = f'<div class="ram">{ic("moon", 16)}<span>{ramadan}</span></div>' if ramadan else ""
    many = " many" if len(data) > 6 else ""
    items = "".join(
        f'<div class="r {s} k-{k}"><i></i><span class="en">{n}</span><span class="arabic">{_arabic(k, n)}</span>'
        f'<span class="am">{ic(m, 16)}</span><b>{t}</b></div>' for k, n, t, s, m in data)
    body = f"""<div class="aleft">{ram}{astro.clock(data, _now(data, big, small), 530, label, big, small, sub, rise)}</div>
<div class="aright"><div class="chead"><span class="date"><b>{date}</b><small>{hijri} · {place}</small><small class="arabic">{hijri_ar}</small></span><span class="tools">{btn("qibla", "Qibla")}{btn("sliders", "Settings")}</span></div>
{top}<div class="arows">{items}</div>
<div class="afoot"><span>{ic("pin", 15)} Times: {times}</span><span>{ic("headset", 15)} Alerts sound while your Quest is awake</span></div></div>"""
    return panel(w, h, body, theme, "clock alarge" + many)


# ---------- generic screens (400 x 640) ----------

def screen(title, body, theme="dark", back=True, w=400, h=640, foot=""):
    b = f'<span class="ib">{ic("back", 22)}</span>' if back else ""
    head = f'<div class="shead">{b}<h4>{title}</h4></div>' if title else ""
    f = f'<div class="sfoot">{foot}</div>' if foot else ""
    return panel(w, h, f'{head}<div class="sbody">{body}</div>{f}', theme, "scr")


def item(label, value="", icon="", chevron=True, sel=None, sub=""):
    lead = ic(icon, 20) if icon else ""
    if sel is not None:
        lead = f'<span class="radio{" on" if sel else ""}"></span>'
    s = f'<small>{sub}</small>' if sub else ""
    v = f'<span class="val">{value}</span>' if value else ""
    c = ic("right", 16) if chevron and sel is None else ""
    return f'<div class="it{" sel" if sel else ""}">{lead}<span class="il"><b>{label}</b>{s}</span>{v}{c}</div>'


def toggle(label, on=True, sub=""):
    s = f'<small>{sub}</small>' if sub else ""
    return f'<div class="it"><span class="il"><b>{label}</b>{s}</span><span class="sw{" on" if on else ""}"></span></div>'


def card(*items):
    return f'<div class="card">{"".join(items)}</div>'


def group(title):
    return f'<div class="grp">{title}</div>'


def note(text, icon="info"):
    return f'<div class="note">{ic(icon, 18)}<span>{text}</span></div>'


def button(text, kind="primary", icon=""):
    i = ic(icon, 20) if icon else ""
    return f'<div class="b {kind}">{i}<span>{text}</span></div>'


def seg(options, on):
    return '<div class="seg">' + "".join(f'<span class="{"on" if o == on else ""}">{o}</span>' for o in options) + "</div>"


def dial(bearing, size=250):
    return (f'<div class="dial" style="width:{size}px;height:{size}px"><i class="q-body"></i><i class="q-rete"></i>'
            f'<i class="q-kaaba" style="transform:rotate({bearing}deg)"></i><i class="q-needle" style="transform:rotate({bearing}deg)"></i>'
            f'<i class="q-hub"></i></div>')
