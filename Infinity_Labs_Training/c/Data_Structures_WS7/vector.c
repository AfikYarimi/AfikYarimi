#include <stdlib.h>
#include <stdio.h>
#include "vector.h"

enum
{
    SUCCESS = 0,
    FAILURE = 1
};

int ConstructVector(vector_t *vector, size_t new_capacity)
{
    int* tmp_ptr = (int*) calloc(new_capacity, sizeof(int));
    if(tmp_ptr == NULL)
    {
        printf("ERROR: Allocation failed.\n");
        return FAILURE;
    }
    vector->size = 0;
    vector->capacity = new_capacity;
    vector->data = tmp_ptr;
    return SUCCESS;
}

int Get(vector_t *vector, size_t index)
{
    if(index >= vector->size)
    {
        printf("ERROR: Index out of boundries.\n");
        exit(0);
    }
    return vector->data[index];
}

int PushBack(vector_t *vector, int *new_data, size_t size_new)
{
    size_t i = 0;
    while(vector->size + size_new > vector->capacity)
    {
        Resize(vector, vector->capacity * GROWTH_FACTOR);
    }
    while(i < size_new)
    {
        vector->data[vector->size] = new_data[i];
        vector->size++;
        i++;
    }
    return SUCCESS;
}

int Set(vector_t *vector, size_t index, int value)
{
    if(index >= vector->size)
    {
        printf("ERROR: Index out of boundries.\n");
        return FAILURE;
    }
    vector->data[index] = value;
    return SUCCESS;
}

int Resize(vector_t* vector, size_t new_capacity)
{
    int* tmp_ptr = (int *)realloc(vector->data, new_capacity * sizeof(int));
    if (tmp_ptr == NULL)
    {
        printf("ERROR: Resize allocation failed.\n");
        return FAILURE;
    }
    vector->capacity = new_capacity;
    vector->data = tmp_ptr;
    return SUCCESS;
}

void PushLeft(int* arr, size_t start_index, size_t size)
{
    size_t i = start_index;
    while(i < size)
    {
        arr[i-1] = arr[i];
        i++;
    }
    arr[i-1] = 0;
}

int Delete(vector_t *vector, size_t index)
{
    size_t i = index;
    if(index >= vector->size)
    {
        printf("ERROR: Index out of boundries.\n");
        return FAILURE;
    }
    PushLeft(vector->data, index+1, vector->size);
    (vector->size)--;
    if((vector->size) * 4 <= vector->capacity)
    {
        Resize(vector, (vector->capacity) / GROWTH_FACTOR);
    }
}

void PushRight(vector_t *vector, size_t num_elements, size_t last_index)
{

    size_t i = last_index, j = 0;
    while(j < num_elements)
    {
        vector->data[i+1] = vector->data[i];
        i--;
        j++;
    }
}

int Insert(vector_t *vector, int *new_data, size_t index, size_t size_new)
{
    size_t j = 0;
    size_t num_elements = vector->size - index, last_index = vector->size - 1;
    if(vector->capacity == 0)
    {
        vector->capacity++;
    }
    while(vector->size + size_new > vector->capacity)
    {
        Resize(vector, vector->capacity * GROWTH_FACTOR);
    }
    vector->size = vector->size + size_new;
    while(j < size_new)
    {
        PushRight(vector, num_elements, last_index);
        last_index++;
        j++;
    }
    j = 0;
    while(j < size_new)
    {
        vector->data[index + j] = new_data[j];
        j++;
    }
}
