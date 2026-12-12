"""Read-only worker inventory. No tool execution or evaluation."""
import argparse
import json
import os
from pathlib import Path
import shutil
import sys


_UNSET = object()
_PROJECT = Path(__file__).parent.parent / "HurricaneParty.uproject"
_MODULE = {"Name": "HurricaneParty", "Type": "Runtime", "LoadingPhase": "Default"}


class Parser(argparse.ArgumentParser):
    def error(self, message):
        # argparse's default error can include private command-line values.
        self.exit(2, "usage: preflight.py --target {fixture,windows}\n")


def file_marker(value, *parts, name=None):
    if not value:
        return None
    try:
        path = Path(value, *parts)
        if name and path.name.casefold() != name.casefold():
            return None
        return path if path.is_file() else None
    except (OSError, ValueError, TypeError, OverflowError):
        return None


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key")
        result[key] = value
    return result


def reject_constant(value):
    raise ValueError("invalid JSON constant")


def metadata(path):
    if path is None:
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8-sig"),
                          object_pairs_hook=unique_object,
                          parse_constant=reject_constant)
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError, TypeError, RecursionError, OverflowError):
        return {}


def integer_field(data, key, expected):
    value = data.get(key)
    return type(value) is int and value == expected


def project_marker(data):
    if not (integer_field(data, "FileVersion", 3)
            and data.get("EngineAssociation") == "5.8"
            and data.get("Modules") == [_MODULE]):
        return False
    plugins = data.get("Plugins")
    if not isinstance(plugins, list):
        return False
    seen = set()
    enabled = set()
    for plugin in plugins:
        if not isinstance(plugin, dict):
            return False
        name = plugin.get("Name")
        if not isinstance(name, str) or not name.strip() or name.casefold() in seen:
            return False
        seen.add(name.casefold())
        if type(plugin.get("Enabled")) is not bool:
            return False
        if plugin["Enabled"]:
            enabled.add(name)
    return enabled == {"Water", "Niagara"}


def main(argv=None, *, host=sys.platform, version=sys.version_info,
         which=shutil.which, project=_PROJECT, engine=_UNSET,
         sdk=_UNSET, gdk=_UNSET):
    parser = Parser(prog="preflight.py", description=__doc__, allow_abbrev=False)
    parser.add_argument("--target", required=True, choices=("fixture", "windows"))
    target = parser.parse_args(argv).target

    if engine is _UNSET:
        engine = os.getenv("HP_UE_ROOT")
    if sdk is _UNSET:
        sdk = os.getenv("HP_WINDOWS_HEADER")
    if gdk is _UNSET:
        gdk = os.getenv("HP_GDK_HEADER")

    def tool(name):
        try:
            return file_marker(which(name)) is not None
        except (OSError, ValueError, TypeError, OverflowError):
            return False

    build = metadata(file_marker(engine, "Engine", "Build", "Build.version"))
    editor = file_marker(engine, "Engine", "Binaries", "Win64", "UnrealEditor.exe")
    report = {
        "scope": "inventory_only",
        "target": target,
        "fixture": {
            "linux": host == "linux",
            "python311": version[:2] >= (3, 11),
            "g++": tool("g++"),
            "git": tool("git"),
            "git-lfs": tool("git-lfs"),
            "blender": tool("blender"),
        },
        "windows": {
            "win32": host == "win32",
            "cl.exe": tool("cl.exe"),
            "sdk": file_marker(sdk, name="Windows.h") is not None,
            "gdk": file_marker(gdk, name="XGameRuntime.h") is not None,
            "xbox": tool("xbox"),
            "editor": editor is not None,
            "ue58": (integer_field(build, "MajorVersion", 5)
                     and integer_field(build, "MinorVersion", 8)),
            "project": project_marker(metadata(file_marker(project))),
        },
    }
    print(json.dumps(report, sort_keys=True))
    return 0 if all(report[target].values()) else 1


if __name__ == "__main__":
    sys.exit(main())
