#include <stdio.h>

void Swap(int* a, int* b);

void main()
{
    int x = 3, y = 5;
    printf("Before Swap:\nx = %d\ny = %d\n", x, y);
    Swap(&x, &y);
    printf("After Swap:\nx = %d\ny = %d\n", x, y);
}

void Swap(int* a, int* b)
{
    int temp = *a;
    *a = *b;
    *b = temp;
}