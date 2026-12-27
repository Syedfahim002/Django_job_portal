from django import forms
from .models import Job, Application

class JobForm(forms.ModelForm):
    class Meta:
        model = Job
        fields = ("title", "company", "location", "job_type", "salary", "description", "requirements", "is_active")
        widgets = {"description": forms.Textarea(attrs={"rows": 5}), "requirements": forms.Textarea(attrs={"rows": 4})}

class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ("cover_letter",)
        widgets = {"cover_letter": forms.Textarea(attrs={"rows": 5, "placeholder": "Tell the recruiter why you are a good fit (optional)."})}
