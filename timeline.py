"""Linked-list timeline implementation."""


class TimelineNode:
    """Node used by the singly linked list timeline."""

    def __init__(self, post):
        self.post = post
        self.next = None


class Timeline:
    """Stores posts in chronological order using a singly linked list."""

    def __init__(self):
        self.head = None

    def add_post(self, post):
        """Append a new post at the end of the timeline."""
        new_node = TimelineNode(post)
        if self.head is None:
            self.head = new_node
            return

        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def get_post(self, index):
        """Return the post at the selected zero-based index."""
        current = self.head
        count = 0
        while current:
            if count == index:
                return current.post
            current = current.next
            count += 1
        return None

    def display(self):
        """Print all posts in the timeline."""
        if self.head is None:
            print("No posts yet.")
            return

        current = self.head
        while current:
            print(f"Post by {current.post.author.username}: {current.post.content}")
            current.post.display_comments()
            print("-----")
            current = current.next
