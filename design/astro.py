"""The astrolabe: the main clock face, the adhan face and the see-through Qibla. No star-like shapes.

The clock is a 24-hour astrolabe: noon at the top, midnight at the bottom. The outer limb carries the hours, the
enamel band inside it carries the prayer periods with a bead where each begins, and a rule with the sun (a crescent
at night) points at the present time.
"""
import itertools
import math

_uid = itertools.count(1)
AR = "٠١٢٣٤٥٦٧٨٩"

ARABIC = {"fajr": "الفجر", "rise": "الشروق", "dhuhr": "الظهر", "jumuah": "الجمعة", "asr": "العصر",
          "maghrib": "المغرب", "isha": "العشاء", "suhoor": "السحور", "imsak": "الإمساك"}


def arnum(n):
    return "".join(AR[int(d)] for d in str(n))


def minutes(key, text):
    """'1:37' of the asr row -> minutes after midnight."""
    h, m = (int(x) for x in text.split(":"))
    if key in ("asr", "maghrib", "isha") and h < 12:
        h += 12
    if key == "dhuhr" and h < 10:
        h += 12
    return h * 60 + m


def angle(mins):
    return (mins / 60 - 12) * 15


def pt(r, deg):
    t = math.radians(deg)
    return r * math.sin(t), -r * math.cos(t)


def xy(r, deg):
    x, y = pt(r, deg)
    return f"{x:.1f} {y:.1f}"


def arc(r, a0, a1):
    sweep = (a1 - a0) % 360
    return f"M{xy(r, a0)}A{r} {r} 0 {1 if sweep > 180 else 0} 1 {xy(r, a0 + sweep)}"


def line(r0, r1, deg, color, width, extra=""):
    x0, y0 = pt(r0, deg)
    x1, y1 = pt(r1, deg)
    return f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{color}" stroke-width="{width}" stroke-linecap="round" {extra}/>'


def circle(r, fill="none", stroke="none", width=0, cx=0, cy=0, extra=""):
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" {extra}/>'


def _svg(body, size):
    return f'<svg viewBox="-300 -300 600 600" width="{size}" height="{size}" aria-hidden="true">{body}</svg>'


def _defs(i):
    return (f'<defs><linearGradient id="br{i}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0BC"/><stop offset=".28" stop-color="#E7BF63"/>'
            f'<stop offset=".55" stop-color="#C4953A"/><stop offset=".78" stop-color="#F0CF7C"/><stop offset="1" stop-color="#7E5A18"/></linearGradient>'
            f'<radialGradient id="sk{i}" cx=".5" cy=".36" r=".72"><stop offset="0" stop-color="#34458F"/><stop offset=".55" stop-color="#1A2452"/><stop offset="1" stop-color="#0A0F29"/></radialGradient>'
            f'<radialGradient id="su{i}" cx=".38" cy=".34" r=".75"><stop offset="0" stop-color="#FFF8DC"/><stop offset=".45" stop-color="#FFD257"/><stop offset="1" stop-color="#B97F0E"/></radialGradient>'
            f'<clipPath id="cl{i}"><circle r="230"/></clipPath></defs>')


def _limb(i):
    s = [circle(298, f"url(#br{i})", "#5A3E0C", 2), circle(296, "none", "#FFF3C6", 1, extra='opacity=".8"'), circle(288, "none", "#6B4A10", 1.2)]
    s.append(circle(292, "none", "#6B4A10", 3, extra='stroke-dasharray="0.1 7.54" stroke-linecap="round"'))
    s.append(circle(292, "none", "#FFF6D2", 1.6, cx=-.5, cy=-.5, extra='stroke-dasharray="0.1 7.54" stroke-linecap="round"'))
    ink = "#432A03"
    for q in range(96):  # every quarter hour
        d = q * 3.75
        r0 = 274 if q % 4 == 0 else (279 if q % 2 == 0 else 282)
        s.append(line(r0, 287, d, ink, 1.8 if q % 4 == 0 else .9))
    for h in range(0, 24, 2):
        d = angle(h * 60)
        x, y = pt(268, d)
        n = 24 if h == 0 else h
        rot = d % 360
        if 90 < rot < 270:
            rot -= 180
        s.append(f'<text x="{x:.1f}" y="{y:.1f}" transform="rotate({rot:.1f} {x:.1f} {y:.1f})" font-family="Amiri,serif" font-weight="700" font-size="15" fill="{ink}" text-anchor="middle" dominant-baseline="central">{arnum(n)}</text>')
    s.append(circle(261, "none", "#5A3E0C", 2))
    return "".join(s)


