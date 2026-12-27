from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth import get_user_model
from django.db.models import Count
from django.shortcuts import render

from accounts.models import Profile
from jobs.models import Application, Job


@staff_member_required
def admin_dashboard(request):
    users = get_user_model().objects.all()
    jobs = Job.objects.all()
    applications = Application.objects.all()
    total_applications = applications.count()
    status_counts = dict(applications.values("status").annotate(total=Count("id")).values_list("status", "total"))
    breakdown = []
    for value, label in Application.Status.choices:
        count = status_counts.get(value, 0)
        breakdown.append({
            "label": label,
            "count": count,
            "percent": round(count * 100 / total_applications) if total_applications else 0,
        })
    return render(request, "management/admin_dashboard.html", {
        "user_count": users.count(),
        "seeker_count": Profile.objects.filter(role=Profile.Role.SEEKER).count(),
        "recruiter_count": Profile.objects.filter(role=Profile.Role.RECRUITER).count(),
        "job_count": jobs.count(),
        "active_job_count": jobs.filter(is_active=True).count(),
        "application_count": total_applications,
        "breakdown": breakdown,
        "recent_jobs": jobs.select_related("recruiter")[:6],
        "recent_applications": applications.select_related("job", "seeker")[:6],
    })
