import os
from pathlib import Path
import check50

EXPECTED_FOLDER = "website"

@check50.check()
def in_right_folder():
    """submitted from the correct directory"""
    pwd = os.environ.get("PWD", "")
    actual_folder = Path(pwd).name
    if actual_folder != EXPECTED_FOLDER:
        raise check50.Failure(
            f"Expected to be in folder '{EXPECTED_FOLDER}' not {actual_folder}.",
            help=f"Navigate to your {EXPECTED_FOLDER} folder and try again."
        )

@check50.check(in_right_folder)
def submitted():
    """Homepage files submitted"""
    pass
