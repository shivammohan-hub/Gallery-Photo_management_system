from django.db import models


# Create your models here.
class Album(models.Model):
    albumName = models.CharField(max_length=100)
    description = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.albumName
    

class Photo(models.Model):
    photoTitle = models.CharField(max_length=100)
    albumName = models.ForeignKey(Album,on_delete=models.CASCADE)
    image = models.ImageField(upload_to="images/")

    def __str__(self):
        return self.photoTitle