"""Demo runner for the Mini Social Network project."""

from social_network import SocialNetwork


def main():
    network = SocialNetwork()

    # Add sample users
    network.add_user("Arber")
    network.add_user("Elira")
    network.add_user("Klaudjo")

    # Create friendships
    network.add_friendship("Arber", "Elira")
    network.add_friendship("Klaudjo", "Arber")

    # Create posts
    network.create_post("Arber", "Hello world! This is my first post.")
    network.create_post("Elira", "Nice weather today.")
    network.create_post("Klaudjo", "Working on my software engineering portfolio.")

    # Add root comments
    root_comment = network.add_comment("Elira", "Arber", 0, "Hi Arber!")
    network.add_comment("Arber", "Elira", 0, "Indeed!")
    network.add_comment("Arber", "Klaudjo", 0, "Good luck with the project!")

    # Add nested reply
    if root_comment:
        network.add_comment("Arber", "Arber", 0, "Thanks Elira!", parent_comment=root_comment)

    # Display timelines
    network.display_user_timeline("Arber")
    network.display_user_timeline("Elira")
    network.display_user_timeline("Klaudjo")


if __name__ == "__main__":
    main()
