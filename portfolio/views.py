from pathlib import Path

from django.conf import settings
from django.http import FileResponse, Http404
from django.shortcuts import render

from .models import Certification, Education, Experience, Project, Skill

PROFILE_INFO = {
    "name": "Ayushi Kasundra",
    "role": "Python Developer | Django Developer",
    "location": "Rajkot, Gujarat, India",
    "email": "kasundraayushi97@gmail.com",
    "github_url": "https://github.com/AyushiKasundra28/",
    "linkedin_url": "https://www.linkedin.com/in/ayushi-kasundra-106806403",
    "summary": (
        "I am a BCA graduate with a strong foundation in Python and Django development. "
        "I have knowledge of MySQL, HTML, CSS, JavaScript, Git, and GitHub. "
        "I am passionate about building efficient web applications, solving problems, and "
        "continuously learning new technologies. I am seeking an opportunity as a Python "
        "Developer to apply my technical skills and contribute to an organization."
    ),
}


def home(request):
    """Render the main portfolio page using data from SQLite."""
    context = {
        "profile": PROFILE_INFO,
        "experiences": Experience.objects.all(),
        "education_list": Education.objects.all(),
        "technical_skills": Skill.objects.filter(skill_type="technical"),
        "soft_skills": Skill.objects.filter(skill_type="soft"),
        "featured_projects": Project.objects.filter(project_type="featured"),
        "github_projects": Project.objects.filter(project_type="github"),
        "certifications": Certification.objects.all(),
    }
    return render(request, "portfolio/home.html", context)


def resume_page(request):
    """Render a clean, printable resume view populated from the database."""
    context = {
        "profile": PROFILE_INFO,
        "experiences": Experience.objects.all(),
        "education_list": Education.objects.all(),
        "technical_skills": Skill.objects.filter(skill_type="technical"),
        "soft_skills": Skill.objects.filter(skill_type="soft"),
        "featured_projects": Project.objects.filter(project_type="featured"),
        "certifications": Certification.objects.all(),
    }
    return render(request, "portfolio/resume.html", context)


def download_resume(request):
    """Serve the original PDF resume file as a downloadable attachment."""
    resume_path = Path(settings.BASE_DIR) / "static" / "portfolio" / "files" / "Ayushi_Kasundra_Resume.pdf"
    if not resume_path.exists():
        raise Http404("Resume file not found.")

    return FileResponse(
        open(resume_path, "rb"),
        as_attachment=True,
        filename="Ayushi_Kasundra_Resume.pdf",
        content_type="application/pdf",
    )
