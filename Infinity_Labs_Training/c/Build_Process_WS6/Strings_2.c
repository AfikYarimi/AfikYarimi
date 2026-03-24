#include <stdio.h>

size_t strlen(const char *s)
{
    size_t count = 0;
    while(*s != '\0')
    {
        s++;
        count++;
    }
    return count;
}