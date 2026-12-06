# GitHub Repository Analytics

A Python-based data engineering and analytics tool that collects repository information from the GitHub REST API, transforms raw API responses into structured datasets, and generates meaningful repository analytics.

The project demonstrates a complete data pipeline, from API integration and data collection to transformation, analysis, and data export.

---

## Overview

Understanding the development activity of a GitHub repository often requires collecting information from multiple API endpoints and combining different types of data.

GitHub Repository Analytics automates this process.

Given a repository in `owner/repo` format, the application collects:

- Repository metadata
- Contributors and their contribution counts
- Commit history and author information

It then processes the collected data, calculates analytical metrics, and exports the results into JSON and CSV files.

The project is designed with a modular architecture, separating API communication, data collection, transformation, analytics, and export responsibilities.

## Key Features

### API Integration
- Integrates with the GitHub REST API.
- Supports authenticated API requests using a GitHub Personal Access Token.
- Uses reusable HTTP sessions.
- Handles API pagination for large datasets.

### Reliability and Performance
- Implements request timeouts and exception handling.
- Supports retry logic for transient failures.
- Handles GitHub rate limits using response headers and retry delays.
- Implements TTL-based response caching to reduce unnecessary API requests.

### Data Engineering
- Collects repository metadata, contributors, and commits.
- Transforms raw API responses into structured datasets.
- Handles missing and optional API fields.
- Exports processed data into JSON and CSV formats.

### Analytics
- Calculates total contributors.
- Calculates total contributions.
- Computes average contributions per contributor.
- Identifies the top contributor.
- Calculates total collected commits.
- Groups commits by author.
- Provides commit author statistics.

### Testing
- Includes automated tests using Pytest.
- Tests API client behavior, error handling, pagination, caching, transformation, export, and the data pipeline.

---

## System Architecture

The application follows a modular, pipeline-oriented architecture.

Each component has a specific responsibility, making the codebase easier to understand, test, maintain, and extend.

### High-Level Architecture

```mermaid
flowchart TD
    A["GitHub REST API"] --> B["GitHub API Client"]
    B --> C["Data Collector"]
    C --> D["Data Transformer"]
    D --> E["Processed Dataset"]
    E --> F["Analytics Engine"]
    E --> G["Data Exporter"]
    F --> H["Analytics Report"]
    G --> I["JSON Export"]
    G --> J["CSV Export"]

    K["CLI / main.py"] -.-> B
    K -.-> C
    K -.-> D
    K -.-> F
    K -.-> G
```

### Component Responsibilities

| Component | Responsibility |
|---|---|
| `main.py` | Application entry point and workflow orchestration |
| `github_client.py` | HTTP communication, authentication, pagination, caching, and retry handling |
| `collector.py` | Collects repository metadata, contributors, and commits |
| `transformer.py` | Converts raw API responses into structured datasets |
| `analytics.py` | Calculates repository and contributor metrics |
| `exporter.py` | Exports processed data into JSON and CSV files |

### Data Processing Workflow

The application processes repository information through the following stages:

**1. API Communication**

The GitHub API Client sends HTTP requests to GitHub REST API endpoints.

It is responsible for:
- Authentication
- Request configuration
- HTTP response handling
- Pagination
- Caching
- Retry logic

**2. Data Collection**

The Data Collector retrieves information from the required GitHub endpoints.

The collected data includes:
- Repository information
- Contributor information
- Commit history

At this stage, the responses are still close to their original API structure.

**3. Data Transformation**

The Data Transformer converts raw API responses into cleaner and more consistent Python data structures.

For example, nested commit information is extracted into a flatter structure containing fields such as:

- Commit SHA
- Commit URL
- Author username
- Author name
- Commit message
- Commit date

**4. Data Analytics**

The Analytics Engine operates on the transformed datasets and calculates repository metrics.

Examples include:
- Total number of contributors
- Total contributions
- Average contributions
- Top contributor
- Total collected commits
- Commits grouped by author

**5. Data Export**

The Data Exporter saves the processed datasets into files that can be used by other applications, dashboards, or further analysis workflows.

The supported formats are JSON and CSV.

---

## Project Structure

