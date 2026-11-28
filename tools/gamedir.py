# module containing constants about game directory
#
# VER: py27

import os

_REPO_ROOT = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
REL_PATH_GAME = os.path.join(_REPO_ROOT, "Monika After Story", "game") + os.sep
REL_PATH_DEV = os.path.join(REL_PATH_GAME, "dev") + os.sep
