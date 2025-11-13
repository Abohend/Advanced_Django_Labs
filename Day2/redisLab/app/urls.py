from django.urls import path
from . import views

urlpatterns = [
    path('cached-func/', views.cached_function_view),
    path('cached-orm/', views.cached_orm_view),
    path('cached-full/', views.full_view_cached),
    path('cached-fragment/', views.fragment_cached_view),
]
