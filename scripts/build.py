#!/usr/bin/env python3
"""Builds the static guide pages into the repo root. Edit content here, run: python3 scripts/build.py"""
import html, pathlib, subprocess, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
try:
    STAMP = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip() or str(int(time.time()))
except Exception:
    STAMP = str(int(time.time()))
VERSION = "Draft for the next portal version, checked against the upcoming portal on 12 December 2026. Everything in it is invented sample data. These pages go live when the portal update ships."

NAV = [
    ("Start here", [
        ("index.html", "Welcome"),
        ("getting-started.html", "Signing in and your account"),
        ("people-pages.html", "Pupil and teacher pages"),
        ("not-yet-live.html", "Not live yet"),
    ]),
    ("For teachers", [
        ("teacher-register.html", "Take a register"),
        ("teacher-notes.html", "Lesson notes and emailing parents"),
        ("teacher-timetable.html", "Your timetable"),
        ("teacher-reports.html", "End-of-year reports"),
        ("teacher-messages.html", "Messages"),
    ]),
    ("For the office", [
        ("office-dashboard.html", "The office dashboard"),
        ("office-registers.html", "Registers overview"),
        ("office-finance.html", "Finance"),
        ("office-people.html", "People and roles"),
        ("office-onboarding.html", "Onboarding and invites"),
        ("office-rooms.html", "Rooms"),
        ("office-activity.html", "Activity log"),
        ("office-reports.html", "Reports and notes"),
    ]),
    ("For parents", [
        ("parent-home.html", "Home and reporting an absence"),
        ("parent-timetable.html", "Timetable"),
        ("parent-register.html", "Attendance"),
        ("parent-reports.html", "Reports"),
        ("parent-messages.html", "Messages"),
    ]),
]

KEYWORDS = {
    "index.html": "welcome start help guide",
    "getting-started.html": "password sign in login logout account dark mode light tour",
    "people-pages.html": "pupil student teacher profile page dob birthday",
    "not-yet-live.html": "coming soon invoices payments tour email missing",
    "teacher-register.html": "attendance present late absent cancelled mark today",
    "teacher-notes.html": "note email parents practise practice visible",
    "teacher-timetable.html": "week classes room dates term",
    "teacher-reports.html": "end of year write reports progress",
    "teacher-messages.html": "send message class group families recipients",
    "office-dashboard.html": "home today attention registers absences",
    "office-registers.html": "live registers edit past fix incomplete",
    "office-finance.html": "money balances invoices deposits bursary reminders payments extras staff",
    "office-people.html": "roles director head of department permissions",
    "office-onboarding.html": "invite invites sign up link expired chase",
    "office-rooms.html": "room change where",
    "office-activity.html": "log history who did what trail",
    "office-reports.html": "reports notes publish writing stage progress",
    "parent-home.html": "absent absence away sick report next lessons",
    "parent-timetable.html": "week lessons room teacher dates",
    "parent-register.html": "attendance late absent term percentage",
    "parent-reports.html": "end of year reports read teacher",
    "parent-messages.html": "message teacher reply conversation",
}

def search_index():
    rows = []
    for group, items in NAV:
        for href, label in items:
            rows.append({"url": href, "title": label, "section": group, "keywords": KEYWORDS.get(href, "")})
    return rows

def nav_html(current):
    out = []
    for group, items in NAV:
        out.append(f'<p class="nav-group">{html.escape(group)}</p><ul>')
        for href, label in items:
            cls = ' class="current"' if href == current else ''
            out.append(f'<li><a href="{href}"{cls}>{html.escape(label)}</a></li>')
        out.append('</ul>')
    return "\n".join(out)

