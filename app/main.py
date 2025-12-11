import argparse
import csv
from tabulate import tabulate
import app.performance_report
from app.base import get_report


def load_data(paths):
    data = []
    for path in paths:
        with open(path, newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                data.append(row)
    return data


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--files', nargs='+', required=True)
    parser.add_argument('--report', required=True)
    args = parser.parse_args()

    data = load_data(args.files)
    report = get_report(args.report)
    if not report:
        raise ValueError(f'Report {args.report} not found')
    result = report(data)
    print(tabulate(result["table"], headers=result["headers"]))

if __name__ == '__main__':
    main()
