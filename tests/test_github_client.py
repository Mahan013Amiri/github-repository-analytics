
from unittest.mock import patch, Mock

from src.api.github_client import GitHubAPIClient


def test_retry_on_server_error():

    client = GitHubAPIClient(
        max_retries=3,
        base_delay=1
    )

    failed_response_1 = Mock()
    failed_response_1.status_code = 503
    failed_response_1.headers = {}

    failed_response_2 = Mock()
    failed_response_2.status_code = 503
    failed_response_2.headers = {}

    successful_response = Mock()
    successful_response.status_code = 200
    successful_response.headers = {}
    successful_response.json.return_value = {
        "full_name": "psf/requests",
        "stargazers_count": 100
    }

    client.session.get = Mock(
        side_effect=[
            failed_response_1,
            failed_response_2,
            successful_response
        ]
    )

    with patch(
        "src.api.github_client.time.sleep"
    ) as mocked_sleep:

        result = client.get_repository(
            "psf",
            "requests"
        )

    assert result["full_name"] == "psf/requests"

    assert client.session.get.call_count == 3

    assert mocked_sleep.call_count == 2

    print("Retry test passed!")


import requests


def test_retry_on_timeout():

    client = GitHubAPIClient(
        max_retries=2,
        base_delay=1
    )

    successful_response = Mock()
    successful_response.status_code = 200
    successful_response.headers = {}
    successful_response.json.return_value = {
        "full_name": "psf/requests"
    }

    client.session.get = Mock(
        side_effect=[
            requests.exceptions.Timeout,
            successful_response
        ]
    )

    with patch(
        "src.api.github_client.time.sleep"
    ) as mocked_sleep:

        result = client.get_repository(
            "psf",
            "requests"
        )

    assert result["full_name"] == "psf/requests"
    assert client.session.get.call_count == 2
    assert mocked_sleep.call_count == 1



def test_retry_on_rate_limit():

    client = GitHubAPIClient(
        max_retries=2,
        base_delay=1
    )

    rate_limited_response = Mock()
    rate_limited_response.status_code = 429
    rate_limited_response.headers = {
        "Retry-After": "2"
    }

    successful_response = Mock()
    successful_response.status_code = 200
    successful_response.headers = {}
    successful_response.json.return_value = {
        "full_name": "psf/requests"
    }

    client.session.get = Mock(
        side_effect=[
            rate_limited_response,
            successful_response
        ]
    )

    with patch(
        "src.api.github_client.time.sleep"
    ) as mocked_sleep:

        result = client.get_repository(
            "psf",
            "requests"
        )

    assert result["full_name"] == "psf/requests"
    assert client.session.get.call_count == 2

    mocked_sleep.assert_called_once_with(2.0)


def test_get_paginated_collects_multiple_pages():

    client = GitHubAPIClient()

    client.get = Mock(
        side_effect=[
            [{"login": "user1"}, {"login": "user2"}],
            [{"login": "user3"}, {"login": "user4"}],
            [{"login": "user5"}]
        ]
    )

    result = client.get_paginated(
        "repos/test/repo/contributors",
        per_page=2
    )

    assert len(result) == 5
    assert result[0]["login"] == "user1"
    assert result[-1]["login"] == "user5"
    assert client.get.call_count == 3


def test_get_paginated_stops_at_max_pages():

    client = GitHubAPIClient()

    client.get = Mock(
        return_value=[
            {"login": "user1"},
            {"login": "user2"}
        ]
    )

    result = client.get_paginated(
        "repos/test/repo/contributors",
        per_page=2,
        max_pages=2
    )

    assert len(result) == 4
    assert client.get.call_count == 2

def test_cache_hit():

    client = GitHubAPIClient()

    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.headers = {}
    mock_response.json.return_value = {
        "full_name": "psf/requests"
    }

    client.session.get = Mock(
        return_value=mock_response
    )

    client.get_repository("psf", "requests")
    result = client.get_repository("psf", "requests")

    assert result["full_name"] == "psf/requests"
    assert client.session.get.call_count == 1


def test_cache_expiration():

    client = GitHubAPIClient(cache_ttl=0.01)

    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.headers = {}
    mock_response.json.return_value = {
        "full_name": "psf/requests"
    }

    client.session.get = Mock(
        return_value=mock_response
    )

    client.get_repository("psf", "requests")

    import time
    time.sleep(0.02)

    client.get_repository("psf", "requests")

    assert client.session.get.call_count == 2


def test_cache_returns_independent_copy():

    client = GitHubAPIClient()

    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.headers = {}
    mock_response.json.return_value = {
        "full_name": "psf/requests",
        "metadata": {"stars": 100}
    }

    client.session.get = Mock(
        return_value=mock_response
    )

    first_result = client.get_repository("psf", "requests")

    first_result["metadata"]["stars"] = 999

    second_result = client.get_repository("psf", "requests")

    assert second_result["metadata"]["stars"] == 100
    assert client.session.get.call_count == 1

def test_get_paginated_commits():

    client = GitHubAPIClient()

    client.get = Mock(
        side_effect=[
            [
                {"sha": "commit1"},
                {"sha": "commit2"},
            ],
            [
                {"sha": "commit3"},
            ],
        ]
    )

    result = client.get_paginated(
        "repos/test/repo/commits",
        per_page=2
    )

    assert len(result) == 3
    assert result[0]["sha"] == "commit1"
    assert result[-1]["sha"] == "commit3"
    assert client.get.call_count == 2