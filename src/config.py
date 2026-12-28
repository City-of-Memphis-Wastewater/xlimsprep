import toml
import sys
from pathlib import Path
from .context import CONFIG_DIR

def get_skip_list_from_exclude_parameters_toml():
    config_path = CONFIG_DIR / "exclude_parameters.toml"
    if not Path(config_path).exists():
        print(f"Config file path not found: {config_path}")
        #sys.exit(0)
        return []
    config = toml.load(config_path.resolve())
    skip_list = config["skip_parameters"]
    return skip_list

def config_show_parameter_list():
    config_path = CONFIG_DIR / "show_parameter_lists.toml"
    if not Path(config_path).exists():
        print(f"Config file path not found: {config_path}")
        #sys.exit(0)
        return []
    config = toml.load(config_path.resolve())
    show_parameter_lists = bool(config["show_parameter_lists"])
    return show_parameter_lists
