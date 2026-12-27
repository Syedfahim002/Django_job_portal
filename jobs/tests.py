from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from accounts.models import Profile
from .models import Job, Application

class PortalWorkflowTests(TestCase):
    def setUp(self):
        User = get_user_model()
        self.recruiter = User.objects.create_user(username="recruiter", password="test-password-123")
        self.seeker = User.objects.create_user(username="seeker", password="test-password-123")
        Profile.objects.create(user=self.recruiter, role=Profile.Role.RECRUITER)
        Profile.objects.create(user=self.seeker, role=Profile.Role.SEEKER)
        self.job = Job.objects.create(recruiter=self.recruiter, title="Designer", company="Studio",
                                      location="Dhaka", description="Design products.")

    def test_public_pages_and_search(self):
        for name in ("home", "job_list", "signup", "login"):
            self.assertEqual(self.client.get(reverse(name)).status_code, 200)
        response = self.client.get(reverse("job_list"), {"q": "Designer"})
        self.assertContains(response, "Designer")
        self.assertNotContains(self.client.get(reverse("job_list"), {"q": "Unmatched"}), "Designer")

    def test_seeker_application_and_recruiter_review(self):
        self.client.force_login(self.seeker)
        response = self.client.post(reverse("apply", args=[self.job.pk]), {"cover_letter": "Hello"})
        self.assertEqual(response.status_code, 302)
        application = Application.objects.get(job=self.job, seeker=self.seeker)
        self.client.post(reverse("apply", args=[self.job.pk]), {"cover_letter": "Again"})
        self.assertEqual(Application.objects.count(), 1)
        self.client.force_login(self.recruiter)
        self.assertEqual(self.client.get(reverse("applicant_detail", args=[application.pk])).status_code, 200)
        self.client.post(reverse("update_status", args=[application.pk]), {"status": "Reviewing"})
        application.refresh_from_db()
        self.assertEqual(application.status, "Reviewing")
        self.assertContains(self.client.get(reverse("dashboard")), "Designer")

    def test_signup_and_profile(self):
        response = self.client.post(reverse("signup"), {
            "username": "new_recruiter", "first_name": "Sam", "last_name": "Lee",
            "email": "sam@example.com", "role": "recruiter",
            "password1": "UnusualPass456!", "password2": "UnusualPass456!",
        })
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Profile.objects.get(user__username="new_recruiter").role, "recruiter")
        self.assertEqual(self.client.get(reverse("profile")).status_code, 200)

    def test_recruiter_posts_job(self):
        self.client.force_login(self.recruiter)
        response = self.client.post(reverse("job_create"), {
            "title": "Analyst", "company": "Studio", "location": "Remote",
            "job_type": "Full-time", "description": "Analyze data.", "is_active": "on",
        })
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Job.objects.filter(title="Analyst", recruiter=self.recruiter).exists())

class AdminDashboardTests(TestCase):
    def test_dashboard_overview(self):
        user = get_user_model().objects.create_superuser("admin", password="ExamplePass456!")
        self.client.force_login(user)
        response = self.client.get(reverse("admin_dashboard"))
        self.assertContains(response, "Status breakdown")
        self.assertContains(response, "Recent job posts")
        self.assertEqual(response.context["user_count"], 1)
        self.assertEqual(self.client.get(reverse("admin:index")).status_code, 200)