PAGE = """<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Colourstrings Portal guide</title>
<meta name="description" content="{desc}">
<link rel="stylesheet" href="assets/styles.css?v={stamp}">
<script>
try {{
  var t = localStorage.getItem('guide-theme');
  if (!t) t = matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
  document.documentElement.setAttribute('data-theme', t);
}} catch (e) {{ document.documentElement.setAttribute('data-theme', 'light'); }}
</script>
</head>
<body>
<header class="topbar">
  <button type="button" id="nav-toggle" aria-label="Open the guide menu" aria-expanded="false" aria-controls="sidebar">
    <svg class="menu-open-icon" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 6h16M4 12h16M4 18h16"/></svg>
    <svg class="menu-close-icon" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="m6 6 12 12M18 6 6 18"/></svg>
  </button>
  <a class="brand" href="index.html"><img class="brand-light" src="assets/logo.jpg" alt="Colourstrings Music School"><img class="brand-dark" src="assets/logo-dark.png" alt="Colourstrings Music School"><span>Portal guide</span></a>
  <input id="nav-search" type="search" placeholder="Search the guide" aria-label="Search the guide" role="combobox" aria-expanded="false" aria-controls="search-suggestions" autocomplete="off">
<div id="search-suggestions" role="listbox" aria-label="Matching pages" hidden></div>
  <button id="theme-toggle" aria-label="Switch to dark mode">
    <svg class="icon-moon" viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>
    <svg class="icon-sun" viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4.5"/><path d="M12 2v2.5M12 19.5V22M4.9 4.9l1.8 1.8M17.3 17.3l1.8 1.8M2 12h2.5M19.5 12H22M4.9 19.1l1.8-1.8M17.3 6.7l1.8-1.8"/></svg>
  </button>
</header>
<div class="shell">
  <nav id="sidebar" aria-label="Guide sections">
{nav}
  </nav>
  <main>
{body}
    <footer class="page-footer">{version}<br>Portal: <a href="https://colourstrings-portal.pages.dev/staff/">staff</a> &middot; <a href="https://colourstrings-portal.pages.dev/parents/">parents and carers</a></footer>
  </main>
</div>
<script src="assets/search-index.js?v={stamp}"></script>
<script src="assets/app.js?v={stamp}"></script>
</body>
</html>
"""

# Only select variants captured against the same Portal release as this guide.
SHOT_SET = "next"

def shot(src, alt):
    stem = pathlib.Path(src).stem
    files = {f"{layout}-{mode}": f"assets/shots/{SHOT_SET}/{stem}--{layout}-{mode}.webp"
             for layout in ("mobile", "desktop") for mode in ("light", "dark")}
    if not all((ROOT / name).is_file() for name in files.values()):
        return f'<figure><img src="assets/shots/{src}" alt="{html.escape(alt)}" loading="lazy"></figure>'
    desc = html.escape(alt, quote=True)
    def pair(layout):
        return "".join(f'<img class="shot-{mode}" src="{files[f"{layout}-{mode}"]}" alt="{desc}" loading="lazy">'
                       for mode in ("light", "dark"))
    return (f'<figure class="guide-shot"><div class="shot-mobile">{pair("mobile")}'
            '<details class="shot-alternative"><summary>Show desktop screenshot</summary>'
            f'{pair("desktop")}<a class="shot-light" href="{files["desktop-light"]}">Open full-size desktop screenshot</a>'
            f'<a class="shot-dark" href="{files["desktop-dark"]}">Open full-size desktop screenshot</a></details>'
            f'</div><div class="shot-desktop">{pair("desktop")}</div></figure>')

def steps(items):
    return "<ol class=\"steps\">\n" + "\n".join(f"<li>{i}</li>" for i in items) + "\n</ol>"

def tip(text):
    return f'<aside class="tip"><strong>Good to know:</strong> {text}</aside>'

def warn(text):
    return f'<aside class="warn"><strong>Not yet:</strong> {text}</aside>'

PAGES = {}

PAGES["index.html"] = dict(
    title="Welcome",
    desc="The user guide for the Colourstrings Music School staff and parent portal.",
    body=f"""
<h1>Welcome to the Portal guide</h1>
<p class="lede">This guide shows you how to use the Colourstrings Music School portal, screen by screen: taking registers, reporting absences, messaging families, writing reports and more.</p>
<aside class="status">This guide describes the portal you can sign into today. Every name, lesson and message in it (and in this guide) is made up for illustration, and the screens may change as the portal grows. Features still being built are listed under <strong>Not live yet</strong>, so you never mistake them for something you can use now. {VERSION}</aside>
<h2>Pick who you are</h2>
<div class="cards">
  <a class="card" href="teacher-register.html"><h3>Teachers</h3><p>Registers, lesson notes, your timetable, reports and messages.</p></a>
  <a class="card" href="office-dashboard.html"><h3>The office</h3><p>Registers across the school, finance, people and roles, onboarding, rooms and the activity log.</p></a>
  <a class="card" href="parent-home.html"><h3>Parents and carers</h3><p>Your child's lessons, attendance, reports, absence reports and messages.</p></a>
</div>
<h2>Open the portal</h2>
<p>Teachers and office staff use the <a href="https://colourstrings-portal.pages.dev/staff/">staff portal</a>; parents and carers use the <a href="https://colourstrings-portal.pages.dev/parents/">parents portal</a>.</p>
<h2>How this guide works</h2>
{steps([
  "Find your task in the menu on the left (or the menu button on your phone), or use the search box at the top.",
  "Follow the numbered steps. Screenshots show exactly what you should see.",
  "Anything that is not live yet is listed on the <a href='not-yet-live.html'>Not live yet</a> page, so you never wonder whether you are missing a button.",
])}
{tip('New to the portal? Start with <a href="getting-started.html">Signing in and your account</a>.')}
""")

