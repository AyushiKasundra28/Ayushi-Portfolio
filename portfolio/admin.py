from django.contrib import admin

from .models import (
    Certification,
    Education,
    Experience,
    Project,
    Skill,
)

admin.site.site_header = "Ayushi Kasundra Portfolio Admin"
admin.site.site_title = "Portfolio Admin"
admin.site.index_title = "Manage Portfolio Content"


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "skill_type", "icon_key", "order")
    list_filter = ("skill_type",)
    search_fields = ("name", "category")
    ordering = ("order", "id")


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ("role", "company", "location", "period", "is_current", "order")
    list_filter = ("is_current",)
    search_fields = ("role", "company", "location")
    ordering = ("order", "id")


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ("degree", "field_of_study", "institution", "completion_date", "order")
    search_fields = ("degree", "institution")
    ordering = ("order", "id")


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "project_type", "status_label", "order")
    list_filter = ("project_type",)
    search_fields = ("title", "technologies", "summary")
    ordering = ("order", "id")


@admin.register(Certification)
class CertificationAdmin(admin.ModelAdmin):
    list_display = ("title", "issuer", "order")
    search_fields = ("title", "issuer")
    ordering = ("order", "id")
