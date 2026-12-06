import csv
import json


class GitHubDataExporter:

    def export_json(self, data, output_file):

        with open(
            output_file,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                data,
                file,
                ensure_ascii=False,
                indent=4
            )

    def export_contributors_csv(
        self,
        contributors,
        output_file
    ):

        if not contributors:
            return

        fieldnames = contributors[0].keys()

        with open(
            output_file,
            "w",
            encoding="utf-8",
            newline=""
        ) as file:

            writer = csv.DictWriter(
                file,
                fieldnames=fieldnames
            )

            writer.writeheader()
            writer.writerows(contributors)