PAGES["getting-started.html"] = dict(
    title="Signing in and your account",
    desc="How to sign in, switch roles, use dark mode and sign out.",
    body=f"""
<h1>Signing in and your account</h1>
<p class="lede">Staff and parents sign in on separate addresses. Your email and password are the same on any device.</p>
<h2>Sign in</h2>
{steps([
  "Go to your portal address: the <a href='https://colourstrings-portal.pages.dev/staff/'>staff portal</a> for teachers and office staff, the <a href='https://colourstrings-portal.pages.dev/parents/'>parents portal</a> for parents and carers.",
  "Enter your email address and password, then choose <strong>Sign in</strong>.",
  "Choose <strong>Show</strong> next to the password box if you want to check what you typed.",
  "If you cannot remember your password, choose <strong>Forgot password?</strong> and follow the instructions.",
])}
{shot("parent-signin.png", "The parent sign-in screen with email and password boxes")}
<h2>Your account menu</h2>
<p>Your name sits at the top right. Choose it to open your account menu.</p>
{shot("account-menu.png", "The account menu showing Your view, Profile and Switch person")}
<ul>
  <li><strong>Profile</strong> &mdash; your details and password.</li>
  <li><strong>Switch person</strong> &mdash; while the portal is being prepared, this jumps between the sample people without signing out.</li>
  <li><strong>Sign out</strong> &mdash; always sign out on a shared computer.</li>
</ul>
<p>If you hold more than one role (for example a teacher who also works in the office), your name at the top right lets you switch between your views.</p>
<h2>Take a tour</h2>
<p>New to the portal? Your account menu has <strong>Take a tour</strong>: a short guided look at the controls, one card at a time.</p>
{steps([
  "Choose your name at the top right, then <strong>Take a tour</strong>.",
  "Each card points at one control and tells you what it does. Some cards invite you to try the control &mdash; nothing you press on the tour sends a message or changes a record.",
  "Move on with <strong>Next</strong>, go back with <strong>Back</strong>, or leave any time with <strong>Skip tour</strong>. The last card ends with <strong>Done</strong>.",
  "Run it again whenever you like from the same menu.",
])}
{shot("take-a-tour.png", "The first tour card over the office home screen, with Skip tour and Next")}
{tip("The tour matches your view: teachers see their sections, the office sees theirs (including Finance), and parents see theirs (including Report an absence).")}
<h2>Messages, dark mode and notifications</h2>
<ul>
  <li>The speech bubble at the top opens <strong>Messages</strong>. A number on it counts unread messages.</li>
  <li>The moon button at the top right switches between light and dark. The portal remembers your choice.</li>
  <li>Staff see a bell with notifications, for example when a parent reports an absence.</li>
</ul>
{tip("Tap a pupil or teacher name anywhere it appears to open their page &mdash; see <a href='people-pages.html'>Pupil and teacher pages</a>.")}
""")

PAGES["teacher-register.html"] = dict(
    title="Take a register",
    desc="How teachers mark present, late, absent, cancelled and N/A, and finish a day's register.",
    body=f"""
<h1>Take a register</h1>
<p class="lede">Your register lists every lesson you teach that day, in time order. Mark each pupil as you go, or all at once.</p>
<h2>Open the register</h2>
{steps([
  "Sign in to the staff portal. <strong>Home</strong> shows today's register at the top &mdash; choose <strong>Open this register</strong>. You can also choose <strong>Register</strong> in the menu.",
  "Home also lists your coming-up teaching days (including days with no lessons) and anything that needs your attention.",
  "Use the date chips at the top to move between days. <strong>Earlier</strong> counts the days you still need to finish; future days are marked <strong>Future</strong>.",
])}
{shot("teacher-home.png", "Teacher home with today's register, coming-up days and needs your attention")}
{shot("teacher-register.png", "A teacher's register for Saturday 12th December, with a row per lesson")}
<h2>Mark a pupil</h2>
{steps([
  "Choose the status button on the pupil's row (it starts as <strong>Not marked</strong>).",
  "Pick a status: <strong>Present</strong>, <strong>Late</strong>, <strong>Absent</strong>, <strong>Cancelled&hellip;</strong> (the lesson is not happening) or <strong>N/A</strong>.",
  "The row updates straight away. To change a mark, choose the status button again and pick the new one.",
])}
{shot("register-status.png", "The status choices for a lesson: Present, Late, Absent, Cancelled and N/A")}
<h2>Mark everyone present at once</h2>
{steps([
  "Choose <strong>All present for the day</strong> at the top right.",
  "Only lessons that are not marked yet are set to Present &mdash; anything you already marked stays as it is.",
])}
<h2>Add or cancel a lesson</h2>
<ul>
  <li><strong>Add a lesson</strong> records an extra lesson on that day.</li>
  <li><strong>Cancel a lesson</strong> marks a lesson as not happening, with a reason parents can see.</li>
</ul>
{tip("Group lessons (like choirs) appear as one row showing how many pupils are in the group. Open the row to mark each pupil.")}
{tip("Choose a pupil's name on their row to open their page &mdash; attendance, notes and reports in one place. See <a href='people-pages.html'>Pupil and teacher pages</a>.")}
""")

