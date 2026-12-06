# GitHub Repository Analytics

A Python CLI tool for collecting, transforming, exporting, and analyzing GitHub repository data using the GitHub REST API.

## Features

- Fetch repository metadata from GitHub.
- Collect repository contributors and commits.
- Support API pagination.
- Cache API responses to reduce repeated requests.
- Authenticate using a GitHub Personal Access Token (PAT).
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
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.10+
- Git
- A GitHub account

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Mahan013Amiri/github-repository-analytics.git
cd github-repository-analytics
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

**Windows (PowerShell):**

```powershell
.venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## Configuration

The project uses `python-dotenv` to load environment variables from a `.env` file.

First, create your local `.env` file from the provided example.

**Windows (PowerShell):**

```powershell
Copy-Item .env.example .env
```

**Linux / macOS:**

```bash
cp .env.example .env
```

Open the `.env` file and add your GitHub Personal Access Token:

```env
GITHUB_TOKEN=your_github_token
```

A GitHub Personal Access Token is used to authenticate API requests and access the GitHub REST API with the permissions associated with the token.

**Security:**

- Never commit your `.env` file.
- Never expose or share your personal access token.
- The `.env` file is excluded through `.gitignore`.
- The `.env.example` file is a template and should not contain real credentials.

## Usage

Run the CLI by providing a repository name in `owner/repo` format:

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

- `repository.json` contains repository metadata, contributors, and commits.
- `contributors.csv` contains contributor information.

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

The current test suite contains **28 passing tests**.
