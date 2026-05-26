"""Post model for the Mini Social Network project."""


class Post:
    """Represents a post created by a user."""

    def __init__(self, content, author):
        self.content = content
        self.author = author
        self.comments_root = []  # Root comments; replies are stored as child nodes

    def add_comment(self, comment_node):
        """Add a root comment to this post."""
        self.comments_root.append(comment_node)

    def display_comments(self):
        """Display all root comments and their nested replies."""
        if not self.comments_root:
            print("  No comments yet.")
            return

        for comment in self.comments_root:
            comment.display(level=1)
