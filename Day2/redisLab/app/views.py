from django.shortcuts import render
from django.core.cache import cache
from django.views.decorators.cache import cache_page
import time
from .tasks import heavy_task_1, heavy_task_2
from django.http import JsonResponse


# 1. Function cache
def heavy_function():
    time.sleep(3)
    return "Result of heavy function"

def cached_function_view(request):
    data = cache.get('heavy_function_result')
    if not data:
        data = heavy_function()
        cache.set('heavy_function_result', data, timeout=60)
    return render(request, 'cached_function.html', {'data': data})


# 2. Simulated ORM heavy query
def cached_orm_view(request):
    data = cache.get('heavy_data')
    if not data:
        print("Simulating heavy DB query...")
        time.sleep(2)
        data = [f"Item {i}" for i in range(1, 6)]  # Fake DB data
        cache.set('heavy_data', data, timeout=60)
    return render(request, 'cached_orm.html', {'data': data})


# 3. Full view cache
@cache_page(60 * 2)
def full_view_cached(request):
    print("Rendering full cached view...")
    time.sleep(2)
    return render(request, 'full_cached.html', {'message': 'This view is cached'})


# 4. Template fragment cache
def fragment_cached_view(request):
    return render(request, 'fragment_cached.html')



#######################################
def run_task_1(request):
    task = heavy_task_1.delay()  
    return JsonResponse({"task_id": task.id, "status": "Task 1 started"})

def run_task_2(request):
    x = int(request.GET.get("x", 5))
    y = int(request.GET.get("y", 7))
    task = heavy_task_2.delay(x, y)
    return JsonResponse({"task_id": task.id, "status": f"Task 2 started with {x} + {y}"})