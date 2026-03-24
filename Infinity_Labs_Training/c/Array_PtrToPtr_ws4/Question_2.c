#include <stdio.h>
#include <string.h>

void foo(int a[], unsigned size);

void main()
{
    char str1[] = "Welcome Home";
    char* str2 = "Welcome Home";
    int arr[10] = {0};
    printf("sizeof(str1): %ld, strlen(str1): %ld\n", sizeof(str1), strlen(str1));
    printf("sizeof(str2): %ld, strlen(str2): %ld\n", sizeof(str2), strlen(str2));
    printf("sizeof(arr): %ld\n", sizeof(arr));
    foo(arr, 10);
}

void foo(int a[], unsigned size)
{
    printf("sizeof(a): %ld\n", sizeof(a));
}