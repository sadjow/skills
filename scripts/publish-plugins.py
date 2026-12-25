"""Publish one verified snapshot to a dedicated GitHub marketplace."""
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from zipfile import ZipFile


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def snapshot(files):
    require("provenance.json" in files, "Target is not a generated marketplace")
    provenance = json.loads(files["provenance.json"])
    actual = {name: sha256(data).hexdigest() for name, data in files.items() if name != "provenance.json"}
    require(provenance["files"] == actual, "Review changes outside the generated snapshot")
    require(re.fullmatch(r"1\.0\.\d+", provenance["version"]), "Invalid release version")
    return provenance


def read_folder(folder):
    files = {}
    for path in folder.rglob("*"):
        require(not path.is_symlink(), "Unexpected symlink in release")
        if path.is_file():
            files[path.relative_to(folder).as_posix()] = path.read_bytes()
    return files


def validate_bundle(root, source, revision):
    files = read_folder(root / "marketplace")
    info = snapshot(files)
    require((info["source"], info["revision"]) == (source, revision), "Wrong source repository or revision")
    assets = read_folder(root / "release")
    checksums = assets.pop("SHA256SUMS")
    actual = "".join(f"{sha256(assets[name]).hexdigest()}  {name}\n" for name in sorted(assets))
    require(actual.encode() == checksums, "Release checksums do not match")
    require(assets.pop("marketplace.json") == files[".claude-plugin/marketplace.json"] and
            assets.pop("provenance.json") == files["provenance.json"], "Release metadata changed")
    for entry in json.loads(files[".claude-plugin/marketplace.json"])["plugins"]:
        name = entry["name"]
        filename = f"{name}-{info['version']}.zip"
        require(re.fullmatch(r"[a-z0-9-]+", name) and filename in assets, "Missing plugin archive")
        prefix = f"plugins/{name}/"
        expected = {key[len(prefix):]: data for key, data in files.items() if key.startswith(prefix)}
        with ZipFile(root / "release" / filename) as archive:
            require(sorted(archive.namelist()) == sorted(expected) and
                    all(archive.read(path) == data for path, data in expected.items()), "Archive content changed")
        assets.pop(filename)
    require(not assets, "Unexpected release asset")
    return files, info


def push(market, url, branch, files, info):
    with tempfile.TemporaryDirectory() as directory:
        def git(*args):
            return subprocess.check_output([
                "git", "-c", "credential.helper=", "-c", "credential.helper=!gh auth git-credential",
                "-c", "user.name=github-actions[bot]", "-c", "user.email=41898282+github-actions[bot]@users.noreply.github.com",
                *args], cwd=directory)

        git("init", "-q")
        ref = f"refs/heads/{branch}"
        tag = "v" + info["version"]
        tag_ref = f"refs/tags/{tag}"
        git("check-ref-format", ref)
        refs = {line.split()[1]: line.split()[0] for line in git("ls-remote", url).decode().splitlines()}
        parents = []
        if refs:
            require(ref in refs, "Missing target default branch")
            git("fetch", "-q", "--depth=1", url, ref)
            parent = git("rev-parse", "FETCH_HEAD").decode().strip()
            require(parent == refs[ref], "Target moved during publication")
            previous = {}
            for line in git("ls-tree", "-rz", parent).split(b"\0"):
                if line:
                    meta, name = line.split(b"\t", 1)
                    require(meta.startswith(b"100644 blob "), "Unexpected mode on target")
                    previous[name.decode()] = git("cat-file", "blob", meta.split()[-1])
            old = snapshot(previous)
            require(old["source"] == info["source"], "Target belongs to a different source")
            if previous == files:
                require(refs.get(tag_ref) == parent, "Target tag is missing or points elsewhere")
                return tag
            require(int(info["version"].split(".")[-1]) > int(old["version"].split(".")[-1]),
                    "Stale publication. Revert in the source and build a new version")
            parents = ["-p", parent]
        require(tag_ref not in refs, "Release tag already exists")
        git("--work-tree", str(market), "add", "-f", "--", *files)
        tree = git("write-tree").decode().strip()
        commit = git("commit-tree", tree, *parents, "-m", f"chore: publish plugins {tag} from {info['revision']}")
        sha = commit.decode().strip()
        git("push", "--atomic", url, f"{sha}:{ref}", f"{sha}:{tag_ref}")
        return tag


def release(repo, tag, assets, info):
    def gh(*args, check=True):
        return subprocess.run(["gh", "release", *args, "--repo", repo],
                              capture_output=True, check=check)

    source = f"https://github.com/{info['source']}/commit/{info['revision']}"
    title = f"Agent plugins {tag}"
    notes = f"Built from [the reviewed skill sources]({source}). Verify downloads with SHA256SUMS."
    projection = (f"{{isDraft, owned: (.name == {json.dumps(title)} and .body == {json.dumps(notes)}), "
                  "assets: [.assets[].name]}")
    view = ("view", tag, "--json", "isDraft,name,body,assets", "--jq", projection)
    current = gh(*view, check=False)
    if current.returncode:
        gh("create", tag, "--verify-tag", "--draft", "--title", title, "--notes", notes)
        current = gh(*view)
    status = json.loads(current.stdout)
    require(status["owned"], "Tag is in use by another release")
    expected = read_folder(assets)

    def verify_downloads():
        with tempfile.TemporaryDirectory() as temp:
            gh("download", tag, "--dir", temp)
            downloaded = read_folder(Path(temp))
            require(downloaded.items() <= expected.items(), "Released files differ from the validated bundle")
            return set(downloaded)

    existing = verify_downloads() if status["assets"] else set()
    missing = sorted(expected.keys() - existing)
    if missing:
        require(status["isDraft"], "Published release is incomplete")
        gh("upload", tag, *(assets / name for name in missing))
        require(verify_downloads() == set(expected), "Incomplete upload")
    if status["isDraft"]:
        gh("edit", tag, "--draft=false", "--latest")


def main(root):
    source = os.environ["GITHUB_REPOSITORY"]
    owner = source.split("/")[0]
    repo = owner + "/agent-plugins"
    require(source != repo and os.environ["PLUGIN_MARKETPLACE"] == repo, "Check the marketplace destination")
    files, info = validate_bundle(root, source, os.environ["GITHUB_SHA"])
    metadata = json.loads(subprocess.check_output([
        "gh", "api", f"repos/{repo}", "--jq", "{full_name,visibility,default_branch,archived,fork}"]))
    require(metadata["full_name"] == repo and not metadata["archived"] and not metadata["fork"],
            "Expected a dedicated marketplace repository")
    require(metadata["visibility"] == "private" or
            metadata["visibility"] == os.environ["SOURCE_VISIBILITY"], "Check repository visibility")
    tag = push(root / "marketplace", f"https://github.com/{repo}.git", metadata["default_branch"], files, info)
    release(repo, tag, root / "release", info)
    print(f"Verified release {tag} in {repo}")


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve())