PAGES["teacher-notes.html"] = dict(
    title="Lesson notes and emailing parents",
    desc="How to write a lesson note for a pupil and email their parents from the register.",
    body=f"""
<h1>Lesson notes and emailing parents</h1>
<p class="lede">Every lesson row has a <strong>Note</strong> and an <strong>Email</strong> button, so you can write up the lesson or contact home without leaving the register.</p>
<h2>Write a lesson note</h2>
{steps([
  "On the pupil's row, choose <strong>Note</strong>.",
  "Write what you covered and what they should practise.",
  "Leave <strong>Visible to parents in their portal</strong> on if parents should read it, or switch it off for a private note.",
  "Choose <strong>Save note</strong>.",
])}
{shot("note-dialog.png", "The lesson note box with the Visible to parents switch")}
<h2>Email a pupil's parents</h2>
{steps([
  "On the pupil's row, choose <strong>Email</strong>.",
  "A message box opens addressed to that pupil's household. Write your message and send.",
])}
<h2>See every note you have written</h2>
{steps([
  "Choose <strong>Notes</strong> in the menu. Below your reports round, every note you have written is listed.",
  "Filter <strong>All</strong>, <strong>Visible to parents</strong> or <strong>Staff only</strong>, or narrow to one pupil or class.",
  "Choose <strong>Add note</strong> to write a note without opening the register.",
])}
{tip("You never need to know or type a parent's email address &mdash; the portal addresses the message to the household for you. For wider messages, see <a href='teacher-messages.html'>Messages</a>.")}
{warn("Messages are recorded in the office activity log, but no email is sent yet.")}
""")

PAGES["teacher-timetable.html"] = dict(
    title="Your timetable",
    desc="How teachers see their classes, lesson dates and rooms.",
    body=f"""
<h1>Your timetable</h1>
<p class="lede">Timetable shows your weekly classes on the left and your lesson dates for the term on the right, with rooms.</p>
{steps([
  "Choose <strong>Timetable</strong> in the menu.",
  "The <strong>Classes</strong> list shows every class and lesson you teach, in time order. Choose one for its details.",
  "The <strong>Lesson dates</strong> table shows each teaching date, its times, the room and the status. <strong>Lesson day</strong> marks today; <strong>Past</strong> marks days gone by.",
  "A room shown as <em>expected</em> is the usual room and may still change. Term breaks appear in the list with a note.",
])}
{shot("teacher-timetable.png", "A teacher timetable with classes on the left and lesson dates on the right")}
""")

PAGES["teacher-reports.html"] = dict(
    title="End-of-year reports",
    desc="How teachers write and edit end-of-year reports for their pupils.",
    body=f"""
<h1>End-of-year reports</h1>
<p class="lede">Reports lists every pupil you teach and whether their report is written, so you can work through them one by one.</p>
{steps([
  "Choose <strong>Notes</strong> in the menu &mdash; while a report round is open, it sits at the top of the Notes screen.",
  "Open the round (for example <strong>End of year reports 2026</strong>) to see your pupil list and how many you have written.",
  "Choose <strong>Write report</strong> next to a pupil, write your report and save.",
  "Come back any time with <strong>Edit report</strong> until reports are published.",
])}
{shot("teacher-notes-reports.png", "The reports round at the top of the Notes screen with Write report buttons")}
{tip("The heading keeps a running count (for example 4 of 24 written), so you always know how much is left.")}
""")

