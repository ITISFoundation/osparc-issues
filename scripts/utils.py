import argparse
import re
from pathlib import Path

INITIALS_TO_USERNAMES: dict[str, str] = {
    "ANE": "GitHK",
    "APG": "alexpargon",
    "BL": "dyollb",
    "DK": "mrnicegyu11",
    "GCR": "giancarloromeo",
    "IP": "ignapas",
    "JGO": "JavierGOrdonnez",
    "MaG": "mguidon",
    "MB": "bisgaard-itis",
    "MD": "matusdrobuliak66",
    "MEST": "Konohana0608",
    "OM": "odeimaiz",
    "PC": "pcrespov",
    "SAN": "sanderegg",
    "SB": "sbenkler",
    "SCA": "SCA-ZMT",
    "TN": "newton1985",
    "WVG": "wvangeit",
    "YH": "YuryHrytsuk",
}


def validate_version(version: str) -> str:
    pattern = re.compile(r"^\d+\.\d+\.\d+$")
    if not pattern.match(version):
        raise argparse.ArgumentTypeError(
            f"Invalid version format: '{version}'. Expected format: 'X.X.X' where X are numbers."
        )
    return version


def list_folders_in_path(path: Path) -> list[Path]:
    return [x for x in path.glob("*") if x.is_dir()]
