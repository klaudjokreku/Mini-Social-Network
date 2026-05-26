"""User model for the Mini Social Network project."""

from timeline import Timeline


class User:
    """Represents a social network user."""

    def __init__(self, username):
        self.username = username
        self.friends = []
        self.timeline = Timeline()

    def add_friend(self, friend_user):
        """Add another user as a friend."""
        if friend_user not in self.friends:
            self.friends.append(friend_user)

    def remove_friend(self, friend_user):
        """Remove another user from the friend list."""
        if friend_user in self.friends:
            self.friends.remove(friend_user)

    def __repr__(self):
        return self.username
