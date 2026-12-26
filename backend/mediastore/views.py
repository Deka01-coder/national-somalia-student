import mimetypes

from django.http import Http404, HttpResponse

from .models import StoredFile


def media_file(request, name):
    row = StoredFile.objects.filter(name=name).first()
    if row is None:
        raise Http404("File not found")
    content_type = mimetypes.guess_type(name)[0] or "application/octet-stream"
    response = HttpResponse(bytes(row.content), content_type=content_type)
    response["Cache-Control"] = "public, max-age=86400"
    return response
