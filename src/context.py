
from datetime import date
from pathlib import Path

from dworshak_env import DworshakEnv

env = DworshakEnv()

APP_DIR = Path.home() / ".xlimsprep"

IMPORTS_DIR = APP_DIR / "imports"
EXPORTS_DIR = APP_DIR / "exports"
CONFIGS_DIR = APP_DIR / "configs"
ENV_BACKUPS_DIR = APP_DIR / "env_backups"

IMPORT_DIR_DEFAULT = IMPORTS_DIR / "default"
EXPORT_DIR_DEFAULT = EXPORTS_DIR / "default"
CONFIG_DIR_DEFAULT = CONFIGS_DIR / "default"
EXPORT_DIR_DATED = EXPORTS_DIR / f"{date.today():%Y%m%d}"


def get_env_bool(key: str, default: bool = False) -> bool:
    value = env.get(key, default=str(default))

    if isinstance(value, bool):
        return value

    value = str(value).strip().lower()

    if value in ("true", "1", "yes", "on"):
        return True
    if value in ("false", "0", "no", "off"):
        return False

    raise ValueError(f"Invalid Boolean value for {key}: {value!r}")


def get_directory(
    *,
    use_absolute: bool,
    absolute_path: str | None,
    parent_dir: Path,
    directory_name: str | None,
    default_dir: Path,
) -> Path:
    if use_absolute:
        if not absolute_path or not absolute_path.strip():
            raise ValueError("Absolute directory path is required.")

        path = Path(absolute_path).expanduser()

        if not path.is_absolute():
            raise ValueError(f"Expected an absolute path: {path}")

        return path.resolve()

    if directory_name is None or not directory_name.strip():
        return default_dir.resolve()

    path = Path(directory_name).expanduser()

    if path.is_absolute() or len(path.parts) != 1 or path.name in (".", ".."):
        raise ValueError(
            f"Expected a single relative directory name, got: {directory_name!r}"
        )

    return (parent_dir / path).resolve()


USE_IMPORT_ABSOLUTE_PATH = get_env_bool("USE_IMPORT_ABSOLUTE_PATH")

IMPORT_DIR = get_directory(
    use_absolute=USE_IMPORT_ABSOLUTE_PATH,
    absolute_path=env.get("IMPORT_ABSOLUTE_DIR_PATH"),
    parent_dir=IMPORTS_DIR,
    directory_name=env.get("IMPORT_DIR_NAME"),
    default_dir=IMPORT_DIR_DEFAULT,
)

USE_EXPORT_ABSOLUTE_PATH = get_env_bool("USE_EXPORT_ABSOLUTE_PATH")
USE_EXPORTS_DIR_DATED = get_env_bool("USE_EXPORTS_DIR_DATED")

EXPORT_DIR = get_directory(
    use_absolute=USE_EXPORT_ABSOLUTE_PATH,
    absolute_path=env.get("EXPORT_ABSOLUTE_DIR_PATH"),
    parent_dir=EXPORTS_DIR,
    directory_name=(
        f"{date.today():%Y%m%d}"
        if USE_EXPORTS_DIR_DATED and not USE_EXPORT_ABSOLUTE_PATH
        else env.get("EXPORT_DIR_NAME")
    ),
    default_dir=(
        EXPORT_DIR_DATED
        if USE_EXPORTS_DIR_DATED and not USE_EXPORT_ABSOLUTE_PATH
        else EXPORT_DIR_DEFAULT
    ),
)

CONFIG_DIR = get_directory(
    use_absolute=False,
    absolute_path=None,
    parent_dir=CONFIGS_DIR,
    directory_name=env.get("CONFIG_DIR_NAME"),
    default_dir=CONFIG_DIR_DEFAULT,
)

APP_DIR.mkdir(parents=True, exist_ok=True)
IMPORT_DIR.mkdir(parents=True, exist_ok=True)
EXPORT_DIR.mkdir(parents=True, exist_ok=True)
CONFIG_DIR.mkdir(parents=True, exist_ok=True)

