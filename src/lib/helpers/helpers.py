import inspect
from pathlib import Path

from ..environment.context import EXPORT_DIR, IMPORT_DIR


def get_csv_filepaths_in_imports() -> list[Path]:
    return sorted(f.resolve() for f in IMPORT_DIR.glob("*.csv") if f.is_file())


def convert_filename_to_title(filename: Path | str) -> str:
    filename = Path(filename)
    name = filename.stem.replace("_xlims", "")
    return name.replace("_", " ").title()


def convert_csv_import_path_to_png_export_path(
    csv_path: Path,
) -> Path:
    return EXPORT_DIR / csv_path.with_suffix(".png").name


def convert_csv_import_filepath_to_csv_export_filepath(
    csv_path: Path,
) -> Path:
    return EXPORT_DIR / csv_path.with_suffix(".csv").name


def test_get_csv_filepaths_in_imports():
    # Example usage
    print("Get CSV files in imports dir")
    print("\nFiles:")
    for csv_file in get_csv_filepaths_in_imports():
        print(csv_file.name)
        print(convert_filename_to_title(filename=csv_file.name))

    print("\nEND\n")


if __name__ == "__main__":
    test_get_csv_filepaths_in_imports()
