from django.core.management.base import BaseCommand

from portfolio.models import (
    Certification,
    Education,
    Experience,
    Project,
    Skill,
)


class Command(BaseCommand):
    help = "Populate the database with Ayushi Kasundra's resume and verified GitHub data."

    def add_arguments(self, parser):
        parser.add_argument(
            "--if-empty",
            action="store_true",
            help="Seed portfolio content only if no skills or projects exist yet.",
        )

    def handle(self, *args, **options):
        if options["if_empty"] and (Skill.objects.exists() or Project.objects.exists()):
            self.stdout.write("Portfolio database already contains data; skipping seed.")
            return

        self._seed_skills()
        self._seed_experience()
        self._seed_education()
        self._seed_projects()
        self._seed_certifications()
        self.stdout.write(self.style.SUCCESS("Portfolio database seeded successfully."))

    def _seed_skills(self):
        Skill.objects.all().delete()
        technical_skills = [
            ("Python", "Backend Language", "python", 1),
            ("Django", "Web Framework", "django", 2),
            ("MySQL", "Relational Database", "database", 3),
            ("HTML", "Markup", "code", 4),
            ("CSS", "Styling & Layout", "palette", 5),
            ("JavaScript", "Frontend Scripting", "braces", 6),
            ("Bootstrap", "UI Framework", "layout", 7),
            ("Git", "Version Control", "git", 8),
            ("GitHub", "Code Hosting", "github", 9),
            ("PHP", "Server Scripting", "server", 10),
        ]
        for name, category, icon_key, order in technical_skills:
            Skill.objects.create(
                name=name,
                category=category,
                skill_type="technical",
                icon_key=icon_key,
                order=order,
            )

        soft_skills = [
            ("Problem Solving", 11),
            ("Communication", 12),
            ("Teamwork", 13),
            ("Time Management", 14),
            ("Project Management", 15),
            ("Quick Learning", 16),
        ]
        for name, order in soft_skills:
            Skill.objects.create(
                name=name,
                category="Soft Skill",
                skill_type="soft",
                icon_key="check",
                order=order,
            )

    def _seed_experience(self):
        Experience.objects.all().delete()
        Experience.objects.create(
            role="Python Intern",
            company="Alphabit Infoway Pvt. Ltd.",
            location="Rajkot, India",
            period="June 2026 – Present",
            is_current=True,
            description_points="\n".join([
                "Gaining hands-on Python development internship experience.",
                "Working with Python, Django, MySQL, HTML, CSS, and JavaScript.",
                "Using Git and GitHub for version control.",
                "Developing technical and problem-solving skills.",
            ]),
            order=1,
        )
        Experience.objects.create(
            role="Web Developer Intern",
            company="OmNetLinks Pvt. Ltd.",
            location="Rajkot, India",
            period="December 2025 – February 2026",
            is_current=False,
            description_points="\n".join([
                "Developed a Dynamic Product Management System using PHP, MySQL, HTML, CSS, Bootstrap, and JavaScript.",
                "Created responsive web pages.",
                "Implemented CRUD operations, authentication, form validation, and database integration.",
                "Collaborated with the development team to test, debug, and deploy application features.",
            ]),
            order=2,
        )

    def _seed_education(self):
        Education.objects.all().delete()
        Education.objects.create(
            degree="Bachelor of Computer Application (BCA)",
            field_of_study="IT Field",
            institution="Saurashtra University, Rajkot",
            completion_date="May 2026",
            description="Built a strong foundation in Python, Django, databases, and modern web development.",
            order=1,
        )

    def _seed_projects(self):
        Project.objects.all().delete()
        Project.objects.create(
            title="RBO – Business Directory & Management System",
            category="Django Web Application",
            project_type="featured",
            status_label="Academic / Local Project",
            summary=(
                "A web-based business directory and management system built for Rajkot Business Owners (RBO) "
                "to connect business owners and support business networking."
            ),
            highlights="\n".join([
                "Implemented business category management and member management.",
                "Developed dashboard functionality for managing directory records.",
                "Worked with Django views, URL routing, database operations, and templates.",
                "Designed a responsive and user-friendly interface.",
            ]),
            technologies="Python, Django, HTML, CSS, JavaScript, SQLite",
            github_url="",
            repo_note="Private / local Django project.",
            order=1,
        )
        Project.objects.create(
            title="Dynamic Product Management System",
            category="Full-Stack Web Application",
            project_type="featured",
            status_label="Internship Project",
            summary=(
                "A dynamic web application developed during my internship at OmNetLinks Pvt. Ltd. "
                "to manage product information with database persistence."
            ),
            highlights="\n".join([
                "Implemented Create, Read, Update, and Delete (CRUD) operations.",
                "Integrated MySQL for data storage and retrieval.",
                "Added authentication and form validation.",
                "Designed responsive pages using Bootstrap.",
            ]),
            technologies="PHP, MySQL, HTML, CSS, Bootstrap, JavaScript",
            github_url="",
            repo_note="Developed during Web Developer Internship at OmNetLinks Pvt. Ltd.",
            order=2,
        )

        # Verified public repositories on https://github.com/AyushiKasundra28/
        github_repos = [
            (
                "OIBSIP",
                "Python",
                "Python internship projects featuring a BMI Calculator, Weather App, and Chat Application.",
                "https://github.com/AyushiKasundra28/OIBSIP",
                3,
            ),
            (
                "student-grade-management-system",
                "Python",
                "Beginner-friendly Python project to calculate student marks, percentages, and grades.",
                "https://github.com/AyushiKasundra28/student-grade-management-system",
                4,
            ),
            (
                "Password-Generator",
                "Python",
                "Python Password Generator built using functions, loops, random, and string modules.",
                "https://github.com/AyushiKasundra28/Password-Generator",
                5,
            ),
            (
                "Python-Beginner-Games",
                "Python",
                "Collection of interactive beginner-friendly Python games using core programming concepts.",
                "https://github.com/AyushiKasundra28/Python-Beginner-Games",
                6,
            ),
        ]
        for title, tech, summary, url, order in github_repos:
            Project.objects.create(
                title=title,
                category="GitHub Repository",
                project_type="github",
                status_label="Public Repo",
                summary=summary,
                highlights="",
                technologies=tech,
                github_url=url,
                repo_note="Verified public repository on GitHub.",
                order=order,
            )

    def _seed_certifications(self):
        Certification.objects.all().delete()
        certs = [
            ("Internship Common Aptitude Test (ICAT) Certification", "ICAT Assessment", 1),
            ("Basic of Python", "UniAthena", 2),
            ("Microsoft Introduction to MS Excel", "Simplilearn", 3),
            ("Introduction to Data Analytics", "Simplilearn", 4),
        ]
        for title, issuer, order in certs:
            Certification.objects.create(title=title, issuer=issuer, order=order)
