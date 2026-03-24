#include <stdio.h>
#include <stdlib.h>

void PrintAddresses();

void main()
{
    PrintAddresses();
}

void PrintAddresses()
{
    static int s_i = 7;
    int i = 7;
    int* ptr = &i;
    int* ptr2 = (int *)malloc(sizeof(int));
    printf("Variable Address:\ns_i = %p\ni = %p\nptr = %p\nptr2 = %p\n", &s_i, &i, &ptr, &ptr2);    

    if(ptr)
    {
        int** ptr3 = &ptr;
        printf("ptr3 = %p\n", &ptr3);
    }

    free(ptr2);
    printf("ptr2 after using free() = %p\n", &ptr2);
}