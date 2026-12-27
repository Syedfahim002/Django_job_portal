from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from accounts.models import Profile
from jobs.models import Job, Application

class Command(BaseCommand):
    help = "Create local demonstration accounts and sample job openings."

    def handle(self, *args, **options):
        User = get_user_model()
        recruiter, created = User.objects.get_or_create(
            username="demo_recruiter",
            defaults={"first_name": "Nadia", "last_name": "Rahman", "email": "nadia@example.com"},
        )
        if created:
            recruiter.set_password("CareerDemo2026!")
            recruiter.save()
        Profile.objects.get_or_create(user=recruiter, defaults={
            "role": Profile.Role.RECRUITER, "headline": "Talent Acquisition Partner",
            "company": "Northstar Studio", "location": "Dhaka, Bangladesh",
            "bio": "Connecting creative and technical talent with growing teams.",
            "skills": "Recruitment, Talent strategy, Employer branding",
            "website": "https://example.com",
        })
        seeker, created = User.objects.get_or_create(
            username="demo_seeker",
            defaults={"first_name": "Arif", "last_name": "Hossain", "email": "arif@example.com"},
        )
        if created:
            seeker.set_password("CareerDemo2026!")
            seeker.save()
        Profile.objects.get_or_create(user=seeker, defaults={
            "role": Profile.Role.SEEKER, "headline": "Junior Product Designer",
            "location": "Dhaka, Bangladesh",
            "bio": "Designer interested in accessible digital products and thoughtful user experiences.",
            "skills": "Figma, UX research, Prototyping, Design systems",
        })
        samples = [
            ("Product Designer", "Northstar Studio", "Dhaka, Bangladesh", "Full-time", "৳ 65k–90k / month", "Design intuitive digital experiences for a collaborative product team."),
            ("Frontend Developer", "PixelWorks", "Remote", "Full-time", "৳ 70k–110k / month", "Build responsive interfaces and collaborate with designers on web products."),
            ("UX Research Intern", "Brightfield Labs", "Dhaka, Bangladesh", "Internship", "৳ 20k / month", "Support interviews, synthesize findings, and present research insights."),
            ("Data Analyst", "Meridian Analytics", "Chattogram, Bangladesh", "Full-time", "৳ 55k–85k / month", "Turn business data into clear reports and actionable insights."),
            ("Content Strategist", "Northstar Studio", "Remote", "Contract", "Negotiable", "Plan editorial content for digital products and campaigns."),
            ("People Operations Associate", "Harbor Group", "Dhaka, Bangladesh", "Part-time", "৳ 30k–45k / month", "Coordinate onboarding and support day-to-day people operations."),
        ]
        first_job = None
        for title, company, location, kind, salary, description in samples:
            job, _ = Job.objects.get_or_create(
                recruiter=recruiter, title=title, company=company,
                defaults={"location": location, "job_type": kind, "salary": salary,
                          "description": description,
                          "requirements": "Strong communication, collaboration, and relevant practical skills."},
            )
            if first_job is None:
                first_job = job
        Application.objects.get_or_create(job=first_job, seeker=seeker, defaults={
            "cover_letter": "I enjoy designing clear, user-focused digital experiences.",
        })
        self.stdout.write(self.style.SUCCESS("Demo accounts and jobs are ready. See README for credentials."))
