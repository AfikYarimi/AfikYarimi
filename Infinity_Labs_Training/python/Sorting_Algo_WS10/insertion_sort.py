"Insertion Sort - Time Complexity O(n^2), Space Complexity O(n), Stable, In-Place"
def insertion_sort(arr):
    for i in range(1, len(arr)):
        for j in range(i-1, -1, -1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
            else:
                break

my_arr = [7, 4, 1, 9, 3, 0, 2, 6, 5, 8]
print(f"Array before Insertion Sort: {my_arr}")
insertion_sort(my_arr)
print(f"Array after Insertion Sort: {my_arr}")

