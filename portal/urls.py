from django.contrib import admin
from django.urls import include, path
from .management_views import admin_dashboard

urlpatterns = [
    path("management/", admin_dashboard, name="admin_dashboard"),
    path("admin/", admin.site.urls),
    path("accounts/", include("accounts.urls")),
    path("", include("jobs.urls")),
]
