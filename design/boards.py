"""Every board of the design, grouped into sections."""
from ui import *
import astro
from scenes import placed, ROOMS, bar


def b(bid, title, note_, html, w, h):
    return dict(id=bid, title=title, note=note_, html=html, w=w, h=h)


# ---------------------------------------------------------------- 1. placed clock
JKT_HIJRI = "١٢ رمضان ١٤٤٨"


def _jkt_eve_large():
    return large(JKT_EVE, "Fasting ends in", "", "0:41", ":50", "Iftar · Maghrib 6:18 pm", "Friday 19 February",
                 "12 Ramadan 1448", "Jakarta", "Kemenag Indonesia", "Ramadan · day 12", hijri_ar=JKT_HIJRI)


def _jkt_dawn_compact():
    return compact(JKT_DAWN, "Suhoor reminder in", "0:09", ":20", "Imsak 4:31 · Fajr 4:41", "Jakarta",
                   "Kemenag Indonesia", "Ramadan 12 · Friday", rise="5:55")


def clock_section():
    wall_normal = placed("pass", "wall", large(), 1024, 640, 0.66, 400, 80)
    wall_ram = placed("virtual", "wall", _jkt_eve_large(), 1024, 640, 0.66, 430, 70)
    desk_ram = placed("pass", "desk", _jkt_dawn_compact(), 320, 500, 0.84, 850, 84)
    desk_normal = placed("virtual", "desk", compact(), 320, 500, 0.84, 900, 84)
    return [
        b("wall-day", "Astrolabe, on a wall, passthrough", "An ordinary Sunday in London. The instrument is a 24-hour dial, noon at the top: the gold band is the prayer you are in (Dhuhr), the ringed bead is the next one (Asr), and the rule carries the sun to the present time. The countdown sits at its heart.", wall_normal, 1280, 720),
        b("desk-ramadan", "Astrolabe, over a desk, passthrough, Ramadan", "Before dawn in Jakarta: a crescent rides the rule at night, Suhoor reminder and Imsak get small beads of their own. Horizon OS snaps windows to walls only, so a desk clock floats just above the desk.", desk_ram, 1280, 720),
        b("wall-ramadan", "Astrolabe, on a wall, virtual room, Ramadan", "Friday evening: Dhuhr reads Jumu'ah, and the countdown is to Iftar. One alert at Maghrib, never two.", wall_ram, 1280, 720),
        b("desk-day", "Astrolabe, over a desk, virtual room", "The same window looks the same in passthrough and in a virtual home. The window itself has a solid navy back, so it stays readable over anything.", desk_normal, 1280, 720),
    ]


def size_section():
    return [
        b("size-large", "Astrolabe, large: 1024 × 640 (default)", "For a wall. The astrolabe is 530 dp across with the countdown inside it; today's times beside it carry their Arabic names.", large(), 1024, 640),
        b("size-compact", "Astrolabe, compact: 320 × 500 (default)", "The smallest window Horizon OS allows. For a desk or beside a window.", compact(), 320, 500),
        b("size-compact-ldn-ram", "Compact, Ramadan in London", "London's API gives Imsak equal to Fajr, so there is one row, \"Fajr · suhoor ends\", and one alert (open question, same on every app).",
          compact(LDN_DAWN, "Suhoor reminder in", "0:12", ":05", "Suhoor ends at 5:27 am", "London", LONDON, "Ramadan 12 · Friday"), 320, 500),
        b("size-compact-light", "Compact, light theme", "Display › Theme: System, Light or Dark. The brass and the night sky keep their colours.", compact(theme="light"), 320, 500),
        b("size-large-ram", "Large, Ramadan before dawn", "Seven rows. The window's own size decides the layout: drag a corner and it switches.",
          large(JKT_DAWN, "Suhoor reminder in", "", "0:09", ":20", "Imsak 4:31 · Fajr 4:41", "Friday 19 February", "12 Ramadan 1448", "Jakarta", "Kemenag Indonesia", "Ramadan · day 12", hijri_ar=JKT_HIJRI, rise="5:55"), 1024, 640),
        b("size-simple-large", "Simple face, large (option)", "Display › Face: Simple. The plain clock, with the biggest countdown (184 dp) for reading from the far side of a room.", large_simple(), 1024, 640),
        b("size-simple-compact", "Simple face, compact (option)", "Same times, alerts and rules; only the face changes.", compact_simple(), 320, 500),
    ]


