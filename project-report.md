# MUSIC PLAYLIST ENGINE
## Data Structures and Algorithms Project Report

**Project:** Music Playlist Engine  
**Programming Language:** Python  
**Data Structures:** Singly Linked List, Doubly Linked List, Circular Singly Linked List

---

## 1. Introduction

The Music Playlist Engine is a Python project developed to understand and apply linked-list data structures.

A music playlist contains a collection of songs that users may want to add, remove, search, and navigate through. In this project, I implemented three different types of linked lists to manage song information.

The three implementations are a singly linked list, a doubly linked list, and a circular singly linked list. Although they manage the same type of information, they have different ways of connecting their nodes.

The main purpose of this project is to understand how linked lists work and compare their operations and behavior.

## 2. Project Objectives

The main objectives of this project are:

- To understand the structure and behavior of linked lists.
- To implement three different types of linked lists using Python.
- To practice insertion, deletion, searching, and traversal.
- To implement playlist navigation.
- To calculate the total duration of songs.
- To understand how linked lists can be reversed.
- To compare the performance and memory requirements of the three implementations.

## 3. System Design and Implementation

The project is divided into separate Python files to keep the code organized and make each part easier to understand and maintain.

### 3.1 Song Class

The Song class stores information about each song. Every song contains:

- Song ID
- Title
- Artist
- Album
- Duration

The duration is validated to ensure that it is a positive integer. Boolean values and invalid duration values are also rejected.

### 3.2 Node Class

The Node class stores a song and connects it to another node.

It contains:

- `data`: Stores the song object.
- `next`: Points to the next node.
- `prev`: Points to the previous node when needed by a doubly linked list.

### 3.3 Singly Linked Playlist

In the singly linked playlist, each node points to the next node.

The playlist contains three main references: `head`, `tail`, and `current`.

The head points to the first song, the tail points to the last song, and the current pointer identifies the selected song.

This implementation supports adding, inserting, removing, searching, displaying, reversing, and navigating forward through songs.

**Structure:**

```text
HEAD
 |
 v
[A] -> [B] -> [C] -> NULL
                   ^
                  TAIL
```

The last node points to `None`, indicating the end of the playlist.

### 3.4 Doubly Linked Playlist

The doubly linked playlist has two links in each node: `next` and `prev`.

The next pointer connects to the following song, while the previous pointer connects to the preceding song.

One advantage of this implementation is that it supports navigation in both directions. For this reason, it is suitable when users need both next and previous song functionality.

**Structure:**

```text
NULL <- [A] <-> [B] <-> [C] -> NULL
         ^                 ^
        HEAD              TAIL
```

The first node has no previous node, and the last node has no next node.

### 3.5 Circular Singly Linked Playlist

In the circular singly linked playlist, the last node points back to the first node instead of pointing to `None`.

This allows continuous forward navigation. When the current song reaches the last node and the user moves to the next song, the playlist returns to the first song.

An important condition maintained by this implementation is:

`tail.next == head`

**Structure:**

```text
       +-------------------+
       |                   |
       v                   |
HEAD -> [A] -> [B] -> [C] --+
                      ^
                     TAIL
```

This connection must remain valid after insertion, deletion, and reversal.

## 4. Main Operations

The three playlist implementations support the following operations:

| Operation | Description |
|---|---|
| Add song | Adds a new song to the playlist. |
| Insert song | Inserts a song at a given position. |
| Remove song | Removes a song using its ID. |
| Search song | Finds songs using their titles. |
| Current song | Returns the currently selected song. |
| Next song | Moves to the next song. |
| Previous song | Moves backward in the doubly linked playlist. |
| Display playlist | Displays all songs. |
| Total duration | Calculates the total duration of the playlist. |
| Reverse playlist | Changes the order of the songs. |

The project also prevents duplicate song IDs within the same playlist. Different songs can still have the same title as long as their IDs are different.

## 5. Time Complexity Analysis

Time complexity describes how the running time of an operation changes as the number of songs increases.

Let **n** represent the number of songs in the playlist.

