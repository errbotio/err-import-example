import importlib.metadata
import shutil
import sys
from pathlib import Path

import pytest
from errbot import BotPlugin
from errbot.plugin_info import PluginInfo
from errbot.utils import entry_point_plugins, find_roots

from import_example.common import addition

pytest_plugins = ["errbot.backends.test"]


class TestPackaging:
    @pytest.mark.parametrize(
        ("ep_name", "cls_name"),
        [
            ("pluga", "PluginA"),
            ("plugb", "PluginB"),
        ],
    )
    def test_entry_points_registered(self, ep_name, cls_name):
        eps = importlib.metadata.entry_points(group="errbot.plugins")
        names = [ep.name for ep in eps]
        assert ep_name in names

        ep = next(ep for ep in eps if ep.name == ep_name)
        plugin_cls = ep.load()
        assert plugin_cls.__name__ == cls_name

    @pytest.mark.parametrize("plug_filename", ["a.plug", "b.plug"])
    def test_entry_point_discovers_plug_files(self, plug_filename):
        paths = entry_point_plugins("errbot.plugins")
        plug_files = [Path(p) / plug_filename for p in paths if (Path(p) / plug_filename).exists()]
        assert plug_files, f"Expected {plug_filename} to be discoverable via errbot.plugins entry point"

    def test_repo_root_discovers_plug_files(self):
        repo_root = Path(__file__).resolve().parent.parent
        roots = find_roots(str(repo_root))
        assert str(repo_root / "src" / "import_example" / "pluga") in roots
        assert str(repo_root / "src" / "import_example" / "plugb") in roots

    def test_repo_root_fallback_import_without_installed_package(self, tmp_path, monkeypatch):
        repo_root = Path(__file__).resolve().parent.parent
        shutil.copytree(repo_root / "src", tmp_path / "src")

        loaded_modules = [
            name for name in sys.modules if name == "import_example" or name.startswith("import_example.")
        ]
        for mod_name in loaded_modules:
            monkeypatch.delitem(sys.modules, mod_name)
        monkeypatch.setattr(
            sys,
            "path",
            [p for p in sys.path if not (Path(p) / "import_example").exists()],
        )

        plug_a = PluginInfo.load(tmp_path / "src" / "import_example" / "pluga" / "a.plug")
        plug_b = PluginInfo.load(tmp_path / "src" / "import_example" / "plugb" / "b.plug")

        classes_a = plug_a.load_plugin_classes("errbot.test_repo_fallback", BotPlugin)
        classes_b = plug_b.load_plugin_classes("errbot.test_repo_fallback", BotPlugin)

        assert [name for name, _ in classes_a] == ["PluginA"]
        assert [name for name, _ in classes_b] == ["PluginB"]
        assert str(tmp_path / "src") in sys.path
        expected_common = (tmp_path / "src" / "import_example" / "common" / "__init__.py").resolve()
        assert Path(sys.modules["import_example.common"].__file__).resolve() == expected_common


class TestCommonHelpers:
    @pytest.mark.parametrize(
        ("left", "right", "expected"),
        [
            (2, 2, 4),
            (3, 3, 6),
            (-1, 5, 4),
            (0, 0, 0),
            (1.5, 2.5, 4.0),
        ],
    )
    def test_addition(self, left, right, expected):
        assert addition(left, right) == expected


class TestImportExampleCommands:
    def test_plugins_load_and_show_in_status(self, testbot):
        testbot.push_message("!status plugins")
        status = testbot.pop_message()
        assert "A" in status
        assert "B" in status

    def test_plugin_a_command(self, testbot):
        testbot.push_message("!a")
        assert testbot.pop_message() == "yeah I am A and I know how to add 2+2=4"

    def test_plugin_b_command(self, testbot):
        testbot.push_message("!b")
        assert testbot.pop_message() == "yeah I am B and I know how to add 3+3=6"

    def test_plugins_share_common_module(self, testbot):
        plugin_a = testbot.bot.plugin_manager.plugins["A"]
        plugin_b = testbot.bot.plugin_manager.plugins["B"]
        mod_a = sys.modules[plugin_a.__class__.__module__]
        mod_b = sys.modules[plugin_b.__class__.__module__]
        assert mod_a.addition is mod_b.addition
        assert mod_a.addition is addition
