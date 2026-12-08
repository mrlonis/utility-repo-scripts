"""configupdater utility functions."""

from os import getenv
from pathlib import Path

from configupdater import ConfigUpdater


def create_config_updater() -> ConfigUpdater:
    """Create an INI editor with the settings used by the setup scripts."""
    # Pylint misses the __len__ implementation inherited from ConfigUpdater's Container.
    # pylint: disable-next=abstract-class-instantiated
    return ConfigUpdater(allow_no_value=True, space_around_delimiters=False)


def load_ini_file(debug: bool, exists: bool, filename: str, sample: str) -> ConfigUpdater:
    """Load an ini file or create it from a sample."""
    data = create_config_updater()

    if exists:
        if debug:
            print(f"{filename} already exists...")
            print(f"Loading {filename}...")
        pwd = getenv("PWD")
        if pwd is None:
            raise RuntimeError("PWD environment variable is not set.")
        filepath = f"{pwd}/{filename}"
        if debug:
            print(f"filepath: {filepath}")
        data.read(Path(filepath).resolve())
    else:
        if debug:
            print(f"{filename} doesn't exists...")
            print(f"Creating {filename} from sample...")
        data.read_string(sample)

    return data
