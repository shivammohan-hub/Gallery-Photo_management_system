from django.shortcuts import render, redirect
from .models import Album, Photo


def home(request):
    data = {
        "albums": Album.objects.all(),
        "photos": Photo.objects.all(),
    }
    return render(request, "home.html", data)


def add_album(request):
    if request.method == "POST":
        Album.objects.create(
            albumName=request.POST.get("albumName"),
            description=request.POST.get("description")
        )
        return redirect("home")

    return render(request, "add_album.html")


def add_photo(request):
    data = {
        "albums": Album.objects.all()
    }

    if request.method == "POST":
        Photo.objects.create(
            photoTitle=request.POST.get("photoTitle"),
            albumName=Album.objects.get(id=request.POST.get("albumName")),
            image=request.FILES.get("image")
        )
        return redirect("home")

    return render(request, "add_photo.html", data)


def album(request):
    data = {
        "albums": Album.objects.all()
    }
    return render(request, "album.html", data)


def filterByAlbum(request, album_id):
    selected_album = Album.objects.get(id=album_id)

    data = {
        "albums": Album.objects.all(),
        "album": selected_album,
        "photos": Photo.objects.filter(albumName=selected_album),
    }

    return render(request, "filter.html", data)