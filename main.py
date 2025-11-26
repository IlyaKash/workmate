import argparse
import csv
import sys

from tabulate import tabulate

from report_app.report_factory import ReportFactory


def read_csv_files(file_paths: list[str]) -> list[dict]:
    """
    Читает данные из файла.
    """
    all_data = []

    for file_path in file_paths:
        try:
            with open(file_path, encoding="utf-8") as f:
                reader = csv.DictReader(f)
                all_data.extend(list(reader))
        except FileNotFoundError:
            print(f"Error file {file_path} not found", file=sys.stderr)
            sys.exit(1)
        except Exception as e:
            print(f"Error reading file {file_path}: {str(e)}", file=sys.stderr)
            sys.exit(1)
    return all_data


def get_params():
    parser = argparse.ArgumentParser(description="Generate reports from CSV files")
    parser.add_argument(
        "--files", nargs="+", required=True, help="csv files for reporting"
    )
    parser.add_argument("--report", type=str, required=True, help="report type")
    args = parser.parse_args()
    return args


def main():
    args = get_params()
    data = read_csv_files(args.files)

    if not data:
        print("No data found")
        return

    try:
        report_generator = ReportFactory.create_report(args.report)
        result = report_generator.generate(data)

        if result:
            print(tabulate(result, headers="keys", tablefmt="grid"))
        else:
            print("No data to display")
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
