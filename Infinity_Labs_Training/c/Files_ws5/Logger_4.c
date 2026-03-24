/* The program gets 3 arguments:
program name, file name to write to, max chars per input
Example: ./Logger text.txt 50  */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef int (*OperateFunc)(char*, char*);
typedef int (*CompareFunc)(char*, char*);

typedef struct Responsibility_Levels
{
    char* str;
    OperateFunc operate;
    CompareFunc compare;
}respond_level;

enum OperationResults
{
    FILE_OPEN_FAILED = -1,
    FAILURE,
    SUCCESS
};

void DefineLevels(respond_level* levels, char* compare_strings[], OperateFunc* operate_funcs, CompareFunc compare_funcs[], int size);
int Write(char* file_name, char* input_arr);
FILE* CopyFile(FILE* fptr, char* file_name);
int WriteOnTop(char* file_name, char* input_arr);
char* GetInput(unsigned max_char);
int GetRespondLevel(respond_level* levels, char* input_str, unsigned size);
int IsEqualStr(char* level_str, char* input_str);
int CountLines(char* file_name, char* input_str);
int RemoveFile(char* file_name, char* input_str);
int ExitProgram(char* file_name, char* input_str);
void FreeMemory(char* ptr);
void ClearInputBuffer();


void main(int argc, char *argv[])
{
    int i = 0;
    char* file_name = argv[1];
    unsigned max_input_chars = atoi(argv[2]);
    unsigned levels_size = 5;
    respond_level levels[5];
    char* compare_strings[] = {"-exit", "-remove", "-count", "<", ""};
    OperateFunc operate_funcs[] = {ExitProgram, RemoveFile, CountLines, WriteOnTop, Write};
    CompareFunc compare_funcs[] = {IsEqualStr, IsEqualStr, IsEqualStr, IsEqualStr, IsEqualStr};
    DefineLevels(levels, compare_strings, operate_funcs,compare_funcs, levels_size);
    while(1)
    {
        char* input_str = GetInput(max_input_chars);
        int level_number = GetRespondLevel(levels, input_str, levels_size);
        levels[level_number].operate(file_name, input_str);
    }
}

void DefineLevels(respond_level* levels, char* compare_strings[], OperateFunc* operate_funcs, CompareFunc compare_funcs[], int size)
{
    int i;
    for(i = 0; i < size; i++)
    {
        levels[i].str = compare_strings[i];
        levels[i].compare = compare_funcs[i];
        levels[i].operate = operate_funcs[i];
    }
}

int GetRespondLevel(respond_level* levels, char* input_str, unsigned size)
{
    int count = 0;
    while(levels->compare(levels->str, input_str) == 0 && count < (size-1))
    {
        levels++;
        count++;
    }
    return count;
}

int CountLines(char* file_name, char* input_str)
{
    FILE* fptr = fopen(file_name, "r");
    if(fptr == NULL)
    {
        perror("File not opened");
        return FILE_OPEN_FAILED;
    }
    int count = 0, ch;
    fseek(fptr, 0, SEEK_SET);
    ch = fgetc(fptr);
    while (ch != EOF)
    {
        if(ch == '\n')
        {
            count++;
        }
        ch = fgetc(fptr);
    }
    fclose(fptr);
    printf("The number of lines in '%s' is: %d\n", file_name, count);
    return SUCCESS;
}

int RemoveFile(char* file_name, char* input_str)
{
    if(remove(file_name) == 0)
    {
        printf("File '%s' removed successfuly.\n", file_name);
        return SUCCESS;
    }
    else
    {
        perror("Failed - Remove file");
        return FAILURE;
    }
}

int ExitProgram(char* file_name, char* input_str)
{
    exit(0);
    perror("Exit failed.");
    return FAILURE;
}

int Write(char* file_name, char* input_arr)
{
    FILE* fptr = fopen("text.txt", "a");
    if(fptr == NULL)
    {
        perror("File not opened.");
        return FILE_OPEN_FAILED;
    }
    fputs(input_arr, fptr);
    ClearInputBuffer;
    fclose(fptr);
    printf("Write to file - '%s' succeed.\n", file_name);
    return SUCCESS;
}

FILE* CopyFile(FILE* fptr, char* file_name)
{
    int ch;
    FILE* fptr_tmp = fopen(file_name, "w");
    //fseek(fptr, 0, SEEK_SET);
    if(fptr_tmp == NULL)
    {
        perror("Tmp file not opened");
        return NULL;
    }
    ch = fgetc(fptr);
    while(ch != EOF)
    {
        fputc(ch, fptr_tmp);
        ch = fgetc(fptr);
    }
    return fptr_tmp;
}

int WriteOnTop(char* file_name, char* input_arr)
{
    int ch;
    FILE* fptr = fopen(file_name, "r");
    if(fptr == NULL)
    {
        perror("File not opened");
        return FILE_OPEN_FAILED;
    }
    FILE* tmp_data = CopyFile(fptr, "tmp.txt");
    fclose(fptr);
    if(tmp_data == NULL)
    {
        perror("Tmp file not opened");
        return FILE_OPEN_FAILED;
    }
    fptr = fopen(file_name, "w");
    if(fptr == NULL)
    {
        perror("File not opened");
        return FILE_OPEN_FAILED;
    }
    fputs(input_arr, fptr);
    fseek(tmp_data, 0, SEEK_SET);
    fclose(tmp_data);
    tmp_data = fopen("tmp.txt", "r");
    ch = fgetc(tmp_data);
    while(ch != EOF)
    {
        fputc(ch, fptr);
        ch = fgetc(tmp_data);
    }
    fclose(fptr);
    fclose(tmp_data);
    remove("tmp.txt");
    ClearInputBuffer;
    printf("Write on top to file - '%s' succeed.\n", file_name);
    return SUCCESS;
}

char* GetInput(unsigned max_char)
{
    char* arr = calloc(max_char + 2, sizeof(char));
    printf("Please enter your input (max chars - %d):\n", max_char);
    fgets(arr, max_char+2, stdin);
    arr[max_char] = '\n';
    return arr;
}

int IsEqualStr(char* level_str, char* input_str)
{
    if(strncmp(input_str, level_str, strlen(level_str)) == 0)
    {
        return 1;
    }
    return 0;
}

void FreeMemory(char* ptr)
{
    free(ptr);
    ptr = NULL;
}

void ClearInputBuffer()
{
    int c;
    while ((c = getchar()) != '\n' && c != EOF) { }
}