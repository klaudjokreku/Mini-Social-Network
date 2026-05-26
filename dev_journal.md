# Development Journal for Mini Social Network

---

## [Date: 2025-06-01]

### Task:
- Started project setup.
- Created folder structure.
- Defined core data structures: CommentNode (tree), Post, Timeline (linked list), User, HashTable.

### Changes:
- Added `comment.py` with CommentNode class for nested comments.
- Added `post.py` to handle posts and attach comment trees.
- Added `timeline.py` with linked list to hold posts per user.
- Added `user.py` to store user info, friend list, and timeline.
- Added `hash_table.py` for user lookup.
- Added `social_network.py` as main controller to manage users, posts, friendships, comments.

### Design Decisions:
- Used a tree (CommentNode) to support arbitrary levels of nested comments.
- Used linked list for timelines to allow easy appending of posts and efficient traversal.
- Hash table for O(1) average user lookup by username.
- Kept friend list as a simple Python list; since friendships are bidirectional, added/removal must sync both sides.

---

## [Date: 2025-06-02]

### Task:
- Implemented SocialNetwork methods for adding/removing users and friendships.
- Implemented posting and commenting.
- Added support for nested comments (replies).
- Created `main.py` for testing all features end-to-end.

### Changes:
- Added methods: `add_user()`, `remove_user()`, `add_friendship()`, `remove_friendship()` in `SocialNetwork`.
- Implemented `create_post()` and `add_comment()`.
- Added display methods for timelines and comments.
- Created example script in `main.py` to demonstrate basic functionality.

### Design Decisions:
- Simplified comment reply by passing the parent CommentNode.
- Posts stored in linked list for chronological order.
- Timeline traversal prints posts and nested comments recursively.

---

## [Date: 2025-06-03]

### Task:
- Testing and debugging.
- Verified bidirectional friendships.
- Verified nested comments display correctly.
- Cleaned up code structure and added docstrings.

### Changes:
- Fixed bugs in friendship removal.
- Added more detailed display output in timelines.
- Documented each class with comments.

### Design Decisions:
- Decided to keep timeline as singly linked list, since no removal of posts required.
- Used simple hash table with separate chaining for user lookup.
- Focused on clarity and maintainability.

---

## Summary

- Data structures used fit assignment requirements perfectly.
- All key features implemented and tested.
- Code is modular with separate classes/files for clarity.
- Ready for final submission including documentation and sample output.

---
