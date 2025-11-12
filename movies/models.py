from django.db import models
from django.db.models import Index

# MovieLens Dataset Minimal Models
class User(models.Model):
    user_id = models.IntegerField(unique=True)
    name = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return f"{self.user_id} - {self.name}"


class Movie(models.Model):
    movie_id = models.IntegerField(unique=True)
    title = models.CharField(max_length=200)
    genres = models.CharField(max_length=200)

    def __str__(self):
        return self.title


class Rating(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    rating = models.FloatField()
    timestamp = models.IntegerField()

    class Meta:
        indexes = [Index(fields=['rating']), Index(fields=['timestamp'])]
