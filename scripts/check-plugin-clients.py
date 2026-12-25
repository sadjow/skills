"""Exercise the two plugin clients and existing single-skill installs without a login."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile


SOURCE = Path(__file__).resolve().parents[1]


def session(home):
    project = home / "project"
    project.mkdir()
    codex = home / ".codex"
    codex.mkdir()
    (codex / "config.toml").write_text(f'[projects."{project}"]\ntrust_level = "trusted"\n')
    blocked = "http://127.0.0.1:1"
    env = dict(HOME=str(home), PATH=os.environ["PATH"], CODEX_HOME=str(codex),
               CLAUDE_CONFIG_DIR=str(home / ".claude"), XDG_CONFIG_HOME=str(home / ".config"),
               GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull, CI="1", NO_COLOR="1",
               DISABLE_TELEMETRY="1", DISABLE_AUTOUPDATER="1", CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC="1",
               HTTPS_PROXY=blocked, HTTP_PROXY=blocked, ALL_PROXY=blocked)

    def run(*command, stdin=""):
        process = subprocess.run(command, cwd=project, input=stdin, env=env,
                                 capture_output=True, text=True, timeout=90)
        if process.returncode:
            raise RuntimeError(f"{command[0]} {command[1]} failed with status {process.returncode}")
        return process.stdout

    return run


def commands(run, *paths):
    request = {"type": "control_request", "request_id": "discovery", "request": {"subtype": "initialize"}}
    stream = run("claude", "-p", "--input-format", "stream-json", "--output-format", "stream-json",
                 "--verbose", "--no-session-persistence", "--strict-mcp-config",
                 *[item for path in paths for item in ("--plugin-dir", str(path))],
                 stdin=json.dumps(request) + "\n")
    for line in stream.splitlines():
        event = json.loads(line)
        if event.get("type") == "control_response" and event["response"].get("request_id") == "discovery":
            return {item["name"] for item in event["response"]["response"]["commands"]}
    raise RuntimeError("Claude did not report discovery")


def check_plugins(root, home):
    run = session(home)
    market = root / "marketplace"
    metadata = json.loads((market / ".claude-plugin/marketplace.json").read_bytes())
    name = metadata["name"]
    plugins = [item["name"] for item in metadata["plugins"]]
    expected = {}
    automatic = set()
    for plugin in plugins:
        folder = market / "plugins" / plugin
        run("claude", "plugin", "validate", "--strict", "--json", folder)
        for path in (folder / "skills").glob("*/SKILL.md"):
            key = path.parent.name
            expected[key] = f"{plugin}:{key}"
            if "disable-model-invocation: true" not in path.read_text().split("---", 2)[1]:
                automatic.add(key)
    run("claude", "plugin", "validate", "--strict", "--json", market)
    all_commands = set(expected.values())

    def discover(active):
        prompt = run("codex", "debug", "prompt-input", "Where did we stop?")
        listed = {skill for skill in expected if f"/{skill}/SKILL.md" in prompt}
        assert listed == automatic.intersection(active), "Wrong Codex discovery or manual activation"
        assert commands(run) & all_commands == {expected[key] for key in active}, "Wrong Claude discovery"

    discover(set())
    run("codex", "plugin", "marketplace", "add", market, "--json")
    run("claude", "plugin", "marketplace", "add", market, "--json")
    for plugin in plugins:
        selector = f"{plugin}@{name}"
        run("codex", "plugin", "add", selector, "--json")
        run("claude", "plugin", "install", selector, "--json")
    installed = {p.parent.name for p in (home / ".codex/plugins/cache" / name).glob("*/*/skills/*/SKILL.md")}
    assert installed == set(expected), "Missing installed skill"
    discover(set(expected))
    selector = f"{plugins[-1]}@{name}"
    run("codex", "plugin", "remove", selector, "--json")
    run("claude", "plugin", "disable", selector, "--json")
    discover({key for key, value in expected.items() if not value.startswith(plugins[-1] + ":")})
    print(f"CLI discovery passed for {len(expected)} skills, {len(automatic)} eligible for implicit use in Codex.")


def check_legacy(home):
    run = session(home)
    listing = run("skills", "add", SOURCE, "--list")
    names = {path.parent.name for path in (SOURCE / "skills").glob("*/SKILL.md")}
    assert all(name in listing for name in names), "Standalone skill missing from the CLI"
    sample = "web-ui-design"
    run("skills", "add", SOURCE, "--skill", sample, "-a", "claude-code", "codex", "-y")
    run("skills", "add", SOURCE, "--skill", sample, "-a", "codex", "-g", "-y")

    def snapshot(path):
        return {file.relative_to(path): file.read_bytes() for file in path.rglob("*") if file.is_file()}

    original = snapshot(SOURCE / "skills" / sample)
    for directory in (home / "project/.claude", home / "project/.agents", home / ".agents"):
        assert snapshot(directory / "skills" / sample) == original, "Single-skill install changed"
    print(f"Found {len(names)} standalone skills. Project and global installs match the source.")


def main(root):
    with tempfile.TemporaryDirectory() as tmp:
        check_legacy(Path(tmp).resolve())
    with tempfile.TemporaryDirectory() as tmp:
        check_plugins(root, Path(tmp).resolve())
    with tempfile.TemporaryDirectory() as tmp:
        run = session(Path(tmp).resolve())
        for archive in sorted((root / "release").glob("*.zip")):
            skills = {f"{folder.name}:{skill.name}"
                      for folder in (root / "marketplace/plugins").iterdir()
                      if archive.name.startswith(folder.name + "-")
                      for skill in (folder / "skills").iterdir()}
            assert skills and skills <= commands(run, archive), "Failed to load a standalone ZIP"
    print("Claude Code discovered the standalone ZIPs.")


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve())
