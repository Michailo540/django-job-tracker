from django.contrib import admin
from .models import Job, Application


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ["title", "created_by", "status", "created_at"]
    list_filter = ["status", "created_at"]
    search_fields = ["title", "description"]


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ["job", "user", "status", "applied_at"]
    list_filter = ["status", "applied_at"]
    search_fields = ["job__title", "user__username"]