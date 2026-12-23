"""Build or check both public downloads. Requires Python 3.9+ only."""
import argparse
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins/dcfg-3p-review"
SKILL = "skills/dcfg-3p"
ROLES = ("review", "discipline", "walkthrough", "synthesis")
REFERENCES = (*ROLES, "scoring", "sample")


def plugin_files():
    # Package only these files, even if the working directory contains local data.
    paths = [
        "plugin.json", "LICENSE", "assets/review.svg",
        f"{SKILL}/SKILL.md", f"{SKILL}/agents/openai.yaml",
        *(f"{SKILL}/references/{name}.md" for name in REFERENCES),
    ]
    files = {path: (PLUGIN / path).read_bytes() for path in paths}
    if files["LICENSE"] != (ROOT / "LICENSE").read_bytes():
        raise ValueError("Synchronize the plugin and project licenses.")
    if files[f"{SKILL}/references/sample.md"] != (ROOT / "examples/sample-sop.md").read_bytes():
        raise ValueError("Synchronize the public and embedded SOP samples.")
    return files


def standalone_files(plugin):
    files = {"workflow.zh-CN.md": (ROOT / "docs/workflow.zh-CN.md").read_bytes()}
    for role in ROLES:
        name = "dcfg-3p-" + role
        meta = ROOT / "roles" / role
        header = (meta / "frontmatter.yaml").read_bytes().strip()
        body = plugin[f"{SKILL}/references/{role}.md"]
        if role == "review":
            body = body.replace(b"](scoring.md)", b"](references/scoring.md)")
            files[f"{name}/references/scoring.md"] = plugin[f"{SKILL}/references/scoring.md"]
        files[f"{name}/SKILL.md"] = b"---\n" + header + b"\n---\n\n" + body
        files[f"{name}/agents/openai.yaml"] = (meta / "openai.yaml").read_bytes()
        files[f"{name}/LICENSE"] = plugin["LICENSE"]
    return files


def archive(files):
    # Stable order, file mode and timestamp. Stored entries avoid zlib version differences.
    data = BytesIO()
    with ZipFile(data, "w") as output:
        for name, contents in sorted(files.items()):
            info = ZipInfo(name)
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            output.writestr(info, contents)
    return data.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify without writing files.")
    args = parser.parse_args()
    plugin = plugin_files()
    for package, files in [("review", plugin), ("skills", standalone_files(plugin))]:
        path = ROOT / "downloads" / f"dcfg-3p-{package}.zip"
        data = archive(files)
        if args.check:
            if not path.is_file() or path.read_bytes() != data:
                raise SystemExit(f"{path.name} is missing or stale. Run python3 tools/build.py")
        else:
            path.parent.mkdir(exist_ok=True)
            path.write_bytes(data)
        print(f"{path.name}  {len(files)} files  {len(data)} bytes")


if __name__ == "__main__":
    main()
