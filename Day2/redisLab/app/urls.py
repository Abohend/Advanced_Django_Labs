from django.urls import path
from . import views

urlpatterns = [
    path('cached-func/', views.cached_function_view),
    path('cached-orm/', views.cached_orm_view),
    path('cached-full/', views.full_view_cached),
    path('cached-fragment/', views.fragment_cached_view),
    path('task1/', views.run_task_1, name='task1'),
    path('task2/', views.run_task_2, name='task2'),
]
