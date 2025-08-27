from django.contrib import admin

from apps.tasks.models import Task


# Register your models here.

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'description', 'user', 'status']
    ordering = ['id']