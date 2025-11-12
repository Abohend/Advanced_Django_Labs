from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.db.models import F, Q
from .models import User, Movie, Rating
from .serializers import RatingSerializer, MovieSerializer, UserSerializer
import cProfile
import io
import pstats
from django.http import HttpResponse

# lab1: N+1 query demo
@api_view(['GET'])
def ratings_list(request):
    # Original query (N+1 problem)
    # ratings = Rating.objects.all()
    
    # Optimized query using select_related
    ratings = Rating.objects.select_related('user', 'movie')[:50]  # limit to 50 for testing
    serializer = RatingSerializer(ratings, many=True)
    return Response(serializer.data)

# lab2: dynamic filtering with Q and F update
@api_view(['GET'])
def filter_movies(request):
    min_rating = request.GET.get('min_rating', 0)
    filtered = Movie.objects.filter(
        Q(rating__rating__gte=min_rating) | Q(title__icontains="love")
    ).distinct()[:50]
    serializer = MovieSerializer(filtered, many=True)
    return Response(serializer.data)

@api_view(['POST'])
def update_ratings(request):
    # ex: increase all ratings by 0.1 using F()
    Rating.objects.all().update(rating=F('rating') + 0.1)
    return Response({"status": "updated"})


def heavy_view(request):
    pr = cProfile.Profile()
    pr.enable()
    
    # code to profile
    ratings = Rating.objects.select_related('user', 'movie')[:100]
    
    pr.disable()
    s = io.StringIO()
    ps = pstats.Stats(pr, stream=s).sort_stats('cumtime')
    ps.print_stats()
    return HttpResponse(f"<pre>{s.getvalue()}</pre>")