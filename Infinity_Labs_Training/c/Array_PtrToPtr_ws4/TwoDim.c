#include <stdio.h>

void SumRows(int arr[][3], int result[], size_t n, size_t m);

void main()
{
    unsigned i, n = 2, m = 3;
    int arr[2][3] = { {1, 12, 16}, {7, 8, 9} };
    int result[2] = {0};
    printf("sizeof(arr): %zu, sizeof(result): %zu\n", sizeof(arr), sizeof(result));
    SumRows(arr, result, n, m);
    for(i = 0; i < n; i++)
    {
        printf("Sum of row %d is: %d\n", i, result[i]);
    }
}

void SumRows(int arr[][3], int result[], size_t n, size_t m)
{
    unsigned i, j;
    for(i = 0; i < n; i++)
    {
        for(j = 0; j < m; j++)
        {
            result[i] += *(*arr + (i * 3) + j); /* = *(*(arr + i) + j) = arr[i][j] */
        }
    }
}

// int matrix[2][3] = { {1, 2, 3}, {4, 5, 6} };
/* Comments
void TwoDim(int arr[2][3], size_t n, size_t m);
/* Advantages - Contiguous memory. 
void TwoDim(int arr[][3], size_t n, size_t m);
/* Advantages - Can use different arrays with different rows number. 
void TwoDim(int (*arr)[3], size_t n, size_t m);
/* Advantage - one less malloc for each coloumn 
void TwoDim(int** arr, size_t n, size_t m)
/* Advantage - can resize, can work with arrays of different sizes 
can not assume contigous memory, and also need to malloc and free manually, 
TwoDim(arr, 2, 3);
arr[i][j]; /* go to specific element in the array inside the function.
arr = &(arr[0][0]); Same meaning
The type is pointer to array of 3 ints. */
