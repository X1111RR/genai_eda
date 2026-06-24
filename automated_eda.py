"""Run automated EDA reports for the sample sales dataset.

This script loads sales_data.csv, creates a YData Profiling report, and creates
a Sweetviz report using revenue as the target variable.
"""

from __future__ import annotations

import re
from importlib import metadata
from pathlib import Path

import pandas as pd


DATA_FILE = Path("sales_data.csv")
YDATA_REPORT_FILE = Path("ydata_report.html")
SWEETVIZ_REPORT_FILE = Path("sweetviz_report.html")

REQUIRED_PACKAGES = {
    "pandas": "2.0.0",
    "ydata-profiling": "4.6.0",
    "sweetviz": "2.3.0",
}


def parse_version(version: str) -> tuple[int, ...]:
    """Convert a version string into comparable integer parts."""
    return tuple(int(part) for part in re.findall(r"\d+", version)[:3])


def verify_library_versions() -> None:
    """Confirm required libraries are installed at compatible versions."""
    print("Verifying library versions...")

    for package_name, minimum_version in REQUIRED_PACKAGES.items():
        installed_version = metadata.version(package_name)

        if parse_version(installed_version) < parse_version(minimum_version):
            raise RuntimeError(
                f"{package_name}>={minimum_version} is required, "
                f"but {installed_version} is installed."
            )

        print(f"OK: {package_name} {installed_version}")


def load_sales_data(file_path: Path = DATA_FILE) -> pd.DataFrame:
    """Load the sales dataset into a pandas DataFrame."""
    print(f"Loading dataset from {file_path}...")

    if not file_path.exists():
        raise FileNotFoundError(
            f"{file_path} was not found. Run generate_sales_data.py first."
        )

    data = pd.read_csv(file_path, parse_dates=["date"])
    print(f"Dataset loaded successfully with {len(data):,} rows.")
    return data


def create_ydata_report(data: pd.DataFrame) -> None:
    """Create and save a minimal YData Profiling report."""
    from ydata_profiling import ProfileReport

    print("Creating YData Profiling report...")
    report = ProfileReport(
        data,
        title="Sales Dataset EDA Report",
        minimal=True,
    )
    report.to_file(YDATA_REPORT_FILE)
    print(f"YData report saved as {YDATA_REPORT_FILE}.")


def create_sweetviz_report(data: pd.DataFrame) -> None:
    """Create and save a Sweetviz report using revenue as the target."""
    import sweetviz as sv

    print("Creating Sweetviz report...")
    report = sv.analyze(data, target_feat="revenue")
    report.show_html(str(SWEETVIZ_REPORT_FILE), open_browser=False)
    print(f"Sweetviz report saved as {SWEETVIZ_REPORT_FILE}.")


def main() -> None:
    """Run all automated EDA steps with clear progress messages."""
    try:
        verify_library_versions()
        sales_data = load_sales_data()
        create_ydata_report(sales_data)
        create_sweetviz_report(sales_data)
        print("Automated EDA completed successfully.")
    except (
        FileNotFoundError,
        ImportError,
        RuntimeError,
        ValueError,
        metadata.PackageNotFoundError,
    ) as error:
        print(f"Automated EDA failed: {error}")
        raise


if __name__ == "__main__":
    main()
