def calculate_active_totals(records, target_ids):
    if not records or not target_ids:
        return {"total": 0.0, "count": 0, "items": []}

    target_id_set = set(target_ids)
    total_amount = 0.0
    matched_items = []

    for record in records:
        if not isinstance(record, dict):
            continue
        record_id = record.get("id")
        amount = record.get("amount")
        if (
            record_id is not None
            and record_id in target_id_set
            and record.get("status") == "ACTIVE"
            and isinstance(amount, (int, float))
        ):
            total_amount += amount
            matched_items.append(record)

    return {
        "total": total_amount,
        "count": len(matched_items),
        "items": matched_items,
    }
