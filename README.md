# Music Playlist Engine

## Files
- `music_playlist.py` — Song model, three linked-list implementations, and demonstration.
- `test_music_playlist.py` — automated assertion-based tests.
- `report.md` — short project report and complexity discussion.

## Requirements
Python 3.8 or newer. No third-party packages are needed.

## Run the demonstration
```bash
python music_playlist.py
```

## Run the tests
```bash
python -m unittest -v test_music_playlist.py
```

## Important implementation notes
- Each playlist has its own node class and linked structure.
- Playlist storage and navigation use node references, not Python lists/dictionaries/sets.
- `search_song` and `display_playlist` return Python lists only as output collections, which the assignment permits.
- Song IDs are checked by traversing the relevant linked list.
- The first inserted song becomes current. Later insertions and reversal preserve the selected node.
- The circular list traverses exactly `size` nodes for display, search, and duration calculation.
