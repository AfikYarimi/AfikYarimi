"Lomuto Sort - Time Complexity O(n^2), Space Complexity O(n), Auxiliary Space O(n), Not Stable, Not In-Place"
def lomuto_partition(arr):
    i = -1
    pivot = arr[-1]
    for j in range(len(arr)-1):
        if arr[j] < pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i+1], arr[-1] = arr[-1], arr[i+1]
    return arr[0:i+1], arr[i+1:len(arr)]

def quick_sort(arr):
    if len(arr) == 1:
        return [arr[0]]
    elif len(arr) == 2:
        return [min(arr), max(arr)]
    left_arr, right_arr = lomuto_partition(arr)
    left_pivot = quick_sort(left_arr)
    right_pivot = quick_sort(right_arr)
    return left_pivot + right_pivot


my_arr = [7, 4, 1, 9, 3, 0, 2, 6, 5, 8]
print(f"Array before Quick Sort: {my_arr}")
merged_arr = quick_sort(my_arr)
print(f"Array after Quick Sort: {merged_arr}")