def _plate(i, rise, dusk):
    """The engraved plate under the rete: almucantars, azimuth lines, horizon (sunrise to sunset)."""
    g = [circle(230, f"url(#sk{i})")]
    for k in range(1, 9):
        g.append(circle(18 + k * 31, "none", "#E8B83A", .8, 0, -96 + k * 15, 'opacity=".20"'))
    for a in range(-75, 90, 25):
        x = a * 4.2
        g.append(f'<path d="M0 -96Q{x * .55:.0f} {20:.0f} {x:.0f} 250" fill="none" stroke="#E8B83A" stroke-width=".8" opacity=".16"/>')
    x0, y0 = pt(230, angle(rise))
    x1, y1 = pt(230, angle(dusk))
    horizon = f"M{x0:.1f} {y0:.1f}Q0 {max(y0, y1) + 70:.1f} {x1:.1f} {y1:.1f}"
    g.append(f'<path d="{horizon}L{x1:.1f} 300L{x0:.1f} 300Z" fill="#050818" opacity=".42"/>')
    g.append(f'<path d="{horizon}" fill="none" stroke="#E8B83A" stroke-width="1.8" opacity=".62"/>')
    g.append('<path d="M0 -230V230M-230 0H230" stroke="#E8B83A" stroke-width=".8" opacity=".22"/>')
    return f'<g clip-path="url(#cl{i})">{"".join(g)}</g>'


def _band(i, data):
    pts = {k: minutes(k, t) for k, _, t, _, _ in data}
    states = {k: s for k, _, _, s, _ in data}
    s = [circle(246, "none", "#0F1637", 30)]
    order = [k for k in ("fajr", "rise", "dhuhr", "asr", "maghrib", "isha") if k in pts]
    for n, k in enumerate(order):
        a0 = angle(pts[k])
        nxt = order[(n + 1) % len(order)]
        a1 = angle(pts[nxt])
        st = states[k]
        if st == "now":
            color, op = "#F2C44C", 1
        elif k == "rise":
            color, op = "#3A4778", .35
        elif st == "past":
            color, op = "#7A6330", .6
        else:
            color, op = {"fajr": "#6C7FCB", "dhuhr": "#4D5C9C", "asr": "#56649F", "maghrib": "#8A5F86", "isha": "#37417A"}[k], .95
        s.append(f'<path d="{arc(246, a0 + .8, a1 - .8)}" fill="none" stroke="{color}" stroke-width="24" opacity="{op}"/>')
        if st == "now":
            s.append(f'<path d="{arc(246, a0 + .8, a1 - .8)}" fill="none" stroke="#FFF3C4" stroke-width="2" opacity=".9"/>')
    s.append(circle(261, "none", f"url(#br{i})", 4) + circle(231, "none", f"url(#br{i})", 5))
    for n, k in enumerate(order):
        a0 = angle(pts[k])
        span = (angle(pts[order[(n + 1) % len(order)]]) - a0) % 360
        if span < 30 or k == "rise":
            continue
        mid = (a0 + span / 2) % 360
        flip = 90 < mid < 270
        d0, d1 = mid - span / 2, mid + span / 2
        path = f"M{xy(246, d1)}A246 246 0 0 0 {xy(246, d0)}" if flip else f"M{xy(246, d0)}A246 246 0 0 1 {xy(246, d1)}"
        ink = "#3B2600" if states[k] == "now" else "#FFEFC4"
        s.append(f'<path id="tp{i}{k}" d="{path}" fill="none"/><text font-family="Amiri,serif" font-weight="700" font-size="18" fill="{ink}" opacity="{.7 if states[k] == "past" else 1}">'
                 f'<textPath href="#tp{i}{k}" startOffset="50%" text-anchor="middle" dominant-baseline="central">{ARABIC[k]}</textPath></text>')
    for k, _, t, st, _ in data:
        d = angle(minutes(k, t))
        x, y = pt(246, d)
        if k in ("suhoor", "imsak"):
            s.append(circle(5.5, "#0F1637", "#FFE7A6", 2.5, x, y))
        elif st == "next":
            s.append(circle(22, "none", "#FFD76A", 3.5, x, y) + circle(12, f"url(#su{i})", "#5A3E0C", 1.5, x, y))
        elif k == "rise":
            s.append(circle(6, "#2A356A", "#C9D0EA", 2, x, y))
        else:
            s.append(circle(9, "#8E7A4A" if st == "past" else "#FFF4D6", "#5A3E0C", 1.5, x, y))
    return "".join(s)


