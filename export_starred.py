import requests
import pandas as pd

# 設定
USERNAME = 'GITHUB_USERNAME'
TOKEN = 'GITHUB_TOKEN'  # 可選
HEADERS = {'Authorization': f'token {TOKEN}'} if TOKEN else {}
PER_PAGE = 100  # 每頁 100 筆

def get_starred_repos(username):
    repos = []
    page = 1
    while True:
        url = f'https://api.github.com/users/{username}/starred?per_page={PER_PAGE}&page={page}'
        response = requests.get(url, headers=HEADERS)
        if response.status_code != 200:
            break
        data = response.json()
        if not data:
            break
        for repo in data:
            repos.append({
                'Repository': f"{repo['owner']['login']}/{repo['name']}",
                'Owner': repo['owner']['login'],
                'Description': repo['description'] or '',
                'Language': repo['language'] or '',
                'Stars': repo['stargazers_count'],
                'Forks': repo['forks_count'],
                'URL': repo['html_url']
            })
        page += 1
    return repos

# 執行
repos = get_starred_repos(USERNAME)
df = pd.DataFrame(repos)
df.to_csv('starred_repos.csv', index=False, encoding='utf-8')
print(f"匯出 {len(repos)} 筆記錄到 starred_repos.csv")