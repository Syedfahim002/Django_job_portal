from django.conf import settings
from django.db import models

class Job(models.Model):
    class Type(models.TextChoices):
        FULL_TIME = "Full-time", "Full-time"
        PART_TIME = "Part-time", "Part-time"
        CONTRACT = "Contract", "Contract"
        INTERNSHIP = "Internship", "Internship"

    recruiter = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="posted_jobs")
    title = models.CharField(max_length=120)
    company = models.CharField(max_length=120)
    location = models.CharField(max_length=100)
    job_type = models.CharField(max_length=20, choices=Type.choices, default=Type.FULL_TIME)
    salary = models.CharField(max_length=80, blank=True, help_text="For example, $60k–$80k / year")
    description = models.TextField()
    requirements = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.title} at {self.company}"

class Application(models.Model):
    class Status(models.TextChoices):
        SUBMITTED = "Submitted", "Submitted"
        REVIEWING = "Reviewing", "Reviewing"
        ACCEPTED = "Accepted", "Accepted"
        DECLINED = "Declined", "Declined"

    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name="applications")
    seeker = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="applications")
    cover_letter = models.TextField(blank=True)
    status = models.CharField(max_length=12, choices=Status.choices, default=Status.SUBMITTED)
    applied_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-applied_at"]
        constraints = [models.UniqueConstraint(fields=["job", "seeker"], name="unique_job_seeker")]

    def __str__(self):
        return f"{self.seeker} → {self.job}"
