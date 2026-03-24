#include <stdio.h>

void main()
{
    const char* str1 = NULL; /* str1 pointer to char const (value const, pointer modifiable) */
    char const* str2; /* str2 pointer to char const (value const, pointer modifiable) */
    char* const str3 = NULL; /* str3 const pointer to char (value modifiable, pointer const) */
    char* str4 = NULL; /* pointer to char (nothing const) */
    char* const str5; /* str5 const pointer to char (value modifiable, pointer const) */

    str1 = str2; /* COMPILE - assignment is from readable pointer to modifiable pointer */
    str2 = str3; /* COMPILE - assignment is from readable pointer to modifiable pointer */
    str4 = str3; /* COMPILE - assignment is from readble pointer to modifiable pointer */
    str3 = str4; /* NOT COMPILE - assignment is from readble pointer to const pointer */
    str2 = str4; /* COMPILE - assignment is from readble pointer to modifiable pointer */
    str4 = str2; /* COMPILE - assignment is from readble pointer to modifiable pointer*/
    str5 = str4; /* NOT COMPILE - assignment is from readble pointer to const pointer */
}