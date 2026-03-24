#include <stdio.h>
#include <stdio.h>

void CopyArray(int* source, int* dest, unsigned size);

void main()
{
    int i, size = 5;
    int arr1[] = {0, 1, 2, 3, 4};
    int arr2[size];
    CopyArray(arr1, arr2, size);
    for(i = 0; i < size; i++)
    {
        printf("%d element - arr1: %d, arr2: %d\n", i, arr1[i], arr2[i]);
    }
}

void CopyArray(int* source, int* dest, unsigned size)
{
    unsigned int i;
    for(i = 0; i < size; i++)
    {
        *(dest + i) = *(source + i); 
    }
}