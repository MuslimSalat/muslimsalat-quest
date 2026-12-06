"""Drawn rooms for the "placed clock" boards (illustrations, not headset captures). 1280 x 720."""
import itertools
import re


def _passthrough_wall():
    return '''<svg viewBox="0 0 1280 720" width="1280" height="720" aria-hidden="true">
<defs><linearGradient id="pw" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#D9D3C8"/><stop offset="1" stop-color="#B9B1A3"/></linearGradient>
<linearGradient id="pf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8C6F52"/><stop offset="1" stop-color="#6C5340"/></linearGradient>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#A9C3DA"/><stop offset="1" stop-color="#E5E8E6"/></linearGradient></defs>
<rect width="1280" height="590" fill="url(#pw)"/><rect y="590" width="1280" height="130" fill="url(#pf)"/><rect y="582" width="1280" height="10" fill="#EEEAE2"/>
<g transform="translate(70 90)"><rect width="250" height="330" fill="#F2EFE8"/><rect x="14" y="14" width="222" height="302" fill="url(#sky)"/><path d="M125 14v302M14 165h222" stroke="#F2EFE8" stroke-width="10"/><path d="M14 270q60-40 110-12t112-22v80H14z" fill="#8FA48C"/></g>
<g transform="translate(1120 360)"><rect x="34" y="140" width="70" height="90" rx="8" fill="#B96F4B"/><path d="M69 145C20 110 20 60 34 30c28 24 40 70 35 115zm0 0c6-60 30-100 64-112 6 45-18 90-64 112zm0 0C60 90 64 40 82 0c22 40 18 100-13 145z" fill="#4E7049"/></g>
<g transform="translate(60 480)"><rect width="330" height="110" rx="26" fill="#5E6B72"/><rect x="18" y="-46" width="294" height="76" rx="22" fill="#6C7A82"/><rect x="26" y="110" width="12" height="26" fill="#3D3129"/><rect x="292" y="110" width="12" height="26" fill="#3D3129"/></g>
</svg>'''


def _passthrough_desk():
    return '''<svg viewBox="0 0 1280 720" width="1280" height="720" aria-hidden="true">
<defs><linearGradient id="dw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#CFC8BB"/><stop offset="1" stop-color="#B4AC9E"/></linearGradient>
<linearGradient id="dd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#A67C55"/><stop offset="1" stop-color="#7B583C"/></linearGradient></defs>
<rect width="1280" height="720" fill="url(#dw)"/>
<g transform="translate(120 70)"><rect width="300" height="14" fill="#7B583C"/><rect x="18" y="-92" width="26" height="92" fill="#3F5C6E"/><rect x="48" y="-80" width="20" height="80" fill="#C69B52"/><rect x="72" y="-100" width="30" height="100" fill="#6F4140"/><circle cx="230" cy="-34" r="34" fill="#E8E3D8"/></g>
<path d="M0 520h1280v200H0z" fill="url(#dd)"/><path d="M0 520h1280v14H0z" fill="#C09468"/>
<g transform="translate(250 260)"><rect width="440" height="250" rx="12" fill="#23262B"/><rect x="12" y="12" width="416" height="226" fill="#3B4048"/><path d="M40 60h200M40 92h300M40 124h260M40 156h180" stroke="#6C737E" stroke-width="8" stroke-linecap="round"/><path d="M-40 262h520l-14 20H-26z" fill="#8E949C"/></g>
<g transform="translate(150 505)"><rect width="58" height="76" rx="10" fill="#EAE5DA"/><path d="M58 16h8a18 18 0 0 1 0 36h-8" fill="none" stroke="#EAE5DA" stroke-width="9"/></g>
<g transform="translate(520 560)"><rect width="250" height="86" rx="12" fill="#2C2F35"/><path d="M18 24h214M18 44h214M44 64h162" stroke="#555B66" stroke-width="9" stroke-linecap="round" stroke-dasharray="14 8"/></g>
</svg>'''


