def monthly_report(expenses, month):
    total = 0
    for e in expenses:
        if e.date.startswith(month):
            total += e.amount
    return total

def category_report(expenses):
    summary = {}
    for e in expenses:
        summary[e.category] = summary.get(e.category, 0) + e.amount
    return summary
