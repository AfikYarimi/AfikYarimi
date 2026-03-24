#include <stdio.h>


unsigned LastSoldier(unsigned size);
unsigned GetNextAlive(int* arr, unsigned cur_index, unsigned size);

void main()
{
    unsigned last_soldier = LastSoldier(100);
    printf("The Lucky Winner Is (1-100):\n%d (:\n", last_soldier + 1);
}

unsigned LastSoldier(unsigned size)
{
    /* Find & return last soldier alive index. */
    int i;
    int arr[size];
    for(i = 0; i < size; i++)
    {
        arr[i] = 0;
    }
    unsigned cur_index = 0, next_alive = size;
    while(cur_index != next_alive)
    {
        next_alive = GetNextAlive(arr, cur_index, size);
        arr[next_alive] = 1;
        cur_index = GetNextAlive(arr, cur_index, size);
    }
    return cur_index;
}

unsigned GetNextAlive(int* arr, unsigned cur_index, unsigned size)
{
    /* Find & return next alive person in the arr */
    int count = 1;
    while(count != size)
    {
        if(arr[(cur_index + count) % size] == 0)
        {
            return (cur_index + count) % size;
        }
        count++;
    }
    return cur_index;
}

