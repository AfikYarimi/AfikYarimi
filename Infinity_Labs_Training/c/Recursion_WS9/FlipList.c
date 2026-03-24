#include <stdio.h>

typedef struct Node
{
    struct Node *next; /* Pointer to the next node */ 
    int data;          /* Data part of the node */
} Node;

Node* FlipList(Node* node)
{
    Node* next_node;
    if(node->next == NULL || node == NULL)
    {
        return node;
    }
    next_node = FlipList(node->next);
    node->next->next = node;
    node->next = NULL;
    return next_node;
}

void PrintSLL(Node* node)
{
    while(node != NULL)
    {
        printf(" %d", node->data);
        node = node->next;
    }
}

void main()
{
    Node first, second, third, fourth;
    Node *tmp;
    first.data = 3;
    second.data = 4;
    third.data = 5;
    fourth.data = 6;
    first.next = &second;
    second.next = &third;
    third.next = &fourth;
    fourth.next = NULL;
    PrintSLL(&first);
    printf("\n");
    tmp = FlipList(&first);
    PrintSLL(tmp);
    printf("\n");
}