def _step(n, title, text, art):
    return panel(400, 460, f'<div class="stepart">{art}</div><div class="steptext"><span class="n">{n}</span><b>{title}</b><p>{text}</p></div>', "dark", "step")


def place_section():
    mini = '<div class="mini"><b></b><i></i><i></i></div>'
    a1 = f'<div class="s1">{mini}<div class="grabdemo">{bar(120)}</div><span class="handic">{ic("hand", 46, 1.4)}</span></div>'
    a2 = f'<div class="s2"><div class="wallline"></div>{mini}<div class="snap"></div></div>'
    a3 = f'<div class="s3">{mini}<div class="corner"></div><div class="mini big"><b></b><i></i><i></i></div></div>'
    return [
        b("place-1", "1. Grab", "", _step("1", "Grab the bar under the clock", "Pinch or hold the trigger on the handle and carry the window.", a1), 400, 460),
        b("place-2", "2. Put it on a wall", "", _step("2", "Push it against a wall", "It snaps flat to the wall. For a desk, leave it floating just above.", a2), 400, 460),
        b("place-3", "3. Choose a size", "", _step("3", "Drag a corner to resize", "Small shows a compact clock. Wide shows the large one for across the room.", a3), 400, 460),
        b("place-honest", "What stays, honestly", "Shown once after setup and kept in Settings › About.",
          screen("Keeping it there", note("Horizon OS decides where windows open. The app cannot move itself or know which wall it is on.", "pin")
                 + note("After a restart or a system update the window may open somewhere else. Open MuslimSalat and push it back to the wall.", "warn")
                 + note("Closing the window stops the clock on screen, not your alerts.", "clock")
                 + note("Alerts sound only while your Quest is awake. Keep your phone or watch for the rest of the day.", "headset"),
                 foot=button("Got it")), 400, 640),
    ]


# ---------------------------------------------------------------- 2. adhan and notifications
def _adhan_compact(name="Asr", time="1:37 pm", arabic="حَيَّ عَلَى ٱلصَّلَاة", place="London", pos="0:42"):
    return panel(320, 500, f'''<div class="adh"><span class="lab">It is time for</span><span class="pname">{name}</span><span class="sub">{time} · {place}</span>
<div class="adhastro">{astro.adhan(212, arabic, .21)}</div>
<div class="ptimes"><span>{pos}</span><span>3:21</span></div>
{button("Stop adhan", "primary stopb", "stop")}<small class="hint">or tap anywhere</small></div>''', "dark", "adhan")


def _adhan_large():
    return panel(1024, 640, f'''<div class="adhl"><div class="lart">{astro.adhan(500, "ٱللَّهُ أَكْبَر", .21)}</div>
<div class="lside"><div class="ram">{ic("moon", 18)}<span>Ramadan · day 12</span></div><span class="lab">It is time to break your fast</span><span class="pname xl">Iftar · Maghrib</span><span class="sub">6:18 pm · Jakarta</span>
<div class="ptimes"><span>0:42</span><span>3:21</span></div>{button("Stop adhan", "primary stopb", "stop")}<small class="hint">or tap anywhere</small></div></div>''', "dark", "adhan")


def _toast(title, text, action="Stop", extra=""):
    a = f'<span class="tb">{action}</span>' if action else ""
    return f'<div class="toast"><span class="ti"></span><span class="tx"><small>MuslimSalat {extra}</small><b>{title}</b><span>{text}</span></span>{a}</div>'


