from pathlib import Path

from django.conf import settings
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse

from portfolio.models import (
    Certification,
    Education,
    Experience,
    Project,
    Skill,
)


class PortfolioViewsTests(TestCase):
    def setUp(self):
        call_command("seed_portfolio")

    def test_seed_populates_expected_counts(self):
        self.assertEqual(Skill.objects.filter(skill_type="technical").count(), 10)
        self.assertEqual(Skill.objects.filter(skill_type="soft").count(), 6)
        self.assertEqual(Experience.objects.count(), 2)
        self.assertEqual(Education.objects.count(), 1)
        self.assertEqual(Project.objects.filter(project_type="featured").count(), 2)
        self.assertEqual(Project.objects.filter(project_type="github").count(), 4)
        self.assertEqual(Certification.objects.count(), 4)

    def test_home_page_renders_resume_content_and_photo(self):
        response = self.client.get(reverse("portfolio:home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Ayushi Kasundra")
        self.assertContains(response, "Python Developer | Django Developer")
        self.assertContains(response, "abc.jpeg")
        self.assertContains(response, "Alphabit Infoway Pvt. Ltd.")
        self.assertContains(response, "OmNetLinks Pvt. Ltd.")
        self.assertContains(response, "Saurashtra University, Rajkot")
        self.assertContains(response, "RBO")
        self.assertContains(response, "Dynamic Product Management System")
        self.assertContains(response, "Internship Common Aptitude Test (ICAT) Certification")
        # Confirm Send a Message form was removed
        self.assertNotContains(response, "Send a Message")
        self.assertNotContains(response, "<form")

    def test_resume_page_renders(self):
        response = self.client.get(reverse("portfolio:resume"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Ayushi Kasundra")
        self.assertContains(response, "Bachelor of Computer Application (BCA)")

    def test_download_resume_returns_original_pdf(self):
        response = self.client.get(reverse("portfolio:download_resume"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Content-Type"], "application/pdf")
        self.assertIn("Ayushi_Kasundra_Resume.pdf", response["Content-Disposition"])

        original_pdf = Path(settings.BASE_DIR).parent / "Ayushi_Kasundra_Resume.pdf"
        static_pdf = Path(settings.BASE_DIR) / "static" / "portfolio" / "files" / "Ayushi_Kasundra_Resume.pdf"
        self.assertEqual(static_pdf.read_bytes(), original_pdf.read_bytes())

    def test_seed_if_empty_skips_when_data_exists(self):
        first_project = Project.objects.first()
        first_project.title = "Custom Edited Title"
        first_project.save()

        call_command("seed_portfolio", "--if-empty")
        first_project.refresh_from_db()
        self.assertEqual(first_project.title, "Custom Edited Title")

    def test_admin_login_accessible(self):
        response = self.client.get("/admin/login/")
        self.assertEqual(response.status_code, 200)
