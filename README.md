# Compliance deadline tracking pattern

A pattern note and a small runnable reference demo for tracking compliance obligations by deadline, so every obligation carries one clear status and nothing slips past its due date unnoticed. The pattern is drawn from Zeinloop, a real estate compliance SaaS built by Nirmeet Rao around New York City decarbonization data, taken from concept to MVP and presented on his portfolio at nirmeetrao.com. He builds AI native products across healthcare, payments, and enterprise SaaS.

## The problem

Compliance work is a list of obligations, and each one has a due date. The work fails quietly. An obligation that was filed looks the same in a spreadsheet as one that was not. One that is due next week sits in the same list as one that is due next quarter. By the time someone notices the one that went past its date, the deadline has already done its damage.

The fix is to give every obligation exactly one status, computed the same way every time. Filed means the filing is done, whatever the calendar says. Overdue means the due date has passed and no filing is recorded. Due soon means the due date falls inside a short review window, so the obligation needs attention now. On track means the due date is still comfortably ahead. Nothing sits in an unnamed middle state.

## What the pattern requires

1. One list holds the obligations, and intake rejects a duplicate obligation and an obligation with no identifier.
2. Each accepted obligation is judged on two facts only: whether it has been filed, and how many days are left before its due date.
3. A filed obligation is filed, even when its recorded due date has already passed.
4. An unfiled obligation past its due date is overdue.
5. An unfiled obligation due inside the review window is due soon. The demo uses a window of 30 days.
6. Every other unfiled obligation is on track, and the tracker reports counts for each status, so the work that needs attention is visible at a glance.

## What the demo in this repository does

The demo folder contains a small reference demo in plain Python with no external packages and no network calls. It feeds 8 invented obligations into a deadline tracker. Six obligations are accepted, and two are rejected, one as a duplicate item and one for a missing identifier. Of the six accepted obligations, 2 end as filed, 1 ends as on track, 2 end as due soon, and 1 ends as overdue. All of its built in checks pass.

The docs folder holds the pattern note: why filed is judged first, why the review window matters, why overdue is its own status and not just a late due soon, and what the demo does and does not model.

## What this is not

This demo is not the Zeinloop product and it is not a compliance system. It tracks invented obligation identifiers in memory only, and it holds no building records, no filings, and no owner information. No metrics, users, or outcomes are claimed for Zeinloop here, and all sample obligations are labelled invented. A real system would add the steps this demo does not model, such as the actual filing rules for each obligation, reminders, durable storage, and the filing itself. None of those are modeled here.

## Links

1. Zeinloop case study: https://github.com/zaczee77/zeinloop-compliance
2. Portfolio: https://nirmeetrao.com
3. GitHub: https://github.com/Zaczee77
4. LinkedIn: https://www.linkedin.com/in/nirmeet-rao
