from django.db import models
from tenants.models import Tenant
from users.models import TenantUser

# Create your models here.
class AuditLog(models.Model):
    tenant = models.ForeignKey(Tenant, on_delete=models.CASCADE)
    user = models.ForeignKey(TenantUser, on_delete=models.SET_NULL, null=True)
    action = models.CharField(max_length=255)
    changes = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)
    