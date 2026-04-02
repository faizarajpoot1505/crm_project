from django.db.models.signals import pre_save
from django.dispatch import receiver
from .models import TenantUser

@receiver(pre_save, sender=TenantUser)
def check_user_limit(sender, instance, **kwargs):
    tenant = instance.tenant

    if tenant.plan == 'free':
        if TenantUser.objects.filter(tenant=tenant).count() >= 3:
            raise ValueError("User limit reached. Upgrade your plan.")
        
        