# Compliance deadline tracking pattern

## The idea in one paragraph

Compliance work is a list of obligations, and each obligation has a due date. Tracking works when each obligation is judged on the same two facts, whether it has been filed and how many days are left before its due date, and given exactly one named status. Filed means the filing is done. Overdue means the due date has passed with no filing recorded. Due soon means the due date falls inside a short review window. On track means the due date is still comfortably ahead. The pattern is drawn from Zeinloop, a real estate compliance SaaS built around New York City decarbonization data, where knowing which obligations need attention, and when, is the core of the work.

## Why filed is judged first

A filing that is done is done. If the tracker judged the calendar before the filing record, an obligation that was filed on time could still show as overdue whenever its recorded due date sits in the past, and the list would cry wolf on finished work. Judging filed first keeps the status honest: the only obligations that can be overdue or due soon are the ones still waiting on a filing.

## Why the review window matters

A due date on its own does not say when work should start. An obligation due in 90 days and one due in 9 days are both unfiled, but only one of them needs attention this week. The review window turns the calendar into a work queue. Anything due inside the window is due soon, which is the list a person should be working from. The window length is a choice the team makes once, and the demo uses 30 days. The pattern only requires that the window exists and is the same for every obligation.

## Why overdue is its own status

Overdue is not just a stronger form of due soon. An obligation that is due soon can still be filed on time. An obligation that is overdue cannot, and it usually needs a different conversation, about late filing and what it costs. Giving it its own status keeps that conversation visible instead of letting the item blend into the general list of upcoming work.

## Rules the demo enforces

1. Intake accepts each obligation identifier once. A repeated identifier is rejected as a duplicate item, and a blank identifier is rejected as a missing identifier.
2. Status reads two facts per obligation: whether it has been filed, and how many days are left before its due date.
3. A filed obligation receives the status filed, whatever its days left say.
4. An unfiled obligation with days left below zero is overdue.
5. An unfiled obligation with days left inside the review window, 30 days in the demo, is due soon.
6. Every other unfiled obligation is on track. Every accepted obligation receives exactly one status, and the tracker counts each status.

## What the demo shows, and what it does not show

The demo shows the tracking at miniature scale: 8 obligations received, 6 accepted, 2 rejected at intake, 2 filed, 1 on track, 2 due soon, and 1 overdue, with all checks passing. It does not show the Zeinloop product, real filing rules, reminders, durable storage, or any real compliance work, and it claims no usage or quality result. It is a reference implementation of the status flow, written in plain Python with no external packages.

## Where the pattern fits

The pattern fits any work where items carry deadlines and a done state: regulatory filings, permit renewals, reporting obligations, and recurring submissions of every kind. Real estate decarbonization compliance is the example on his record, through Zeinloop. The same shape would fit any obligation list where the team needs one honest status per item and a short list of what needs attention now.

## Links

1. Zeinloop case study: https://github.com/zaczee77/zeinloop-compliance
2. Portfolio: https://nirmeetrao.com
3. GitHub: https://github.com/Zaczee77
4. LinkedIn: https://www.linkedin.com/in/nirmeet-rao