PAGES["teacher-messages.html"] = dict(
    title="Messages",
    desc="How teachers send messages to picked pupils or whole groups of families.",
    body=f"""
<h1>Messages</h1>
<p class="lede">Messages is for more than one household: a whole class, picked pupils, or every family in your department.</p>
<h2>Send a message</h2>
{steps([
  "Choose the speech bubble at the top of the screen, then <strong>New message</strong>.",
  "Choose <strong>Select recipients</strong> and tick who should get it: picked pupils, or a whole group such as all your department's families.",
  "Add a subject and write your message. Use the toolbar for bold, italic, lists and links.",
  "Choose <strong>Send</strong>.",
])}
{shot("message-composer.png", "The new message box with recipients, subject, message and formatting toolbar")}
{shot("recipient-picker.png", "The recipient picker with Selected pupils and All Piano families")}
<ul>
  <li>Drafts stay on your device until you send, so you can come back to a half-written message.</li>
  <li>Sent messages appear in your Messages list, addressed to the households &mdash; you never handle email addresses.</li>
</ul>
{warn("Messages are recorded in the office activity log, but no email is sent yet.")}
""")

PAGES["office-dashboard.html"] = dict(
    title="The office dashboard",
    desc="What the office home screen shows: registers to finish, absences, cancellations and emails.",
    body=f"""
<h1>The office dashboard</h1>
<p class="lede">The office home page answers &ldquo;what needs my attention today?&rdquo; at a glance.</p>
{steps([
  "Sign in to the staff portal. If you also teach, switch to the <strong>Office</strong> view from your account menu.",
  "The four cards at the top count today's registers done, absences reported by parents, cancelled dates and emails logged.",
  "Below, <strong>Registers still to finish</strong> lists each teacher and how far they have got. Choose <strong>Open registers</strong> to jump to the registers overview.",
])}
{shot("office-home.png", "The office dashboard with stat cards and registers still to finish")}
""")

PAGES["office-registers.html"] = dict(
    title="Registers overview",
    desc="How the office watches every register across the school, live.",
    body=f"""
<h1>Registers overview</h1>
<p class="lede">Registers shows every class register for the day across the whole school, updating live as teachers mark.</p>
{steps([
  "Choose <strong>Registers</strong> in the office menu.",
  "Use the status filters &mdash; <strong>Live</strong>, <strong>All</strong>, <strong>Incomplete</strong>, <strong>Complete</strong> &mdash; to focus on what is still open.",
  "Narrow down by teacher or by department with the filter lists.",
])}
{shot("office-registers.png", "The office registers overview with status, teacher and department filters")}
<h2>Fix a past register</h2>
{steps([
  "Open <strong>Edit a past register</strong> on the right.",
  "Pick the teacher and the date, then choose <strong>Open register to edit</strong> and make the correction.",
])}
{tip("Departments show their head (for example Piano, head: Szandra), which helps you chase the right person.")}
""")

PAGES["office-people.html"] = dict(
    title="People and roles",
    desc="How the office sees and edits the roles each person holds.",
    body=f"""
<h1>People and roles</h1>
<p class="lede">People lists everyone on the portal and the roles they hold: Teacher, Office, Director, Parent and Head of Department titles.</p>
{steps([
  "Choose <strong>People</strong> in the office menu.",
  "Each row shows the person's roles as pills &mdash; one person can hold several at once, like a teacher who is also a parent.",
  "Choose <strong>Edit roles</strong> to change what someone can do.",
])}
{shot("office-people.png", "The people list with role pills and Edit roles buttons")}
""")

PAGES["office-onboarding.html"] = dict(
    title="Onboarding and invites",
    desc="How the office invites teachers and families and tracks who has signed up.",
    body=f"""
<h1>Onboarding and invites</h1>
<p class="lede">Onboarding tracks every teacher and family from <em>not invited</em> to <em>logged in</em>, so nobody gets missed.</p>
{steps([
  "Choose <strong>Onboarding</strong> in the office menu.",
  "The counters at the top show how many people are at each stage: <strong>Not invited</strong>, <strong>Invited</strong>, <strong>Link expired</strong>, <strong>Signed up</strong> and <strong>Logged in</strong>.",
  "Filter the list by stage or by who (teachers or families) to see exactly who needs a nudge.",
])}
<h2>Invite a teacher or parent</h2>
{steps([
  "Open <strong>Invite a teacher or parent</strong> on the right and pick <strong>Teacher</strong> or <strong>Parent</strong>.",
  "Enter their name and email address, then choose <strong>Create invite link</strong>.",
  "Copy the link and send it to them yourself. Each link works once and expires after 7 days; creating a new link for the same address stops the old one.",
])}
<h2>Chase an invite</h2>
<ul>
  <li><strong>Invites sent</strong> lists each invite as <strong>Waiting</strong>, <strong>Expired</strong>, <strong>Joined</strong> or <strong>Cancelled</strong>.</li>
  <li>Use <strong>New link</strong> or <strong>Invite again</strong> for anyone who needs a fresh link, or <strong>Cancel invite</strong> to withdraw one.</li>
</ul>
{shot("office-onboarding.png", "The onboarding screen with stage counters and filters")}
{tip("A person counts as <strong>Logged in</strong> once they have actually signed in, so you know their account works.")}
""")

