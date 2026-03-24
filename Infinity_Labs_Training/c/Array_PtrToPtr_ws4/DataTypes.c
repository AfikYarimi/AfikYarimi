#include <stdio.h>

/* Printing sizes of types. */

void main()
{
    int arr[13] = {};
    int* int_ptr;
    char* char_ptr;
    printf("\nTable of data types sizes (Bytes Unit) using sizeof():\n\n");
    printf("char: %zu\nint: %zu\nunsigned int: %zu\nlong: %zu\n", sizeof(char), sizeof(int), sizeof(unsigned int), sizeof(long));
    printf("unsigned long: %zu\nfloat: %zu\ndouble: %zu\n", sizeof(unsigned long), sizeof(float), sizeof(double));
    printf("13 elements array: %zu\nint ptr: %zu\nchar ptr: %zu\n\n", sizeof(arr), sizeof(int_ptr), sizeof(char_ptr));
}