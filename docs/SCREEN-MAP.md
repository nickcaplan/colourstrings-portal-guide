# Screen map — portal screens to guide pages

This branch is the draft for the **next portal version**. Screens below were walked in a real browser on the upcoming build on **12 December 2026**. Merge to `main` only when that portal version ships, then re-verify each row against the hosted portal.
When a portal release changes one of these screens, update its guide page and re-shoot its screenshots (see `RELEASE-CHECKLIST.md`).

## Shell (both apps)

| Portal screen / route | Guide page | Verified |
| --- | --- | --- |
| Sign-in (`/staff/`, `/parents/` signed out) | getting-started.html | 11 Dec 2026 |
| Account menu: Your view, Profile, Switch person, Sign out | getting-started.html | 11 Dec 2026 |
| Messages (speech bubble, unread count), dark mode toggle, notifications bell | getting-started.html | 12 Dec 2026 (next version) |
| Take a tour (account menu; teacher 6 steps, office 5, parent 6, role-specific) | getting-started.html | 12 Dec 2026 (next version), tour card refreshed from 2b06bac in both themes at phone and desktop widths; refresh again if the launch build changes |
| Profile (`/staff/profile`, `/parents/profile`) | getting-started.html | 11 Dec 2026 |

## Staff — teacher view

| Portal screen / route | Guide page | Verified |
| --- | --- | --- |
| Teacher home (`/staff/`): today card, coming up, needs your attention | teacher-register.html | 12 Dec 2026 (next version) |
| Register day view (`/staff/register`, `/staff/register/<date>`); Earlier counts unfinished days; pupil names open pupil pages | teacher-register.html | 12 Dec 2026 (next version) |
| Status picker (Present/Late/Absent/Cancelled/N/A) | teacher-register.html | 11 Dec 2026 |
| All present for the day; Add/Cancel a lesson | teacher-register.html | 11 Dec 2026 |
| Lesson note dialog (visible-to-parents switch); Notes screen lists all notes with filters and Add note (`/staff/notes`) | teacher-notes.html | 12 Dec 2026 (next version) |
| Email household from register row | teacher-notes.html | 11 Dec 2026 |
| Timetable (`/staff/timetable`) | teacher-timetable.html | 12 Dec 2026 (next version) |
| Reports round at the top of Notes (`/staff/notes`), Write report / Edit report per pupil | teacher-reports.html | 12 Dec 2026 (next version) |
| Messages + New message + recipient picker (`/staff/messages`), opened from the speech bubble | teacher-messages.html | 12 Dec 2026 (next version) |

## Staff — office view

| Portal screen / route | Guide page | Verified |
| --- | --- | --- |
| Office home (`/staff/`); nav now Home, Registers, Finance, Activity, People, Onboarding, Rooms, More | office-dashboard.html | 12 Dec 2026 (next version) |
| Registers overview (`/staff/registers`) with Edit a past register | office-registers.html | 12 Dec 2026 (next version) |
| Activity log (`/staff/activity`) | office-activity.html | 12 Dec 2026 (next version) |
| People and roles (`/staff/people`) | office-people.html | 12 Dec 2026 (next version) |
| Onboarding and invites (`/staff/onboarding`, `/staff/invites`) | office-onboarding.html | 12 Dec 2026 (next version) |
| Rooms (`/staff/rooms`) | office-rooms.html | 12 Dec 2026 (next version) |
| Reports round and school-wide notes browser under More, then Notes (`/staff/notes`); publishing asks for confirmation first | office-reports.html | 12 Dec 2026 (next version) |

## Parents app

| Portal screen / route | Guide page | Verified |
| --- | --- | --- |
| Parent home (`/parents/`): child chips with several children; a single-child home adds latest notes and this term | parent-home.html | 12 Dec 2026 (next version) |
| Report an absence dialog | parent-home.html | 11 Dec 2026 |
| Timetable (`/parents/timetable`) with child chips | parent-timetable.html | 12 Dec 2026 (next version) |
| Register / attendance (`/parents/register`) with term selector and child chips | parent-register.html | 12 Dec 2026 (next version) |
| Reports (`/parents/reports`) grouped by year; teacher names open teacher pages (text-verified; re-shoot at release) | parent-reports.html | 12 Dec 2026 (next version) |
| Messages + New message (`/parents/messages`), opened from the speech bubble | parent-messages.html | 12 Dec 2026 (next version) |

## Known not live (documented on not-yet-live.html)

Real email sending; real accounts and data; creating invoices and taking payments in the portal; in-app guided tour; staff-to-staff messaging.

## New in the next version (walked 12 Dec 2026 on the upcoming build)

| Portal screen / route | Guide page | Verified |
| --- | --- | --- |
| Finance (`/staff/finance`): family balances, payment exceptions, payment reminders, deposits, extras invoices, staff invoices, bursary report | office-finance.html | 12 Dec 2026 (next version) |
| Pupil page (`/staff/pupils/<id>`) | people-pages.html | 12 Dec 2026 (next version) |
| Teacher page (`/staff/teachers/<id>`) | people-pages.html | 12 Dec 2026 (next version) |
| Parent view of a teacher (`/parents/teachers/<id>`) | people-pages.html | 12 Dec 2026 (next version) |
