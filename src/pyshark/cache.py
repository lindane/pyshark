import pathlib
import shutil

import appdirs


def get_cache_dir(tshark_version) -> pathlib.Path:
    cache_dir = pathlib.Path(appdirs.user_cache_dir(appname="pyshark", version=tshark_version))
    if not cache_dir.exists():
        cache_dir.mkdir(parents=True)
    return cache_dir


def cache_disk_usage(tshark_version) -> int:
    cache_dir = pathlib.Path(appdirs.user_cache_dir(appname="pyshark", version=tshark_version))
    if not cache_dir.exists():
        return 0
    return sum(f.stat().st_size for f in cache_dir.rglob('*') if f.is_file())


def clear_cache(tshark_version=None):
    shutil.rmtree(get_cache_dir(tshark_version))
