from functools import wraps
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.db import IntegrityError, transaction
from django.db.models import Q
from django.http import HttpResponseBadRequest
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from accounts.models import Profile
from .forms import JobForm, ApplicationForm
from .models import Job, Application

def role_of(user):
    profile, _ = Profile.objects.get_or_create(user=user)
    return profile.role

def role_required(role):
    def decorator(view):
        @login_required
        @wraps(view)
        def wrapped(request, *args, **kwargs):
            if role_of(request.user) != role:
                raise PermissionDenied
            return view(request, *args, **kwargs)
        return wrapped
    return decorator

def home(request):
    return render(request, "jobs/home.html", {
        "jobs": Job.objects.filter(is_active=True)[:6],
        "job_count": Job.objects.filter(is_active=True).count(),
        "company_count": Job.objects.filter(is_active=True).values("company").distinct().count(),
    })

def job_list(request):
    jobs = Job.objects.filter(is_active=True)
    query = request.GET.get("q", "").strip()
    location = request.GET.get("location", "").strip()
    kind = request.GET.get("type", "")
    if query:
        jobs = jobs.filter(Q(title__icontains=query) | Q(company__icontains=query) | Q(description__icontains=query))
    if location:
        jobs = jobs.filter(location__icontains=location)
    if kind in Job.Type.values:
        jobs = jobs.filter(job_type=kind)
    return render(request, "jobs/list.html", {"jobs": jobs, "query": query, "location": location, "kind": kind, "types": Job.Type.choices})

def job_detail(request, pk):
    job = get_object_or_404(Job, pk=pk)
    if not job.is_active and job.recruiter_id != request.user.pk:
        raise PermissionDenied
    applied = request.user.is_authenticated and Application.objects.filter(job=job, seeker=request.user).exists()
    return render(request, "jobs/detail.html", {"job": job, "applied": applied, "role": role_of(request.user) if request.user.is_authenticated else ""})

@role_required(Profile.Role.SEEKER)
def apply(request, pk):
    job = get_object_or_404(Job, pk=pk, is_active=True)
    if Application.objects.filter(job=job, seeker=request.user).exists():
        messages.info(request, "You have already applied for this job.")
        return redirect("job_detail", pk=pk)
    form = ApplicationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        try:
            with transaction.atomic():
                application = form.save(commit=False)
                application.job = job
                application.seeker = request.user
                application.save()
        except IntegrityError:
            messages.info(request, "You have already applied for this job.")
        else:
            messages.success(request, "Application submitted successfully.")
        return redirect("dashboard")
    return render(request, "jobs/apply.html", {"form": form, "job": job})

@login_required
def dashboard(request):
    if request.user.is_staff:
        return redirect("admin_dashboard")
    role = role_of(request.user)
    if role == Profile.Role.RECRUITER:
        jobs = Job.objects.filter(recruiter=request.user)
        applications = Application.objects.filter(job__recruiter=request.user).select_related("job", "seeker")
    else:
        jobs = Job.objects.none()
        applications = Application.objects.filter(seeker=request.user).select_related("job")
    return render(request, "jobs/dashboard.html", {"role": role, "jobs": jobs, "applications": applications})

@role_required(Profile.Role.RECRUITER)
def job_create(request):
    profile = Profile.objects.get(user=request.user)
    form = JobForm(request.POST or None, initial={"company": profile.company})
    if request.method == "POST" and form.is_valid():
        job = form.save(commit=False)
        job.recruiter = request.user
        job.save()
        messages.success(request, "Job posted successfully.")
        return redirect("dashboard")
    return render(request, "jobs/job_form.html", {"form": form, "heading": "Post a new job"})

@role_required(Profile.Role.RECRUITER)
def job_edit(request, pk):
    job = get_object_or_404(Job, pk=pk, recruiter=request.user)
    form = JobForm(request.POST or None, instance=job)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Job updated successfully.")
        return redirect("dashboard")
    return render(request, "jobs/job_form.html", {"form": form, "heading": "Edit job"})

@role_required(Profile.Role.RECRUITER)
@require_POST
def update_status(request, pk):
    application = get_object_or_404(Application, pk=pk, job__recruiter=request.user)
    status = request.POST.get("status")
    if status not in Application.Status.values:
        return HttpResponseBadRequest("Invalid status.")
    application.status = status
    application.save(update_fields=["status"])
    messages.success(request, "Application status updated.")
    return redirect("dashboard")

@role_required(Profile.Role.RECRUITER)
def applicant_detail(request, pk):
    application = get_object_or_404(Application, pk=pk, job__recruiter=request.user)
    profile = get_object_or_404(Profile, user=application.seeker)
    return render(request, "jobs/applicant.html", {"application": application, "profile": profile})
