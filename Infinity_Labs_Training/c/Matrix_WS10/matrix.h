
#ifndef MATRIX_H
#define MATRIX_H

#include <stdlib.h>

typedef struct matrix
{
    float** data;
    size_t rows;
    size_t cols;
}matrix;

matrix* CreateMat(size_t rows,size_t cols);

int DestroyMat(matrix* mat);

matrix* Add(const matrix *mat1, const matrix *mat2);
/* Return: 1 - SUCCESS, 0 - FAILURE */

matrix* Multiply(const matrix *mat1, const matrix *mat2);
/* Return: 1 - SUCCESS, 0 - FAILURE */

matrix* MultiplyScalar(matrix* mat, float scalar);
/* Return: 1 - SUCCESS, 0 - FAILURE */

int Compare(const matrix *mat1, const matrix *mat2);
/* Return: 1 - SUCCESS, 0 - FAILURE */

matrix* Transpose(matrix *mat);


float Trace(matrix *mat);


matrix* SubMatrix(matrix *mat, size_t i,size_t j);
/* Delete row i and col j from arr */

matrix* Invert(matrix *mat);


float Determinant(matrix *mat);


float FrobeniusNorm(matrix *mat);



#endif