import argparse
from pathlib import Path

from src.data.collector import GitHubDataCollector
from src.data.transformer import GitHubDataTransformer
from src.data.exporter import GitHubDataExporter
from src.data.analytics import GitHubDataAnalytics

def print_analytics_report(analytics_result):

    print("\n" + "=" * 45)
    print("              ANALYTICS REPORT")
    print("=" * 45)

    print(f"Total Contributors       : {analytics_result['total_contributors']:,}")
    print(f"Total Contributions     : {analytics_result['total_contributions']:,}")
    print(f"Average Contributions   : {analytics_result['average_contributions']:.2f}")
    print(f"Top Contributor         : {analytics_result['top_contributor']}")
    print(f"Top Contributor Contributions : {analytics_result['top_contributor_contributions']:,}")
    print(f"Total Commits           : {analytics_result['total_commits']:,}")

    print("\n" + "-" * 45)
    print("          TOP 10 COMMIT AUTHORS")
    print("-" * 45)

    commits_by_author = analytics_result["commits_by_author"]

    top_authors = sorted(
        commits_by_author.items(),
        key=lambda item: item[1],
        reverse=True
    )[:10]

    if not top_authors:
        print("No commit activity found.")
    else:
        for rank, (author, count) in enumerate(top_authors, start=1):
            print(f"{rank:>2}. {author:<25} {count:>6,} commits")

    print("=" * 45)


def main():

    parser = argparse.ArgumentParser(
        description="GitHub Repository Analytics"
    )

    parser.add_argument(
        "--repo",
        required=True,
        help="Repository name in owner/repo format"
    )

    args = parser.parse_args()

    try:
        owner, repo = args.repo.split("/")

        if not owner or not repo:
            raise ValueError

    except ValueError:
        parser.error("Repository must have owner/repo format")

    collector = GitHubDataCollector()
    transformer = GitHubDataTransformer()
    analytics = GitHubDataAnalytics()
    exporter = GitHubDataExporter()

    try:
        print("\n" + "=" * 45)
        print("       GITHUB REPOSITORY ANALYTICS")
        print("=" * 45)

        print("\n[1/4] Collecting Data...")

        raw_data = collector.collect_repository(
            owner,
            repo
        )

        print("\n[2/4] Transforming Data...")

        transformed_data = transformer.transform(
            raw_data
        )

        print("\n[3/4] Running Analytics...")

        analytics_result = analytics.analyze(
            transformed_data["contributors"],
            transformed_data["commits"]
        )

        print_analytics_report(analytics_result)

        print("\n[4/4] Exporting Data...")

        output_dir = Path("data")
        output_dir.mkdir(
            parents=True,
            exist_ok=True
        )

        json_file = output_dir / "repository.json"
        csv_file = output_dir / "contributors.csv"

        exporter.export_json(
            transformed_data,
            json_file
        )

        exporter.export_contributors_csv(
            transformed_data["contributors"],
            csv_file
        )

        print("\n" + "=" * 45)
        print("           EXPORT COMPLETED")
        print("=" * 45)

        print(f"JSON: {json_file}")
        print(f"CSV : {csv_file}")

        print("\n" + "=" * 45)
        print("        REPOSITORY INFORMATION")
        print("=" * 45)

        repository = transformed_data["repository"]

        print(f"Name        : {repository['full_name']}")
        print(f"Description : {repository['description']}")
        print(f"Stars       : {repository['stargazers_count']:,}")
        print(f"Forks       : {repository['forks_count']:,}")
        print(f"Open Issues : {repository['open_issues_count']:,}")
        print(f"Language    : {repository['language']}")
        print(
            f"Contributors: "
            f"{len(transformed_data['contributors']):,}"
        )

        print("\n" + "=" * 45)
        print("             PROCESS FINISHED")
        print("=" * 45)

    except RuntimeError as error:
        print(f"\nAPI Error: {error}")



if __name__ == "__main__":
    main()