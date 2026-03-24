"Counting Sort - Time Complexity O(n+m), Space Complexity O(n+m), Auxiliary Space O(n+m), Stable, Not In-Place"
def counting_sort(arr):
    cnt_arr = [0] * (max(arr) + 1)
    for i in range(len(arr)):
        cnt_arr[arr[i]] += 1
    for i in range(1,len(cnt_arr)):
        cnt_arr[i] = cnt_arr[i] + cnt_arr[i-1]
    result_arr = [0] * len(arr)
    for i in range(len(arr) - 1, -1, -1):
        result_arr[cnt_arr[arr[i]] - 1] = arr[i]
        cnt_arr[arr[i]] -= 1
    return result_arr

# my_arr = [7, 4, 1, 9, 3, 0, 2, 6, 5, 8]
my_arr = [2, 5, 3, 0, 2, 3, 0, 3]
print(f"Array before Counting Sort: {my_arr}")
merged_arr = counting_sort(my_arr)
print(f"Array after Counting Sort: {merged_arr}")