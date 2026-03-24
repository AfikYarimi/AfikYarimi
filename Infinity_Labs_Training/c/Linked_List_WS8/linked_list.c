#include <stdlib.h>
#include <stdio.h>
#include "linked_list.h"


enum
{
    FAILURE = 0,
    SUCCESS = 1
};

Node* InitHead()
{
    Node *tmp = malloc(sizeof(Node));
    if(tmp == NULL)
    {
        printf("ERROR: unable to allocate memory\n");
        return NULL;
    }
    tmp->data = 0;
    tmp->next = tmp;
    return tmp;
}

int Insert(Node *head, int data, int inx)
{
    Node *tmp_node = InitHead();
    Node *cur_node = head;
    if(tmp_node == NULL)
    {
        printf("ERROR: unable to allocate memory\n");
        return FAILURE;
    }
    int count = 0;
    while((cur_node->next) != head && (count < inx))
    {
        count++;
        cur_node = cur_node->next;
    }
    if(count != inx)
    {
        printf("ERROR: index out of boundries.\n");
        return FAILURE;
    }
    tmp_node->data = data;
    tmp_node->next = cur_node->next;
    cur_node->next = tmp_node;
    return SUCCESS;
}

int Delete(Node *head, int inx)
{
    Node *cur_node = head;
    Node *delete_node;
    int count = 0;
    while((cur_node->next != head) && (count < inx))
    {
        count++;
        cur_node = cur_node->next;
    }
    if(count != inx || cur_node->next == head)
    {
        printf("ERROR: index out of boundries.\n");
        return FAILURE;
    }
    delete_node = cur_node->next;
    cur_node->next = delete_node->next;
    free(delete_node);
    return SUCCESS;
}

int Search(Node *head, int data)
{
    Node *cur_node = head->next;
    int count = 0;
    while(cur_node->next != head)
    {
        if(cur_node->data == data)
        {
            return count;
        }
        count++;
        cur_node = cur_node->next;
    }
    if(cur_node->data == data)
    {
        return count;
    }
    return -1;
}

int Length(Node *head)
{
    int size = 0;
    Node *cur_node = head;
    while(cur_node->next != head)
    {
        size++;
        cur_node = cur_node->next;
    }
    return size;
}

int DeleteAll(Node *head)
{
    int success_flag = SUCCESS;
    while(head->next != head)
    {
        success_flag = Delete(head, 0);
        if(success_flag == 0)
        {
            return FAILURE;
        }
    }
    return success_flag;
}

void PrintLinkedList(Node *head)
{
    Node *cur_node = head->next;
    printf("\n");
    while(cur_node->next != head)
    {
        printf(" %d", cur_node->data);
        cur_node = cur_node->next;
    }
    if(cur_node->next != cur_node)
    {
        printf(" %d", cur_node->data);
    }
    printf("\nThe length of the linked list is: %d\n", Length(head));
}

void main()
{
    int i = 0, size = 6, search_check = 0;
    Node *head = InitHead();
    for(i = 0; i < size; i++)
    {
        if(!Insert(head, i+3, i))
        {
            printf("Insertion Failed!");
        }
    }
    PrintLinkedList(head);
    search_check = Search(head, 3);
    printf("Search Check '3' - Expected value: 0, value = %d\n", search_check);
    search_check = Search(head, 5);
    printf("Search Check '5' - Expected value: 2, value = %d\n", search_check);
    search_check = Search(head, 8);
    printf("Search Check '8'- Expected value: 5, value = %d\n", search_check);
    search_check = Search(head, 10);
    printf("Search Check '10' - Expected value: -1, value = %d\n", search_check);
    Delete(head, 0);
    printf("Element 0 deleted:");
    PrintLinkedList(head);
    Delete(head, 2);
    printf("Element 2 deleted:");
    PrintLinkedList(head);
    Delete(head, 3);
    printf("Element 3 deleted:");
    PrintLinkedList(head);
    printf("Try to delete element 3: ");
    Delete(head, 3);
    DeleteAll(head);
    printf("After using delete all:\n");
    PrintLinkedList(head);
    printf("Try to delete element 0 from empty linked list: ");
    Delete(head, 0);
}