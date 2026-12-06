from django.urls import path

from . import views

app_name = "portfolio"

urlpatterns = [
    path("", views.home, name="home"),
    path("resume/", views.resume_page, name="resume"),
    path("resume/download/", views.download_resume, name="download_resume"),
]
