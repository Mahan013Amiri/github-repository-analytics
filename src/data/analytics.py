class GitHubDataAnalytics:

    def total_contributors(self, contributors):
        return len(contributors)

    def total_commits(self, commits):
        return len(commits)

    def commits_by_author(self, commits):

        result = {}

        for commit in commits:

            author = commit.get("author_login")

            if author is None:
                continue

            result[author] = result.get(author, 0) + 1

        return result

    def total_contributions(self, contributors):
        return sum(
            contributor.get("contributions") or 0
            for contributor in contributors
        )

    def top_contributor(self, contributors):
        if not contributors:
            return None

        return max(
            contributors,
            key=lambda contributor: (
                contributor.get("contributions") or 0
            )
        )

    def average_contributions(self, contributors):
        if not contributors:
            return 0

        total = self.total_contributions(
            contributors
        )

        return total / len(contributors)

    def analyze(self, contributors, commits=None):
        commits = commits or []

        top = self.top_contributor(contributors)

        return {
            "total_contributors": self.total_contributors(
                contributors
            ),
            "total_contributions": self.total_contributions(
                contributors
            ),
            "average_contributions": self.average_contributions(
                contributors
            ),
            "top_contributor": (
                top["login"] if top else None
            ),
            "top_contributor_contributions": (
                top.get("contributions", 0)
                if top
                else 0
            ),
            "total_commits": self.total_commits(commits),
            "commits_by_author": self.commits_by_author(
                commits
            ),
        }