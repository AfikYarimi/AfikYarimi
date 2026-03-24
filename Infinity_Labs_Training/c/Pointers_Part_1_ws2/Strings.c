#include <stdio.h>

size_t strlen(const char *s);
int strcmp(const char *s1, const char *s2);

void main()
{
    char* string = "Welcome";
    char arr1[2] = {'a', 'b'};
    char arr2[3] = {'a', 'b', '\0'};
    int result1, result2, result3;
    
    /* printf("string length: %ld\n", strlen(string));
    printf("string length: %ld\n", strlen(arr1));
    printf("string length: %ld\n", strlen(arr2)); */

    result1 = strcmp("abc", "cba"); // s1 < s2
    result2 = strcmp("abc", "abc"); // s1 == s3
    result3 = strcmp("cba", "abc"); // s2 > s1
    printf("Result of comparing '%s' and '%s': %d\n", "apple", "banana", result1);
    printf("Result of comparing '%s' and '%s': %d\n", "apple", "apple", result2);
    printf("Result of comparing '%s' and '%s': %d\n", "banana", "apple", result3);
}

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

int strcmp(const char *s1, const char *s2)
{
    unsigned sum_s1 = 0, sum_s2 = 0;
    while(*s1 != '\0' && *s2 != '\0')
    {
        if(*s1 > *s2)
        {
            return 1;
        }
        else if(*s1 < *s2)
        {
            return -1;
        }
    }
    if(*s1 != '\0' && *s2 == '\0')
    {
        return 1;
    }
    if(*s1 == '\0' && *s2 != '\0')
    {
        return -1;
    }
    return 0;
}