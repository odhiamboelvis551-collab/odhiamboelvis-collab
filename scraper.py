# First, install the library in VS Code terminal:
# pip install instaloader

import instaloader

def scrape_instagram_profile(username):
    loader = instaloader.Instaloader()
    try:
        profile = instaloader.Profile.from_username(loader.context, username)
        print(f"Username: {profile.username}")
        print(f"Bio: {profile.biography}")
        print(f"Followers: {profile.followers}")
        print(f"Posts: {profile.mediacount}")
        
        print("\nRecent posts captions:")
        for post in profile.get_posts():
            print(f"- {post.caption[:100]}")  # print first 100 chars of caption
            break  # Remove this line to print more posts
            
    except Exception as e:
        print(f"Failed to scrape {username}: {e}")

if __name__ == "__main__":
    # Replace with the list of Instagram usernames you want to scan
    usernames = ["virtual_model_queen", "ai.entertainment", "adult.ai.model"]
    for user in usernames:
        scrape_instagram_profile(user)
        print("-----------")
        
        import instaloader

def scrape_instagram_profile(username):
    loader = instaloader.Instaloader()
    try:
        profile = instaloader.Profile.from_username(loader.context, username)
        print(f"Username: {profile.username}")
        print(f"Bio: {profile.biography}")
        print(f"Followers: {profile.followers}")
        print(f"Posts: {profile.mediacount}")
        print("\nRecent posts captions:")
        for post in profile.get_posts():
            print(f"- {post.caption[:100]}")  # shows first 100 chars
            break  # remove break to get more posts
    except Exception as e:
        print(f"Failed to scrape {username}: {e}")

if __name__ == "__main__":
    usernames = ["virtual_model_queen", "ai.entertainment", "adult.ai.model"]
    for user in usernames:
        scrape_instagram_profile(user)
        print("-----------")