def _rule(i, now, night):
    d = angle(now)
    x, y = pt(205 if night else 246, d)
    s = [f'<g transform="rotate({d:.2f})" fill="url(#br{i})" stroke="#4E3507" stroke-width="1"><path d="M-5 -166L-2 -222L0 -297L2 -222L5 -166Z"/>'
         '<path d="M-3.5 168L-2 205Q-12 214 0 229Q12 214 2 205L3.5 168Z"/></g>']
    s.append(circle(25, "#FFD257", extra=f'opacity=".16" transform="translate({x:.1f} {y:.1f})"'))
    if night:  # a crescent alone, never a star
        s.append(f'<g transform="translate({x:.1f} {y:.1f})"><path d="M5 -14A14.5 14.5 0 1 0 14 6A12 12 0 0 1 5 -14Z" fill="#FFF1C2" stroke="#6B4A10" stroke-width="1.2"/></g>')
    else:
        s.append(circle(13, f"url(#su{i})", "#FFF3C4", 2, x, y))
    return "".join(s)


def _layers(size, under, over, rete_turn, core, cls=""):
    """Stack: throne, brass and plate, the pierced rete, rule and sun, then the words."""
    canvas = size * (596 / 600) / .87
    off = (size - canvas) / 2
    box = f"width:{canvas:.0f}px;height:{canvas:.0f}px;left:{off:.0f}px;top:{off:.0f}px"
    sky = size * 460 / 600
    rete = sky * .97 / .515
    roff = (size - rete) / 2
    rete_box = f"width:{rete:.0f}px;height:{rete:.0f}px;left:{roff:.0f}px;top:{roff:.0f}px"
    return (f'<div class="astro {cls}" style="width:{size}px;height:{size}px;margin-top:{size * .085:.0f}px">'
            f'<i class="a-throne" style="{box}"></i>{_svg(under, size)}'
            f'<i class="a-rete" style="{rete_box};transform:rotate({rete_turn:.1f}deg)"></i>'
            f'<span class="a-veil" style="inset:{size * .19:.0f}px"></span>'
            f'<span class="a-over">{_svg(over, size)}</span>{core}</div>')


def clock(data, now, size, label, big, small, sub, rise_at=None):
    i = next(_uid)
    if rise_at and not any(d[0] == "rise" for d in data):
        data = data + [("rise", "Sunrise", rise_at, "", "off")]
    pts = {k: minutes(k, t) for k, _, t, _, _ in data}
    rise, dusk = pts.get("rise", 7 * 60), pts.get("maghrib", 18 * 60)
    night = not rise <= now < dusk
    under = _defs(i) + _limb(i) + _plate(i, rise, dusk) + _band(i, data)
    core = (f'<div class="a-core"><span class="a-lab" style="font-size:{max(12, size * .043):.0f}px">{label}</span>'
            f'<span class="a-big" style="font-size:{size * .235:.0f}px">{big}</span>'
            f'<span class="a-sec" style="font-size:{size * .085:.0f}px">{small}</span>'
            f'<span class="a-sub" style="font-size:{max(11, size * .037):.0f}px">{sub}</span></div>')
    return _layers(size, under, _rule(i, now, night), angle(now), core)


