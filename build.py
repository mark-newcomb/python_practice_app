#   -*- coding: utf-8 -*-
from pybuilder.core import use_plugin, init

use_plugin("python.core")
use_plugin("pypi:pybuilder_pytest")
use_plugin("python.flake8")
use_plugin("python.distutils")


name = "python_practice_app"
default_task = "publish"


@init
def set_properties(project):
    pass
