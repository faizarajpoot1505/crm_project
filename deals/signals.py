from django.db.models.signals import pre_save
from django.dispatch import receiver
from .models import Deal
from datetime import date

@receiver(pre_save, sender=Deal)
def deal_logic(sender, instance, **kwargs):

    if instance.pk:
        old = Deal.objects.get(pk=instance.pk)
        if instance.stage == 'closed_won' and old.stage != 'closed_won':
            instance.actual_close_date = date.today()
            
        if instance.stage == 'closed_lost' and old.stage != 'closed_lost':
            instance.lead.status = 'lost'
            instance.lead.save()