def adhan(size, arabic, progress):
    """The same instrument while the adhan plays: the band fills with the recording."""
    i = next(_uid)
    under = [_defs(i), _limb(i), _plate(i, 7 * 60, 17 * 60), circle(246, "none", "#0F1637", 30)]
    end = max(1.0, 360 * progress)
    under.append(f'<path d="{arc(246, 0, end)}" fill="none" stroke="#F2C44C" stroke-width="22"/>')
    under.append(circle(261, "none", f"url(#br{i})", 4) + circle(231, "none", f"url(#br{i})", 5))
    x, y = pt(246, end)
    over = circle(24, "#FFD257", cx=x, cy=y, extra='opacity=".22"') + circle(13, f"url(#su{i})", "#FFF3C4", 2, x, y)
    core = f'<div class="a-core"><span class="arabic" style="font-size:{size * .092:.0f}px">{arabic}</span></div>'
    return _layers(size, "".join(under), over, 0, core, "sounding")


# ---------------------------------------------------------------- the see-through Qibla

TONE = {"wrong": ("#FF5F52", "#FFB3AB"), "right": ("#58D68D", "#FFE08A"), "set": ("#F2C44C", "#FFE08A"), "none": ("#C9CED8", "#C9CED8")}


def sight(offset, state, size=330, ghost=False, opened=False):
    """The floating sight: the astrolabe's rim, rete and throne with nothing behind them. The index at the top is
    where your head points; the rule and the Kaaba show where the Qibla is; the wedge is the turn still to make."""
    i = next(_uid)
    main, soft = TONE[state]
    s = [_defs(i)]
    turn = 0 if offset is None else -offset
    if state == "wrong":
        a0, a1 = (0, offset) if offset > 0 else (offset, 0)
        s.append(f'<path d="M0 0L{xy(234, a0)}A234 234 0 {1 if a1 - a0 > 180 else 0} 1 {xy(234, a1)}Z" fill="{main}" opacity=".22"/>')
    if state == "right":
        s.append(circle(234, main, extra='opacity=".12"') + circle(300, "none", main, 26, extra='opacity=".22"'))
    ring = [circle(262, "none", "#0C1438", 46, extra='opacity=".80"'),
            circle(289, "none", f"url(#br{i})", 11), circle(296, "none", "#FFF3C6", 1.2), circle(237, "none", f"url(#br{i})", 6)]
    ring.append(circle(289, "none", "#5A3E0C", 3, extra='stroke-dasharray="0.1 9" stroke-linecap="round"'))
    for d in range(0, 360, 2):
        long = d % 30 == 0
        ring.append(line(268 if long else (275 if d % 10 == 0 else 278), 283, d, "#FFE6A8", 2.6 if long else 1.1))
    for d in range(0, 360, 30):  # the scale turns with the head, true bearings in Arabic-Indic figures
        at = d - (119 + turn)
        x, y = pt(253, at)
        ring.append(f'<text x="{x:.1f}" y="{y:.1f}" transform="rotate({at:.0f} {x:.1f} {y:.1f})" font-family="Amiri,serif" font-weight="700" font-size="21" fill="#FFF1C8" text-anchor="middle" dominant-baseline="central">{arnum(d)}</text>')
    op = ".45" if state == "none" else "1"
    if ghost:
        ring = [circle(r, "none", "#F4F5F8", 4, extra='stroke-dasharray="14 14"') for r in (292, 237)]
    s.append(f'<g opacity="{op}">{"".join(ring)}</g>')
    if state == "wrong":
        way = 1 if offset > 0 else -1
        s.append(f'<path d="{arc(222, a0, a1)}" fill="none" stroke="{main}" stroke-width="15" stroke-linecap="round"/>')
        for k in range(1, 4):
            d = way * (14 + k * 17)
            s.append(f'<g transform="rotate({d:.1f})"><path d="M{-11 * way} -198L{11 * way} -181L{-11 * way} -164" fill="none" stroke="{main}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" opacity="{1.15 - k * .22:.2f}"/></g>')
    if state == "right":
        s.append(circle(222, "none", main, 13))
    if state != "none" and not opened:
        s.append(f'<g transform="rotate({offset})"><path d="M-9 0L-4 -150L0 -232L4 -150L9 0Z" fill="url(#br{i})" stroke="#4E3507" stroke-width="1.5"/><path d="M-2 -20L0 -214L2 -20Z" fill="{main}"/>'
                 f'<path d="M-6 0L-4 120Q-18 136 0 158Q18 136 4 120L6 0Z" fill="url(#br{i})" stroke="#4E3507" stroke-width="1.5"/></g>')
        s.append(circle(26, f"url(#br{i})", "#4E3507", 2) + circle(9, "#1A2250", "#FFF3C6", 2))
    if state != "none":
        x, y = pt(262, offset)
        s.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({offset})"><circle r="34" fill="#0B1022" stroke="{main}" stroke-width="6"/>'
                 '<rect x="-16" y="-17" width="32" height="34" rx="2" fill="#050506" stroke="#F2C44C" stroke-width="2.5"/><path d="M-16 -6H16" stroke="#F2C44C" stroke-width="5"/></g>')
    # fixed index: where your head points
    s.append(f'<path d="M0 -196L-17 -164H17Z" fill="#FFF6D8" stroke="#4E3507" stroke-width="2"/>' if state != "right" else "")
    canvas = size * (590 / 660) / .87
    off = (size - canvas) / 2
    box = f"width:{canvas:.0f}px;height:{canvas:.0f}px;left:{off:.0f}px;top:{off:.0f}px"
    rete = size * (470 / 660) / .515
    roff = (size - rete) / 2
    dim = ";opacity:.28;filter:grayscale(1)" if state == "none" else ""
    open_ = ";opacity:.1" if opened else dim
    return (f'<span class="sightbox" style="width:{size}px;height:{size}px">'
            f'<i class="s-rete" style="width:{rete:.0f}px;height:{rete:.0f}px;left:{roff:.0f}px;top:{roff:.0f}px;transform:rotate({turn - 119}deg){open_}"></i>'
            f'<svg class="sight" viewBox="-330 -330 660 660" width="{size}" height="{size}" aria-hidden="true">{"".join(s)}</svg>'
            f'<i class="s-throne" style="{box}{dim}"></i></span>')


