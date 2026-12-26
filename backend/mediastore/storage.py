"""Django file storage that keeps uploaded photos in the database."""
from urllib.parse import quote

from django.conf import settings
from django.core.files.base import ContentFile
from django.core.files.storage import Storage
from django.utils.deconstruct import deconstructible

from .models import StoredFile


@deconstructible
class DatabaseStorage(Storage):
    def _save(self, name, content):
        name = name.replace("\\", "/")
        content.seek(0)
        StoredFile.objects.create(name=name, content=content.read())
        return name

    def _open(self, name, mode="rb"):
        row = StoredFile.objects.get(name=name)
        return ContentFile(bytes(row.content), name=name)

    def exists(self, name):
        return StoredFile.objects.filter(name=name).exists()

    def delete(self, name):
        StoredFile.objects.filter(name=name).delete()

    def size(self, name):
        return len(StoredFile.objects.get(name=name).content)

    def url(self, name):
        return settings.MEDIA_URL + quote(name)
