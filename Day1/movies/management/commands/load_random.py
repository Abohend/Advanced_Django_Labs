from django.core.management.base import BaseCommand
from movies.models import User, Movie, Rating
import random
from faker import Faker

fake = Faker()

class Command(BaseCommand):
    help = "Load random data for Users, Movies, and Ratings"

    def handle(self, *args, **kwargs):
        # Clean existing data (keep for instructor review)
        # User.objects.all().delete()
        # Movie.objects.all().delete()
        # Rating.objects.all().delete()

        users_count = 50
        movies_count = 30
        ratings_count = 200

        # Create users
        for i in range(1, users_count + 1):
            User.objects.get_or_create(
                user_id=i,
                defaults={"name": fake.name()}
            )

        # Create movies
        genres_list = ["Action", "Comedy", "Drama", "Sci-Fi", "Romance"]
        for i in range(1, movies_count + 1):
            Movie.objects.get_or_create(
                movie_id=i,
                defaults={
                    "title": fake.sentence(nb_words=3).replace('.', ''),
                    "genres": random.choice(genres_list),
                }
            )

        # Create ratings
        for _ in range(ratings_count):
            user = random.choice(User.objects.all())
            movie = random.choice(Movie.objects.all())
            Rating.objects.create(
                user=user,
                movie=movie,
                rating=random.uniform(1, 5),
                timestamp=random.randint(1500000000, 1700000000)
            )

        self.stdout.write(self.style.SUCCESS(
            f"Loaded {users_count} users, {movies_count} movies, {ratings_count} ratings."
        ))