PAGES["office-rooms.html"] = dict(
    title="Rooms",
    desc="How the office sets the room for every lesson each week.",
    body=f"""
<h1>Rooms</h1>
<p class="lede">Rooms sets where every lesson happens, week by week. Teachers and parents then see the room on their timetables.</p>
{steps([
  "Choose <strong>Rooms</strong> in the office menu.",
  "Pick the lesson date at the top.",
  "Each teacher and group is listed with its room. Open a group to put one class in a different room when needed.",
  "Choose <strong>Save rooms</strong> when you are done.",
])}
{shot("office-rooms.png", "The rooms screen with dates, teachers and Save rooms")}
""")

PAGES["office-activity.html"] = dict(
    title="Activity log",
    desc="How the office sees who did what across the portal.",
    body=f"""
<h1>Activity log</h1>
<p class="lede">Activity is the portal's paper trail: registers, cancellations, absences, notes, room changes, messages, invites and more, newest first.</p>
{steps([
  "Choose <strong>Activity</strong> in the office menu.",
  "Filter by <strong>type</strong> (registers, emails, invites and so on), by <strong>who</strong> (office, teachers, parents) and by date.",
  "Each entry says what happened, who did it and when.",
])}
{shot("office-activity.png", "The activity log filters for type, who and dates")}
""")

PAGES["office-reports.html"] = dict(
    title="Reports and notes",
    desc="How the office runs the reports round and reads every lesson note in the school.",
    body=f"""
<h1>Reports and notes</h1>
<p class="lede">Reports progress and every teacher's lesson notes live together under <strong>More &rarr; Notes</strong>.</p>
<h2>Run the reports round</h2>
{steps([
  "Choose <strong>More</strong> in the office menu, then <strong>Notes</strong>. The reports round sits at the top.",
  "The <strong>Off / Writing / Published</strong> switch controls the round: Writing while teachers write, Published when reports go out to parents.",
  "Each teacher has their own count, so you can see who needs a reminder. Open <strong>Read reports</strong> to read what has been written.",
  "Choosing <strong>Published</strong> asks you to confirm first. Families then see every report written so far, and reports written later appear as soon as they are saved.",
])}
{shot("office-notes.png", "The office Notes screen with the reports round and the notes browser")}
<h2>Find any note</h2>
<ul>
  <li>The notes browser lists every lesson note in the school, newest first.</li>
  <li>Filter <strong>All</strong>, <strong>Visible to parents</strong> or <strong>Staff only</strong>, and narrow by teacher or by pupil or class.</li>
</ul>
""")

PAGES["parent-home.html"] = dict(
    title="Home and reporting an absence",
    desc="How parents see next lessons and report an absence.",
    body=f"""
<h1>Home and reporting an absence</h1>
<p class="lede">Home shows your children's next lessons and is the quickest place to tell the school someone will be away.</p>
<h2>See next lessons</h2>
{steps([
  "Sign in to the parents portal. Home opens on its own.",
  "If you have more than one child, use the child chips at the top (<strong>All children</strong> or one child's name) to filter everything you see. Your choice follows you across the tabs.",
  "With one child, Home also shows the latest lesson notes and this term's attendance at a glance.",
])}
{shot("parent-home-switcher.png", "The parent home page with next lessons and child chips")}
<h2>Report an absence</h2>
{steps([
  "Choose <strong>Report an absence</strong>.",
  "Tick the child (or children) who will be away.",
  "Tick every date they will miss.",
  "Add a reason if you like, then choose <strong>Send absence report</strong>.",
])}
{shot("absence-dialog.png", "The report an absence box with child and date tick boxes")}
{tip("The teacher and the office are told straight away, and the absence appears on your home page under Coming up.")}
""")

