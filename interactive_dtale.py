"""Launch D-Tale for interactive EDA on the sales dataset.

Run this script after installing pandas and dtale in the dtale_env virtual
environment. It loads sales_data.csv, starts D-Tale, opens the browser, and
prints the URL for manual access.
"""

from __future__ import annotations

from importlib import metadata
from pathlib import Path

import pandas as pd


DATA_FILE = Path("sales_data.csv")
REQUIRED_PACKAGES = {
    "pandas": "2.0.0",
    "dtale": "3.10.0",
}


def version_tuple(version: str) -> tuple[int, ...]:
    """Return numeric version parts for simple minimum-version checks."""
    cleaned_parts = []
    for part in version.replace("-", ".").split("."):
        if part.isdigit():
            cleaned_parts.append(int(part))
        else:
            digits = "".join(character for character in part if character.isdigit())
            if digits:
                cleaned_parts.append(int(digits))
        if len(cleaned_parts) == 3:
            break
    return tuple(cleaned_parts)


def verify_library_versions() -> None:
    """Confirm the required packages are installed at compatible versions."""
    print("Verifying library versions...")

    for package_name, minimum_version in REQUIRED_PACKAGES.items():
        installed_version = metadata.version(package_name)
        if version_tuple(installed_version) < version_tuple(minimum_version):
            raise RuntimeError(
                f"{package_name}>={minimum_version} is required, "
                f"but {installed_version} is installed."
            )
        print(f"OK: {package_name} {installed_version}")


def load_sales_data(file_path: Path = DATA_FILE) -> pd.DataFrame:
    """Load sales_data.csv into a pandas DataFrame with helpful errors."""
    print(f"Loading dataset from {file_path}...")

    if not file_path.exists():
        raise FileNotFoundError(
            f"{file_path} was not found. Run generate_sales_data.py first."
        )

    data = pd.read_csv(file_path, parse_dates=["date"])
    print(
        f"Dataset loaded successfully with {len(data):,} rows "
        f"and {len(data.columns)} columns."
    )
    return data


def get_dtale_url(instance: object) -> str:
    """Return the D-Tale URL across compatible D-Tale versions."""
    if hasattr(instance, "main_url"):
        main_url = getattr(instance, "main_url")
        return main_url() if callable(main_url) else str(main_url)

    if hasattr(instance, "_main_url"):
        return str(getattr(instance, "_main_url"))

    return "http://localhost:40000"


def launch_dtale(data: pd.DataFrame) -> str:
    """Launch D-Tale in a browser and return the interface URL."""
    import dtale

    print("Launching D-Tale interactive EDA interface...")
    instance = dtale.show(data, open_browser=True)
    url = get_dtale_url(instance)
    print("D-Tale launched successfully.")
    print(f"Access the interface at: {url}")
    return url


def wait_for_user() -> None:
    """Keep the Python process alive while the user explores D-Tale."""
    try:
        input("Press Enter to stop this script after you finish using D-Tale...")
    except EOFError:
        print("No interactive input stream detected; D-Tale launch completed.")


def main() -> None:
    """Run the D-Tale launch workflow."""
    try:
        verify_library_versions()
        sales_data = load_sales_data()
        launch_dtale(sales_data)
        wait_for_user()
    except (
        FileNotFoundError,
        ImportError,
        RuntimeError,
        ValueError,
        metadata.PackageNotFoundError,
    ) as error:
        print(f"Failed to launch D-Tale: {error}")
        raise


if __name__ == "__main__":
    main()