def floor(offset, state, size=760, beam=True):
    """The astrolabe laid on your own floor, with a beam along the Qibla."""
    i = next(_uid)
    main, soft = TONE[state]
    s = [_defs(i), circle(296, "#0B1022", extra='opacity=".16"')]
    for r, w in ((296, 5), (268, 2.5), (200, 1.5), (120, 1.5), (52, 3)):
        s.append(circle(r, "none", "#FFD978", w, extra='opacity=".85"'))
    for d in range(0, 360, 5):
        s.append(line(270 if d % 30 == 0 else 282, 294, d, "#FFE6A8", 4 if d % 30 == 0 else 2))
    for d in range(0, 360, 45):
        s.append(f'<path d="M{xy(52, d)}Q{xy(150, d + 26)} {xy(200, d)}Q{xy(236, d - 18)} {xy(268, d)}" fill="none" stroke="#FFD978" stroke-width="2.5" opacity=".6"/>')
    for k in (1, 2, 3):
        s.append(circle(40 + k * 44, "none", "#FFD978", 1, 0, -70 + k * 22, 'opacity=".4"'))
    if state != "none":
        for bearing, word in ((0, "شمال"), (90, "شرق"), (180, "جنوب"), (270, "غرب")):
            at = bearing - 119 + offset
            x, y = pt(236, at)
            s.append(f'<text x="{x:.1f}" y="{y:.1f}" transform="rotate({at:.0f} {x:.1f} {y:.1f})" font-family="Amiri,serif" font-weight="700" font-size="38" fill="#FFEFC0" text-anchor="middle" dominant-baseline="central">{word}</text>')
    if state != "none" and beam:
        s.append(f'<g transform="rotate({offset})"><path d="M-34 0L-6 -430L6 -430L34 0Z" fill="{main}" opacity=".30"/>'
                 f'<path d="M-7 -52L0 -330L7 -52Z" fill="{main}"/><path d="M-30 -300L0 -352L30 -300" fill="none" stroke="{main}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/></g>')
    s.append(circle(18, f"url(#br{i})", "#5A3E0C", 2))
    return f'<svg viewBox="-440 -440 880 880" width="{size}" height="{size}" aria-hidden="true">{"".join(s)}</svg>'


