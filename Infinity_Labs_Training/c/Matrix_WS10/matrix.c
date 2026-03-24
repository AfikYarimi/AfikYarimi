#include <stdlib.h>
#include <stdio.h>
#include <math.h>
#include "matrix.h"

enum
{
    FAILURE = 0,
    SUCCESS = 1
};

matrix* CreateMat(size_t rows,size_t cols)
{
    size_t i = 0;
    matrix *mat = (matrix*) malloc(sizeof(matrix));
    if(mat == NULL)
    {
        printf("ERROR: Didn't succeed to allocate memory.");
        exit(0);
    }
    mat->rows = rows;
    mat->cols = cols;
    mat->data = (float**) malloc(rows * sizeof(float *));
    if(mat->data == NULL)
    {
        printf("ERROR: Didn't succeed to allocate memory.");
        exit(0);
    }
    while (i < rows)
    {
        mat->data[i] = (float*) malloc(cols * sizeof(float));
        if(mat->data[i] == NULL)
        {
            printf("ERROR: Didn't succeed to allocate memory.");
            exit(0);
        }
        i++;
    }
    return mat;
}

int DestroyMat(matrix* mat)
{
    size_t i;
    for(i = 0; i < mat->rows; i++)
    {
        free(mat->data[i]);
    }
    free(mat->data);
    return SUCCESS;
}

int DimensionCheck(const matrix mat1, const matrix mat2)
{
    return (mat1.rows == mat2.rows && mat1.cols == mat2.cols);
}

matrix* Add(const matrix *mat1, const matrix *mat2)
{
    size_t i, j;
    matrix *result;
    if(!DimensionCheck(*mat1, *mat2))
    {
        printf("ERROR: Dimensions of matrix inputs are not compatible.\n");
        exit(0);
    }
    result = CreateMat(mat1->rows, mat1->cols);
    for(i = 0; i < result->rows; i++)
    {
        for(j = 0; j < result->cols; j++)
        {
            result->data[i][j] = mat1->data[i][j] + mat2->data[i][j];
        }
    }
    return result;
}

matrix* Multiply(const matrix *mat1, const matrix *mat2)
{
    size_t i, j, k;
    matrix *result;
    if(mat1->cols != mat2->rows)
    {
        printf("ERROR: Dimensions of matrix inputs are not compatible.\n");
        exit(0);
    }
    result = CreateMat(mat1->rows, mat2->cols);
    for(i = 0; i < mat1->rows; i++)
    {
        for(j = 0; j < mat2->cols; j++)
        {
            for(k = 0; k < mat1->cols; k++)
            {
                result->data[i][j] += mat1->data[i][k] * mat2->data[k][j];
            }
        }
    }
    return result;
}

matrix* MultiplyScalar(matrix* mat, float scalar)
{
    size_t i, j;
    matrix *result = CreateMat(mat->rows, mat->cols);
    for(i = 0; i < mat->rows; i++)
    {
        for(j = 0; j < mat->cols; j++)
        {
            result->data[i][j] = scalar * mat->data[i][j];
        }
    }
    return result;
}

int Compare(const matrix *mat1, const matrix *mat2)
{
    size_t i, j;
    matrix *result;
    if(!DimensionCheck(*mat1, *mat2))
    {
        return FAILURE;
    }
    result = CreateMat(mat1->rows, mat1->cols);
    for(i = 0; i < result->rows; i++)
    {
        for(j = 0; j < result->cols; j++)
        {
            if(mat1->data[i][j] != mat2->data[i][j])
            {
                return FAILURE;
            }
        }
    }
    return SUCCESS;
}

matrix* Transpose(matrix *mat)
{
    size_t i, j;
    matrix *result;
    result = CreateMat(mat->cols, mat->rows);
    for(i = 0; i < mat->rows; i++)
    {
        for(j = 0; j < mat->cols; j++)
        {
            result->data[j][i] = mat->data[i][j];
        }
    }
    return result;
}

float Trace(matrix *mat)
{
    size_t i;
    float result = 0;
    if(mat->cols != mat->rows)
    {
        printf("ERROR: Dimensions of matrix inputs are not compatible.\n");
        exit(0);
    }
    for(i = 0; i < mat->rows; i++)
    {
        result += mat->data[i][i];
    }
    return result;
}

