#include <stdio.h>

int FlipNum(int num);

void main()
{
    printf("%d\n", FlipNum(12340));
    printf("%d\n", FlipNum(456));
    printf("%d\n", FlipNum(4321));
    printf("%d\n", FlipNum(-4321));
}

int FlipNum(int num)
{
    int result = 0, sign = num;
    while(num != 0)
    {
        result = result * 10 + num % 10;
        num = num / 10;
    }
    return result;
}