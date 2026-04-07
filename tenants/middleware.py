from django.http import JsonResponse
from .models import Tenant

class TenantMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        tenant_slug = request.headers.get("X-Tenant")
        if not tenant_slug:
            request.tenant = Tenant.objects.first()
            return self.get_response(request)
        try:
            request.tenant = Tenant.objects.get(slug=tenant_slug, is_active=True)
        except Tenant.DoesNotExist:
            return JsonResponse({"error": "Tenant not found"}, status=403)
        return self.get_response(request)
    
    