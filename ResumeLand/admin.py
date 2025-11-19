from django.contrib import admin
from .models import Resume, Skill, Experience

class SkillInline(admin.TabularInline):
    model = Skill
    extra = 3

class ExperienceInline(admin.StackedInline):
    model = Experience
    extra = 2

@admin.register(Resume)
class ResumeAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'phone']
    prepopulated_fields = {'slug': ('name',)}
    inlines = [SkillInline, ExperienceInline]