def room():
    """A drawn living room as seen through passthrough, with a deep floor. 1280 x 720."""
    i = next(_uid)
    planks = "".join(f'<path d="M{640 + k * 62} 430L{640 + k * 250} 720" stroke="#6A4F38" stroke-width="2.5"/>' for k in range(-9, 10))
    return f'''<svg class="roomsvg" viewBox="0 0 1280 720" width="1280" height="720" aria-hidden="true">
<defs><linearGradient id="mrw{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#D8D1C4"/><stop offset="1" stop-color="#BDB4A5"/></linearGradient>
<linearGradient id="mrf{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6F5540"/><stop offset="1" stop-color="#9A7A5B"/></linearGradient></defs>
<rect width="1280" height="720" fill="url(#mrw{i})"/>
<path d="M0 0L150 60V430L0 560Z" fill="#A9A091"/><path d="M1280 0L1130 60V430L1280 560Z" fill="#ADA496"/><path d="M0 0H1280L1130 60H150Z" fill="#E6E1D8"/>
<path d="M150 430H1130L1280 560V720H0V560Z" fill="url(#mrf{i})"/>{planks}<path d="M150 430H1130" stroke="#EEEAE2" stroke-width="8"/>
<g transform="translate(200 120)"><rect width="200" height="230" fill="#F2EFE8"/><rect x="12" y="12" width="176" height="206" fill="#B7CCDD"/><path d="M100 12v206M12 115h176" stroke="#F2EFE8" stroke-width="9"/><path d="M12 180q50-36 88-8t88-18v64H12z" fill="#8FA48C"/></g>
<g transform="translate(880 330)"><rect width="230" height="76" rx="18" fill="#5E6B72"/><rect x="12" y="-34" width="206" height="54" rx="16" fill="#6C7A82"/><rect x="20" y="76" width="10" height="22" fill="#3D3129"/><rect x="200" y="76" width="10" height="22" fill="#3D3129"/></g>
<g transform="translate(90 330)"><rect x="20" y="86" width="56" height="70" rx="8" fill="#B96F4B"/><path d="M48 92C14 62 14 30 22 8c24 20 32 52 26 84zm0 0c4-46 22-76 48-86 4 34-14 70-48 86z" fill="#4E7049"/></g>
</svg>'''


