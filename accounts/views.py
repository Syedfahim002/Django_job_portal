from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import redirect, render
from .forms import SignupForm, UserForm, ProfileForm
from .models import Profile

def signup(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    form = SignupForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        with transaction.atomic():
            user = form.save()
            Profile.objects.create(user=user, role=form.cleaned_data["role"])
        login(request, user, backend="django.contrib.auth.backends.ModelBackend")
        return redirect("profile_edit")
    return render(request, "accounts/signup.html", {"form": form})

@login_required
def profile_edit(request):
    profile, _ = Profile.objects.get_or_create(user=request.user)
    user_form = UserForm(request.POST or None, instance=request.user)
    profile_form = ProfileForm(request.POST or None, instance=profile)
    if request.method == "POST" and user_form.is_valid() and profile_form.is_valid():
        with transaction.atomic():
            user_form.save()
            profile_form.save()
        messages.success(request, "Your profile has been updated.")
        return redirect("profile")
    return render(request, "accounts/profile_edit.html", {"user_form": user_form, "profile_form": profile_form})

@login_required
def profile_view(request):
    profile, _ = Profile.objects.get_or_create(user=request.user)
    return render(request, "accounts/profile.html", {"profile": profile})

def recruiter_profile(request, pk):
    from django.shortcuts import get_object_or_404
    profile = get_object_or_404(Profile, user_id=pk, role=Profile.Role.RECRUITER)
    from jobs.models import Job
    jobs = Job.objects.filter(recruiter_id=pk, is_active=True)
    return render(request, "accounts/recruiter.html", {"profile": profile, "jobs": jobs})