PAGES["parent-timetable.html"] = dict(
    title="Timetable",
    desc="How parents see lesson dates, teachers and rooms for the term.",
    body=f"""
<h1>Timetable</h1>
<p class="lede">Timetable shows every class your children take and all their lesson dates for the term, with teachers and rooms.</p>
{steps([
  "Choose <strong>Timetable</strong> in the menu.",
  "The <strong>Classes</strong> list shows each child's classes; use the child chips to focus on one child.",
  "The table lists each date with the lesson, the teacher and the room. <strong>Lesson day</strong> is today; rooms marked <em>expected</em> are the usual rooms and may still change.",
])}
{shot("parent-timetable.png", "The parent timetable with classes and a table of lesson dates")}
""")

PAGES["parent-register.html"] = dict(
    title="Attendance",
    desc="How parents see their child's attendance, term by term.",
    body=f"""
<h1>Attendance</h1>
<p class="lede">Register shows your child's attendance record for each class: every date, its status, and the term's totals.</p>
{steps([
  "Choose <strong>Register</strong> in the menu.",
  "Pick a term at the top (Autumn, Spring, Summer or the whole year).",
  "Each class shows its totals: lessons, attended, late, absent and the attendance percentage.",
  "The list below shows every date. <strong>Pending</strong> means the teacher has not confirmed that day's register yet; <strong>Cancelled</strong> dates show the reason.",
])}
{shot("parent-register.png", "A child's register with totals and a date-by-date list")}
""")

PAGES["parent-reports.html"] = dict(
    title="Reports",
    desc="How parents read their children's end-of-year reports.",
    body=f"""
<h1>Reports</h1>
<p class="lede">Reports collects every report the school has published for your children, year by year.</p>
{steps([
  "Choose <strong>Reports</strong> in the menu. It appears once the school has published a report for your child.",
  "Reports are grouped by year. Each one names the child, the class and the teacher.",
  "Use the child chips to read one child's reports at a time.",
  "Choose a teacher's name to open their page &mdash; from there you can message them. See <a href='people-pages.html'>Pupil and teacher pages</a>.",
])}
{shot("parent-reports.png", "The parent reports page grouped by year")}
""")

PAGES["parent-messages.html"] = dict(
    title="Messages",
    desc="How parents message a teacher and reply to school messages.",
    body=f"""
<h1>Messages</h1>
<p class="lede">Messages keeps your conversations with teachers and the office in one place, about the right child.</p>
<h2>Reply to a message</h2>
{steps([
  "Choose the speech bubble at the top of the screen. Each thread shows who it is from and which child it is about; a number on the bubble counts unread messages.",
  "Choose <strong>Reply</strong> under the thread, write your reply and send.",
])}
<h2>Start a new message</h2>
{steps([
  "Choose <strong>New message</strong>.",
  "Pick the teacher in the <strong>To</strong> list &mdash; the teachers of your children's classes are there.",
  "Add a subject and your message, then <strong>Send</strong>.",
])}
{warn("Messages stay inside the portal for now; no email is sent yet.")}
""")

PAGES["office-finance.html"] = dict(
    title="Finance",
    desc="How the office sees family balances, payment exceptions, reminders, deposits, extras, staff invoices and bursaries.",
    body=f"""
<h1>Finance</h1>
<p class="lede">Finance brings the school's money picture into one place: what families owe, payments that need a person, reminders, deposits, extras, staff invoices and bursary awards.</p>
{warn("Finance is for review and preparation. Money moves in the school's bank account, not in the portal, and nothing here emails families.")}
<h2>Family balances</h2>
{steps([
  "Choose <strong>Finance</strong> in the office menu. <strong>Family balances</strong> opens first.",
  "Search for a family or invoice, or filter <strong>All families</strong>, <strong>Outstanding</strong>, <strong>Due now</strong> or <strong>Paid</strong>.",
  "Each family card shows the total, paid to date, outstanding, due now and the unpaid percentage.",
  "Choose <strong>Open reminder</strong> on a card to jump straight to that family's reminder. <strong>Preview CSV</strong> at the bottom downloads the balances as a file.",
])}
{shot("office-finance.png", "Family balances with totals and a card per family")}
<h2>Payment exceptions</h2>
<ul>
  <li>Bank payments that need a person are listed as <strong>Unmatched</strong>, <strong>Possible duplicate</strong> or <strong>Returned</strong>.</li>
  <li>This list is review only &mdash; exceptions do not change family balances.</li>
</ul>
<h2>Payment reminders</h2>
{steps([
  "Pick the family. Their invoice appears with an <strong>Invoice PDF</strong> you can open.",
  "Choose <strong>Prepare reminder</strong>, check the message and tick <strong>Attach invoice</strong> if you want it included.",
  "The draft is saved on this device until it is sent.",
])}
<h2>Deposits</h2>
<ul>
  <li>One card per pupil shows the deposit total, how much has been invoiced, any bursary amount, what is held and what is outstanding.</li>
  <li><strong>Deposit transactions</strong> below lists each movement; filter <strong>Refunds only</strong> to check refunds.</li>
  <li>Review only: held funds and refunds are decided outside this view.</li>
</ul>
{shot("finance-deposits.png", "Deposits with a card per pupil and the transactions list")}
<h2>Extras invoices</h2>
<ul>
  <li>One-off items marked for the next invoice are listed here &mdash; for example a music book loan, an accompanist fee or an exam entry.</li>
  <li>Each item has an <strong>Extras PDF</strong>. Adding or changing items happens outside this view.</li>
</ul>
{shot("finance-extras.png", "Extras marked for the next invoice")}
<h2>Staff invoices</h2>
{steps([
  "Under <strong>Submit for a teacher</strong>, pick the teacher and the pay period, attach their invoice file (Word or PDF) and choose <strong>Add to review queue</strong>.",
  "The <strong>Review queue</strong> tracks each invoice from <strong>Submitted</strong> to reviewed: <strong>Start review</strong>, then <strong>Mark reviewed</strong>, or <strong>Return to teacher</strong> if something needs fixing.",
])}
{tip("Checking, approval and payment happen outside the queue &mdash; the portal tracks where each invoice is, not the money.")}
{shot("finance-staff-invoices.png", "The staff invoice review queue")}
<h2>Bursary report</h2>
<ul>
  <li>Pick a year to see each bursary award and the total awarded.</li>
  <li>Review only: awards are approved by trustees outside this report.</li>
</ul>
{shot("finance-bursary.png", "The bursary report for a year")}
""")

