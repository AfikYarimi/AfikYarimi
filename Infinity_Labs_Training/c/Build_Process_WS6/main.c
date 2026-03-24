#include "g.h"
#include "stdio.h"

int g_s = 3;

int main()
{
    printf("%d\n", g_s);
    Foo();
    printf("%d\n", g_s);
    return 0;
}