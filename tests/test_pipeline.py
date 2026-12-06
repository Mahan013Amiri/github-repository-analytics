from src.data.analytics import GitHubDataAnalytics
from src.data.collector import GitHubDataCollector
from src.data.transformer import GitHubDataTransformer
from src.data.exporter import GitHubDataExporter
from unittest.mock import Mock


def test_data_pipeline(tmp_path):

    collector = GitHubDataCollector()
    transformer = GitHubDataTransformer()
    analytics = GitHubDataAnalytics()
    exporter = GitHubDataExporter()

    raw_data = {
        "repository": {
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
        },
        "contributors": [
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
                "contributions": 100,
                "html_url": "https://github.com/user2",
            },
        ],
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
                        "date": "2024-01-01T12:00:00Z",
                    },
                },
            },
            {
                "sha": "def456",
                "html_url": "https://github.com/test/repo/commit/def456",
                "author": {
                    "login": "user2"
                },
                "commit": {
                    "message": "Fix bug",
                    "author": {
                        "name": "User Two",
                        "date": "2024-01-02T12:00:00Z",
                    },
                },
            },
            {
                "sha": "ghi789",
                "html_url": "https://github.com/test/repo/commit/ghi789",
                "author": {
                    "login": "user1"
                },
                "commit": {
                    "message": "Improve tests",
                    "author": {
                        "name": "User One",
                        "date": "2024-01-03T12:00:00Z",
                    },
                },
            },
        ],
    }

    transformed_data = transformer.transform(
        raw_data
    )

    analytics_result = analytics.analyze(
        transformed_data["contributors"],
        transformed_data["commits"]
    )

    json_file = tmp_path / "repository.json"
    csv_file = tmp_path / "contributors.csv"

    exporter.export_json(
        transformed_data,
        json_file
    )

    exporter.export_contributors_csv(
        transformed_data["contributors"],
        csv_file
    )

    assert json_file.exists()
    assert csv_file.exists()

    assert transformed_data["repository"]["full_name"] == (
        "test/repo"
    )

    assert len(
        transformed_data["contributors"]
    ) == 2

    assert analytics_result["total_contributors"] == 2
    assert analytics_result["total_contributions"] == 150
    assert analytics_result["top_contributor"] == "user2"
    assert analytics_result["top_contributor_contributions"] == 100
    assert len(transformed_data["commits"]) == 3

    assert analytics_result["total_commits"] == 3

    assert analytics_result["commits_by_author"] == {
        "user1": 2,
        "user2": 1,
    }




def test_collect_repository_includes_commits():

    client = Mock()

    client.get_repository.return_value = {
        "full_name": "test/repo"
    }

    client.get_paginated.side_effect = [
        [
            {
                "login": "user1",
                "contributions": 50
            }
        ],
        [
            {
                "sha": "abc123"
            },
            {
                "sha": "def456"
            }
        ],
    ]

    collector = GitHubDataCollector(
        client=client
    )

    result = collector.collect_repository(
        "test",
        "repo"
    )

    assert result["repository"]["full_name"] == (
        "test/repo"
    )

    assert len(result["contributors"]) == 1
    assert result["contributors"][0]["login"] == "user1"

    assert len(result["commits"]) == 2
    assert result["commits"][0]["sha"] == "abc123"
    assert result["commits"][1]["sha"] == "def456"

    client.get_repository.assert_called_once_with(
        "test",
        "repo"
    )

    assert client.get_paginated.call_count == 2

    client.get_paginated.assert_any_call(
        "repos/test/repo/contributors",
        per_page=100
    )

    client.get_paginated.assert_any_call(
        "repos/test/repo/commits",
        per_page=100
    )