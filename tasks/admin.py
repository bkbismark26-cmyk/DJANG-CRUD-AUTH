from django.contrib import admin

from .models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ("title", "user", "important", "created", "datecompleted")
    list_filter = ("important", "created")
    search_fields = ("title", "user__username")
    readonly_fields = ("created",)
