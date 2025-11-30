# chatapp/admin.py
from django.contrib import admin
from .models import Message

@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ("id", "sender", "text", "timestamp")
    list_filter = ("sender", "timestamp")
    search_fields = ("text",)
