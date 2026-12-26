def calculate_active_totals(records, target_ids):
    TotalAmount = 0.0
    matchedItems = []

    for r in records:
        for tid in target_ids:
            if r["id"] == tid and r["status"] == "ACTIVE":
                TotalAmount += r["amount"]
                matchedItems.append(r)

    return {
        "total": TotalAmount,
        "count": len(matchedItems),
        "items": matchedItems
    }
