# Demo: compliance deadline tracking flow

A small reference demo of the deadline tracking flow behind Zeinloop compliance work: each obligation is judged on whether it has been filed and how many days are left before its due date, and each accepted obligation ends as filed, on track, due soon, or overdue.

## How to run it

From the repository root, or from this folder:

```
python3 demo/deadline_demo.py
```

Plain Python, no external packages, no network calls.

## What it does

1. It feeds 8 invented obligations into a deadline tracker with a review window of 30 days.
2. It accepts 6 obligations and rejects 2 at intake, one as a duplicate item and one for a missing identifier.
3. It judges each accepted obligation on two facts: whether it has been filed, and how many days are left before its due date.
4. It reports 2 obligations as filed, 1 as on track, 2 as due soon, and 1 as overdue, with the status for each obligation printed by identifier.
5. All of its built in checks pass.

## What it printed when it was tested

Obligations received 8, obligations accepted 6, filed 2, on track 1, due soon 2, and overdue 1. Rejection reasons were duplicate item and missing identifier. Z001 and Z005 were filed, Z002 was on track, Z003 and Z006 were due soon, and Z004 was overdue. All checks passed.

## What the sample data is

Every obligation identifier, filed value, and days left value in `deadline_demo.py` is invented sample data written only to exercise the flow. Nothing here is a real building, a real filing, a real deadline, or real product behaviour. A real system would add the actual filing rules for each obligation, reminders, durable storage, and the filing itself. None of that is modeled here, and the demo calls no network.

## Files

1. `deadline_demo.py`: the demo. The tracker class, the intake rules, the status rules, the sample obligations, and the built in assertions.
2. `README.md`: this file.
