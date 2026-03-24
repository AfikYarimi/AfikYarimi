#ifndef VECTOR_H
#define VECTOR_H

#include <stdlib.h>
#define GROWTH_FACTOR 2

typedef struct
{
    int* data;
    size_t capacity;
    size_t size;
    
}vector_t;


int ConstructVector(vector_t *vector, size_t new_capacity);
/* Construct Vector - Allocate memory to new capacity int elements and initialize members of vector struct 
   Return 0 - SUCCESS, Non-negative - FAILURE */
   
int PushBack(vector_t *vector, int *new_data, size_t size_new);
/* Insert data to the end of the vector
   Return 0 - SUCCESS, Non-negative - FAILURE */

int Set(vector_t *vector, size_t index, int value);
/* Sets the element i with value
   Return 0 - SUCCESS, Non-negative - FAILURE */

int Delete(vector_t *vector, size_t index);
/* Deletes the element at specific index
   Return 0 - SUCCESS, Non-negative - FAILURE */

int Get(vector_t *vector, size_t index);
/* Get the value of the element with index i 
   Return the value of the element on Success, Abort on Failure*/

int Resize(vector_t* vector, size_t new_capacity);
/* Resize the vector to the new capacity
   Return 0 - SUCCESS, Non-negative - FAILURE */

int Insert(vector_t *vector, int *new_data, size_t index, size_t size_new);
/* Insert data to index of the vector
   Return 0 - SUCCESS, Non-negative - FAILURE */

#endif

/* Advanced implementation
Insert(vector_t *vector, int *new_data, size_t index, size_t size_new);
   Insert data to index of the vector
   Return 0 - SUCCESS, Non-negative - FAILURE */