from django.contrib import admin
from app.models import Course, Mentor, Contact, Student, TeamMember, Review


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['name', 'level', 'duration_months', 'age_range', 'price', 'is_active', 'order']
    list_editable = ['is_active', 'order']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']


@admin.register(Mentor)
class MentorAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'position', 'course', 'experience_years', 'order']
    list_editable = ['order']
    search_fields = ['full_name', 'position']


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ['name', 'phone_number', 'course', 'created_at', 'is_processed']
    list_editable = ['is_processed']
    list_filter = ['is_processed', 'course']
    readonly_fields = ['created_at']


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'course', 'project_title', 'graduation_year', 'is_featured']
    list_editable = ['is_featured']


@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'position', 'order']
    list_editable = ['order']


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['parent_name', 'child_name', 'course', 'rating', 'is_active']
    list_editable = ['is_active']
