import check50

EXPECTED_FOLDER = "website"

@check50.check()
def in_right_folder():
    """submitted from the correct directory"""
    actual_folder = check50.internal.run_dir.name
    if actual_folder != EXPECTED_FOLDER:
        raise check50.Failure(
            f"Expected to be in folder '{EXPECTED_FOLDER}', but you ran this from '{actual_folder}'.",
            help=f"Run `cd ~/{EXPECTED_FOLDER}` (or navigate to your {EXPECTED_FOLDER} folder) and try again."
        )

@check50.check(in_right_folder)
def submitted():
    """Homepage files submitted"""
    pass
