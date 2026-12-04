# Music Playlist Engine
## Data Structures and Algorithms Mini-Project

### 1. Introduction
This project implements a music playlist management engine using three linked-list structures: singly linked, doubly linked, and circular singly linked lists. It stores song metadata and changes a current-node reference to simulate playlist navigation. It does not play audio or provide a graphical interface.

### 2. Song data model
Each `Song` stores a unique ID, title, artist, album, and duration in seconds. The duration must be a positive integer. Duplicate IDs are rejected within a playlist, while duplicate titles are allowed. Title search ignores letter case.

### 3. Data-structure designs
**Singly linked:** Each node stores a song and a `next` reference. The tail's `next` is `None`.

`head → A → B → C → None`

**Doubly linked:** Each node stores a song, `next`, and `previous`. The head's `previous` and tail's `next` are `None`.

`None ← A ⇄ B ⇄ C → None`

**Circular singly linked:** Each node stores a song and `next`. The tail points to the head. Traversal uses the playlist size to stop after visiting each node once.

`A → B → C → (back to A)`

### 4. Operations
All three variants implement append, insertion at a zero-based position, deletion by ID, case-insensitive title search, current-song lookup, next-song navigation, display, total duration, and in-place reversal by changing node references. The doubly linked variant also implements previous-song navigation.

When a current song is deleted, the next song is selected if it exists; otherwise the previous song is selected. In a circular playlist, the circular successor is selected. Removing the only song clears `head`, `tail`, and `current`. The first insertion selects the first song. Insertion and reversal do not change the selected node.

### 5. Demonstration and test outcomes
The demonstration appends A (180 seconds), B (240 seconds), and C (200 seconds). The expected total is 620 seconds. It demonstrates forward navigation, backward navigation for the doubly linked list, circular wraparound, deletion of B, and reversal.

After deleting B, the remaining duration is 380 seconds. Reversing produces C, A, while C remains selected.

Run the automated tests with:

`python -m unittest -v test_music_playlist.py`

The tests cover all three variants, insertion at the head/middle/tail, deletion, search, duration, reversal, duplicate IDs, invalid duration, invalid positions, missing IDs, empty and single-node lists, navigation boundaries, and circular traversal termination. Record the actual test output after running the tests on your computer.

### 6. Complexity analysis
Let `n` be the number of songs. The implementation maintains `head`, `tail`, `current`, and `size`. It does not maintain an ID index, so checking for duplicate IDs requires a traversal. Search and deletion also traverse nodes. Output lists returned by display/search are not used as playlist storage.

| Operation | Singly | Doubly | Circular singly |
|---|---:|---:|---:|
| Add at tail | O(n) validation + O(1) link | O(n) validation + O(1) link | O(n) validation + O(1) link |
| Insert at position | O(n) | O(n) | O(n) |
| Remove by ID | O(n) | O(n) | O(n) |
| Search title | O(n) | O(n) | O(n) |
| Current song | O(1) | O(1) | O(1) |
| Next song | O(1) | O(1) | O(1) |
| Previous song | Not supported | O(1) | Not supported |
| Display | O(n) | O(n) | O(n) |
| Total duration | O(n) | O(n) | O(n) |
| Reverse | O(n) | O(n) | O(n) |

**Auxiliary space:** Pointer-changing operations such as insertion, deletion, navigation, and reversal use O(1) auxiliary space. Display and search use O(n) output space because they return a collection of matching/displayed songs. The playlist itself uses O(n) node storage.

### 7. Memory overhead and comparison
A singly linked node stores one link (`next`). A doubly linked node stores two links (`next` and `previous`), so it has greater per-node reference overhead. A circular singly linked node stores one link, like the singly linked node, but the tail link points to the head rather than `None`.

### 8. Conclusion
The doubly linked list is the best choice when a playlist must support both forward and backward navigation. Its `previous` reference allows moving backward in O(1) time from the current node. The trade-off is the extra memory needed for the second link and the need to keep both directions consistent.

### 9. Execution instructions
1. Keep `music_playlist.py` and `test_music_playlist.py` in the same folder.
2. Run `python music_playlist.py` to see the demonstration.
3. Run `python -m unittest -v test_music_playlist.py` to execute the tests.