matrix* SubMatrix(matrix *mat, size_t i,size_t j)
{
    matrix *result;
    size_t n, m;
    result = CreateMat((mat->cols - 1), (mat->rows - 1));
    for(n = 0; n < mat->rows - 1; n++)
    {
        for(m = 0; m < mat->cols - 1; m++)
        {
            if(n >= i && m >= j)
            {
                result->data[n][m] = mat->data[n+1][m+1];
            }
            else if(n >= i || m >= j)
            {
                if(n >= i)
                {
                    result->data[n][m] = mat->data[n+1][m];
                }
                else
                {
                    result->data[n][m] = mat->data[n][m+1];
                }
            }
            else
            {
                result->data[n][m] = mat->data[n][m];
            }
        }
    }
    return result;
}

float Determinant(matrix *mat)
{
    size_t i;
    float result = 0;
    int sign = 0;
    if(mat->rows != mat->cols)
    {
        printf("ERROR: Dimensions of matrix inputs are not compatible.\n");
        exit(0);
    }
    if(mat->rows == 2)
    {
        return (mat->data[0][0] * mat->data[1][1] - mat->data[0][1] * mat->data[1][0]);
    }
    for(i = 0; i < mat->cols; i++)
    {
        sign = (i % 2) == 0 ? 1 : -1;  
        result += sign * mat->data[0][i] * Determinant(SubMatrix(mat, 0, i));
    }
    return result;
}

matrix* CofactorMat(matrix *mat)
{
    size_t i, j;
    int sign = 0;
    matrix *result = CreateMat(mat->rows, mat->cols);
    matrix* sub_mat;
    for(i = 0; i < mat->rows; i++)
    {
        for(j = 0; j < mat->cols; j++)
        {
            sign = ((j + i) % 2) == 0 ? 1 : -1;
            sub_mat = SubMatrix(mat, i, j);
            result->data[i][j] = sign * Determinant(sub_mat);
            DestroyMat(sub_mat);
        }
    }
    return result;
}

matrix* Invert(matrix *mat)
{
    size_t i;
    matrix *cofactor_mat;
    matrix *adjoint;
    matrix *invert_mat;
    if(mat->cols != mat->rows)
    {
        printf("ERROR: Dimensions of matrix inputs are not compatible.\n");
        exit(0);
    }
    cofactor_mat = CofactorMat(mat);
    adjoint = Transpose(cofactor_mat);
    invert_mat = MultiplyScalar(adjoint, 1 / Determinant(mat));
    DestroyMat(cofactor_mat);
    DestroyMat(adjoint);
    return invert_mat;
}

float FrobeniusNorm(matrix *mat)
{
    size_t i, j;
    float result = 0;
    for(i = 0; i < mat->rows; i++)
    {
        for(j = 0; j < mat->cols; j++)
        {
            result += pow(mat->data[i][j], 2);
        }
    }
    return sqrt(result);
}

void InitializeMat(matrix mat, float factor)
{
    size_t i, j;
    for(i = 0; i < mat.rows; i++)
    {
        for(j = 0; j < mat.cols; j++)
        {
            // mat.data[i][j] = (i * mat.cols + j + factor);
            mat.data[i][j] = (i + 1) * (j + 1) + (i == j);
        }
    }
}

void PrintMat(matrix mat)
{
    size_t i, j;
    printf("\n");
    for(i = 0; i < mat.rows; i++)
    {
        for(j = 0; j < mat.cols; j++)
        {
            printf(" %.4f",mat.data[i][j]);
        }
        printf("\n");
    }
}

void main()
{
    matrix *mat1 = CreateMat(4, 4);
    matrix *mat2 = CreateMat(3, 3);
    matrix *mat3;
    InitializeMat(*mat1, 1);
    InitializeMat(*mat2, 1);
    // mat3 = Add(mat1, mat2);
    // PrintMat(*mat3);
    // mat3 = MultiplyScalar(mat3, 2);
    // PrintMat(*mat3);
    // mat3 = Multiply(mat1, mat2);
    // PrintMat(*mat3);
    // PrintMat(*mat1);
    // PrintMat(*mat2);
    // printf("%d\n", Compare(mat1, mat2));
    // printf("%d\n",DestroyMat(mat1));
    // PrintMat(*mat1);
    // mat3 = Transpose(mat1);
    // PrintMat(*mat3);
    // PrintMat(*mat2);
    // printf("%.1f\n", Trace(mat2));
    // PrintMat(*mat1);
    // mat3 = SubMatrix(mat1, 1, 1);
    // PrintMat(*mat3);
    PrintMat(*mat1);
    // printf("%.2f\n", Determinant(mat1));
    // printf("%.2f\n", FrobeniusNorm(mat1));
    mat3 = Invert(mat1);
    PrintMat(*mat3);
    DestroyMat(mat1);
    DestroyMat(mat2);
    DestroyMat(mat3);
}