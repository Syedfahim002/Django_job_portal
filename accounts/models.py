from django.conf import settings
from django.db import models

class Profile(models.Model):
    class Role(models.TextChoices):
        SEEKER = "seeker", "Job seeker"
        RECRUITER = "recruiter", "Recruiter"

    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="profile")
    role = models.CharField(max_length=12, choices=Role.choices, default=Role.SEEKER)
    headline = models.CharField(max_length=120, blank=True)
    location = models.CharField(max_length=100, blank=True)
    bio = models.TextField(blank=True)
    skills = models.CharField(max_length=300, blank=True, help_text="Separate skills with commas.")
    company = models.CharField(max_length=120, blank=True)
    website = models.URLField(blank=True)

    @property
    def skill_list(self):
        return [skill.strip() for skill in self.skills.split(",") if skill.strip()]

    def __str__(self):
        return f"{self.user.username} · {self.get_role_display()}"
