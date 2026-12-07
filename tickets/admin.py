from django.contrib import admin
from .models import Ticket, Comment


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ("title", "status", "priority", "requester", "assignee", "created_at")
    list_filter = ("status", "priority")
    search_fields = ("title", "description")


admin.site.register(Comment)