def _marker(x, state, inside=False):
    """The mihrab that stands in your room on the Qibla line, with the Kaaba inside."""
    i = next(_uid)
    main, soft = TONE[state]
    outer = "M24 360V150C24 92 70 56 120 14C170 56 216 92 216 150V360"
    cusps = "M52 360V164Q52 146 64 138Q60 118 76 110Q76 90 96 84Q104 66 120 54Q136 66 144 84Q164 90 164 110Q180 118 176 138Q188 146 188 164V360"
    columns = "".join(f'<rect x="{cx - 7}" y="170" width="14" height="184" fill="url(#br{i})"/><rect x="{cx - 14}" y="156" width="28" height="15" rx="3" fill="url(#br{i})"/><rect x="{cx - 13}" y="350" width="26" height="12" rx="2" fill="url(#br{i})"/>' for cx in (38, 202))
    lattice = "".join(f'<circle cx="{cx}" cy="{cy}" r="22" fill="none" stroke="{soft}" stroke-width="1" opacity=".5"/>' for cy in range(118, 260, 22) for cx in range(76 + (cy % 44) // 2, 180, 44))
    k = .66 if inside else 1
    top = 262 - 192 * k if inside else 74
    return (f'<svg class="mk" style="left:{x - 120 * k:.0f}px;top:{top:.0f}px" viewBox="0 0 240 384" width="{240 * k:.0f}" height="{384 * k:.0f}" aria-hidden="true">{_defs(i)}'
            f'<clipPath id="mh{i}"><path d="{cusps}Z"/></clipPath>'
            f'<path d="{outer}Z" fill="{main}" opacity=".12"/><g clip-path="url(#mh{i})"><rect width="240" height="384" fill="#0C1438" opacity=".55"/>{lattice}</g>'
            f'<path d="{outer}" fill="none" stroke="url(#br{i})" stroke-width="9"/><path d="{cusps}" fill="none" stroke="{main}" stroke-width="3.5"/>{columns}'
            '<path d="M120 54V128" stroke="#F2C44C" stroke-width="1.5"/><path d="M110 128h20l6 16q-3 18 -16 20q-13 -2 -16 -20z" fill="#FFD76A" stroke="#7A5310" stroke-width="1.5"/><circle cx="120" cy="147" r="30" fill="#FFD76A" opacity=".2"/>'
            '<g transform="translate(120 296)"><path d="M-40 -34L0 -50L40 -34V36L0 54L-40 36Z" fill="#08080A" stroke="#F2C44C" stroke-width="2"/><path d="M-40 -34L0 -18L40 -34M0 -18V54" fill="none" stroke="#3A3A40" stroke-width="2"/><path d="M-40 -14L0 2L40 -14" fill="none" stroke="#F2C44C" stroke-width="8"/><path d="M12 45V22L24 17V40" fill="#C9962C"/></g>'
            f'<ellipse cx="120" cy="364" rx="104" ry="11" fill="{soft}" opacity=".55"/>'
            '<text x="120" y="383" font-family="Amiri,serif" font-weight="700" font-size="19" fill="#FFF1C8" text-anchor="middle">القبلة</text></svg>')


def _beam(x, state):
    """Light running over your floor from the astrolabe to the mihrab."""
    i = next(_uid)
    main, _ = TONE[state]
    return (f'<svg class="beam" viewBox="0 0 1280 720" width="1280" height="720" aria-hidden="true"><defs><linearGradient id="bm{i}" gradientUnits="userSpaceOnUse" x1="640" y1="590" x2="{x:.0f}" y2="440">'
            f'<stop offset="0" stop-color="{main}" stop-opacity=".85"/><stop offset="1" stop-color="{main}" stop-opacity=".25"/></linearGradient></defs>'
            f'<path d="M604 592L{x - 9:.0f} 438H{x + 9:.0f}L676 592Z" fill="url(#bm{i})" opacity=".62"/><path d="M640 590L{x:.0f} 440" stroke="{main}" stroke-width="3" stroke-dasharray="2 14" stroke-linecap="round"/></svg>')


def mr(offset, state, title, sub, foot="119° from true north · 4,794 km to Makkah", extra="", show_sight=True, ghost=False, button_="Done"):
    """One see-through frame (1280 x 720)."""
    parts = [room()]
    parts.append(f'<div class="floorwrap"><div class="floorin">{floor(offset or 0, state, 760, not (state != "none" and abs(offset) <= 40))}</div></div>')
    aligned = state == "right"
    if state != "none" and abs(offset) <= 40:
        mx = 640 + 700 * math.tan(math.radians(offset))
        parts.append(_beam(mx, state))
        parts.append(_marker(mx, state, aligned))
    if state == "wrong" and abs(offset) > 40:
        side = "right" if offset > 0 else "left"
        chev = "M8 6L40 40L8 74M40 6L72 40L40 74" if offset > 0 else "M72 6L40 40L72 74M40 6L8 40L40 74"
        parts.append(f'<div class="edge {side}"><svg viewBox="0 0 80 80" width="80" height="80"><path d="{chev}" fill="none" stroke="#FF5F52" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/></svg><span>Qibla</span></div>')
    if show_sight:
        parts.append(f'<div class="sightwrap{" big" if aligned else ""}">{sight(offset, state, 430 if aligned else 340, ghost, aligned)}</div>')
    parts.append(f'<div class="cue {state}"><b>{title}</b><span>{sub}</span></div>')
    parts.append(extra)
    if foot:
        parts.append(f'<div class="mrfoot">{foot}</div>')
    if button_:
        parts.append(f'<div class="mrbtn">{button_}</div>')
    return f'<div class="scene mr">{"".join(parts)}</div>'


def mr_card(body, w=640, h=560):
    """A translucent card floating in the room, for setting up."""
    return f'<div class="scene mr card_" style="width:{w}px;height:{h}px">{room()}<div class="glass">{body}</div></div>'
