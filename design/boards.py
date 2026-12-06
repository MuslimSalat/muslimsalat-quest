"""Every board of the design, grouped into sections."""
from ui import *
from scenes import placed, ROOMS, bar


def b(bid, title, note_, html, w, h):
    return dict(id=bid, title=title, note=note_, html=html, w=w, h=h)


# ---------------------------------------------------------------- 1. placed clock
def clock_section():
    wall_normal = placed("pass", "wall", large(), 1024, 640, 0.66, 400, 90)
    wall_ram = placed("virtual", "wall", large(JKT_EVE, "Fasting ends in", "Iftar · Maghrib", "0:41", ":50", "at 6:18 pm",
                      "Friday 19 February", "12 Ramadan 1448", "Jakarta", "Kemenag Indonesia",
                      "Ramadan 12"), 1024, 640, 0.66, 430, 80)
    desk_ram = placed("pass", "desk", compact(JKT_DAWN, "Suhoor reminder in", "0:09", ":20", "Imsak 4:31 · Fajr 4:41",
                      "Jakarta", "Kemenag Indonesia", "Ramadan 12 · Friday"), 320, 500, 0.82, 850, 90)
    desk_normal = placed("virtual", "desk", compact(), 320, 500, 0.82, 900, 90)
    return [
        b("wall-day", "Large, on a wall, passthrough", "An ordinary Sunday in London. Next prayer is the hero; Dhuhr (the current one) is gold; past times are dimmed. The bar under the window is drawn by Horizon OS.", wall_normal, 1280, 720),
        b("desk-ramadan", "Compact, over a desk, passthrough, Ramadan", "Before dawn in Jakarta: Suhoor reminder, Imsak and Fajr each have a row, and Maghrib is labelled Iftar. Horizon OS snaps windows to walls only, so a desk clock floats just above the desk.", desk_ram, 1280, 720),
        b("wall-ramadan", "Large, on a wall, virtual room, Ramadan", "Friday evening: Dhuhr reads Jumu'ah, and the countdown is to Iftar. One alert at Maghrib, never two.", wall_ram, 1280, 720),
        b("desk-day", "Compact, over a desk, virtual room", "The same window looks the same in passthrough and in a virtual home: an opaque navy card, so it stays readable over anything.", desk_normal, 1280, 720),
    ]


def size_section():
    return [
        b("size-large", "Large: 1024 × 640", "For a wall, read from 2 to 3 metres. The countdown is set in 184 dp type.", large(), 1024, 640),
        b("size-compact", "Compact: 320 × 500", "The smallest window Horizon OS allows. For a desk or beside a window.", compact(), 320, 500),
        b("size-compact-ldn-ram", "Compact, Ramadan in London", "London's API gives Imsak equal to Fajr, so there is one row, \"Fajr · suhoor ends\", and one alert (open question, same on every app).",
          compact(LDN_DAWN, "Suhoor reminder in", "0:12", ":05", "Suhoor ends at Fajr, 5:27 am", "London", LONDON, "Ramadan 12 · Friday"), 320, 500),
        b("size-compact-light", "Compact, light theme", "Display › Theme: System, Light or Dark.", compact(theme="light"), 320, 500),
        b("size-large-ram", "Large, Ramadan before dawn", "Seven rows. The window's own size decides the layout: drag a corner and it switches.",
          large(JKT_DAWN, "Next", "Suhoor reminder", "0:09", ":20", "Imsak 4:31, stop eating soon · Fajr 4:41 ends suhoor", "Friday 19 February", "12 Ramadan 1448", "Jakarta", "Kemenag Indonesia", "Ramadan 12"), 1024, 640),
    ]


def _step(n, title, text, art):
    return panel(400, 460, f'<div class="stepart">{art}</div><div class="steptext"><span class="n">{n}</span><b>{title}</b><p>{text}</p></div>', "dark", "step")


def place_section():
    mini = '<div class="mini"><b></b><i></i><i></i><i></i></div>'
    a1 = f'<div class="s1">{mini}<div class="grabdemo">{bar(120)}</div><span class="handic">{ic("hand", 46, 1.4)}</span></div>'
    a2 = f'<div class="s2"><div class="wallline"></div>{mini}<div class="snap"></div></div>'
    a3 = f'<div class="s3">{mini}<div class="corner"></div><div class="mini big"><b></b><i></i></div></div>'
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
<span class="arch"><span class="arabic">{arabic}</span></span>
<div class="prog"><i style="width:21%"></i></div><div class="ptimes"><span>{pos}</span><span>3:21</span></div>
{button("Stop adhan", "primary stopb", "stop")}<small class="hint">or tap anywhere</small></div>''', "dark", "adhan")


def _adhan_large():
    return panel(1024, 640, f'''<div class="adhl"><div class="lleft"><div class="ram">{ic("moon", 18)}<span>Ramadan 12</span></div><span class="lab">It is time to break your fast</span><span class="pname xl">Iftar · Maghrib</span><span class="sub">6:18 pm · Jakarta</span>
