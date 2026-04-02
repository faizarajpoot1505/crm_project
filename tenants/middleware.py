from django.http import JsonResponse
from .models import Tenant

class TenantMiddleware:
    """
    Middleware to attach tenant to request using X-Tenant header.
    Skips /api/auth/ endpoints.
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Skip /api/auth/ endpoints
        if not request.path.startswith("/api/"):
    # normal page, allow without X-Tenant
            request.tenant = None
            return self.get_response(request)

        tenant_slug = request.headers.get("X-Tenant")
        if not tenant_slug:
            return JsonResponse({"error": "X-Tenant header missing"}, status=403)

        try:
            tenant = Tenant.objects.get(slug=tenant_slug, is_active=True)
        except Tenant.DoesNotExist:
            return JsonResponse({"error": "Tenant not found or inactive"}, status=403)

        # attach tenant to request
        request.tenant = tenant

        # log request
        print(f"[TenantMiddleware] Tenant: {tenant.slug}, Path: {request.path}")

        response = self.get_response(request)
        return response
    
    