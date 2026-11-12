
import argparse
import pandas as pd
from rich.console import Console
from rich.table import Table


def main():
    parser = argparse.ArgumentParser(
        description="Server memory monitoring tool"
    )
    parser.add_argument("file", help="Path to the CSV file")
    args = parser.parse_args()

    df = pd.read_csv(args.file)

    # Keep servers with high memory usage and low disk usage
    filtered = df[
        (df["memory"] >= 60) & (df["disk"] < 70)
    ]

    table = Table(title="High Memory and Low Disk Usage Servers")

    for column in filtered.columns:
        table.add_column(column)

    for row in filtered.itertuples(index=False):
        table.add_row(*[str(value) for value in row])

    Console().print(table)

    filtered.to_excel("result.xlsx", index=False)
    print("Saved result.xlsx")


if __name__ == "__main__":
    main()
