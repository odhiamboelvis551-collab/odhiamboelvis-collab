import streamlit as st
import instaloader

def scrape_instagram_profile(username):
    loader = instaloader.Instaloader()
    try:
        profile = instaloader.Profile.from_username(loader.context, username)
        return {
            "Username": profile.username,
            "Bio": profile.biography,
            "Followers": profile.followers,
            "Posts": profile.mediacount,
            "Recent Caption": next(profile.get_posts()).caption[:100]
        }
    except Exception as e:
        return {"Error": str(e)}

st.title("Instagram AI Model Influencer Scraper")

user_input = st.text_input("Enter Instagram usernames (comma separated)")

if st.button('Scrape'):
    usernames = [u.strip() for u in user_input.split(',')]
    results = []
    for user in usernames:
        data = scrape_instagram_profile(user)
        results.append(data)
    st.write(results)
