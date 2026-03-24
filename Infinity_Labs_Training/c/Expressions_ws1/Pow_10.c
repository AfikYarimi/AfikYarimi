#include <stdio.h>

unsigned Pow_10(int n);

void main()
{
    unsigned result = Pow_10(7);
    printf("result = %d\n", result);
    result = Pow_10(4);
    printf("result = %d\n", result);
    result = Pow_10(3);
    printf("result = %d\n", result);
    result = Pow_10(1);
    printf("result = %d\n", result);
}

unsigned Pow_10(int n)
{
    unsigned result = 1, mul = 10, sign = n;
    while(n != 0)
    {
        if(n % 2 != 0)
        {
            result = result * mul;
        }
        mul = mul * mul;
        n = n / 2;
    }
    if(sign < 0)
    {
        return 1 / result;
    }
    return result;
}

