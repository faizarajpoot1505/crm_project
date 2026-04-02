from django.contrib import admin
from .models import Deal

# Register your models here.
@admin.register(Deal)
class DealAdmin(admin.ModelAdmin):
    list_display = ('lead', 'stage', 'actual_close_date')
    list_filter = ('stage',)
    search_fields = ('lead__name',)