def _over_app():
    video = '<div class="otherapp"><div class="vid"><span>▶</span></div><div class="vbar"><i></i></div></div>'
    media = f'<div class="media"><span class="ti"></span><span class="tx"><b>Adhan · Asr</b><span>MuslimSalat · system media controls</span></span><span class="mbtn">{ic("stop", 22)}</span></div>'
    return (f'<div class="scene">{ROOMS[("pass", "wall")]()}<div class="win" style="left:330px;top:150px;width:620px;height:400px">{video}{bar(190)}</div>'
            f'<div style="position:absolute;left:420px;top:30px">{_toast("Asr · 1:37 pm", "The adhan is playing.")}</div>'
            f'<div style="position:absolute;left:420px;top:590px">{media}</div></div>')


def _notes():
    cards = "".join([
        _toast("Suhoor reminder", "Imsak at 4:31 am, Fajr at 4:41 am.", "", "· chime"),
        _toast("Imsak · stop eating soon", "Fajr at 4:41 am ends suhoor.", "", "· chime"),
        _toast("Iftar · Maghrib", "6:18 pm. The adhan is playing.", "Stop", "· adhan"),
        _toast("Asr in 10 minutes", "Asr is at 1:37 pm.", "", "· pre-prayer reminder"),
        _toast("Dhuhr · 11:57 am", "Silent notice, no sound.", "", "· silent"),
        _toast("Please open MuslimSalat", "Saved times run out in 3 days. Connect to the internet.", "Open", "· once"),
    ])
    return panel(560, 620, f'<div class="stack">{cards}</div>', "dark", "bare")


def adhan_section():
    missed = banner("quiet", "headset", "While your Quest was asleep", "Dhuhr 11:57 am and Asr 1:37 pm passed. No adhan is played late.", close=True)
    return [
        b("adhan-compact", "Adhan playing, compact", "The window turns into the adhan with one big Stop; the astrolabe's band fills as the recording plays. Any tap on the window stops it. The recording's 9 silent seconds are trimmed, so it runs 3:21.", _adhan_compact(), 320, 500),
        b("adhan-fajr", "Fajr", "The Fajr adhan needs \"as-salatu khayrun min an-nawm\". Only one recording exists today; there is a slot for a Fajr recording.", _adhan_compact("Fajr", "6:05 am", "حَيَّ عَلَى ٱلْفَلَاح"), 320, 500),
        b("adhan-large", "Iftar = Maghrib, large", "In Ramadan the one Maghrib adhan is the Iftar alert.", _adhan_large(), 1024, 640),
        b("adhan-over-app", "While you are in another app", "The adhan plays as background audio, with a system pop-up and system media controls to stop it. Horizon OS draws both; their exact look, and whether they appear over a game, need a real headset.", _over_app(), 1280, 720),
        b("notifications", "Notifications", "Chime, silent and reminder alerts. Suhoor and Imsak never play an adhan.", _notes(), 560, 620),
        b("missed", "After the headset was asleep", "If an alert comes due more than 5 minutes late (the headset slept or was off), nothing plays; the clock says what passed.",
          compact(top=missed, label="Maghrib in", big="1:40", small=":00", sub="at 3:55 pm", data=AFTER_ASR), 320, 500),
    ]


AFTER_ASR = [(k, n, t, {"dhuhr": "past", "asr": "now", "maghrib": "next", "fajr": "past", "rise": "past"}.get(k, ""), m) for k, n, t, _, m in DAY]


