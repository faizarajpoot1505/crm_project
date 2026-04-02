from django.shortcuts import render
from .models import Lead

def dashboard(request):
    tenant = getattr(request, 'tenant', None)
    if tenant:
        leads = Lead.objects.filter(tenant=tenant)
    else:
        leads = []
    return render(request, "leads/dashboard.html", {"leads": leads})


def add_lead(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        status = request.POST.get('status')
        tenant = getattr(request, 'tenant', None)
        if tenant:
            Lead.objects.create(
                name=name,
                email=email,
                status=status,
                tenant=tenant
            )
            
def home(request):
    tenant = getattr(request, 'tenant', None)

    total_leads = 0
    if tenant:
        total_leads = Lead.objects.filter(tenant=tenant).count()

    return render(request, "home.html", {"total_leads": total_leads})


     
