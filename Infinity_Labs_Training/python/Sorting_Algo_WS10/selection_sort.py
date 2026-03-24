"Selection Sort - Time Complexity O(n^2), Space Complexity O(n), Stable, In-Place"
def selection_sort(arr):
    for i in range(len(arr)-1):
        smallest_elem_idx = i
        for j in range(i+1, len(arr)):
            if arr[j] < arr[smallest_elem_idx]:
                smallest_elem_idx = j
        arr[i], arr[smallest_elem_idx] = arr[smallest_elem_idx], arr[i]

my_arr = [7, 4, 1, 9, 3, 0, 2, 6, 5, 8]
print(f"Array before Selection Sort: {my_arr}")
selection_sort(my_arr)
print(f"Array after Selection Sort: {my_arr}")