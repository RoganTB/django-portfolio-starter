from django.conf import settings
from django.http import HttpResponseForbidden
from django.utils.deprecation import MiddlewareMixin

EXEMPT_PATHS = (
    "/admin/",  # povol admin
    "/static/", # statika
)

class AccessKeyMiddleware(MiddlewareMixin):
    def process_request(self, request):
        # vypnout ochranu v DEBUG režimu
        if settings.DEBUG:
            return None

        if any(request.path.startswith(p) for p in EXEMPT_PATHS):
            return None

        # cookie z předchozí autorizace?
        if request.COOKIES.get("access_granted") == "1":
            return None

        # URL klíč?
        url_key = request.GET.get("key")
        if url_key and settings.SITE_ACCESS_KEY and url_key == settings.SITE_ACCESS_KEY:
            request._grant_access_cookie = True
            return None

        return HttpResponseForbidden(
            "<h1>403 – Přístup odepřen</h1>"
            "<p>Tato stránka je přístupná pouze přes privátní odkaz.</p>"
        )

    def process_response(self, request, response):
        if getattr(request, "_grant_access_cookie", False):
            response.set_cookie(
                "access_granted", "1",
                max_age=60*60*24*14,  # 14 dní
                httponly=True,
                samesite="Lax",
                secure=not settings.DEBUG,
            )
        return response