from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static

from Photo_Management import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),

    # Albums
    path("album/", views.album, name="album"),
    path("album/filter/<int:album_id>/", views.filterByAlbum, name="filterByAlbum"),

    # Add
    path("add_album/", views.add_album, name="add_album"),
    path("add_photo/", views.add_photo, name="add_photo"),
]

# Media Files
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)