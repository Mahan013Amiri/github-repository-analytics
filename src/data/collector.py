from src.api.github_client import GitHubAPIClient


class GitHubDataCollector:

    def __init__(self, client=None):
        self.client = client or GitHubAPIClient()

    def collect_repository(self, owner, repo):
        repository = self.client.get_repository(
            owner,
            repo
        )

        contributors = self.client.get_paginated(
            f"repos/{owner}/{repo}/contributors",
            per_page=100
        )

        commits = self.collect_commits(
            owner,
            repo
        )

        return {
            "repository": repository,
            "contributors": contributors,
            "commits": commits
        }

    def collect_commits(self, owner, repo):
        return self.client.get_paginated(
            f"repos/{owner}/{repo}/commits",
            per_page=100
        )