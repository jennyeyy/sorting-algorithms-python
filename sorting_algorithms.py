def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

bubble_sort([5, 2, 7, 3, 1, 0])


def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        

        arr[j + 1] = key
    return arr


def selection_sort(arr):
    for i in range(len(arr)):
        min = i
        for j in range(i, len(arr)):
            if arr[j] < arr[min]: 
                min = j
        arr[min], arr[i] = arr[i], arr[min]        
           
   
    return arr


import random

if __name__ == "__main__":
    data = [random.randint(1, 10) for _ in range(10)]

    print("Original array:", data)
    print("Bubble sort:", bubble_sort(data.copy()))
    print("Insertion sort:", insertion_sort(data.copy()))
    print("Selection sort:", selection_sort(data.copy()))
