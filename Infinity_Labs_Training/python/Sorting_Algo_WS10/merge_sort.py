"Merge Sort - Time Complexity O(nlog(n)), Space Complexity O(n), Auxiliary Space O(n), Stable, Not In-Place"
def merge(first_arr, second_arr):
    merged_arr = []
    i, j = 0, 0
    while i < len(first_arr) and j < len(second_arr):
        if first_arr[i] <= second_arr[j]:
            merged_arr.append(first_arr[i])
            i += 1
        else:
            merged_arr.append(second_arr[j])
            j += 1
    while i < len(first_arr):
        merged_arr.append(first_arr[i])
        i += 1
    while j < len(second_arr):
        merged_arr.append(second_arr[j])
        j += 1
    return merged_arr

def merge_sort(arr):
    if len(arr) == 1:
        return arr
    first_arr = merge_sort(arr[0:int(len(arr) / 2)])
    second_arr = merge_sort(arr[int(len(arr) / 2):])
    merged_arr = merge(first_arr, second_arr)
    return merged_arr

my_arr = [7, 4, 1, 9, 3, 0, 2, 6, 5, 8]
print(f"Array before Merge Sort: {my_arr}")
merged_arr = merge_sort(my_arr)
print(f"Array after Merge Sort: {merged_arr}")