# ---------------------------------------------------------------- 3. first run
def first_section():
    dots = lambda n: '<div class="dots3">' + "".join(f'<i class="{"on" if i == n else ""}"></i>' for i in range(3)) + "</div>"
    s1 = screen("", f'<div class="welcome"><i class="appicon"></i><h3>A prayer clock for your room</h3><p>Put it on a wall or over your desk. It counts down to the next prayer and calls the adhan while your Quest is awake.</p></div>', back=False, foot=button("Set it up") + dots(0))
    s2 = screen("Where are you?", note("Your Quest finds an approximate place from Wi-Fi. It is sent to muslimsalat.com only to get prayer times.", "pin")
                + button("Use my location", "primary", "pin") + button("Search for a city", "secondary", "search"), back=True, foot=dots(1))
    dlg = screen("Where are you?", f'<div class="dim"><div class="sysdlg"><b>Allow MuslimSalat to access this device\'s approximate location?</b><span>While using the app</span><span>Only this time</span><span>Don\'t allow</span></div></div>', foot=dots(1))
    s3 = screen("How should it call you?", card(item("Adhan", sel=True, sub="The call to prayer, with Stop"), item("Chime", sel=False, sub="A short ring"), item("Silent notice", sel=False, sub="A pop-up, no sound"))
                + note("Sounds only while your Quest is awake. Off your head and asleep, nothing can sound.", "headset")
                + '<p class="small">Next, Quest asks to allow notifications.</p>', foot=button("Continue") + dots(2))
    done = screen("Ready", f'<div class="sum"><span>Asr in</span><b>0:38</b></div>' + card(
        item("London", "Change", "pin", False, sub="Approximate location"),
        item("Times: Regent's Park Mosque", "Change", "qibla", False, sub="Automatic: my local mosque · Asr as the mosque"),
        item("Alerts: Adhan", "Change", "adhan", False, sub="Fajr, Dhuhr, Asr, Maghrib, Isha")), back=False, foot=button("Place my clock"))
    return [
        b("first-1", "Welcome", "Step 1 of 3.", s1, 400, 640),
        b("first-2", "Location", "Step 2. Never blocks: refusing goes straight to search.", s2, 400, 640),
        b("first-2b", "Quest's own question", "Approximate location only. Drawn by Horizon OS.", dlg, 400, 640),
        b("first-3", "Alerts", "Step 3. Vibrate is left out: the headset has no vibration motor, and controllers are usually asleep when an alert comes.", s3, 400, 640),
        b("first-done", "Summary", "Method and Asr stay automatic unless changed. Next comes the placing guide.", done, 400, 640),
    ]


# ---------------------------------------------------------------- 4. location search
def search_section():
    field = lambda t: f'<div class="field">{ic("search", 18)}<span>{t}</span></div>'
    s1 = screen("Location", field("City or town") + card(item("Automatic", "London", "pin", sub="Approximate, from Wi-Fi"))
                + group("Saved places") + card(item("London", sel=True, sub="England, United Kingdom"), item("Makkah", sel=False, sub="Makkah Province, Saudi Arabia"), item("Jakarta", sel=False, sub="Indonesia")))
    s2 = screen("Search", field("manchester|") + card(item("Greater Manchester", "", "pin", False, sub="UK"))
                + '<div class="preview"><small>Times: Manchester Central Mosque</small><div><span>Fajr<b>6:00</b></span><span>Dhuhr<b>12:00</b></span><span>Asr<b>2:04</b></span><span>Maghrib<b>3:51</b></span><span>Isha<b>6:01</b></span></div></div>',
                foot=button("Use this place") + button("Save to my places", "secondary"))
    s3 = screen("Search", field("mnchstr zzz") + note("No place found for \"mnchstr zzz\". Check the spelling, or add the country: \"Manchester, UK\".", "warn"))
    s4 = screen("Location", note("Location is off for MuslimSalat. Search for your city instead; you can allow location later in Quest settings.", "pin") + field("City or town"))
    return [
        b("loc-list", "Location", "Automatic, search, saved places. A place chosen here stays until changed.", s1, 400, 640),
        b("loc-result", "Search result", "The search returns one best match; its city, state and country (repeats removed) and its mosque confirm it. Today's real answer.", s2, 400, 640),
        b("loc-none", "Not found", "", s3, 400, 640),
        b("loc-denied", "Location refused", "", s4, 400, 640),
    ]


