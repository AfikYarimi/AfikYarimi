#ifndef LINKED_LIST_H
#define LINKED_LIST_H

/* DUMMY IS THE HEAD, HEAD IS THE DUMMY */

typedef struct Node
{
    struct Node *next; /* Pointer to the next node */ 
    int data;          /* Data part of the node */
} Node;


Node* InitHead(); 
/* create head to an empty linked list */

int Insert(Node *head, int data, int inx);
/* Insert node at specific index */

int Delete(Node *head, int inx);
 /* Deletes node at specific index*/

int Search(Node *head, int data);
/* Search for the data in the dist
return : inx or -1 if not found */

int Length(Node *head);
/* return the length of the list*/

int DeleteAll(Node *head);
/* optional - delete all nodes from the list*/

#endif