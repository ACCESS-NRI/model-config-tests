# Copyright 2024 ACCESS-NRI and contributors. See the top-level COPYRIGHT file for details.
# SPDX-License-Identifier: Apache-2.0

"""ACCESS-OM3 specific configuration tests"""

import difflib
import io

import pytest
from ruamel.yaml import YAML

from model_config_tests.config_tests.qa.test_config import (
    check_manifest_exes_in_spack_location,
)


@pytest.mark.access_om3
class TestAccessOM3:
    """ACCESS-OM3 Specific configuration and metadata tests"""

    def test_access_om3_manifest_exe_in_release_spack_location(
        self, config, control_path
    ):

        check_manifest_exes_in_spack_location(
            model_module_name="access-om3",
            model_repo_name="ACCESS-OM3",
            control_path=control_path,
            config=config,
        )

    @pytest.mark.parametrize("filename", ["config.yaml", "metadata.yaml"])
    def test_access_om3_yaml_formatted(self, control_path, filename):
        """config.yaml and metadata.yaml should use the whitespace that
        `!update-configs` and payu write, so automated rewrites don't
        produce whitespace-only diffs"""
        path = control_path / filename
        if not path.exists():
            pytest.skip(f"No {path}")

        # Use the same ruamel.yaml settings as `!update-configs`, see
        # https://github.com/ACCESS-NRI/build-cd/blob/v9/scripts/model_config_manifest/prerelease_update.py
        yaml = YAML()
        yaml.preserve_quotes = True
        yaml.representer.add_representer(
            type(None),
            lambda self, _: self.represent_scalar("tag:yaml.org,2002:null", "null"),
        )
        yaml.width = 1000

        # Dump the yaml into text buffer
        text = path.read_text()
        buf = io.StringIO()
        yaml.dump(yaml.load(text), buf)
        # Keep leading blank lines, which payu writes in metadata.yaml
        leading = text[: len(text) - len(text.lstrip("\n"))]
        formatted = leading + buf.getvalue().lstrip("\n")

        diff = "".join(
            difflib.unified_diff(
                text.splitlines(keepends=True),
                formatted.splitlines(keepends=True),
                fromfile=f"{path} (current)",
                tofile=f"{path} (formatted)",
            )
        )
        # Check diff is empty, otherwise print the message
        assert not diff, f"{path} whitespace doesn't match:\n{diff}"

    def test_access_om3_mom_input_matches_parameter_doc(self, control_path):
        """MOM_input, from the model-written header onwards, should be a copy
        of docs/MOM_parameter_doc.short"""
        mom_input = control_path / "MOM_input"
        doc = control_path / "docs" / "MOM_parameter_doc.short"
        if not (mom_input.exists() and doc.exists()):
            pytest.skip(f"No {mom_input} or {doc}")

        header = "! This file was written by the model"
        _, found, body = mom_input.read_text().partition(header)
        assert found, f"'{header}' header not found in {mom_input}"

        diff = "\n".join(
            difflib.unified_diff(
                (found + body).rstrip().splitlines(),
                doc.read_text().rstrip().splitlines(),
                fromfile="MOM_input",
                tofile="docs/MOM_parameter_doc.short",
                lineterm="",
            )
        )
        assert not diff, f"MOM_input doesn't match MOM_parameter_doc.short:\n{diff}"
