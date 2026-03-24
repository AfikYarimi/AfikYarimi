#include "SecondFile.h"

int i_am_duplicate = 1;
extern int b;


void main()
{
    int x = 4, y = 5;
    add(x, y);
    sub(x, y);
}