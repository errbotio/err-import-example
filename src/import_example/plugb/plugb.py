"""Example Errbot plugin B importing from a shared common module."""

import sys
from pathlib import Path

from errbot import BotPlugin, botcmd

try:
    from import_example.common import addition
except ImportError:
    _src_dir = str(Path(__file__).resolve().parents[2])
    if _src_dir not in sys.path:
        sys.path.insert(0, _src_dir)
    from import_example.common import addition


class PluginB(BotPlugin):
    """Example plugin B."""

    @botcmd
    def b(self, msg, args):
        """Test command demonstrating shared module import."""
        return f"yeah I am B and I know how to add 3+3={addition(3, 3)}"
