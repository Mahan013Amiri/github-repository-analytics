from src.data.transformer import GitHubDataTransformer


def test_transform_repository():

    transformer = GitHubDataTransformer()

    repository = {
        "full_name": "test/repo",
        "description": "Test repository",
        "language": "Python",
        "stargazers_count": 100,
        "forks_count": 20,
        "open_issues_count": 5,
        "created_at": "2024-01-01T00:00:00Z",
        "updated_at": "2024-01-02T00:00:00Z",
        "pushed_at": "2024-01-03T00:00:00Z",
        "default_branch": "main",
        "license": {
            "key": "mit",
            "name": "MIT License"
        },
        "archived": False,
        "unexpected_field": "should be removed"
    }

    result = transformer.transform_repository(repository)

    assert result["full_name"] == "test/repo"
    assert result["language"] == "Python"
    assert result["stargazers_count"] == 100
    assert result["license_key"] == "mit"
    assert result["license_name"] == "MIT License"

    assert "unexpected_field" not in result


def test_transform_repository_handles_missing_and_nested_license():

    transformer = GitHubDataTransformer()

    repository = {
        "full_name": "test/repo",
        "description": None,
        "language": None,
        "stargazers_count": 100,
        "forks_count": None,
        "open_issues_count": 5,
        "created_at": "2024-01-01T00:00:00Z",
        "updated_at": None,
        "pushed_at": "2024-01-03T00:00:00Z",
        "default_branch": "main",
        "license": {
            "key": "mit",
            "name": "MIT License"
        },
        "archived": None
    }

    result = transformer.transform_repository(repository)

    assert result["description"] is None
    assert result["language"] is None
    assert result["forks_count"] is None
    assert result["updated_at"] is None

    assert result["license_key"] == "mit"
    assert result["license_name"] == "MIT License"

    assert result["archived"] is None


def test_transform_contributors_handles_missing_fields():

    transformer = GitHubDataTransformer()

    contributors = [
        {
            "login": "user1",
            "id": 123,
            "type": "User",
            "contributions": 50,
            "html_url": "https://github.com/user1",
        },
        {
            "login": "user2",
            "id": 456,
            "type": "User",
        },
        {
            "login": None,
            "id": None,
            "type": None,
            "contributions": None,
            "html_url": None,
        },
    ]

    result = transformer.transform_contributors(contributors)

    assert len(result) == 3

    assert result[0]["login"] == "user1"
    assert result[0]["contributions"] == 50

    assert result[1]["login"] == "user2"
    assert result[1]["contributions"] is None
    assert result[1]["html_url"] is None

    assert result[2]["login"] is None
    assert result[2]["contributions"] is None


def test_transform_contributors_preserves_numeric_contributions():

    transformer = GitHubDataTransformer()

    contributors = [
        {
            "login": "user1",
            "id": 123,
            "type": "User",
            "contributions": 50,
            "html_url": "https://github.com/user1",
        },
        {
            "login": "user2",
            "id": 456,
            "type": "User",
            "contributions": 0,
            "html_url": "https://github.com/user2",
        },
    ]

    result = transformer.transform_contributors(contributors)

    assert isinstance(result[0]["contributions"], int)
    assert isinstance(result[1]["contributions"], int)

    assert result[0]["contributions"] == 50
    assert result[1]["contributions"] == 0


def test_transform_commits():

    transformer = GitHubDataTransformer()

    commits = [
        {
            "sha": "abc123",
            "html_url": "https://github.com/test/repo/commit/abc123",
            "author": {
                "login": "user1"
            },
            "commit": {
                "message": "Add feature",
                "author": {
                    "name": "User One",
                    "email": "user1@example.com",
                    "date": "2024-01-01T12:00:00Z"
                }
            }
        },
        {
            "sha": "def456",
            "html_url": "https://github.com/test/repo/commit/def456",
            "author": None,
            "commit": {
                "message": "Fix bug",
                "author": {
                    "name": "User Two",
                    "email": "user2@example.com",
                    "date": "2024-01-02T12:00:00Z"
                }
            }
        }
    ]

    result = transformer.transform_commits(
        commits
    )

    assert len(result) == 2

    assert result[0]["sha"] == "abc123"
    assert result[0]["author_login"] == "user1"
    assert result[0]["author_name"] == "User One"
    assert result[0]["message"] == "Add feature"
    assert result[0]["author_date"] == "2024-01-01T12:00:00Z"

    assert result[1]["sha"] == "def456"
    assert result[1]["author_login"] is None
    assert result[1]["author_name"] == "User Two"
    assert result[1]["message"] == "Fix bug"

def test_transform_includes_commits():
    transformer = GitHubDataTransformer()

    data = {
        "repository": {
            "full_name": "test/repo",
        },
        "contributors": [],
        "commits": [
            {
                "sha": "abc123",
                "html_url": "https://github.com/test/repo/commit/abc123",
                "author": {
                    "login": "user1"
                },
                "commit": {
                    "message": "Add feature",
                    "author": {
                        "name": "User One",
                        "date": "2024-01-01T12:00:00Z"
                    }
                }
            }
        ],
    }

    result = transformer.transform(data)

    assert "commits" in result
    assert len(result["commits"]) == 1
    assert result["commits"][0]["sha"] == "abc123"
    assert result["commits"][0]["author_login"] == "user1"