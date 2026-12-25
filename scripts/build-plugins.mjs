import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { createHash } from "node:crypto";
import { mkdirSync, readFileSync, realpathSync, writeFileSync } from "node:fs";
import { dirname, join, resolve, sep } from "node:path";
import { fileURLToPath } from "node:url";
import { parse } from "yaml";

const script = fileURLToPath(import.meta.url);
const root = dirname(dirname(script));
const digest = bytes => createHash("sha256").update(bytes).digest("hex");
const json = value => JSON.stringify(value, null, 2) + "\n";

function identifier(name) {
  assert(typeof name === "string" && name.length <= 64 && /^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(name),
    "Use lowercase hyphenated identifiers");
}

function mapping(value) {
  assert(value && typeof value === "object" && !Array.isArray(value), "Expected a mapping");
}

function fields(value, required, optional = []) {
  mapping(value);
  assert(required.every(key => Object.hasOwn(value, key)) &&
    Object.keys(value).every(key => [...required, ...optional].includes(key)), "Check selection fields");
}

function description(text) {
  assert(typeof text === "string" && text.trim() && !/[\r\n]/.test(text), "Expected a one-line description");
}

function readSkill(name, selection, read) {
  fields(selection, ["mode"], ["references"]);
  const { mode, references = [] } = selection;
  assert(["auto", "manual"].includes(mode), "Choose manual or auto");
  assert(Array.isArray(references) && references.length === new Set(references).size, "Check references");
  references.forEach(identifier);
  const paths = ["SKILL.md", "agents/openai.yaml", ...references.map(ref => `references/${ref}.md`)];
  const files = read(`skills/${name}`, paths);
  const markdown = files["SKILL.md"].toString("utf8");
  const header = markdown.match(/^---\r?\n([\s\S]*?)\r?\n---\r?\n/);
  assert(header && markdown.slice(header[0].length).trim(), "Expected a skill body");
  const metadata = parse(header[1]);
  fields(metadata, ["name", "description"], ["disable-model-invocation", "license", "metadata", "compatibility"]);
  assert.equal(metadata.name, name);
  description(metadata.description);
  const adapter = parse(files["agents/openai.yaml"].toString("utf8"));
  fields(adapter, [], ["interface", "policy"]);
  if (adapter.policy !== undefined) fields(adapter.policy, ["allow_implicit_invocation"]);
  const manual = mode === "manual";
  assert.equal(adapter.policy ? adapter.policy.allow_implicit_invocation : true, !manual,
    `${name} disagrees with its Codex activation policy`);
  if (Object.hasOwn(metadata, "disable-model-invocation")) {
    assert.equal(metadata["disable-model-invocation"], manual, "Conflicting Claude invocation policy");
  } else if (manual) {
    files["SKILL.md"] = Buffer.from(markdown.replace(/^---\r?\n/, "$&disable-model-invocation: true\n"));
  }
  return files;
}