# ---------------------------------------------------------------- 5. settings
def _root(theme="dark", look="Dark"):
    return screen("Settings", card(item("Location", "London", "pin"), item("Calculation method", "My mosque", "qibla"), item("Asr", "As the mosque", "clock"), item("Alerts", "Adhan", "adhan"))
                  + card(item("Ramadan", "Automatic", "moon"), item("Display", f"Astrolabe · {look}", "sliders"), item("General", "English", "info"))
                  + card(item("About", "1.0.0", "heart")), theme=theme)


def _face(name, art, on):
    return f'<div class="face{" on" if on else ""}"><div class="fthumb"><div>{art}</div></div><b>{name}</b></div>'


def settings_section():
    method = screen("Calculation method", card(item("Automatic: my local mosque", sel=True, sub="Regent's Park Mosque (London Central Mosque) · recommended"))
                    + group("Or choose one") + card(item("Muslim World League", sel=False), item("Moonsighting Committee Worldwide", sel=False), item("East London Mosque", sel=False), item("Umm Al-Qura University, Makkah", sel=False))
                    + note("Choosing one replaces your local mosque's timetable. Automatic is always one tap away."))
    asr = screen("Asr", card(item("Automatic: as my local mosque", sel=True, sub="Today 1:37 pm"), item("Standard", sel=False, sub="Shafi'i, Maliki, Hanbali"), item("Hanafi", sel=False, sub="Later Asr")))
    alerts = screen("Alerts", card(item("Set all", "Adhan", "adhan")) + card(item("Fajr", "Adhan"), item("Sunrise", "Off"), item("Dhuhr", "Adhan"), item("Asr", "Adhan"), item("Maghrib", "Adhan"), item("Isha", "Adhan"))
                    + card(item("Reminder before prayer", "Off"), '<div class="it col"><span class="il"><b>Adhan volume</b></span><div class="slider"><i style="width:70%"></i></div></div>'))
    one = screen("Asr alert", card(item("Adhan", sel=True), item("Chime", sel=False), item("Silent notice", sel=False), item("Off", sel=False)) + button("Play the adhan", "secondary", "adhan")
                 + note("Follows your Quest's volume and Do Not Disturb.", "headset"))
    ram = screen("Ramadan", note("Turns on and off by itself from the Hijri date.", "moon") + group("Suhoor reminder, before Imsak") + seg(["Off", "15", "30", "45", "60"], "30")
                 + card(toggle("Imsak alert", True, "Chime. Never an adhan."))
                 + group("Hijri date adjustment") + seg(["−2", "−1", "0", "+1", "+2"], "0") + '<p class="small">Today: 26 Jumada II 1448. Change it if your mosque\'s moon sighting differs.</p>')
    disp = screen("Display", group("Clock face") + '<div class="faces">' + _face("Astrolabe", compact(), True) + _face("Simple", compact_simple(), False) + '</div>'
                  + seg(["12 hour", "24 hour"], "12 hour") + seg(["System", "Light", "Dark"], "Dark")
                  + card(toggle("Show seconds", True), toggle("Show sunrise", True), toggle("Hide buttons when idle", True)))
    gen = screen("General", card(item("Language", "System"), item("How alerts work on Quest", "", "headset"), item("Placing the clock", "", "pin")))
    return [
        b("set-root", "Settings", "Same sections as every MuslimSalat app, with About on its own row.", _root(), 400, 640),
        b("set-method", "Calculation method", "Automatic sends no method to the server.", method, 400, 640),
        b("set-asr", "Asr", "Automatic sends no asr.", asr, 400, 640),
        b("set-alerts", "Alerts", "Per prayer, plus set all. Sunrise offers only Off or Silent notice.", alerts, 400, 640),
        b("set-alert-one", "One prayer's alert", "Opened from the list, or by tapping a row on the clock.", one, 400, 640),
        b("set-ramadan", "Ramadan", "", ram, 400, 640),
        b("set-display", "Display", "Astrolabe is the default face; Simple is one tap away.", disp, 400, 640),
        b("set-general", "General", "No launch-at-login: a Quest app cannot.", gen, 400, 640),
        b("set-light", "Settings, light", "", _root("light", "Light"), 400, 640),
    ]


