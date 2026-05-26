"""Main service class for managing the mini social network."""

from user import User
from post import Post
from comment import CommentNode
from hash_table import HashTable


class SocialNetwork:
    """Controls users, friendships, posts, timelines, and comments."""

    def __init__(self):
        self.users = HashTable()

    def add_user(self, username):
        if self.users.get(username):
            print(f"User '{username}' already exists.")
            return False
        self.users.put(username, User(username))
        print(f"User '{username}' added.")
        return True

    def remove_user(self, username):
        user = self.users.get(username)
        if not user:
            print(f"User '{username}' not found.")
            return False

        for friend in list(user.friends):
            friend.remove_friend(user)
        self.users.remove(username)
        print(f"User '{username}' removed.")
        return True

    def add_friendship(self, username1, username2):
        user1 = self.users.get(username1)
        user2 = self.users.get(username2)
        if not user1 or not user2:
            print("One or both users were not found.")
            return False
        if username1 == username2:
            print("A user cannot be friends with themselves.")
            return False

        user1.add_friend(user2)
        user2.add_friend(user1)
        print(f"Friendship added between '{username1}' and '{username2}'.")
        return True

    def remove_friendship(self, username1, username2):
        user1 = self.users.get(username1)
        user2 = self.users.get(username2)
        if not user1 or not user2:
            print("One or both users were not found.")
            return False

        user1.remove_friend(user2)
        user2.remove_friend(user1)
        print(f"Friendship removed between '{username1}' and '{username2}'.")
        return True

    def create_post(self, username, content):
        user = self.users.get(username)
        if not user:
            print(f"User '{username}' not found.")
            return False

        post = Post(content, user)
        user.timeline.add_post(post)
        print(f"Post added by '{username}': {content}")
        return True

    def get_post(self, post_author, post_index):
        post_owner = self.users.get(post_author)
        if not post_owner:
            return None
        return post_owner.timeline.get_post(post_index)

    def add_comment(self, username, post_author, post_index, comment_content, parent_comment=None):
        user = self.users.get(username)
        post = self.get_post(post_author, post_index)
        if not user:
            print(f"User '{username}' not found.")
            return False
        if not post:
            print("Post not found.")
            return False

        comment_node = CommentNode(comment_content, user)
        if parent_comment is None:
            post.add_comment(comment_node)
            print(f"Root comment added by '{username}' on post {post_index} by '{post_author}'.")
        else:
            parent_comment.add_reply(comment_node)
            print(f"Reply added by '{username}' on post {post_index} by '{post_author}'.")
        return comment_node

    def display_user_timeline(self, username):
        user = self.users.get(username)
        if not user:
            print(f"User '{username}' not found.")
            return
        print(f"\nTimeline of {username}:")
        user.timeline.display()
