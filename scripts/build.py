#!/usr/bin/env python3
"""Builds the static guide pages into the repo root. Edit content here, run: python3 scripts/build.py"""
import html, pathlib, subprocess, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
try:
    STAMP = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip() or str(int(time.time()))
except Exception:
    STAMP = str(int(time.time()))
VERSION = "Guest access and account-menu steps checked on 12 December 2026. Finance, payment exceptions and staff invoice steps checked on 13 December 2026. Portal search checked on 14 December 2026. Screenshots may show an earlier version. All examples use invented records."

NAV = [
    ("Start here", [
        ("index.html", "Welcome"),
        ("getting-started.html", "Getting started"),
        ("not-yet-live.html", "Not live yet"),
    ]),
    ("For teachers", [
        ("teacher-register.html", "Take a register"),
        ("teacher-notes.html", "Lesson notes and emailing parents"),
        ("teacher-timetable.html", "Your timetable"),
        ("teacher-reports.html", "End-of-year reports"),
        ("teacher-messages.html", "Messages"),
        ("teacher-invoices.html", "Submit a staff invoice"),
    ]),
    ("For the office", [
        ("office-dashboard.html", "The office dashboard"),
        ("office-registers.html", "Registers overview"),
        ("office-people.html", "People and roles"),
        ("office-onboarding.html", "Onboarding and invites"),
        ("office-rooms.html", "Rooms"),
        ("office-activity.html", "Activity log"),
        ("office-reports.html", "Reports progress"),
        ("office-finance.html", "Finance: invoices and reminders"),
    ]),
    ("For parents", [
        ("parent-home.html", "Home and reporting an absence"),
        ("parent-timetable.html", "Timetable"),
        ("parent-register.html", "Attendance"),
        ("parent-invoices.html", "View invoices"),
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
    "teacher-invoices.html": "invoice staff pay period submit invoice PDF",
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
    "parent-invoices.html": "invoice parent payment paid due breakdown ask finance",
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
    <footer class="page-footer">{version}<br>Portal: <a href="https://colourstrings-portal.pages.dev/explore/">explore without signing in</a></footer>
  </main>
</div>
<script src="assets/search-index.js?v={stamp}"></script>
<script src="assets/app.js?v={stamp}"></script>
</body>
</html>
"""

# Only select variants captured against the same Portal release as this guide.
SHOT_SET = "current"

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
    def full(layout):
        return (f'<p class="shot-full"><a class="shot-light" href="{files[f"{layout}-light"]}">Open full-size screenshot</a>'
                f'<a class="shot-dark" href="{files[f"{layout}-dark"]}">Open full-size screenshot</a></p>')
    return (f'<figure class="guide-shot">'
            '<div class="shot-toggle" role="group" aria-label="Screenshot view">'
            '<button type="button" data-shot-view="mobile" aria-pressed="false">Mobile</button>'
            '<button type="button" data-shot-view="desktop" aria-pressed="true">Desktop</button>'
            '</div>'
            f'<div class="shot-mobile">{pair("mobile")}{full("mobile")}</div>'
            f'<div class="shot-desktop">{pair("desktop")}{full("desktop")}</div>'
            '</figure>')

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
<aside class="status">This guide describes the portal prototype you can explore today without signing in. Screens may change as the portal grows. Features still being built are listed under <strong>Not live yet</strong>, so you never mistake them for something you can use now. {VERSION}</aside>
<h2>Pick who you are</h2>
<div class="cards">
  <a class="card" href="teacher-register.html"><h3>Teachers</h3><p>Registers, lesson notes, your timetable, reports and messages.</p></a>
  <a class="card" href="office-dashboard.html"><h3>The office</h3><p>Registers across the school, people and roles, onboarding, rooms and the activity log.</p></a>
  <a class="card" href="parent-home.html"><h3>Parents and carers</h3><p>Your child's lessons, attendance, reports, absence reports and messages.</p></a>
</div>
<h2>Try the portal</h2>
<p>You can <a href="https://colourstrings-portal.pages.dev/explore/">explore the portal without signing in</a>: choose Teacher, Office, Finance or Parent. All four use invented records.</p>
<h2>How this guide works</h2>
{steps([
  "Find your task in the menu on the left (or the menu button on your phone), or use the search box at the top.",
  "Follow the numbered steps. Screenshots show exactly what you should see.",
  "Anything that is not live yet is listed on the <a href='not-yet-live.html'>Not live yet</a> page, so you never wonder whether you are missing a button.",
])}
{tip('New to the portal? Start with <a href="getting-started.html">Getting started</a>.')}
""")

PAGES["getting-started.html"] = dict(
    title="Getting started",
    desc="How to explore the portal today, use the account menu and dark mode, and what changes when the school goes live.",
    body=f"""
<h1>Getting started</h1>
<p class="lede">Today the portal is a preview you can explore without signing in. When the school goes live, everyone will sign in with their own account.</p>
<h2>Explore the portal</h2>
{steps([
  "Open the <a href='https://colourstrings-portal.pages.dev/explore/'>explore page</a> and choose who to look around as: <strong>Teacher</strong>, <strong>Office</strong>, <strong>Finance</strong> or <strong>Parent</strong>.",
  "Tap around freely: every name, lesson and message is made up for illustration.",
  "To look around as someone else, open the account menu at the top right and choose <strong>Switch view</strong>, then choose a role.",
])}
{shot("role-chooser.png", "The no-login chooser with four icon-labelled buttons: Teacher, Office, Finance and Parent")}
<h2>Find a section on a phone</h2>
{steps([
  "Choose the <strong>Menu</strong> button (three lines) at the top left, before the school logo. A navy drawer shows all the sections available to your role and marks the one you are on.",
  "Choose a section. The list closes and the page opens at full width.",
  "To close the list without changing sections, choose <strong>Close</strong> or press <kbd>Escape</kbd>.",
])}
<p>On a computer, choose from the tabs across the top, including in the separate Finance view.</p>
{shot("section-menu.png", "Teacher section navigation: a drawer on a phone and tabs on a computer")}
<h2>Search the Portal</h2>
<p>In the Teacher, Office or Parent view, choose <strong>Search</strong> (the magnifying glass) at the top. On a computer, search opens in a window with suggested pages for your view. Choose a page or start typing to see matching results. On a phone, Search opens a full-screen panel. Choose one of the suggested pages or tap the field to start typing. Choose <strong>Close</strong> to return to your page.</p>
<p>Use the arrow keys and <kbd>Enter</kbd> to choose a result, or press <kbd>Escape</kbd> to close search.</p>
<h2>Your account menu</h2>
<p>Your name (or the family name) sits at the top right. Choose it to open your account menu.</p>
{shot("account-menu.png", "The Teacher account menu showing Switch view, Take a tour and User guide")}
<ul>
  <li><strong>Switch view</strong>: choose Teacher, Office, Finance or Parent. In the Teacher view, you can also choose another teacher.</li>
  <li><strong>Take a tour</strong> &mdash; a quick guided look at the controls. Nothing you press changes a record.</li>
  <li><strong>User guide</strong> &mdash; opens this guide.</li>
</ul>
<h2>Dark mode and notifications</h2>
<ul>
  <li>The moon button at the top right switches between light and dark. The portal remembers your choice.</li>
  <li>Staff see a bell with notifications, for example when a parent reports an absence.</li>
</ul>
<h2>When the school goes live: signing in</h2>
<p>Today there is nothing to sign into. When the portal goes live for the school, teachers, office staff, parents and carers will each sign in with their own account, and this guide will walk through it step by step. Until then, everything you can open is the made-up preview.</p>
""")

PAGES["teacher-register.html"] = dict(
    title="Take a register",
    desc="How teachers mark present, late, absent, cancelled and N/A, and finish a day's register.",
    body=f"""
<h1>Take a register</h1>
<p class="lede">Your register lists every lesson you teach that day, in time order. Mark each pupil as you go, or all at once.</p>
<h2>Open the register</h2>
{steps([
  "Open the portal as a teacher (choose <strong>Teacher</strong> on the <a href='https://colourstrings-portal.pages.dev/explore/'>explore page</a>) and choose <strong>Register</strong> in the menu. Today's register opens straight away.",
  "Use the date chips at the top to move between days. <strong>Earlier</strong> shows days you still need to finish; future days are marked <strong>Future</strong>.",
])}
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
  "Open <strong>Notes</strong> (on a phone, choose <strong>Menu</strong> first). The report card appears when the office opens the round for writing. It is hidden in the default Off state.",
  "Open the report round (for example <strong>End of year reports 2026</strong>) to see your pupil list and how many you have written.",
  "Choose <strong>Write report</strong> next to a pupil, write your report and save.",
  "Come back any time with <strong>Edit report</strong> until reports are published.",
])}
<p class="tip">This older screenshot illustrates an open report round. It does not show the current menu or the default Off state.</p>
{shot("teacher-reports.png", "An earlier example of an open teacher report round")}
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
  "Choose <strong>Messages</strong> in the header, then <strong>New message</strong>.",
  "Choose <strong>Choose recipients</strong> and pick the sample recipients.",
  "Add a subject and write your message. Use the toolbar for bold, italic, lists and links.",
  "Choose <strong>Save message</strong> to save the example in this browser.",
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
  "Open the portal as the office (choose <strong>Office</strong> on the <a href='https://colourstrings-portal.pages.dev/explore/'>explore page</a>). The dashboard opens straight away.",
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
<p class="lede">Onboarding and invites are not available in the no-login tour. The steps and screenshot below illustrate an earlier setup. You cannot create or send invites in the tour.</p>
{steps([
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
{tip("Once the school goes live and people have their own accounts, a person counts as <strong>Logged in</strong> once they have signed in, so you know their account works.")}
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
    title="Reports progress",
    desc="How the office tracks end-of-year reports across every teacher.",
    body=f"""
<h1>Reports progress</h1>
<p class="lede">The office Reports screen shows how the whole school's end-of-year reports are coming along.</p>
{steps([
  "Open <strong>Notes</strong> in the Office view (on a phone, choose <strong>Menu</strong> first). Find <strong>End of year reports</strong>. The sample round starts <strong>Off</strong>.",
  "See the stage of the round and the total written. The <strong>Off / Writing / Published</strong> switch controls the round: Writing while teachers write, Published when reports go out to parents.",
  "Each teacher has their own count, so you can see who needs a reminder.",
  "Open <strong>Read reports</strong> to read what has been written.",
])}
<p class="tip">The older screenshot below illustrates report progress, not the current Notes layout.</p>
{shot("office-reports.png", "An earlier example of office report progress")}
""")

PAGES["parent-home.html"] = dict(
    title="Home and reporting an absence",
    desc="How parents see next lessons and report an absence.",
    body=f"""
<h1>Home and reporting an absence</h1>
<p class="lede">Home shows your children's next lessons and is the quickest place to tell the school someone will be away.</p>
<h2>See next lessons</h2>
{steps([
  "Open the portal as a parent (choose <strong>Parent</strong> on the <a href='https://colourstrings-portal.pages.dev/explore/'>explore page</a>). Home opens on its own.",
  "If you have more than one child, use the child chips at the top (<strong>All children</strong> or one child's name) to filter everything you see. Your choice follows you across sections.",
])}
{shot("parent-home.png", "The parent home page with next lessons and child chips")}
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
  "Choose <strong>Reports</strong> when it appears for your family (under the <strong>menu button</strong> on a phone). It is available only if there is a report you can read.",
  "Reports are grouped by year. Each one names the child, the class and the teacher.",
  "Use the child chips to read one child's reports at a time.",
])}
<p class="tip">This older screenshot shows an example family with reports. The family that opens by default in the tour has none, so Reports does not appear.</p>
{shot("parent-reports.png", "An earlier example of parent reports grouped by year")}
""")

PAGES["parent-messages.html"] = dict(
    title="Messages",
    desc="How parents message a teacher and reply to school messages.",
    body=f"""
