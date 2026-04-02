from django.contrib import admin
from .models import AuditLog

# Register your models here.
@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):
    list_display = ('tenant', 'user', 'action', 'created_at')
    list_filter = ('tenant', 'user', 'action')
    search_fields = ('action',)
    