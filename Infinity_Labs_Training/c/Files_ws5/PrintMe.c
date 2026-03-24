#include <stdio.h>

void Print(int num);

typedef struct
{
    int value;
    void (*print)(int);
} print_me;

void main()
{
    unsigned i, size = 10;
    print_me arr[10];
    for(i = 0; i < size; i++)
    {
        arr[i].value = i+1;
        arr[i].print = &Print;
    }
    for(i = 0; i < size; i++)
    { 
        arr[i].print(arr[i].value);
    }
}

void Print(int num)
{
    printf("%d\n", num);
}