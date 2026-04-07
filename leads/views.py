from django.shortcuts import render, redirect
from .models import Lead, Tenant

def dashboard(request):
    tenant = Tenant.objects.first()
    leads = Lead.objects.filter(tenant=tenant)
    return render(request, "leads/dashboard.html", {"leads": leads})


def add_lead(request):
    if request.method == "POST":
        tenant = Tenant.objects.first()
        Lead.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            status=request.POST.get('status'),
            tenant=tenant
        )
        return redirect('dashboard')
    return render(request, "leads/add_lead.html")
         
def home(request):
    tenant = getattr(request, 'tenant', None)
    leads = Lead.objects.all()
    return render(request, "home.html", {"leads": leads})


     