```text
github-api-analytics/
│
├── src/
│   ├── __init__.py
│   ├── main.py
│   │
│   ├── api/
│   │   ├── __init__.py
│   │   └── github_client.py
│   │
│   └── data/
│       ├── __init__.py
│       ├── collector.py
│       ├── transformer.py
│       ├── exporter.py
│       └── analytics.py
│
├── tests/
│   ├── test_analytics.py
│   ├── test_data_transformer.py
│   ├── test_exporter.py
│   ├── test_github_client.py
│   └── test_pipeline.py
│
├── data/
│   ├── repository.json
│   └── contributors.csv
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

### Source Code Organization

**`src/api/`**

Contains the API communication layer.

`github_client.py` provides a reusable client responsible for interacting with GitHub REST API endpoints.

**`src/data/`**

Contains the data processing and analytics components.

- `collector.py`: Retrieves data from GitHub.
- `transformer.py`: Cleans and restructures API responses.
- `analytics.py`: Calculates analytical metrics.
- `exporter.py`: Saves processed datasets.

**`src/main.py`**

Provides the command-line entry point and coordinates the application workflow.

**`tests/`**

Contains automated tests for the individual components and the integrated data pipeline.

**`data/`**

Stores generated JSON and CSV outputs.

---

## Technologies

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| GitHub REST API | External data source |
| Requests | HTTP communication |
| python-dotenv | Environment variable management |
| JSON | Structured data export |
| CSV | Tabular data export |
| Pytest | Automated testing |
| Git | Version control |

---

## Requirements

- Python 3.10+
- Git
- A GitHub account
- A GitHub Personal Access Token

---

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Mahan013Amiri/github-repository-analytics.git

cd github-repository-analytics
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Virtual Environment

**Windows (PowerShell):**

```powershell
.venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

The application uses `python-dotenv` to load credentials from a local `.env` file.

First, create your `.env` file using the provided example.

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

The token is used to authenticate requests to the GitHub REST API.

**Security Notes:**

- Never commit your `.env` file.
- Never expose your GitHub token in source code or public repositories.
- The `.env` file is excluded through `.gitignore`.
- The `.env.example` file is a configuration template and must not contain real credentials.

---

## Usage

Run the application from the project root using the following command:

```bash
python -m src.main --repo psf/requests
```

The `--repo` argument accepts a repository identifier in the following format:

```text
owner/repository
```

For example:

```bash
python -m src.main --repo pandas-dev/pandas
```

Replace the repository identifier with the GitHub repository you want to analyze.

---

## Analytics Metrics

The analytics engine generates the following metrics:

| Metric | Description |
|---|---|
| Total Contributors | Number of contributors returned by the contributors endpoint |
| Total Contributions | Sum of the contribution counts returned for contributors |
| Average Contributions | Average contribution count per collected contributor |
| Top Contributor | Contributor with the highest reported contribution count |
| Total Commits | Number of commits collected by the application |
| Commits by Author | Number of collected commits grouped by GitHub author username |

**Note:** These metrics describe the data collected from the GitHub API. In particular, commit counts depend on the commit history returned by the API and the collection parameters.

---

## Data Export

The application generates two output files:

```text
data/
├── repository.json
└── contributors.csv
```

### repository.json

Contains the transformed repository dataset, including:

- Repository metadata
- Contributors
- Commits

### contributors.csv

Contains structured contributor information in tabular format.

These files can be used for further data analysis, visualization, reporting, or integration with other data processing workflows.

---

## Testing

The project uses Pytest for automated testing.

Run all tests:

```bash
pytest -v
```

The test suite covers:

- GitHub API client functionality
- Request error handling
- Retry and rate-limit behavior
- Pagination
- Response caching
- Data transformation
- JSON and CSV export
- Analytics calculations
- End-to-end data pipeline

**Current Test Status:** 28 passing tests.

---

## Design Principles

The project follows several software engineering principles:

**Separation of Concerns**

Each module is responsible for a specific part of the application workflow.

**Reusability**

The API client and data processing components are implemented as reusable classes.

**Maintainability**

Separating collection, transformation, analytics, and export makes future modifications easier.

**Reliability**

Timeouts, exception handling, retry mechanisms, and caching improve the reliability of API communication.

**Testability**

Components are designed to be tested independently as well as through the integrated pipeline.

---

## Future Improvements

Potential extensions for the project include:

- Repository activity trends over time.
- Commit frequency analysis.
- Contributor activity timelines.
- Interactive analytics dashboards.
- Additional export formats such as Excel and Parquet.
- Database integration.
- Scheduled data collection.
- Comparative analysis between multiple repositories.

---

## Project Status

The core GitHub data collection, transformation, analytics, and export pipeline has been implemented.

The project currently includes:

- GitHub API integration
- Authentication and security configuration
- Pagination and caching
- Error handling and retry mechanisms
- Data transformation
- JSON and CSV export
- Repository analytics
- Automated testing

**Test Suite: 28 passing tests.**

---

## License

No license has been specified yet.
