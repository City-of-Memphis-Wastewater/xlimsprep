import shutil
from pathlib import Path


from pathlib import Path

from .bootstrap import initialize_env_file

ROOT_DIR = Path(__file__).resolve().parents[3]
ENV_PATH = ROOT_DIR / ".env"
ENV_TEMPLATE_PATH = Path(__file__).parent / ".env-default"

def initialize_env_file(
    env_path: Path,
    template_path: Path,
) -> Path:
    if env_path.is_file():
        return env_path

    if not template_path.is_file():
        raise FileNotFoundError(
            f"Environment template not found: {template_path}"
        )

    shutil.copy2(template_path, env_path)
    print(f"Created environment file: {env_path}")

    return env_path
