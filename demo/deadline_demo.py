"""Reference demo: a small compliance deadline tracking helper.

Every sample identifier and value in this file is invented.
The demo models one idea behind Zeinloop: compliance work is a list
of obligations, and each obligation needs one clear status based on
whether it has been filed and how much time is left before its due
date. Filed wins first. After that, an obligation past its due date
is overdue, one due within the review window is due soon, and the
rest are on track. This demo only tracks invented obligation
identifiers in memory. It is not the Zeinloop product and it calls
no network.
"""


class DeadlineTracker:
    def __init__(self, due_soon_window=30):
        self.due_soon_window = due_soon_window
        self.obligations = []
        self.results = {}
        self.rejected = []

    def add_obligations(self, obligations):
        for obligation in obligations:
            obligation_id = obligation.get("id", "")
            if not obligation_id or not str(obligation_id).strip():
                self.rejected.append("missing identifier")
                continue
            if obligation_id in self.results or any(
                existing["id"] == obligation_id for existing in self.obligations
            ):
                self.rejected.append("duplicate item")
                continue
            self.obligations.append(obligation)

    def status_all(self):
        for obligation in self.obligations:
            obligation_id = obligation["id"]
            filed = obligation.get("filed")
            days_left = obligation.get("days_until_due")
            if filed is True:
                status = "filed"
            elif days_left is not None and days_left < 0:
                status = "overdue"
            elif days_left is not None and days_left <= self.due_soon_window:
                status = "due soon"
            else:
                status = "on track"
            self.results[obligation_id] = status
        return self.results

    def count(self, status):
        return sum(1 for value in self.results.values() if value == status)


SAMPLE_OBLIGATIONS = [
    {"id": "Z001", "filed": True, "days_until_due": 45},
    {"id": "Z002", "filed": False, "days_until_due": 90},
    {"id": "Z003", "filed": False, "days_until_due": 12},
    {"id": "Z004", "filed": False, "days_until_due": -5},
    {"id": "Z005", "filed": True, "days_until_due": -20},
    {"id": "Z006", "filed": False, "days_until_due": 30},
    {"id": "Z002", "filed": False, "days_until_due": 90},
    {"id": "", "filed": False, "days_until_due": 10},
]


def main():
    received = len(SAMPLE_OBLIGATIONS)
    tracker = DeadlineTracker()
    tracker.add_obligations(SAMPLE_OBLIGATIONS)
    accepted = len(tracker.obligations)
    results = tracker.status_all()

    reasons = []
    for reason in tracker.rejected:
        if reason not in reasons:
            reasons.append(reason)

    print("Obligations received: %d" % received)
    print("Obligations accepted: %d" % accepted)
    print("Filed: %d" % tracker.count("filed"))
    print("On track: %d" % tracker.count("on track"))
    print("Due soon: %d" % tracker.count("due soon"))
    print("Overdue: %d" % tracker.count("overdue"))
    print("Rejection reasons: %s" % ", ".join(reasons))
    for obligation_id in sorted(results):
        print("%s: %s" % (obligation_id, results[obligation_id]))

    assert received == 8
    assert accepted == 6
    assert tracker.count("filed") == 2
    assert tracker.count("on track") == 1
    assert tracker.count("due soon") == 2
    assert tracker.count("overdue") == 1
    assert results["Z001"] == "filed"
    assert results["Z002"] == "on track"
    assert results["Z003"] == "due soon"
    assert results["Z004"] == "overdue"
    assert results["Z005"] == "filed"
    assert results["Z006"] == "due soon"
    assert "duplicate item" in reasons
    assert "missing identifier" in reasons
    print("All checks passed.")


if __name__ == "__main__":
    main()
