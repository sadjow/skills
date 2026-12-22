# Ecosystem commands

Starting points for steps 2 to 4. Confirm flags against the current registry
documentation when a command fails. Replace `<package>`, `<version>`, and
paths with the values from the update.

## RubyGems (Bundler)

```sh
# Published SHA-256, yanked status, and dates
curl -fsS https://rubygems.org/api/v2/rubygems/<package>/versions/<version>.json \
  | jq '{sha, yanked, created_at, metadata}'
curl -fsS https://rubygems.org/api/v1/gems/<package>/owners.json | jq -r '.[].handle'

# Downloaded artifact: Bundler caches it two levels above the installed gem directory
shasum -a 256 "$(bundle info <package> --path)/../../cache/<package>-<version>.gem"

# Install-time code: extensions and executables
grep -nE 'extensions|executables|add_dependency' <installed gem dir>/<package>.gemspec
```

Bundler 2.6 and later can record checksums in `Gemfile.lock`
(`bundle lock --add-checksums`); when the section exists, compare against it.

## npm and Yarn

```sh
npm view <package>@<version> dist.integrity dist.tarball dist.attestations maintainers time
npm pack <package>@<version> --pack-destination <empty dir>   # downloads without running scripts
npm audit signatures                                          # registry signatures and provenance
```

`yarn.lock` and `package-lock.json` record an `integrity` value per package;
compare it with `dist.integrity`. Check `scripts.preinstall`, `install`, and
`postinstall` in the new `package.json`.

## PyPI

```sh
curl -fsS https://pypi.org/pypi/<package>/<version>/json \
  | jq '.urls[] | {filename, digests, upload_time_iso_8601, yanked}'
```

Each distribution file has its own digest. Wheels contain built code; compare
the sdist with the tag, and treat compiled files as unverifiable unless the
project can rebuild them.

## Hex (Elixir and Erlang)

```sh
mix hex.package fetch <package> <version> --unpack --output <empty dir>
curl -fsS https://hex.pm/api/packages/<package>/releases/<version> | jq '{checksum, retirement, publisher}'
```

`mix.lock` records the package checksum; compare it with the registry.

## GitHub Actions

```sh
gh api repos/<owner>/<repo>/commits/<tag> --jq .sha
gh api repos/<owner>/<repo>/compare/<old sha>...<new sha> --jq '.files[].filename'
```

Pin the full commit SHA. Read `action.yml` and the files it runs; for a
JavaScript action, the committed `dist/` bundle is what runs, so compare it with
a build from source or read it as the code under review.

## Source archive for a tag

```sh
curl -fsSL https://github.com/<owner>/<repo>/archive/refs/tags/<tag>.tar.gz -o <empty dir>/src.tar.gz
diff -rq <unpacked artifact> <unpacked source>
```

Packages often exclude tests and tooling from the artifact; files missing from
the artifact are expected, files present only in the artifact are not.