<h1>Messages</h1>
<p class="lede">Messages keeps your conversations with teachers and the office in one place, about the right child.</p>
<h2>Reply to a message</h2>
{steps([
  "Choose <strong>Messages</strong> in the menu. Each thread shows who it is from and which child it is about.",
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

PAGES["teacher-invoices.html"] = dict(
    title="Submit a staff invoice",
    desc="Try submitting a staff invoice from Teacher Home.",
    body=f"""
<h1>Submit a staff invoice</h1>
<p class="lede">Try submitting a sample invoice from Teacher Home. It stays in this browser.</p>
{steps([
  "Open the <a href='https://colourstrings-portal.pages.dev/explore/'>public prototype</a> and choose <strong>Teacher</strong>.",
  "On <strong>Home</strong>, scroll to <strong>Staff invoice</strong>. Choose a <strong>Pay period</strong>.",
  "Choose <strong>Submit invoice</strong> and note the reference in the confirmation. There is no file to upload.",
  "To see the same submission in the review queue, go back to the chooser and select <strong>Finance</strong> in the same browser. See <a href='office-finance.html#staff-invoices'>Review staff invoices</a>.",
])}
{shot("teacher-staff-invoice.png", "Staff invoice on Teacher Home with a pay-period choice and the Submit invoice button")}
""")

PAGES["office-finance.html"] = dict(
    title="Finance: invoices and reminders",
    desc="Review sample staff invoices, see instalments and simulate a reminder in the Finance preview.",
    body=f"""
<h1>Finance: invoices and reminders</h1>
<p class="lede">Open the <a href="https://colourstrings-portal.pages.dev/explore/">public portal</a> and choose <strong>Finance</strong> to try reviewing a sample invoice or preparing a reminder. Nothing is sent or paid, and changes stay in this browser.</p>
<h2 id="staff-invoices">Review staff invoices</h2>
{steps([
  "Open <strong>Staff invoices</strong> (under the <strong>menu button</strong> on a phone). Set <strong>Show pay period</strong> to the period the teacher selected.",
  "Find the invoice using its reference. Open the PDF to check it is the right invoice. Sample PDFs are marked <strong>Not a payment request. Do not pay.</strong>",
  "Choose <strong>Start review</strong>, then <strong>Mark reviewed</strong>. The status and sample PDF are still available after reloading in the same browser.",
])}
{shot("finance-review.png", "The Staff invoices section showing the pay-period filters and review queue")}
{tip("Marking an invoice reviewed does not approve or make a payment.")}
<p>On a phone, choose the <strong>Menu</strong> button (three lines) at the top left to open the Finance drawer. Choose a section to open it, or use <strong>Close</strong> or <kbd>Escape</kbd> to stay where you are. On a computer, choose from the row of sections.</p>
{shot("finance-menu.png", "Finance section navigation: a drawer on a phone and tabs on a computer")}
<h2 id="payment-exceptions">Filter payment exceptions</h2>
<p>Open <strong>Payment exceptions</strong> (under the <strong>menu button</strong> on a phone). Choose <strong>Unmatched</strong>, <strong>Possible duplicate</strong> or <strong>Returned</strong> to narrow the list. Choose <strong>All exceptions</strong> to see it all again.</p>
{shot("finance-exceptions.png", "Payment exceptions with the Returned filter selected and one matching result")}
<h2>Check instalments and prepare a reminder</h2>
{steps([
  "Open <strong>Family balances</strong> and find a sample invoice, such as <strong>EX-104</strong>. Choose <strong>Open reminder</strong>.",
  "Expand <strong>Instalments and matched payments</strong> to see what is due now, what is due later and which example payments have been matched.",
  "Choose <strong>Prepare reminder</strong>, choose a sample contact, write the draft and optionally attach the sample invoice.",
  "Choose <strong>Simulate reminder</strong> to record the draft in this browser. No email is sent.",
])}
""")

PAGES["parent-invoices.html"] = dict(
    title="View invoices",
    desc="Read sample invoices and try saving a question for Finance.",
    body=f"""
<h1>View invoices</h1>
<p class="lede">The Parent preview shows sample invoices and their payment status. No payment can be taken.</p>
{steps([
  "Open the <a href='https://colourstrings-portal.pages.dev/explore/'>public prototype</a> and choose <strong>Parent</strong>, then <strong>Invoices</strong>.",
  "Choose an invoice to see what is due now or whether it is paid. On a phone, open <strong>Details</strong> to see the breakdown.",
  "Choose <strong>Ask Finance</strong> to try writing a question about the invoice. <strong>Save message locally</strong> keeps it in this browser and does not notify Finance.",
])}
{shot("parent-billing.png", "A sample Parent invoice showing the amount due, Details and Ask Finance")}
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
  <li><strong>Real billing and payments.</strong> Parents can <a href="parent-invoices.html">see sample invoices and payment status</a>. The office can explore <a href="office-finance.html">sample balances, invoice review and reminders</a>. No real invoices are issued and no payments are taken in the prototype.</li>
  <li><strong>Teacher-to-teacher messages.</strong> Teachers cannot message one another in the hosted prototype yet.</li>
  <li><strong>Person pages.</strong> Tapping a pupil or teacher name to open their own page is being built.</li>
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
