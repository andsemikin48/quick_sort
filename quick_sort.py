"""
Напишите функцию для реализации быстрой сортировки
(QuickSort) с примером использования.
"""
import time
from random import randint
arr = [randint(0,999) for i in range(200000)]

def timeit(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        time_run = (end-start)*1000
        return time_run
    return wrapper
    
@timeit
def quick_sort(arr):    
    def _quick_sort(arr, low, high):
        if low < high:
            pivod = arr[high]
            i = low - 1
            for j in range(low,high):
                if arr[j] <= pivod:
                    i += 1
                    arr[i],arr[j] = arr[j], arr[i]
            arr[i + 1], arr[high] = arr[high], arr[i + 1]
            pivot_index = i + 1
            _quick_sort(arr, low, pivot_index - 1)
            _quick_sort(arr, pivot_index + 1, high)
            
    _quick_sort(arr, 0 , len(arr) - 1)
    return arr

log_text = f"Для списка в {len(arr)} элементов, время выполнения {quick_sort(arr):.3f} мс\n"
with open('log.txt', 'a', encoding='utf-8') as file:
    file.write(log_text)

