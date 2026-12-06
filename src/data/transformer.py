class GitHubDataTransformer:

    REPOSITORY_FIELDS = [
        "full_name",
        "description",
        "language",
        "stargazers_count",
        "forks_count",
        "open_issues_count",
        "created_at",
        "updated_at",
        "pushed_at",
        "default_branch",
        "license",
        "archived",
    ]

    CONTRIBUTOR_FIELDS = [
        "login",
        "id",
        "type",
        "contributions",
        "html_url",
    ]

    def transform_repository(self, repository):
        license_data = repository.get("license") or {}

        return {
            field: repository.get(field)
            for field in self.REPOSITORY_FIELDS
            if field != "license"
        } | {
            "license_key": license_data.get("key"),
            "license_name": license_data.get("name"),
        }

    def transform_contributors(self, contributors):
        return [
            {
                field: contributor.get(field)
                for field in self.CONTRIBUTOR_FIELDS
            }
            for contributor in contributors
        ]

    def transform_commits(self, commits):

        transformed_commits = []

        for commit in commits:

            author_data = commit.get("author") or {}
            commit_data = commit.get("commit") or {}
            commit_author_data = commit_data.get("author") or {}

            transformed_commits.append({
                "sha": commit.get("sha"),
                "html_url": commit.get("html_url"),
                "author_login": author_data.get("login"),
                "author_name": commit_author_data.get("name"),
                "message": commit_data.get("message"),
                "author_date": commit_author_data.get("date"),
            })

        return transformed_commits

    def transform(self, data):
        return {
            "repository": self.transform_repository(
                data["repository"]
            ),
            "contributors": self.transform_contributors(
                data["contributors"]
            ),
            "commits": self.transform_commits(
                data.get("commits", [])
            ),
        }