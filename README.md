# Mini Social Network

A Python-based mini social network that demonstrates core software engineering and data structures concepts. The project implements user management, bidirectional friendships, posts, timelines, and nested comments using custom structures.

## Features

- Add and remove users
- Create bidirectional friendships
- Create posts for users
- Store user timelines using a linked list
- Store users using a custom hash table
- Add root comments and nested replies using a tree-like structure
- Display timelines with posts and comment threads

## Technologies Used

- Python 3
- Object-Oriented Programming
- Custom Hash Table
- Linked List
- Tree-Based Comments

## Project Structure

```text
Mini_Social_Network/
├── comment.py          # Comment tree node for nested replies
├── hash_table.py       # Custom hash table for user lookup
├── main.py             # Demo runner
├── post.py             # Post model
├── social_network.py   # Main controller/service logic
├── timeline.py         # Linked-list timeline implementation
├── user.py             # User model
├── dev_journal.md      # Development journal and design decisions
├── README.md           # Project documentation
└── .gitignore          # Git ignore rules
```

## How to Run

1. Make sure Python 3 is installed.
2. Open a terminal in the project folder.
3. Run:

```bash
python main.py
```

On some systems, use:

```bash
python3 main.py
```

## Sample Output

```text
User 'Arber' added.
User 'Elira' added.
Friendship added between 'Arber' and 'Elira'.
Post added by 'Arber': Hello world! This is my first post.
Root comment added by 'Elira' on post 0 by 'Arber'.

Timeline of Arber:
Post by Arber: Hello world! This is my first post.
  Elira: Hi Arber!
    Arber: Thanks Elira!
-----
```

## Academic Purpose

This project was created as an academic software engineering/data structures project. It demonstrates practical implementation of custom data structures instead of relying only on built-in collections.

## Author

Klaudjo Kreku
