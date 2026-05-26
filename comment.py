"""Comment tree implementation for the Mini Social Network project."""


class CommentNode:
    """Represents one comment in a nested comment thread."""

    def __init__(self, content, author):
        self.content = content
        self.author = author
        self.children = []  # Replies to this comment

    def add_reply(self, reply_comment):
        """Attach a reply comment below the current comment."""
        self.children.append(reply_comment)

    def display(self, level=0):
        """Display this comment and all replies recursively."""
        indent = "  " * level
        author_name = getattr(self.author, "username", str(self.author))
        print(f"{indent}{author_name}: {self.content}")
        for child in self.children:
            child.display(level + 1)
