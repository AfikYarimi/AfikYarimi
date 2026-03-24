#include <stdio.h>

int Fibonacci(int element_index)
{
    if(element_index == 0)
    {
        return 0;
    }
    else if(element_index == 1)
    {
        return 1;
    }
    return Fibonacci(element_index - 1) + Fibonacci(element_index - 2);
}

void main()
{
    int i = 5;
    printf("Fibonachi element No.%d is: %d\n", i , Fibonacci(i));
    i = 6;
    printf("Fibonachi element No.%d is: %d\n", i , Fibonacci(i));
    i = 7;
    printf("Fibonachi element No.%d is: %d\n", i , Fibonacci(i));
    i = 0;
    printf("Fibonachi element No.%d is: %d\n", i , Fibonacci(i));
    i = 1;
    printf("Fibonachi element No.%d is: %d\n", i , Fibonacci(i));
}