PAGES["people-pages.html"] = dict(
    title="Pupil and teacher pages",
    desc="How to open a pupil's or teacher's own page from anywhere their name appears.",
    body=f"""
<h1>Pupil and teacher pages</h1>
<p class="lede">Names in the portal are doors. Choose a pupil or teacher name anywhere it appears and their own page opens.</p>
<h2>A pupil's page (teachers and office)</h2>
{steps([
  "Choose a pupil's name in your register or on the Notes screen.",
  "Their page shows today's lesson, their attendance, their notes and their reports.",
  "Act from here too: <strong>Email parent or carer</strong>, <strong>Add note</strong> or <strong>Write report</strong>.",
])}
{shot("pupil-page.png", "A pupil's page with lesson, attendance, notes and reports")}
<h2>A teacher's page (parents)</h2>
{steps([
  "Choose a teacher's name on a report or in the timetable.",
  "Their page shows which of your children they teach.",
  "Choose <strong>Message teacher</strong> to write to them directly.",
])}
{tip("The <strong>Back</strong> button at the top of a person page returns you to where you were.")}
""")

PAGES["not-yet-live.html"] = dict(
    title="Not live yet",
    desc="What the portal does not do yet, so you are not looking for buttons that are not there.",
    body=f"""
<h1>Not live yet</h1>
<p class="lede">The portal is being built piece by piece. These things are coming but are not in the portal yet, so you will not find buttons for them.</p>
<ul>
  <li><strong>Real email.</strong> Messages are written and recorded in the portal, but no email is sent yet.</li>
  <li><strong>Real accounts and data.</strong> Everyone and everything you see in the hosted portal today is invented sample data. Real pupils, real sign-ins and imports come later.</li>
  <li><strong>More finance tools.</strong> <a href='office-finance.html'>Finance</a> shows balances, reminders, deposits, extras, staff invoices and bursaries, but creating invoices and taking payments in the portal comes later.</li>
  <li><strong>Staff-to-staff messages.</strong> Teachers and the office cannot message each other yet &mdash; only teachers, office and families.</li>
</ul>
<p>When any of these goes live, this guide gets a new page for it and this list shrinks.</p>
{tip("Something you expected is not on this list and not in the guide? Tell the office and they will pass it on.")}
""")

def main():
    for name, page in PAGES.items():
        out = PAGE.format(
            stamp=STAMP,
            title=html.escape(page["title"]),
            desc=html.escape(page["desc"]),
            nav=nav_html(name),
            body=page["body"],
            version=VERSION,
        )
        (ROOT / name).write_text(out, encoding="utf-8")
    import json
    (ROOT / "assets" / "search-index.js").write_text(
        "window.GUIDE_INDEX = " + json.dumps(search_index()) + ";\n", encoding="utf-8")
    print(f"wrote {len(PAGES)} pages")

if __name__ == "__main__":
    main()
