import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { mkdtempSync, readFileSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import test from "node:test";
import { parse } from "yaml";
import { build, generate } from "./build-plugins.mjs";

function fixture() {
  const selection = { mode: "manual", references: ["example"] };
  const plugin = { description: "Try the workflow.", skills: { demo: selection } };
  const catalog = { name: "example-tools", source: "example/workflows", description: "Example", plugins: { pilot: plugin } };
  const skill = {
    "SKILL.md": "---\nname: demo\ndescription: Try the checklist.\n---\nComplete the task.\n",
    "agents/openai.yaml": "policy:\n  allow_implicit_invocation: false\n",
    "references/example.md": "Fixture"
  };
  const read = (folder, paths) => {
    if (!folder) return { LICENSE: "Example" };
    assert.equal(folder, "skills/demo");
    assert.deepEqual(paths, Object.keys(skill));
    return skill;
  };
  return { catalog, selection, plugin, skill, run: () => generate(catalog, "a".repeat(40), "1.0.1", read) };
}

test("explicit-only policy survives both clients and the namespace is relative", () => {
  const files = fixture().run();
  const plugin = JSON.parse(files.get(".claude-plugin/marketplace.json")).plugins[0];
  assert.equal(plugin.source, "./plugins/pilot");
  const base = "plugins/pilot/skills/demo/";
  assert.equal(parse(files.get(base + "SKILL.md").toString().split("---")[1])["disable-model-invocation"], true);
  assert.equal(parse(files.get(base + "agents/openai.yaml")).policy.allow_implicit_invocation, false);
  assert.equal(files.get(base + "references/example.md"), "Fixture");
});

test("a second plugin cannot introduce a conflicting copy", () => {
  const { catalog, plugin, run } = fixture();
  catalog.plugins.second = plugin;
  assert.throws(run, /only occur once/);
});

test("no implicit promotion, path escapes, tools or additional activation scopes", () => {
  for (const edit of [
    f => { f.selection.mode = "auto"; },
    f => { f.selection.mode = "always"; },
    f => { f.selection.references = ["../draft"]; },
    f => { f.selection.references = ["example", "example"]; },
    f => { f.selection.include = ["scripts/run"]; },
    f => { f.plugin.hooks = {}; },
    f => { f.plugin.skills = { "../draft": {} }; },
    f => { f.catalog.name = "../test"; },
    f => { f.skill["agents/openai.yaml"] = "policy: {allow_implicit_invocation: 'false'}"; },
    f => { f.skill["SKILL.md"] = f.skill["SKILL.md"].replace("name:", "paths: [docs/*]\nname:"); }
  ]) {
    const f = fixture();
    edit(f);
    assert.throws(f.run);
  }
});

test("fresh builds match, validate every archive and preserve earlier output", t => {
  const tmp = mkdtempSync(join(tmpdir(), "skill-marketplace-"));
  t.after(() => rmSync(tmp, { recursive: true, force: true }));
  const first = join(tmp, "first");
  const second = join(tmp, "second");
  build(first);
  build(second);
  assert.throws(() => build(first), { code: "EEXIST" });
  const sums = path => readFileSync(join(path, "release/SHA256SUMS"), "utf8");
  assert.equal(sums(first), sums(second));
  execFileSync("python3", ["-I", "scripts/test-publication.py", first], { stdio: "inherit" });
});
