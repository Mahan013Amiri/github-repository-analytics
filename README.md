# GitHub Repository Analytics

A Python CLI tool for collecting, transforming, exporting, and analyzing GitHub repository data using the GitHub REST API.

## Features

- Fetch repository metadata from GitHub.
- Collect repository contributors and commits.
- Support API pagination.
- Cache API responses to reduce repeated requests.
- Authenticate using a GitHub Personal Access Token.
- Handle request errors, timeouts, rate limits, and retryable failures.
- Transform raw API responses into structured datasets.
- Export data to JSON and CSV.
- Generate repository analytics reports.

## Project Structure

```text
github-api-analytics/
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── api/
│   │   ├── __init__.py
│   │   └── github_client.py
│   └── data/
│       ├── __init__.py
│       ├── collector.py
│       ├── transformer.py
│       ├── exporter.py
│       └── analytics.py
├── tests/
│   ├── test_analytics.py
│   ├── test_data_transformer.py
│   ├── test_exporter.py
│   ├── test_github_client.py
│   └── test_pipeline.py
├── data/
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.10+
- Git
- GitHub account

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/github-api-analytics.git
cd github-api-analytics
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Configuration

Create a `.env` file in the project root:

```env
GITHUB_TOKEN=your_github_token
```

A GitHub Personal Access Token is used for API authentication.

**Security:** Never commit your `.env` file or expose your personal access token.

The `.env` file is excluded through `.gitignore`.

## Usage

Run the CLI with a repository name in `owner/repo` format:

```bash
python -m src.main --repo psf/requests
```

Replace `psf/requests` with the repository you want to analyze.

## Analytics

The application generates metrics such as:

- Total contributors
- Total contributions
- Average contributions per contributor
- Top contributor
- Total commits
- Commit counts grouped by author
- Top 10 commit authors

## Data Export

The collected and transformed data is exported to:

```text
data/
├── repository.json
└── contributors.csv
```

The JSON file contains repository metadata, contributors, and commits.

The CSV file contains contributor information.

## Testing

Run the test suite:

```bash
pytest -v
```

The project includes tests for:

- GitHub API client
- Retry and rate-limit handling
- Pagination and caching
- Data transformation
- JSON and CSV export
- Analytics
- End-to-end data pipeline

## Technologies

- Python
- GitHub REST API
- Requests
- python-dotenv
- JSON
- CSV
- Pytest

## Project Status

The core data collection, transformation, export, and analytics pipeline has been implemented.

The current test suite contains 28 passing tests.


