"""Read-only checks for a standard Cocos Creator 3.8 build. No game code runs."""
import argparse
import json
import os
from pathlib import Path
import stat
import sys


def inventory(root, errors):
    files = {}

    def inaccessible(_):
        errors.append("Cannot enumerate the complete export")

    for folder, dirs, names in os.walk(root, onerror=inaccessible):
        for name in dirs[:] + names:
            path = Path(folder) / name
            key = path.relative_to(root).as_posix()
            try:
                info = path.lstat()
                linked = stat.S_ISLNK(info.st_mode) or (
                    getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT
                )
                if not linked and stat.S_ISREG(info.st_mode):
                    files[key] = info.st_size
                    continue
                if not linked and stat.S_ISDIR(info.st_mode):
                    continue
                errors.append("Linked or special file: " + key)
            except OSError:
                errors.append("Cannot inspect: " + key)
            if name in dirs:
                dirs.remove(name)
    return files


def inspect_build(root, target, version=None, candidate=False, orientation=None):
    errors, warnings = [], []
    report = dict(target=target, mode="candidate" if candidate else "preview",
                  errors=errors, warnings=warnings)
    if not root.is_dir():
        errors.append("Select the exported build directory")
        return report
    files = inventory(root, errors)

    def require(rel):
        if not files.get(rel):
            errors.append("Missing or empty: " + rel)
            return False
        return True

    def read(rel):
        if require(rel):
            try:
                data = json.loads((root / rel).read_text(encoding="utf-8-sig"))
                if isinstance(data, dict):
                    return data
            except (OSError, ValueError, RecursionError):
                pass
            errors.append("Expected a readable JSON object: " + rel)
        return {}

    def section(obj, field):
        value = obj.get(field, {})
        if isinstance(value, dict):
            return value
        errors.append("Expected an object for " + field)
        return {}

    report["directory_bytes_not_upload_size"] = sum(files.values())
    report["largest_files_bytes"] = sorted(files.items(), key=lambda x: (-x[1], x[0]))[:5]
    settings = read("src/settings.json")
    engine = section(settings, "engine")
    report["creator"] = settings.get("CocosEngine")
    report["platform"] = engine.get("platform")
    report["launch_scene"] = section(settings, "launch").get("launchScene")
    report["custom_pipeline"] = section(settings, "rendering").get("customPipeline")
    if version and report["creator"] != version:
        errors.append("Creator version mismatch")
    if report["platform"] != target:
        errors.append("Unexpected engine.platform, check the selected export")
    if not report["launch_scene"]:
        errors.append("Missing launch.launchScene")
    blockers = errors if candidate else warnings
    if engine.get("debug") is not False:
        blockers.append("Debug disabled not confirmed")
    if target == "web-mobile":
        require("index.html")
    else:
        require("game.js")
        game = read("game.json")
        project = read("project.config.json")
        report["orientation"] = game.get("deviceOrientation")
        if orientation and report["orientation"] != orientation:
            errors.append("Unexpected deviceOrientation")
        app = project.get("appid")
        if not isinstance(app, str) or app.strip().lower() in {
            "", "touristappid", "testappid", "yourappid", "undefined", "null"
        }:
            blockers.append("Missing or placeholder AppID")
        if project.get("compileType") not in (None, "game"):
            errors.append("Unexpected compileType for a mini game")
        if section(project, "setting").get("urlCheck") is False:
            blockers.append("URL checks disabled in project settings")
        packs = game.get("subpackages", game.get("subPackages", []))
        if isinstance(packs, list):
            report["declared_subpackages"] = len(packs)
        else:
            errors.append("Expected a subpackage list")
    report["scope"] = "Local structure only. Verify identity, mocks, quotas, IDE and device separately."
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--target", required=True,
                        choices=["web-mobile", "wechatgame", "bytedance-mini-game"])
    parser.add_argument("--version", help="Expected exact Creator version")
    parser.add_argument("--orientation", choices=["portrait", "landscape"])
    parser.add_argument("--candidate", action="store_true",
                        help="Treat preview-only configuration as errors")
    args = parser.parse_args()
    if args.target == "web-mobile" and args.orientation:
        parser.error("--orientation is for mini games only")
    result = inspect_build(args.root, args.target, args.version, args.candidate, args.orientation)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return int(bool(result["errors"]))


if __name__ == "__main__":
    sys.exit(main())