<div class="prog"><i style="width:21%"></i></div><div class="ptimes"><span>0:42</span><span>3:21</span></div>{button("Stop adhan", "primary stopb", "stop")}<small class="hint">or tap anywhere</small></div>
<div class="lright2"><span class="arch big"><span class="arabic">ٱللَّهُ أَكْبَر</span></span></div></div>''', "dark", "adhan")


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
        b("adhan-compact", "Adhan playing, compact", "The window turns into the adhan with one big Stop. Any tap on the window stops it. The recording's 9 silent seconds are trimmed, so it runs 3:21.", _adhan_compact(), 320, 500),
        b("adhan-fajr", "Fajr", "The Fajr adhan needs \"as-salatu khayrun min an-nawm\". Only one recording exists today; there is a slot for a Fajr recording.", _adhan_compact("Fajr", "6:05 am", "حَيَّ عَلَى ٱلْفَلَاح"), 320, 500),
        b("adhan-large", "Iftar = Maghrib, large", "In Ramadan the one Maghrib adhan is the Iftar alert.", _adhan_large(), 1024, 640),
        b("adhan-over-app", "While you are in another app", "The adhan plays as background audio, with a system pop-up and system media controls to stop it. Horizon OS draws both; their exact look, and whether they appear over a game, need a real headset.", _over_app(), 1280, 720),
        b("notifications", "Notifications", "Chime, silent and reminder alerts. Suhoor and Imsak never play an adhan.", _notes(), 560, 620),
        b("missed", "After the headset was asleep", "If an alert comes due more than 5 minutes late (the headset slept or was off), nothing plays; the clock says what passed.",
          compact(top=missed, label="Maghrib in", big="2:10", small=":00", sub="Maghrib at 3:55 pm",
                  data=[("dhuhr", "Dhuhr", "11:57", "past", "adhan"), ("asr", "Asr", "1:37", "now", "adhan"), ("maghrib", "Maghrib", "3:55", "next", "adhan"), ("isha", "Isha", "5:33", "", "adhan")]), 320, 500),
    ]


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
        b("first-3", "Alerts", "Step 3. Vibrate is left out: a window app has nothing on a Quest to vibrate.", s3, 400, 640),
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
def settings_section():
    root = screen("Settings", card(item("Location", "London", "pin"), item("Calculation method", "My mosque", "qibla"), item("Asr", "As the mosque", "clock"), item("Alerts", "Adhan", "adhan"))
                  + card(item("Ramadan", "Automatic", "moon"), item("Display", "12 h · Dark", "sliders"), item("General", "English", "info")))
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
    disp = screen("Display", group("Time") + seg(["12 hour", "24 hour"], "12 hour") + group("Theme") + seg(["System", "Light", "Dark"], "Dark")
                  + group("Clock") + card(toggle("Show seconds", True), toggle("Show sunrise", True), toggle("Hide buttons when not touched", True, "Qibla and Settings fade after 10 s")))
    gen = screen("General", card(item("Language", "System"), item("How alerts work on Quest", "", "headset"), item("Placing the clock", "", "pin"))
                 + group("About") + card(item("MuslimSalat for Quest", "1.0.0", "", False), item("Privacy", "", "info"), item("Credits", "", "info"))
                 + '<p class="small">No account, ads or tracking. Times from muslimsalat.com.</p>')
    light = screen("Settings", card(item("Location", "London", "pin"), item("Calculation method", "My mosque", "qibla"), item("Asr", "As the mosque", "clock"), item("Alerts", "Adhan", "adhan"))
                   + card(item("Ramadan", "Automatic", "moon"), item("Display", "12 h · Light", "sliders"), item("General", "English", "info")), theme="light")
    return [
        b("set-root", "Settings", "Same sections and order as every MuslimSalat app.", root, 400, 640),
        b("set-method", "Calculation method", "Automatic sends no method to the server.", method, 400, 640),
        b("set-asr", "Asr", "Automatic sends no asr.", asr, 400, 640),
        b("set-alerts", "Alerts", "Per prayer, plus set all. Sunrise offers only Off or Silent notice.", alerts, 400, 640),
        b("set-alert-one", "One prayer's alert", "Opened from the list, or by tapping a row on the clock.", one, 400, 640),
        b("set-ramadan", "Ramadan", "", ram, 400, 640),
        b("set-display", "Display", "", disp, 400, 640),
        b("set-general", "General", "No launch-at-login (a Quest app cannot) and no Donate button (Meta's rules).", gen, 400, 640),
        b("set-light", "Settings, light", "", light, 400, 640),
    ]


# ---------------------------------------------------------------- 6. qibla
def qibla_section():
    head = '<div class="qhead"><b>119°</b><span>from true north · 4,794 km to Makkah</span></div>'
    q1 = screen("Qibla", f'<div class="qwrap">{dial(118.99, 240)}</div>' + head
                + note("A Quest cannot find north. This dial has north at the top; it does not point into your room.", "warn"),
                foot=button("Mark it for this room", "secondary", "pin"))
    q2 = screen("Mark it for this room", '<p class="lead">Stand facing the clock. With your phone\'s compass, which way are you facing?</p>'
                + '<div class="compassgrid"><span>NW</span><span>N</span><span>NE</span><span>W</span><span class="mid">you</span><span class="on">E</span><span>SW</span><span>S</span><span>SE</span></div>'
                + '<div class="stepper"><span>−</span><b>90°</b><span>+</span></div>', foot=button("Show the Qibla"))
    diagram = '''<svg class="plan" viewBox="0 0 320 250" width="320" height="250" role="img" aria-label="Plan of the room from above: face the clock, Qibla is 29 degrees to your right">
