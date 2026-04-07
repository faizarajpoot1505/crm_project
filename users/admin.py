from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import TenantUser


class TenantUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'tenant', 'role', 'is_active')

admin.site.register(TenantUser, TenantUserAdmin)



