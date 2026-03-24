#include <stdio.h>
#include <stdlib.h>

size_t CountDuplicates(int *arr, size_t size);

void main()
{
    int arr[] = {1, 1, 2, 2, 3, 4, 5, 6, 7, 7};
    size_t num_of_dup = CountDuplicates(arr, 10);
    printf("Number of duplicates in the array is: %zu\n", num_of_dup);
}

size_t CountDuplicates(int *arr, size_t size)
{
    size_t i = 0, j = 0, count = 0;
    int is_in_flag = 0;
    int* tmp_arr = malloc(size * sizeof(int));
    for(i = 0; i < size; i++)
    {
        tmp_arr[i] = -1;
    }
    i = 0;
    while(i < size)
    {
        j = 0;
        while(i < size && tmp_arr[j] != -1)
        {
            if(arr[i] == tmp_arr[j])
            {
                count++;
                is_in_flag = 1;
                break;
            }
            j++;
        }
        if(is_in_flag == 0)
        {
            tmp_arr[j] = arr[i];
        }
        is_in_flag = 0;
        i++;
    }
    return count;
}