# ---------------------------------------------------------------- support (SPEC §8)
def _about(support=True):
    top = card(item("Support MuslimSalat", "", "heart")) if support else ""
    return screen("About", '<div class="aboutmark"><i class="appicon"></i><b>MuslimSalat for Quest</b><span>Version 1.0.0</span></div>'
                  + top + card(item("Privacy", "", "info"), item("Credits", "", "info"))
                  + '<p class="small">No account, ads or tracking. Times from muslimsalat.com.</p>')


def _support(off=(), busy="", extra=""):
    heart = f'<div class="bigheart">{ic("heart", 58, 1.2)}</div>'
    tips = "".join(f'<span class="tip{" off" if p in off else ""}{" busy" if p == busy else ""}">{p}</span>' for p in ("$2.99", "$9.99", "$24.99", "$49.99"))
    return screen("", f'<div class="support">{heart}<h3>Support MuslimSalat</h3><p>MuslimSalat is free, with no ads, and we hope to keep it that way.</p>'
                      f'<p>If it helps you pray on time, you can optionally support its upkeep and improvement.</p><div class="tips">{tips}</div>{extra}'
                      '<p class="fine">Your support is entirely optional. Every feature stays free whether or not you contribute.</p></div>', back=True)


def support_section():
    thanks = screen("", f'<div class="welcome"><div class="bigheart">{ic("heart", 72, 1.2)}</div><h3>Thank you</h3><p>Your support helps keep MuslimSalat free. JazakAllahu khayran.</p></div>', back=False, foot=button("Done"))
    return [
        b("sup-about", "Settings › About", "The only way in. Nothing about money on the clock, the astrolabe, alerts or notifications.", _about(), 400, 640),
        b("sup-screen", "Support MuslimSalat", "The shared wording. Prices come from the Meta Horizon Store in the buyer's currency; Meta's own purchase sheet handles payment.", _support(), 400, 640),
        b("sup-partial", "One tip unavailable", "Each button is bound to its own product id. One that fails to load keeps its label, disabled.", _support(off=("$24.99",)), 400, 640),
        b("sup-pending", "Pending", "", _support(busy="$9.99", extra='<div class="note">' + ic("clock", 18) + '<span>Your purchase is pending. There is nothing else to do.</span></div>'), 400, 640),
        b("sup-failed", "Failed", "Cancelling says nothing at all.", _support(extra='<div class="note">' + ic("warn", 18) + '<span>The purchase did not go through. You can try again.</span></div>'), 400, 640),
        b("sup-thanks", "Thank you", "After the purchase is confirmed and finished with the store.", thanks, 400, 640),
        b("sup-hidden", "No products", "Offline, not set up yet, or switched off (SUPPORT_ENABLED): the row is not there.", _about(False), 400, 640),
    ]


