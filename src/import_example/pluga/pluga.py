"""Example Errbot plugin A importing from a shared common module."""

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


class PluginA(BotPlugin):
    """Example plugin A."""

    @botcmd
    def a(self, msg, args):
        """Test command demonstrating shared module import."""
        return f"yeah I am A and I know how to add 2+2={addition(2, 2)}"
