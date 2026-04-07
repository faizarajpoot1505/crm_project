from django.shortcuts import render, redirect, get_object_or_404
from .models import Deal
from leads.models import Lead

# Create your views here.
def deal_list(request):
    deals = Deal.objects.all()
    return render(request, 'deals/deal_list.html', {'deals': deals})