<rect x="20" y="20" width="280" height="12" rx="4" class="wall"/><rect x="118" y="30" width="84" height="12" rx="3" class="clk"/>
<text x="160" y="62" text-anchor="middle" class="lbl">your clock</text>
<path d="M160 200V92" class="dash"/>
<path d="M160 200L214 103" class="ql"/><path d="M214 103l-15 9M214 103l-1 18" class="ql"/>
<path d="M160 142a58 58 0 0 1 28 7" class="arc"/><text x="178" y="132" class="deg">29°</text>
<circle cx="160" cy="205" r="15" class="you"/><text x="160" y="240" text-anchor="middle" class="lbl">you</text>
<rect x="213" y="76" width="22" height="22" class="kb"/><text x="224" y="66" text-anchor="middle" class="lbl">Qibla</text></svg>'''
    q3 = screen("Qibla in this room", f'<div class="qwrap">{diagram}</div><div class="qhead"><b>29° right</b><span>Face the clock, then turn right.</span></div>'
                + note("Worked out from the 90° you entered. If you move the clock, mark it again.", "info"),
                foot=button("Mark again", "secondary") + button("Forget this room", "text"))
    return [
        b("qibla-dial", "Qibla", "The website's dial, north up, with the bearing and distance. No live arrow.", q1, 400, 640),
        b("qibla-mark", "One-time alignment", "The only way a window app can relate Qibla to your room: you tell it one direction you know.", q2, 400, 640),
        b("qibla-room", "Result", "Words and a plan seen from above, tied to what you entered. It does not follow your head.", q3, 400, 640),
    ]


# ---------------------------------------------------------------- 7. updates and notices
def update_section():
    short = [DAY[2], DAY[3], DAY[4], DAY[5]]
    u1 = compact(short, top=banner("gold", "download", "Update available", "Version 1.1", "Open store", True))
    u2 = compact(short, top=banner("warn", "warn", "Please update", "This version has an alert timing bug.", "Update"))
    u3 = compact(short, top=banner("quiet", "info", "New London timetable", "Regent's Park's 2027 times are in.", "Read", True))
    return [
        b("upd-available", "New version", "Dismissible, once per version. Opens the Meta Horizon Store page.", u1, 320, 500),
        b("upd-required", "Crucial update", "Stays on every launch. Times and alerts keep working.", u2, 320, 500),
        b("upd-notice", "Notice", "Shown once. New timetables and methods arrive silently, with no banner at all.", u3, 320, 500),
    ]


# ---------------------------------------------------------------- 8. offline and errors
def error_section():
    short = [DAY[2], DAY[3], DAY[4], DAY[5]]
    o1 = compact(short, top=banner("quiet", "wifioff", "Offline", "Using saved times. Alerts keep working."))
    o2 = screen("", f'<div class="welcome">{ic("wifioff", 46, 1.4)}<h3>Connect once to get your times</h3><p>MuslimSalat needs the internet the first time. After that your alerts work without it.</p></div>', back=False, w=320, h=500, foot=button("Try again") + button("Quest Wi-Fi settings", "secondary"))
    o3 = screen("", f'<div class="welcome">{ic("clock", 46, 1.4)}<h3>No saved times for today</h3><p>The last saved month has ended. Connect to the internet and alerts start again.</p><p class="small">London · Regent\'s Park Mosque</p></div>', back=False, w=320, h=500, foot=button("Try again"))
    o4 = compact(short, top=banner("warn", "off", "Notifications are off", "The adhan still plays. Pop-ups are hidden.", "Allow", True))
    o5 = compact(short, top=banner("warn", "clock", "Alerts may be late", "Exact alarms are not allowed.", "Fix"))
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
        ("sizes", "Sizes and themes", "One window, two layouts.", size_section()),
        ("placing", "Placing it", "Shown after first run, and from Settings.", place_section()),
        ("adhan", "Adhan and notifications", "", adhan_section()),
        ("first", "First run", "Three steps.", first_section()),
        ("location", "Location search", "", search_section()),
        ("settings", "Settings", "", settings_section()),
        ("qibla", "Qibla without a compass", "", qibla_section()),
        ("updates", "Updates and notices", "", update_section()),
        ("errors", "Offline and errors", "", error_section()),
    ]
