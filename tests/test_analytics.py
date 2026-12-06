from src.data.analytics import GitHubDataAnalytics


def test_total_contributors():

    analytics = GitHubDataAnalytics()

    contributors = [
        {"login": "user1", "contributions": 50},
        {"login": "user2", "contributions": 25},
        {"login": "user3", "contributions": 10},
    ]

    result = analytics.total_contributors(
        contributors
    )

    assert result == 3


def test_total_contributions():

    analytics = GitHubDataAnalytics()

    contributors = [
        {"login": "user1", "contributions": 50},
        {"login": "user2", "contributions": 25},
        {"login": "user3", "contributions": 10},
    ]

    result = analytics.total_contributions(
        contributors
    )

    assert result == 85


def test_top_contributor():

    analytics = GitHubDataAnalytics()

    contributors = [
        {"login": "user1", "contributions": 50},
        {"login": "user2", "contributions": 100},
        {"login": "user3", "contributions": 25},
    ]

    result = analytics.top_contributor(
        contributors
    )

    assert result["login"] == "user2"
    assert result["contributions"] == 100


def test_average_contributions():

    analytics = GitHubDataAnalytics()

    contributors = [
        {"login": "user1", "contributions": 50},
        {"login": "user2", "contributions": 100},
        {"login": "user3", "contributions": 25},
    ]

    result = analytics.average_contributions(
        contributors
    )

    assert result == 175 / 3


def test_analyze():

    analytics = GitHubDataAnalytics()

    contributors = [
        {"login": "user1", "contributions": 50},
        {"login": "user2", "contributions": 100},
        {"login": "user3", "contributions": 25},
    ]

    result = analytics.analyze(
        contributors
    )

    assert result["total_contributors"] == 3
    assert result["total_contributions"] == 175
    assert result["average_contributions"] == 175 / 3
    assert result["top_contributor"] == "user2"
    assert result["top_contributor_contributions"] == 100

def test_analyze_includes_commit_activity():

    analytics = GitHubDataAnalytics()

    contributors = [
        {"login": "user1", "contributions": 50},
        {"login": "user2", "contributions": 100},
    ]

    commits = [
        {"author_login": "user1"},
        {"author_login": "user2"},
        {"author_login": "user1"},
    ]

    result = analytics.analyze(
        contributors,
        commits
    )

    assert result["total_commits"] == 3

    assert result["commits_by_author"] == {
        "user1": 2,
        "user2": 1,
    }


def test_total_commits():

    analytics = GitHubDataAnalytics()

    commits = [
        {"sha": "abc123"},
        {"sha": "def456"},
        {"sha": "ghi789"},
    ]

    result = analytics.total_commits(
        commits
    )

    assert result == 3

def test_commits_by_author():

    analytics = GitHubDataAnalytics()

    commits = [
        {"author_login": "user1"},
        {"author_login": "user2"},
        {"author_login": "user1"},
        {"author_login": "user3"},
        {"author_login": "user2"},
        {"author_login": "user2"},
    ]

    result = analytics.commits_by_author(
        commits
    )

    assert result == {
        "user1": 2,
        "user2": 3,
        "user3": 1,
    }