export function generate(config, revision, version, read) {
  fields(config, ["name", "source", "description", "plugins"]);
  identifier(config.name);
  description(config.description);
  assert(/^[a-zA-Z0-9-]+\/[a-zA-Z0-9_.-]+$/.test(config.source), "Expected owner/repository");
  mapping(config.plugins);
  const owner = { name: config.source.split("/")[0] };
  const license = read("", ["LICENSE"]).LICENSE;
  const output = new Map([["LICENSE", license]]);
  const entries = [];
  const selected = new Set();
  const marketplace = `https://github.com/${owner.name}/agent-plugins`;
  const example = `${Object.keys(config.plugins)[0]}@${config.name}`;
  const lines = [`# ${config.name}`, "", config.description, "",
    "Choose one client and install the plugin you want. The examples install the first",
    "plugin below. Replace its name before `@` to select another. Start a new session.", "",
    "## Codex CLI", "", "```sh",
    `codex plugin marketplace add ${marketplace}.git`, `codex plugin add ${example}`, "```", "",
    "## Claude Code", "", "```sh",
    `claude plugin marketplace add ${marketplace}.git`, `claude plugin install ${example}`, "```", "",
    `For a client with ZIP import, download one [plugin archive](${marketplace}/releases/latest).`,
    `Individual skills and the [selection](https://github.com/${config.source}/tree/${revision})`,
    "live in the source repository. Avoid installing the same skill twice.", "",
    "Automatic skills can be selected by the client. Invoke manual skills explicitly.", ""];
  for (const [name, spec] of Object.entries(config.plugins)) {
    identifier(name);
    fields(spec, ["description", "skills"]);
    description(spec.description);
    mapping(spec.skills);
    assert(Object.keys(spec.skills).length, "Empty plugin");
    const folder = `plugins/${name}`;
    const plugin = { name, version, description: spec.description, author: owner };
    entries.push({ name, description: spec.description, source: `./${folder}` });
    output.set(`${folder}/.claude-plugin/plugin.json`, json(plugin));
    output.set(`${folder}/LICENSE`, license);
    lines.push(`## ${name}`, "", spec.description, "");
    for (const [skill, selection] of Object.entries(spec.skills)) {
      identifier(skill);
      assert(!selected.has(skill), "A skill may only occur once in this marketplace");
      selected.add(skill);
      const files = readSkill(skill, selection, read);
      for (const [path, data] of Object.entries(files)) {
        output.set(`${folder}/skills/${skill}/${path}`, data);
      }
      lines.push(`- [${skill}](${folder}/skills/${skill}/SKILL.md) (${selection.mode})`);
    }
    lines.push("");
  }
  assert(entries.length, "Empty marketplace");
  output.set("README.md", lines.join("\n"));
  output.set(".claude-plugin/marketplace.json", json({
    name: config.name, description: config.description, owner, plugins: entries
  }));
  output.set("provenance.json", json({
    source: config.source, revision, version, selection: digest(json(config)),
    files: Object.fromEntries([...output].map(([key, data]) => [key, digest(data)]))
  }));
  return output;
}

function git(...args) {
  return execFileSync("git", ["--no-replace-objects", ...args], { cwd: root });
}

function reader(revision) {
  return (folder, paths) => {
    const prefix = folder ? folder + "/" : "";
    const tree = git("ls-tree", "-rz", revision, "--", folder || "LICENSE").toString().split("\0").filter(Boolean);
    const blobs = new Map(tree.map(line => {
      const parts = line.match(/^100644 blob ([a-f0-9]+)\t(.+)$/);
      assert(parts && parts[2].startsWith(prefix), `Review non-regular resources in ${folder}`);
      return [parts[2].slice(prefix.length), parts[1]];
    }));
    assert.deepEqual([...blobs.keys()].sort(), [...paths].sort(), `Review the file selection for ${folder}`);
    return Object.fromEntries(paths.map(path => [path, git("cat-file", "blob", blobs.get(path))]));
  };
}

export function build(destination) {
  assert(destination, "Pass a fresh output directory outside this repository");
  const directory = resolve(destination);
  const parent = realpathSync(dirname(directory));
  assert(parent !== root && !parent.startsWith(root + sep), "Keep artifacts outside the skill source");
  const revision = git("rev-parse", "HEAD").toString().trim();
  assert.equal(git("rev-parse", "--is-shallow-repository").toString().trim(), "false", "Fetch full history");
  const version = "1.0." + git("rev-list", "--first-parent", "--count", revision).toString().trim();
  const recipe = readFileSync(join(root, "plugins.yaml"), "utf8");
  if (process.env.GITHUB_ACTIONS === "true") {
    assert.equal(recipe, git("show", revision + ":plugins.yaml").toString(), "Build the committed selection");
  }
  const config = parse(recipe);
  const files = generate(config, revision, version, reader(revision));
  mkdirSync(directory, { mode: 0o700 });
  for (const [path, data] of files) {
    const file = join(directory, "marketplace", path);
    mkdirSync(dirname(file), { recursive: true });
    writeFileSync(file, data, { flag: "wx" });
  }
  execFileSync("python3", ["-I", join(root, "scripts/pack-plugins.py"), directory]);
  console.log(`Built ${config.name} ${version} with ${Object.keys(config.plugins).length} plugins.`);
}

if (process.argv[1] && resolve(process.argv[1]) === script) build(process.argv[2]);
