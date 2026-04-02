from django.db import models
from tenants.models import Tenant
from users.models import TenantUser
from django.db.models.signals import pre_save
from django.dispatch import receiver


# Create your models here.
class Lead(models.Model):
    STATUS_CHOICES = [
        ('new', 'New'),
        ('contacted', 'Contacted'),
        ('converted', 'Converted'),
        ('lost', 'Lost'),
    ]
    tenant = models.ForeignKey(Tenant, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    email = models.EmailField()
    assigned_to = models.ForeignKey(TenantUser, on_delete=models.SET_NULL, null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

@receiver(pre_save, sender=Lead)
def restrict_lead_assignment(sender, instance, **kwargs):
    if instance.assigned_to and instance.assigned_to.tenant != instance.tenant:
        raise ValueError("Cannot assign lead to user outside tenant") 

class Deal(models.Model):
    tenant = models.ForeignKey(Tenant, on_delete=models.CASCADE)
    lead = models.ForeignKey(Lead, on_delete=models.CASCADE, related_name='leads_deals') 
    stage_choices = [
        ('proposal', 'Proposal'),
        ('negotiation', 'Negotiation'),
        ('won', 'Won'),
        ('lost', 'Lost'),
    ]
    stage = models.CharField(max_length=20, choices=stage_choices, default='proposal')

    def __str__(self):
        return f"{self.lead.name} - {self.stage}"
    
    