# ---------------------------------------------------------------- 6. qibla
def qibla_section():
    ahead = astro.mr(0, "right", "Qibla ahead", "Within 5° · one soft tone")
    near = astro.mr(28, "wrong", "Turn right", "28° off")
    far = astro.mr(107, "wrong", "Turn right", "107° off")
    left = astro.mr(-34, "wrong", "Turn left", "34° off")
    lost = astro.mr(None, "none", "Set Qibla again for this room", "This room is not recognised", foot="", ghost=True, extra='<div class="mrcta">Set Qibla</div>', button_="Close")
    level = astro.mr(None, "none", "Look straight ahead", "Your head is tipped too far to tell which way you face", ghost=True)
    panel_ = screen("Qibla", f'<div class="qwrap"><div class="qglow">{dial(118.99, 262)}</div></div><div class="qhead"><b>119°</b><span>from true north · 4,794 km to Makkah</span></div>'
                    + card(item("This room", "Set today", "check", False, sub="From your phone compass")),
                    foot=button("Look for the Qibla", "primary", "qibla") + button("Set it again", "text"))
    return [
        b("qibla-right", "Wrong way: turn right", "You see your own room through the headset; only the brass line-work is added. The sight floats ahead with a red arc for the turn left to make, the astrolabe on the floor throws a red beam along the Qibla, and a mihrab stands on that line.", near, 1280, 720),
        b("qibla-ahead", "Qibla ahead", "Within 5° everything turns green and gold, the sight closes round the mihrab, and a soft tone plays once (with a controller buzz if one is in your hand). It turns red again past 7°, so it does not flicker.", ahead, 1280, 720),
        b("qibla-left", "Turn left", "", left, 1280, 720),
        b("qibla-far", "Far off", "When the mihrab is out of view, an edge cue points the shorter way. The scale on the sight turns with your head.", far, 1280, 720),
        b("qibla-lost", "Room not recognised", "No arrow, beam or mihrab unless the saved anchor is found again. Never a guess.", lost, 1280, 720),
        b("qibla-level", "Head tipped", "Looking at the floor or ceiling (or in sujud) there is no reliable facing.", level, 1280, 720),
        b("qibla-panel", "From the clock window", "The Qibla button on the clock: the website's astrolabe with the bearing and distance, and the way into the see-through view.", panel_, 400, 640),
    ]


def qibla_setup_section():
    def way(icon, title, text, tag=""):
        t = f'<em>{tag}</em>' if tag else ""
        return f'<div class="way">{ic(icon, 26)}<span><b>{title}{t}</b><small>{text}</small></span>{ic("right", 18)}</div>'
    choose = astro.mr_card(f'<div class="gsight">{astro.sight(0, "set", 124)}</div>'
                           '<h3>Set Qibla for this room</h3><p>A headset cannot find north, so show it once. It is saved to this room.</p>'
                           + way("qibla", "Phone compass or prayer mat", "Face the Qibla, then confirm", "Recommended")
                           + way("sun", "Look toward the sun", "Worked out from your time and place")
                           + way("compass", "Face north", "With any compass you trust")
                           + '<span class="gbtn text">Cancel</span>')
    mat = astro.mr_card(f'<div class="gsight">{astro.sight(0, "set", 190)}</div><h3>Face the Qibla</h3><p>Use your phone\'s MuslimSalat compass or your prayer mat. Hold your head level, look straight ahead, then tap.</p><span class="gbtn">This is Qibla</span><span class="gbtn text">Back</span>')
    sun = astro.mr_card(f'<div class="gsight">{astro.sight(0, "none", 190)}<i class="gsun"></i></div><h3>Turn toward the sun</h3><p>Sun now: 168° from north, 15° up (London, 11:00 am). Turn until it is straight ahead of you, then tap.</p>'
                        '<div class="gwarn">Do not stare at the sun, and never take the headset off and point its lenses at it.</div><span class="gbtn">The sun is ahead</span><span class="gbtn text">Back</span>')
    north = astro.mr_card(f'<div class="gsight">{astro.sight(0, "none", 168)}<i class="gnorth">N</i></div><h3>Face north</h3><p>Use a compass you trust, face north with your head level, then tap.</p>'
                          '<p class="glab">My compass shows</p>' + seg(["Magnetic north", "True north"], "Magnetic north") + '<span class="gbtn">This is north</span><span class="gbtn text">Back</span>')
    saved = astro.mr_card(f'<div class="gsight">{astro.sight(0, "right", 220)}</div><h3>Saved for this room</h3><p>Next time, the clock\'s Qibla button finds it by itself. If it looks wrong, set it again.</p><span class="gbtn">Done</span><span class="gbtn text">Set it again</span>')
    return [
        b("qset-choose", "Three ways", "Floating glass in your room. The sun way is greyed out, with the reason, unless the sun is between 3° and 60° high; the app cannot know whether clouds hide it.", choose, 640, 560),
        b("qset-mat", "1. Phone compass or prayer mat", "Recommended. The head direction is averaged over the second around your tap.", mat, 640, 560),
        b("qset-sun", "2. The sun", "The sun's direction is computed on the headset.", sun, 640, 560),
        b("qset-north", "3. North", "A plain magnetic compass is corrected to true north for your place (up to 20° or more in some countries).", north, 640, 560),
        b("qset-saved", "Saved", "A spatial anchor holds the direction in this room. Each room is set once.", saved, 640, 560),
    ]


