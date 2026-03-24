"Radix Sort - Time Complexity O(n+m), Space Complexity O(n+m), Auxiliary Space O(n+m), Stable, Not In-Place"
def counting_sort(arr, exp):
    new_arr = [0] * len(arr)
    for i in range(len(arr)):
        new_arr[i] = arr[i] // (10 ** exp)
        new_arr[i] = new_arr[i] % 10
    cnt_arr = [0] * (max(new_arr) + 1)
    for i in range(len(new_arr)):
        cnt_arr[new_arr[i]] += 1
    for i in range(1,len(cnt_arr)):
        cnt_arr[i] = cnt_arr[i] + cnt_arr[i-1]
    result_arr = [0] * len(arr)
    for i in range(len(arr) - 1, -1, -1):
        result_arr[cnt_arr[new_arr[i]] - 1] = arr[i]
        cnt_arr[new_arr[i]] -= 1
    return result_arr

def radix_sort(arr):
    max_num = max(arr)
    digits_count = 0
    while max_num > 0:
        digits_count += 1
        max_num //= 10
    merged_arr = counting_sort(arr, 0)
    for i in range(1, digits_count):
        merged_arr = counting_sort(merged_arr, i)
    return merged_arr

my_arr = [170, 45, 900, 75, 90, 802, 24, 2, 66]
print(f"Array before Radix Sort: {my_arr}")
merged_arr = radix_sort(my_arr)
print(f"Array after Radix Sort: {merged_arr}")