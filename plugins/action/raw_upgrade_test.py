#!/usr/bin/python

# Regression tests for the raw_upgrade action plugin.
#
# Verifies that an empty /tmp/images directory fails cleanly with
# FailedActivationException instead of crashing with IndexError.

from unittest.mock import MagicMock, patch

import pytest
from ansible.plugins.action import ActionBase

from raw_upgrade import ActionModule, FailedActivationException


def _run_with_images(image_lines):
    mod = ActionModule.__new__(ActionModule)
    mod._task = MagicMock(args={"retries": 1, "delay": 0})
    mod._low_level_execute_command = MagicMock(
        return_value={"stdout_lines": image_lines, "stdout": ""})
    with patch.object(ActionBase, "run", return_value={}):
        return mod.run()


def test_empty_images_dir_fails_cleanly():
    with pytest.raises(FailedActivationException,
                       match="No image file is present in /tmp/images"):
        _run_with_images([])


def test_multiple_images_still_fail():
    with pytest.raises(FailedActivationException,
                       match="More than one file is present in /tmp/images"):
        _run_with_images(["image-1.img", "image-2.img"])
