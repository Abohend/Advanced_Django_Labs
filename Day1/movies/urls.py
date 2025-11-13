from django.urls import path
from . import views

urlpatterns = [
    path('ratings/', views.ratings_list),
    path('movies/filter/', views.filter_movies),
    path('ratings/update/', views.update_ratings),
]
