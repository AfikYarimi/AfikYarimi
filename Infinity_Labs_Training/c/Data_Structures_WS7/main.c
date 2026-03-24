#include <stdlib.h>
#include "vector.h"

void PrintElements(vector_t *vector)
{
    size_t i;
    printf("\nDynamic Vector\n{");
    for(i = 0; i < vector->size; i++)
    {
        printf(" %d ", vector->data[i]);
    }
    printf("}");
}

void PrintVectorMembers(vector_t *vector)
{
    printf("\nVector Size = %zu, Vector Capacity = %zu\n", vector->size, vector->capacity);
}

void PrintVector(vector_t *vector)
{
    PrintElements(vector);
    PrintVectorMembers(vector);
}

int main()
{
    size_t i = 0;
    int x = 4;
    vector_t my_vec;
    int arr[4] = {0, 1, 2, 3};
    ConstructVector(&my_vec, 5);
    PushBack(&my_vec, arr, 4);
    Set(&my_vec, 1, 7);
    PrintVector(&my_vec);
    Delete(&my_vec, 2);
    PrintVector(&my_vec);
    Insert(&my_vec, arr, 1, 4);
    PrintVector(&my_vec);
    Insert(&my_vec, arr, 5, 4);
    PrintVector(&my_vec);
    for(i = 0; i < 6; i++)
    {
        Delete(&my_vec, my_vec.size - 1);
    }
    PrintVector(&my_vec);
    return 0;
}