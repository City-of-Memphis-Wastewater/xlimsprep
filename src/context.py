from datetime import date
from pathlib import Path

from dworshak_env import DworshakEnv

env = DworshakEnv()

APP_DIR = Path.home() / ".xlimsprep"
APP_DIR.mkdir(parents=True, exist_ok=True)


def get_env_bool(key: str, default: bool = False) -> bool:
    value = env.get(key, default=str(default)).strip().lower()

    if value in ("true", "1", "yes", "on"):
        return True
    if value in ("false", "0", "no", "off"):
        return False

    raise ValueError(f"Invalid Boolean value for {key}: {value!r}")


def get_directory(
    *,
    use_absolute: bool,
    absolute_path: str | None,
    directory_name: str | None,
    default_name: str,
) -> Path:
    if use_absolute:
        if not absolute_path or not absolute_path.strip():
            raise ValueError("Absolute directory path is required.")

        path = Path(absolute_path).expanduser()

        if not path.is_absolute():
            raise ValueError(f"Expected an absolute path: {path}")

        return path.resolve()

    name = directory_name if directory_name and directory_name.strip() else default_name

    path = Path(name).expanduser()

    if path.is_absolute():
        raise ValueError(f"Expected a relative directory name: {name}")

    return (APP_DIR / path).resolve()


USE_IMPORT_ABSOLUTE_PATH = get_env_bool("USE_IMPORT_ABSOLUTE_PATH")

IMPORT_DIR = get_directory(
    use_absolute=USE_IMPORT_ABSOLUTE_PATH,
    absolute_path=env.get("IMPORT_ABSOLUTE_DIR_PATH"),
    directory_name=env.get("IMPORT_DIR_NAME"),
    default_name="imports",
)

USE_EXPORT_ABSOLUTE_PATH = get_env_bool("USE_EXPORT_ABSOLUTE_PATH")

if USE_EXPORT_ABSOLUTE_PATH:
    EXPORT_DIR = get_directory(
        use_absolute=True,
        absolute_path=env.get("EXPORT_ABSOLUTE_DIR_PATH"),
        directory_name=None,
        default_name="exports",
    )
else:
    USE_EXPORTS_DIR_DATED = get_env_bool("USE_EXPORTS_DIR_DATED")

    EXPORT_DIR = get_directory(
        use_absolute=False,
        absolute_path=None,
        directory_name=(
            f"exports_{date.today():%Y%m%d}"
            if USE_EXPORTS_DIR_DATED
            else env.get("EXPORT_DIR_NAME")
        ),
        default_name="exports",
    )

IMPORT_DIR.mkdir(parents=True, exist_ok=True)
EXPORT_DIR.mkdir(parents=True, exist_ok=True)
