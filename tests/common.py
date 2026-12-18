import os
import subprocess
from pathlib import Path

HERE = os.path.dirname(__file__)
RESOURCES_DIR = Path(f"{HERE}/resources")

CLONE_CONFIGS = {
    # ACCESS-OM2, branch: dev-1deg_jra55_ryf
    "om2-1deg": {
        "repo_url": "https://github.com/ACCESS-NRI/access-om2-configs.git",
        "branch": "dev-1deg_jra55_ryf",
        "commit": "261f3ea",
    },
    # ACCESS-OM2, branch: dev-025deg_jra55_iaf_bgc
    "om2-025deg": {
        "repo_url": "https://github.com/ACCESS-NRI/access-om2-configs.git",
        "branch": "release-025deg_jra55_iaf",
        "commit": "28acc02",
    },
    # ACCESS-OM3, branch: dev-MC_100km_jra_ryf
    "om3-100km": {
        "repo_url": "https://github.com/ACCESS-NRI/access-om3-configs.git",
        "branch": "dev-MC_100km_jra_ryf",
        "commit": "e127dbe",
    },
    # ACCESS-OM3, branch: dev-MCW_100km_jra_ryf
    "om3-100km-wav": {
        "repo_url": "https://github.com/ACCESS-NRI/access-om3-configs.git",
        "branch": "dev-MCW_100km_era_iaf",
        "commit": "f65fd4a",
    },
    # ACCESS-ESM1.5, branch: release-preindustrial+concentrations
    "esm1p5-prein": {
        "repo_url": "https://github.com/ACCESS-NRI/access-esm1.5-configs.git",
        "branch": "release-preindustrial+concentrations",
        "commit": "1e9f8ec",
    },
    # ACCESS-ESM1.6, branch: dev-amip
    "esm1p6-amip": {
        "repo_url": "https://github.com/ACCESS-NRI/access-esm1.6-configs.git",
        "branch": "dev-amip",
        "commit": "df7cf24",
    },
    # ACCESS-ESM1.6, branch: release-preindustrial+concentrations
    "esm1p6-piCtrl": {
        "repo_url": "https://github.com/ACCESS-NRI/access-esm1.6-configs.git",
        "branch": "release-piControl",
        "commit": "bc8db5b",
    },
}

PAYU_TIMINGS = {
    "payu_start_time": "2026-12-01T15:14:50.748807",
    "payu_setup_duration_seconds": 47.5,
    "payu_model_run_duration_seconds": 6666.0,
    "payu_run_duration_seconds": 7777.0,
    "payu_archive_duration_seconds": 8.0,
    "payu_finish_time": "2026-12-01T17:25:25.998807",
    "payu_total_duration_seconds": 7835.25,
}


PAYU_TIMINGS_2 = {
    "payu_start_time": "2026-12-01T15:14:50.748807",
    "payu_setup_duration_seconds": 47.5,
    "payu_model_run_duration_seconds": 6066.0,
    "payu_run_duration_seconds": 7077.0,
    "payu_archive_duration_seconds": 6.0,
    "payu_finish_time": "2026-12-01T17:25:25.998807",
    "payu_total_duration_seconds": 7035.25,
}


def clone_config_repo(config_name, config_dir):
    """Clone necessary config files from a designated branch of a git repository.
    Parameters:
    ----------
    config_name (str): model and branch of the config to clone, which should be a key of CLONE_CONFIGS
    config_dir (Path): the directory to clone the config files into

    Returns:
    ----------
    branch (str): branch name where the config files are cloned from
    """
    branch = CLONE_CONFIGS[config_name]["branch"]

    # Clone the repository with specified branch
    clone_cmd = f"git clone --branch {CLONE_CONFIGS[config_name]['branch']} --single-branch {CLONE_CONFIGS[config_name]['repo_url']} {config_dir.name}"
    try:
        subprocess.run(clone_cmd, cwd=config_dir.parent, shell=True, check=True)
    except subprocess.CalledProcessError as e:
        print(f"Error cloning repository: {e}")
        raise

    # reset to the specific commit for version control
    cmds = [
        f"git reset --hard {CLONE_CONFIGS[config_name]['commit']}",
    ]
    try:
        for cmd in cmds:
            subprocess.run(cmd, cwd=config_dir, shell=True, check=True)
    except subprocess.CalledProcessError as e:
        print(f"Error resetting commit: {e}")
        raise

    return branch