# ---------------------------------------------------------------- 7. updates and notices
def update_section():
    u1 = compact(DAY, top=banner("gold", "download", "Update available", "Version 1.1", "Open store", True))
    u2 = compact(DAY, top=banner("warn", "warn", "Please update", "This version has an alert timing bug.", "Update"))
    u3 = compact(DAY, top=banner("quiet", "info", "New London timetable", "Regent's Park's 2027 times are in.", "Read", True))
    return [
        b("upd-available", "New version", "Dismissible, once per version. Opens the Meta Horizon Store page.", u1, 320, 500),
        b("upd-required", "Crucial update", "Stays on every launch. Times and alerts keep working.", u2, 320, 500),
        b("upd-notice", "Notice", "Shown once. New timetables and methods arrive silently, with no banner at all.", u3, 320, 500),
    ]


# ---------------------------------------------------------------- 8. offline and errors
def error_section():
    o1 = compact(DAY, top=banner("quiet", "wifioff", "Offline", "Using saved times. Alerts keep working."))
    o2 = screen("", f'<div class="welcome">{ic("wifioff", 46, 1.4)}<h3>Connect once to get your times</h3><p>MuslimSalat needs the internet the first time. After that your alerts work without it.</p></div>', back=False, w=320, h=500, foot=button("Try again") + button("Quest Wi-Fi settings", "secondary"))
    o3 = screen("", f'<div class="welcome">{ic("clock", 46, 1.4)}<h3>No saved times for today</h3><p>The last saved month has ended. Connect to the internet and alerts start again.</p><p class="small">London · Regent\'s Park Mosque</p></div>', back=False, w=320, h=500, foot=button("Try again"))
    o4 = compact(DAY, top=banner("warn", "off", "Notifications are off", "The adhan still plays. Pop-ups are hidden.", "Allow", True))
    o5 = compact(DAY, top=banner("warn", "clock", "Alerts may be late", "Exact alarms are not allowed.", "Fix"))
    return [
        b("err-offline", "Offline", "Monthly times are saved (and the next month near its end, and Ramadan when near).", o1, 320, 500),
        b("err-first-offline", "First start, offline", "", o2, 320, 500),
        b("err-expired", "Saved times ran out", "A notification warns 3 days before this.", o3, 320, 500),
        b("err-notif", "Notifications refused", "", o4, 320, 500),
        b("err-alarm", "Exact alarms refused", "", o5, 320, 500),
    ]


def sections():
    return [
        ("placed", "The placed clock", "Rooms are drawings. Panel sizes, type and colours are the real design.", clock_section()),
        ("sizes", "Faces, sizes and themes", "Astrolabe is the main design; the plain clock stays as a choice.", size_section()),
        ("qibla", "Qibla: see your room, see the way", "A see-through view: your real surroundings with a brass astrolabe drawn over them.", qibla_section()),
        ("qsetup", "Setting Qibla, once per room", "", qibla_setup_section()),
        ("adhan", "Adhan and notifications", "", adhan_section()),
        ("placing", "Placing it", "Shown after first run, and from Settings.", place_section()),
        ("first", "First run", "Three steps.", first_section()),
        ("location", "Location search", "", search_section()),
        ("settings", "Settings", "", settings_section()),
        ("support", "Support MuslimSalat", "Four optional tips. They unlock nothing.", support_section()),
        ("updates", "Updates and notices", "", update_section()),
        ("errors", "Offline and errors", "", error_section()),
    ]
