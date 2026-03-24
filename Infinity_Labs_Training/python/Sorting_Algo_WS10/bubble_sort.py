"Bubble Sort - Time Complexity O(n^2), Space Complexity O(n), Stable, In-Place"
def bubble_sort(arr):
    for i in range(len(arr)-1):
        for j in range(len(arr) - 1 - i):
            if arr[j+1] < arr[j]:
                arr[j + 1], arr[j] = arr[j], arr[j+1]

my_arr = [7, 4, 1, 9, 3, 0, 2, 6, 5, 8]
print(f"Array before Bubble Sort: {my_arr}")
bubble_sort(my_arr)
print(f"Array after Bubble Sort: {my_arr}")