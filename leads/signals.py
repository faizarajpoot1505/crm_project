from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Lead

@receiver(post_save, sender=Lead)
def log_lead_change(sender, instance, created, **kwargs):
    if created:
        print(f"Lead {instance.name} created for tenant {instance.tenant.slug}")
    else:
        print(f"Lead {instance.name} updated for tenant {instance.tenant.slug}")
        
     
        