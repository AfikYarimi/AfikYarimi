#include <stdio.h>
#include <string.h>
#include <assert.h>
#include <stdlib.h>

void Swap(void* x, void* y, size_t size);

void main()
{
    int a = 1, b = 5;
    float x = 2.3, y = 7.8;
    printf("Before Swap:\na = %d, b = %d\nx = %.1f, y = %.1f\n", a, b, x, y);
    Swap(&a, &b, sizeof(int));
    Swap(&x, &y, sizeof(float));
    printf("After Swap:\na = %d, b = %d\nx = %.1f, y = %.1f\n", a, b, x, y);
}

void Swap(void* x, void* y, size_t size)
{
    void* temp = malloc(size);
    assert(temp != NULL);
    memcpy(temp, x, size);
    memcpy(x, y, size);
    memcpy(y, temp, size);
    free(temp);
}
