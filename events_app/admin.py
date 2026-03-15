from django.contrib import admin
from django.utils import timezone
from .models import Category, Event


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "start_datetime", "end_datetime", "is_approved", "approved_at", "created_at")
    list_filter = ("is_approved", "category")
    search_fields = ("title", "location", "contact_name", "contact_email")
    ordering = ("-created_at",)
    actions = ["approve_selected"]

    @admin.action(description="Approve selected events")
    def approve_selected(self, request, queryset):
        now = timezone.now()
        queryset.update(is_approved=True, approved_at=now)