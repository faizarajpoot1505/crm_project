from django.db import models
from leads.models import Lead

# Create your models here.
class Deal(models.Model):
    STAGES = [
        ('proposal', 'Proposal'),
        ('negotiation', 'Negotiation'),
        ('closed_won', 'Closed Won'),
        ('closed_lost', 'Closed Lost'),
    ]

    lead = models.ForeignKey(Lead, on_delete=models.CASCADE, related_name='deals_deals')
    stage = models.CharField(max_length=20, choices=STAGES)
    actual_close_date = models.DateField(null=True, blank=True)

    def clean(self):
        allowed_flow = ['proposal', 'negotiation', 'closed_won', 'closed_lost']
        
        