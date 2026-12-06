from django.db import models


class Skill(models.Model):
    """Represents a technical or soft skill displayed on the portfolio."""

    SKILL_TYPE_CHOICES = [
        ("technical", "Technical Skill"),
        ("soft", "Soft Skill"),
    ]

    name = models.CharField(max_length=80)
    category = models.CharField(max_length=80, blank=True)
    skill_type = models.CharField(
        max_length=20,
        choices=SKILL_TYPE_CHOICES,
        default="technical",
    )
    icon_key = models.CharField(
        max_length=30,
        default="code",
        help_text="Icon identifier used by the portfolio template (e.g. python, django, database).",
    )
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return f"{self.name} ({self.get_skill_type_display()})"


class Experience(models.Model):
    """Represents work or internship experience."""

    role = models.CharField(max_length=120)
    company = models.CharField(max_length=150)
    location = models.CharField(max_length=100)
    period = models.CharField(max_length=80)
    is_current = models.BooleanField(default=False)
    description_points = models.TextField(
        help_text="Enter one bullet point per line.",
    )
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def get_points_list(self):
        """Return non-empty bullet points as a Python list."""
        return [line.strip() for line in self.description_points.splitlines() if line.strip()]

    def __str__(self):
        return f"{self.role} - {self.company}"


class Education(models.Model):
    """Represents formal academic education."""

    degree = models.CharField(max_length=150)
    field_of_study = models.CharField(max_length=100)
    institution = models.CharField(max_length=180)
    completion_date = models.CharField(max_length=60)
    description = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]
        verbose_name_plural = "Education"

    def __str__(self):
        return f"{self.degree} ({self.institution})"


class Project(models.Model):
    """Represents a featured portfolio project or verified GitHub repository."""

    PROJECT_TYPE_CHOICES = [
        ("featured", "Featured Project"),
        ("github", "GitHub Repository"),
    ]

    title = models.CharField(max_length=150)
    category = models.CharField(max_length=100)
    project_type = models.CharField(
        max_length=20,
        choices=PROJECT_TYPE_CHOICES,
        default="featured",
    )
    status_label = models.CharField(max_length=80, blank=True)
    summary = models.TextField()
    highlights = models.TextField(
        blank=True,
        help_text="Enter one highlight bullet per line.",
    )
    technologies = models.CharField(
        max_length=250,
        help_text="Comma-separated list of technologies (e.g. Python, Django, SQLite).",
    )
    github_url = models.URLField(
        blank=True,
        help_text="Optional verified GitHub repository URL.",
    )
    repo_note = models.CharField(max_length=180, blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def get_highlights_list(self):
        """Return project bullet points as a list."""
        return [line.strip() for line in self.highlights.splitlines() if line.strip()]

    def get_tech_list(self):
        """Return technology tags as a cleaned list."""
        return [item.strip() for item in self.technologies.split(",") if item.strip()]

    def __str__(self):
        return self.title


class Certification(models.Model):
    """Represents a professional certification or completed course."""

    title = models.CharField(max_length=180)
    issuer = models.CharField(max_length=120)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return f"{self.title} ({self.issuer})"
