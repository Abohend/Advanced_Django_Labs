from celery import shared_task
import time

@shared_task
def heavy_task_1():
    print("Starting heavy task 1...")
    time.sleep(10)  # Simulate heavy work
    print("Finished heavy task 1!")
    return "Task 1 done"

@shared_task
def heavy_task_2(x, y):
    print(f"Starting heavy task 2 with {x} + {y}...")
    time.sleep(15)
    result = x + y
    print(f"Finished heavy task 2! Result: {x + y}")
    return x + y