import pathlib
import shutil

import appdirs


def get_cache_dir(tshark_version) -> pathlib.Path:
    cache_dir = pathlib.Path(appdirs.user_cache_dir(appname="pyshark", version=tshark_version))
    if not cache_dir.exists():
        cache_dir.mkdir(parents=True)
    return cache_dir


def cache_disk_usage(tshark_version) -> int:
    """Return total bytes used by all files under the cache directory.

    Returns 0 when the directory does not exist or is empty.
    """
    cache_dir = pathlib.Path(appdirs.user_cache_dir(appname="pyshark", version=tshark_version))
    if not cache_dir.exists():
        return 0
    return sum(p.stat().st_size for p in cache_dir.rglob("*") if p.is_file())


def clear_cache(tshark_version=None):
    shutil.rmtree(get_cache_dir(tshark_version))