def _virtual_wall():
    return '''<svg viewBox="0 0 1280 720" width="1280" height="720" aria-hidden="true">
<defs><linearGradient id="vs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1D2744"/><stop offset=".62" stop-color="#B5687A"/><stop offset="1" stop-color="#F0B27E"/></linearGradient>
<linearGradient id="vw" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2A2527"/><stop offset="1" stop-color="#3B3333"/></linearGradient></defs>
<rect width="1280" height="720" fill="url(#vw)"/>
<g transform="translate(40 60)"><path d="M0 470V170a170 170 0 0 1 340 0v300z" fill="url(#vs)"/><path d="M0 390l90-70 70 40 90-90 90 80v120H0z" fill="#2B2A47"/><path d="M0 440l120-50 90 30 130-45v95H0z" fill="#191A30"/><path d="M170 0v470" stroke="#2A2527" stroke-width="10"/></g>
<path d="M0 560h1280v160H0z" fill="#58402F"/><path d="M0 560h1280" stroke="#7A5A40" stroke-width="6"/>
<path d="M220 720L420 560M640 720V560M1060 720L860 560" stroke="#4A3527" stroke-width="3"/>
<g transform="translate(1150 140)"><path d="M40 0v90" stroke="#8A7A66" stroke-width="4"/><path d="M4 130a36 40 0 0 1 72 0z" fill="#E8B83A"/><ellipse cx="40" cy="134" rx="70" ry="26" fill="#E8B83A" opacity=".16"/></g>
</svg>'''


def _virtual_desk():
    return '''<svg viewBox="0 0 1280 720" width="1280" height="720" aria-hidden="true">
<defs><linearGradient id="ns" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0B1030"/><stop offset="1" stop-color="#2E3A66"/></linearGradient></defs>
<rect width="1280" height="720" fill="#23232B"/>
<rect x="90" y="50" width="760" height="420" rx="6" fill="url(#ns)"/><path d="M90 400l130-90 90 60 150-120 130 110 110-60 150 90v80H90z" fill="#151A33"/><path d="M470 50v420M90 260h760" stroke="#23232B" stroke-width="8"/>
<path d="M780 130a42 42 0 1 1-40-62 34 34 0 0 0 40 62z" fill="#F3E9C8"/>
<path d="M0 530h1280v190H0z" fill="#3A3138"/><path d="M0 530h1280" stroke="#5B4C57" stroke-width="8"/>
<g transform="translate(170 430)"><path d="M40 100V36L100 0" fill="none" stroke="#9A8C7A" stroke-width="9"/><path d="M80-14l50 8-22 36z" fill="#E8B83A"/><ellipse cx="40" cy="104" rx="44" ry="9" fill="#9A8C7A"/><ellipse cx="150" cy="106" rx="120" ry="20" fill="#E8B83A" opacity=".12"/></g>
</svg>'''


_uid = itertools.count(1)


def _unique(draw):
    def room():
        n = next(_uid)
        return re.sub(r'(id="|url\(#)([a-z]+)', lambda m: f"{m.group(1)}{m.group(2)}_{n}", draw())
    return room


ROOMS = {k: _unique(v) for k, v in ((("pass", "wall"), _passthrough_wall), (("pass", "desk"), _passthrough_desk),
                                    (("virtual", "wall"), _virtual_wall), (("virtual", "desk"), _virtual_desk))}


def bar(w):
    """The window bar Horizon OS draws under every app window (simplified)."""
    return f'<div class="winbar" style="width:{w}px"><span class="dots"></span><span class="grab"></span><span class="x"></span></div>'


def placed(room, spot, panel_html, pw, ph, scale, x, y, extra=""):
    w, h = round(pw * scale), round(ph * scale)
    return (f'<div class="scene">{ROOMS[(room, spot)]()}'
            f'<div class="win" style="left:{x}px;top:{y}px;width:{w}px;height:{h + 38}px">'
            f'<div class="winin" style="width:{w}px;height:{h}px"><div style="transform:scale({scale});transform-origin:0 0">{panel_html}</div></div>'
            f'{bar(min(w, 190))}</div>{extra}</div>')
