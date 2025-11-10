from datetime import timedelta
from django.utils import timezone

# Calculate next medication date (7 days after last dose)
def next_scheduled_date(last_taken_at):
    return last_taken_at + timedelta(days=7)


#  Calculate analytics values for dashboard/summary
def compute_analytics(doses, logs):
    total_doses = doses.count()

    #  Streak: count consecutive weeks where doses are <= 7 days apart
    streak = 0
    prev = None
    for dose in doses.order_by('-taken_at'):
        if prev is None:
            streak = 1
        else:
            delta_days = abs((prev.taken_at.date() - dose.taken_at.date()).days)
            if delta_days <= 7:
                streak += 1
            else:
                break
        prev = dose

    #  Missed Weeks: how many expected weekly doses weren't taken
    missed_weeks = 0
    if total_doses:
        first_dose_date = doses.order_by('taken_at').first().taken_at.date()
        today = timezone.now().date()
        expected_weeks = ((today - first_dose_date).days // 7) + 1
        missed_weeks = max(0, expected_weeks - total_doses)

    #  Average symptom severity if logs exist
    avg_severity = None
    if logs.exists():
        avg_severity = round(sum(log.severity for log in logs) / logs.count(), 2)

    return {
        "total_doses": total_doses,
        "weekly_adherence_streak": streak,
        "missed_weeks": missed_weeks,
        "average_symptom_severity": avg_severity,
    }
