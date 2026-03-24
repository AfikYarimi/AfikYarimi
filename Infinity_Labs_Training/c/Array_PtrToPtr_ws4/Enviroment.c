#include <stdio.h>
#include <string.h>
#include <assert.h>
#include <stdlib.h>


size_t CountStringsNum(char** list);
void CopyStrings(char **dest, char **src);
void PrintStrings(char ** strings);
void StringsToLower(char** strings);
void StrToLow(char* str);
void FreeMemory(char **list);
char CharToLow(char ch);

void main(int argc, char *argv[], char *envp[])
{
    size_t envp_size = CountStringsNum(envp) + 1;
    char** new_envp = (char **) malloc(envp_size * sizeof(char *));
    new_envp[envp_size] = NULL;
    assert(new_envp != NULL);
    CopyStrings(new_envp, envp);
    StringsToLower(new_envp);
    PrintStrings(new_envp);
    FreeMemory(new_envp);
    free(new_envp);
    new_envp = NULL;
}

char CharToLow(char ch)
{
    if(ch >= 'A' && ch <= 'Z')
    {
        ch = ch + ('a'-'A');
    }
    return ch;
}
void StrToLow(char* str)
{
    while(*str != '\0')
    {
        *str = CharToLow(*str);
        str++;
    }
}

void StringsToLower(char** strings)
{
    while(*strings != NULL)
    {
        StrToLow(*strings);
        strings++;
    }
}

void PrintStrings(char ** strings)
{
    while(*strings != NULL)
    {
        printf("%s\n", *strings);
        strings++;
    }
}

void CopyStrings(char **dest, char **src)
{
    while(*src != NULL)
    {
        *dest = (char *) malloc((strlen(*src) + 1) * sizeof(char));
        assert(*dest != NULL);
        strcpy(*dest, *src);
        src++;
        dest++;
    }
}

size_t CountStringsNum(char** list)
{
    size_t list_size = 0;
    while(*list != NULL)
    {
        list_size++;
        list++;
    }
    return list_size;
}

void FreeMemory(char **list)
{
    while(*list != NULL)
    {
        free(*list);
        list++;
    }
}