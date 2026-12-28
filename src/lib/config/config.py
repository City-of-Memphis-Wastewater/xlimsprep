import toml
from pathlib import Path

from ..environment.context import CONFIG_DIR


EXAMPLE_SKIP_LIST = '''\
skip_parameters = [
    "EXAMPLE WITHOUT UNIT"
]
'''

EXAMPLE_SHOW_PARAMETER = """\
show_parameter_lists = false
"""


def load_or_create_config(filename: str, example: str) -> dict:
    config_path = CONFIG_DIR / filename

    if not config_path.is_file():
        CONFIG_DIR.mkdir(parents=True, exist_ok=True)
        config_path.write_text(example, encoding="utf-8")
        print(f"Created config file: {config_path}")

    return toml.load(config_path)


def get_skip_list_from_exclude_parameters_toml() -> list[str]:
    config = load_or_create_config(
        "exclude_parameters.toml",
        EXAMPLE_SKIP_LIST,
    )
    return config["skip_parameters"]


def config_show_parameter_list() -> bool:
    config = load_or_create_config(
        "show_parameter_lists.toml",
        EXAMPLE_SHOW_PARAMETER,
    )
    return config["show_parameter_lists"]
