# GitHub Starred Repositories Exporter

This Python script fetches all starred repositories for a specified GitHub user and exports them to a CSV file.

## Requirements

- Python 3.x
- `requests` library
- `pandas` library

Install dependencies:

```bash
pip install requests pandas
```

## Usage

1. Replace `'GITHUB_USERNAME'` with the target GitHub username.
2. Optionally, set a GitHub Personal Access Token in `TOKEN` for authenticated requests (recommended to avoid rate limits).
3. Run the script:
    
    ```bash
    python script.py
    ```
    
4. The script will generate a `starred_repos.csv` file containing the following columns:
    - **Repository**: Full repository name (owner/repo)
    - **Owner**: Repository owner's username
    - **Description**: Repository description
    - **Language**: Primary programming language
    - **Stars**: Number of stars
    - **Forks**: Number of forks
    - **URL**: Repository URL

## Output

The script outputs a CSV file named `starred_repos.csv` and prints the number of exported repositories.

## Notes

- The script uses the GitHub API to fetch up to 100 repositories per page.
- If no token is provided, the API has stricter rate limits.
- Ensure a stable internet connection to avoid request failures.