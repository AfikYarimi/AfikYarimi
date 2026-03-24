#include <stdio.h>
#include <string.h>

size_t StrLen(const char *s)
{
    if(*s == '\0')
    {
        return 0;
    }
    return StrLen(s+1) + 1; 
}

int StrCmp(const char *s1, const char *s2)
{
    if(*s1 > *s2)
    {
        return 1;
    }
    else if(*s1 < *s2)
    {
        return -1;
    }
    else if(*s1 == '\0' && *s2 == '\0')
    {
        return 0;
    }
    return StrCmp(s1+1, s2+1);
}

char *StrCpy(char* dest, const char* src)
{
    *dest = *src;
    if(*src == '\0')
    {
        return dest;
    }
    StrCpy(dest + 1, src + 1);
    return dest;
}

char *StrStr(const char *haystack, const char *needle)
{
    if(strncmp(haystack, needle, StrLen(needle)) == 0)
    {
        return haystack;
    }
    else if(StrLen(haystack) < StrLen(needle))
    {
        return NULL;
    }
    return StrStr(haystack + 1, needle);
}

char *StrCat(char *dest, const char *src)
{
    if(*dest == '\0')
    {
        StrCpy(dest, src);
        return dest;
    }
    StrCat(dest + 1, src);
    return dest;
}

void main()
{
    char arr[8];
    char arr_cat[50] = "Hello, ";
    char str[20] = "HiToYou";
    printf("StrLen \"Hello\" - Expected value: 5, value: %zu\n", StrLen("Hello"));
    printf("StrLen \"\" - Expected value: 0, value: %zu\n", StrLen(""));
    printf("StrCpy - s1 = '%s', s2 = '%s', Expected value: -1, Result: %d\n", "abc", "cba", StrCmp("abc", "cba"));
    printf("StrCpy - s1 = '%s', s2 = '%s', Expected value: 1, Result: %d\n", "abc", "cba", StrCmp("cba", "abc"));
    printf("StrCpy - s1 = '%s', s2 = '%s', Expected value: 0, Result: %d\n", "abc", "abc", StrCmp("abc", "abc"));
    printf("StrCpyExpected string: \"Worldy\", String: %s\n", StrCpy(arr, "Worldy"));
    printf("StrLen \"Worldy\" - Expected value: 6, value: %zu\n", StrLen(arr));
    printf("StrCat \"Hello, \" and \"World\": %s\n", StrCat(arr_cat, "World"));
    printf("StrStr - \"HiToYou\" and \"You\": %s\n", StrStr(str, "You"));
    printf("StrStr - \"HiToYou\" and \"\": %s\n", StrStr(str, ""));
    printf("StrStr - \"HiToYou\" and \"To\": %s\n", StrStr(str, "To"));
    printf("StrStr - \"HiToYou\" and \"Johhny\": %s\n", StrStr(str, "Johhny"));
}