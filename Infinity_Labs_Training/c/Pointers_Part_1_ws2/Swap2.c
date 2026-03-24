#include <stddef.h>
#include <stdio.h>

void Swap(size_t* a, size_t* b);
void SwapPointers(size_t** a, size_t** b);

void main()
{
    size_t x = 1, y = 3, i = 5, j = 7;
    size_t* p_i = &i;
    size_t* p_j = &j;
    int a = 4, b = 8;
    
    printf("Before Swap:\nx = %zu, y = %zu, i = %zu, j = %zu, &i = %p, &j = %p, a = %i, b = %i\n", x, y, *p_i, *p_j, p_i, p_j, a, b);
    Swap(&x, &y);
    SwapPointers(&p_i, &p_j);
    Swap(&a, &b);
    printf("After Swap:\nx = %zu, y = %zu, i = %zu, j = %zu, &i = %p, &j = %p, a = %i, b = %i\n", x, y, *p_i, *p_j, p_i, p_j, a, b);
}

void Swap(size_t* a, size_t* b)
{
    size_t tmp = *a;
    *a = *b;
    *b = tmp;
}

void SwapPointers(size_t** a, size_t** b)
{
    Swap((size_t*)a, (size_t*)b);
}