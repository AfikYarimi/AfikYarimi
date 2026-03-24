void main()
{
    char* p = "lalala"; /* Possible - p is char pointer to string literal */
    char arr[10] = "lalala"; /* Possible - arr is a pointer to array of 10 char elements */
    ++p; /* Possible - increase p pointer by 1 byte (char size) */
    /* arr++; */ /* */
    /* *p = 's'; */ /* Not Possible - because the value of p is stored in section of data segment which is ROM */
    /* p[0] = 's'; */ /* The same as above, in C ptr[1] = *(ptr + 1) */
    arr[1] = 's'; /* Possible - because arr is stored on stack which is modifiable */
    *(arr + 1) = 's'; /* The same in C arr[1] = *(arr+1) */
    1[arr] = 's'; /* The same because 1[arr] = arr[1] = *(arr+1) */
}