import shutil
import time
from pathlib import Path

from .context import ENV_BACKUPS_DIR


def backup_env_file() -> Path | None:
    env_path = Path(__file__).resolve().parent.parent / ".env"

    if not env_path.is_file():
        print(f"Environment file not found: {env_path}")
        return None

    ENV_BACKUPS_DIR.mkdir(parents=True, exist_ok=True)

    timestamp = int(time.time())
    backup_path = ENV_BACKUPS_DIR / f".env-{timestamp}"

    shutil.copy2(env_path, backup_path)

    print(f"Backed up environment file: {backup_path}")
    return backup_path
