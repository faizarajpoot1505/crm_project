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
    lead = models.ForeignKey(Lead, on_delete=models.CASCADE, related_name='deals')
    stage = models.CharField(max_length=20, choices=STAGES)
    actual_close_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.lead.name} - {self.stage}"
    
    
    

        