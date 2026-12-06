
import json

from src.data.exporter import GitHubDataExporter


def test_export_json(tmp_path):

    exporter = GitHubDataExporter()

    data = {
        "repository": {
            "full_name": "test/repo",
            "language": "Python",
            "stargazers_count": 100,
        },
        "contributors": [
            {
                "login": "user1",
                "contributions": 50,
            },
            {
                "login": "user2",
                "contributions": 25,
            },
        ],
    }

    output_file = tmp_path / "repository.json"

    exporter.export_json(data, output_file)

    assert output_file.exists()

    with open(
        output_file,
        "r",
        encoding="utf-8"
    ) as file:

        saved_data = json.load(file)

    assert saved_data["repository"]["full_name"] == "test/repo"
    assert saved_data["repository"]["language"] == "Python"

    assert len(saved_data["contributors"]) == 2
    assert saved_data["contributors"][0]["login"] == "user1"
    assert saved_data["contributors"][0]["contributions"] == 50


def test_export_contributors_csv(tmp_path):

    exporter = GitHubDataExporter()

    contributors = [
        {
            "login": "user1",
            "id": 123,
            "contributions": 50,
        },
        {
            "login": "user2",
            "id": 456,
            "contributions": 25,
        },
    ]

    output_file = tmp_path / "contributors.csv"

    exporter.export_contributors_csv(
        contributors,
        output_file
    )

    assert output_file.exists()

    import csv

    with open(
        output_file,
        "r",
        encoding="utf-8",
        newline=""
    ) as file:

        rows = list(csv.DictReader(file))

    assert len(rows) == 2
    assert rows[0]["login"] == "user1"
    assert rows[0]["id"] == "123"
    assert rows[0]["contributions"] == "50"


def test_export_contributors_csv_handles_empty_data(tmp_path):

    exporter = GitHubDataExporter()

    output_file = tmp_path / "empty_contributors.csv"

    exporter.export_contributors_csv(
        [],
        output_file
    )

    assert not output_file.exists()
