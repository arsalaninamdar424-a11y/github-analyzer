import requests
import matplotlib.pyplot as plt

def get_user_data(username):
    url = f"https://api.github.com/users/{username}"
    res = requests.get(url)
    
    if res.status_code != 200:
        print("❌ User not found!")
        return None
    
    return res.json()

def get_repos(username):
    url = f"https://api.github.com/users/{username}/repos"
    res = requests.get(url)
    return res.json()

def analyze(username):
    user = get_user_data(username)
    if not user:
        return
    
    repos = get_repos(username)

    total_stars = 0
    language_count = {}

    for repo in repos:
        total_stars += repo["stargazers_count"]
        
        lang = repo["language"]
        if lang:
            language_count[lang] = language_count.get(lang, 0) + 1

    print("\n📊 GitHub Stats")
    print(f"Name: {user['name']}")
    print(f"Public Repos: {user['public_repos']}")
    print(f"Followers: {user['followers']}")
    print(f"Total Stars: {total_stars}")

    print("\n💻 Top Languages:")
    for k, v in language_count.items():
        print(f"{k}: {v}")

    plot_languages(language_count)

def plot_languages(lang_data):
    if not lang_data:
        print("No language data")
        return

    names = list(lang_data.keys())
    values = list(lang_data.values())

    plt.bar(names, values)
    plt.xlabel("Languages")
    plt.ylabel("Repositories")
    plt.title("Language Usage")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

def main():
    print("🚀 GitHub Profile Analyzer")
    username = input("Enter GitHub username: ")
    analyze(username)

if __name__ == "__main__":
    main()