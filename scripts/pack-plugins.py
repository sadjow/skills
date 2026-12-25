"""Create a reproducible, standalone archive for each generated plugin."""
from hashlib import sha256
import json
from pathlib import Path
import sys
from zipfile import ZipFile, ZipInfo


def pack(root):
    marketplace = root / "marketplace"
    assets = root / "release"
    assets.mkdir()
    for folder in sorted((marketplace / "plugins").iterdir()):
        plugin = json.loads((folder / ".claude-plugin/plugin.json").read_bytes())
        archive = assets / f"{folder.name}-{plugin['version']}.zip"
        with ZipFile(archive, "x") as output:
            for path in sorted(folder.rglob("*")):
                if path.is_file():
                    entry = ZipInfo(path.relative_to(folder).as_posix())
                    entry.create_system = 3
                    entry.external_attr = 0o100644 << 16
                    output.writestr(entry, path.read_bytes())
    for path in ("provenance.json", ".claude-plugin/marketplace.json"):
        (assets / Path(path).name).write_bytes((marketplace / path).read_bytes())
    checksums = "".join(f"{sha256(path.read_bytes()).hexdigest()}  {path.name}\n"
                        for path in sorted(assets.iterdir()))
    (assets / "SHA256SUMS").write_text(checksums, encoding="utf-8")


if __name__ == "__main__":
    pack(Path(sys.argv[1]))