| Operation | Singly | Doubly | Circular Singly |
|---|---|---|---|
| Add song | O(n) | O(n) | O(n) |
| Insert song | O(n) | O(n) | O(n) |
| Remove song | O(n) | O(n) | O(n) |
| Search song | O(n) | O(n) | O(n) |
| Current song | O(1) | O(1) | O(1) |
| Next song | O(1) | O(1) | O(1) |
| Previous song | Not supported | O(1) | Not supported |
| Display playlist | O(n) | O(n) | O(n) |
| Total duration | O(n) | O(n) | O(n) |
| Reverse playlist | O(n) | O(n) | O(n) |

The add operation takes O(n) in these implementations because the program checks existing song IDs before inserting a new song.

Insertion and removal may also require traversing the playlist to reach the required position or find a song ID.

The current song operation takes O(1) because the current pointer directly accesses the selected node.

Searching takes O(n) because the program may need to visit every node to find matching titles.

Reversing takes O(n) because the program visits and changes the links of the nodes.

## 6. Space Complexity Analysis

Space complexity describes the additional memory required by an operation as the number of songs increases.

| Operation | Auxiliary Space |
|---|---|
| Add song | O(1) |
| Insert song | O(1) |
| Remove song | O(1) |
| Search song | O(k), where k is the number of matches |
| Current song | O(1) |
| Next song | O(1) |
| Previous song | O(1) in doubly linked list |
| Display playlist | O(1) |
| Total duration | O(1) |
| Reverse playlist | O(1) |

Each node in a singly linked list and circular singly linked list stores one next pointer. A doubly linked list stores both next and previous pointers, requiring additional memory for one extra reference per node.

Therefore, all three implementations require O(n) total storage for the playlist, but the doubly linked list has greater memory overhead because of its additional pointer.

## 7. Testing and Results

The project was tested using sample songs with different IDs, titles, artists, albums, and durations.

The main demonstration used three songs with durations of 180, 240, and 200 seconds.

The initial total duration was:

**180 + 240 + 200 = 620 seconds.**

After removing the second song, the remaining duration was:

**180 + 200 = 380 seconds.**

### 7.1 Automated Test Results

The automated test suite was executed successfully. All tests completed without failure.

The following areas were tested:

- Basic playlist operations for all three implementations.
- Insertion and removal.
- Current song selection after deletion.
- Playlist reversal.
- Duplicate song ID handling.
- Invalid song durations.
- Empty playlist behavior.
- Forward and backward navigation boundaries.
- Doubly linked list pointer consistency.
- Circular linked list pointer consistency.

The tests confirmed that the circular playlist maintains its connection between the tail and head, and that the doubly linked playlist maintains correct previous and next connections.

**Final test result: ALL PLAYLIST TESTS COMPLETED SUCCESSFULLY.**

### 7.2 Main Demonstration

The complete demonstration was also executed through `main.py`, which runs all three playlist implementations.

The demonstration showed that songs could be added, searched, removed, displayed, and reversed successfully. It also demonstrated navigation and total duration calculation.

## 8. Comparison of the Three Implementations

The three linked-list structures have different advantages.

**Singly Linked List:** This structure is simple and uses less pointer memory per node. However, it only supports forward navigation.

**Doubly Linked List:** This structure supports both forward and backward navigation. Its disadvantage is that each node requires an additional previous pointer.

**Circular Singly Linked List:** This structure supports continuous forward navigation because the last node connects back to the first node. It is useful when a playlist should repeat automatically.

Among the three implementations, I would recommend the doubly linked list for a playlist that requires both forward and backward navigation. However, the best choice depends on the requirements of the application.

## 9. Conclusion

This project helped me understand how different linked-list structures work in practice.

I learned that a singly linked list is useful for simple forward navigation, a doubly linked list supports movement in both directions, and a circular singly linked list allows continuous navigation.

I also gained practical experience working with nodes, pointers, insertion, deletion, searching, traversal, and reversal.

Through implementing and testing the three structures, I was able to understand their differences in terms of functionality, time complexity, and memory usage.

Overall, this project gave me a better understanding of linked lists and how they can be used to solve practical programming problems.