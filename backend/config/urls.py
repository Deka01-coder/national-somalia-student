from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.http import FileResponse, HttpResponseNotFound, JsonResponse
from django.urls import include, path, re_path

from mediastore.views import media_file


def health(request):
    return JsonResponse({"status": "ok", "system": "NSD"})


def spa(request):
    """Send the React app for every page address (/login, /schools, ...)."""
    index = settings.FRONTEND_DIST / "index.html"
    if not index.exists():
        return HttpResponseNotFound("Frontend is not built. Run: npm run build")
    response = FileResponse(index.open("rb"), content_type="text/html")
    response["Cache-Control"] = "no-cache"
    return response


urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/health/", health),
    path("api/", include("accounts.urls")),
    path("api/", include("schools.urls")),
    path("api/", include("approvals.urls")),
    path("api/", include("audit.urls")),
    path("api/", include("analytics.urls")),
    path("api/", include("chatbot.urls")),
]

if settings.MEDIA_IN_DB:
    urlpatterns += [path("media/<path:name>", media_file)]
elif settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

# Must stay last
urlpatterns += [re_path(r"^(?!(?:api|admin|media|static|assets)(?:/|$)).*$", spa)]
