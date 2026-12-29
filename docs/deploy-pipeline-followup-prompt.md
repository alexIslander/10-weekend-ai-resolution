# Execution prompt — deploy pipeline, slices 1 / 4 / 5 / 6

Paste the block below into a clean session. It is self-contained: it names the files to
read, the interfaces to build, what not to touch, and how to verify. Nothing in it needs
Cloudflare access.

---

You are building four slices of a deploy pipeline that has been designed and reviewed but
not yet written. Work on branch `feature/deploy-pipeline`, cut from the current HEAD.

## Read first

- `docs/architecture-review-2026-11-15.md` — the findings these slices come from
- `docs/adr/0001-flat-hostnames-under-csete-cc.md` … `0005-grey-cloud-cname-for-aws-origins.md`
- `GLOSSARY.md` — App, Service, App Slug, Apps Registry, Dashboard, Tile, Deploy Target
- `AGENTS.md`
- the ten files in `.github/workflows/`, as evidence for slice 4 only

The five ADRs and `GLOSSARY.md` are currently uncommitted. Commit them first, on the
branch, before any code.

## Ground rules

- **Do not deploy anything.** No `wrangler`, no Cloudflare API calls, no DNS writes.
- **Do not create `deploy.yml` or `_deploy-app.yml`.** They need GitHub Environments and a
  write-scoped token that do not exist yet. Out of scope here.
- **Do not delete workflows.** Slice 4 moves files. Nothing is erased.
- **Do not touch** `.github/workflows/lit-starter-*.yml` or `rubik-pages.yml`.
- **Do not fix MyLifeOps.** No `package.json`, no Vite config, no admin folder work. That
  is a separate spec and the retired workflows are its starting point.
- **Do not re-litigate** ADR-0001 … 0005. If a slice appears to require contradicting one,
  stop and say so instead of working around it.
- **No new dependencies.** There is no root `package.json`; do not create one. Use Node 22's
  built-in test runner: `node --test scripts/`.
- **Never stage `05-MyLifeOps/.env`.** It is untracked and `.gitignore` does not cover it.
  Do not use `git add -A`; name paths explicitly.
- Keep every module pure where it can be. A module that describes work is testable; a
  module that performs it is not.

## Slice 1 — the registry module

Create `apps.json` and `scripts/lib/registry.mjs`.

`registry.mjs` exports four functions and nothing else:

```js
loadRegistry(path = 'apps.json')  // → entry[]; throws with every problem found
validate(entries)                 // → string[] (empty means valid)
hostnameFor(entry)                // → 'https://<slug>.csete.cc' for pages|workers; entry.url for aws
tileView(entry)                   // → { slug, title, kind, url, live }
deployView(entry)                 // → { slug, target, project, build }
```

Validation rules: slugs are unique and kebab-case; `kind` is `app` or `service`;
`target` is `pages`, `workers` or `aws`; a `pages`/`workers` entry needs `project` and
`build: { dir, out }`; an `aws` entry must have no `build`; `build.dir` must exist on disk.

Also `scripts/validate-apps.mjs`: a thin CLI that loads, validates, prints one line per
error and exits non-zero.

Registry contents — nine entries:

| slug | kind | target | project | build dir → out |
|---|---|---|---|---|
| `apps` | app | pages | `10-weekend-ai-resolution` | `08-dashboard` → `dist` |
| `lit-starter` | app | pages | `01-lit-starter` | `01-lit-starter` → `dist` |
| `admin-starter` | app | pages | `02-lit-admin-starter` | `02-lit-admin-starter` → `dist` |
| `rubik` | app | pages | `rubik` | `06-Rubik` → `.` |
| `rubik-game` | app | pages | `rubik-game` | `07-Rubik-game/app/src` → `.` |
| `dualreveal` | app | workers | — | `00-dualreveal` → `dist` |
| `spring-api` | service | aws | — | — |
| `second-brain` | service | aws | — | — |
| `barefoot` | service | aws | — | — |

Every entry starts `live: false`; nothing is provisioned yet. `08-dashboard` does not
exist yet either — that is expected and must not fail validation for `build.out`, only for
`build.dir`.

Known open detail, do not solve: `rubik` publishes the whole folder, including `tools/`,
`tests/` and `source/`. Excluding them is a later ticket.

## Slice 4 — the plan module

Create `scripts/lib/plan.mjs` and `scripts/plan-changes.mjs`.

One pure function, one object in, a decision out:

```js
plan({ entries, changedPaths, trigger })
// trigger: { kind: 'push' } | { kind: 'manual', app: 'all' | slug, stage }
// → { deploy: [{ slug, stage }], skipped: [{ slug, reason }] }
```

Rules:

- `manual` — deploy the named app, or every entry, at the given stage.
- `push` — longest-prefix match against `build.dir`. `05-MyLifeOps/admin` nesting inside
  `05-MyLifeOps` is the case that breaks naive prefix matching, so write the test for it
  before the implementation. Deploying is staging unless the ref is `main`.
- a change to `apps.json`, `scripts/` or `.github/workflows/` deploys every entry
- entries with no `build` are never auto-deployed, and land in `skipped` with a reason

`plan-changes.mjs` is the thin adapter: `--changed <path>...`, or no arguments to read
`git diff --name-only <base>..HEAD` with `--base` defaulting to `origin/main`. It prints
the JSON matrix and nothing else. Keep argv parsing and git access in this file, not in
`plan.mjs`.

Tests in `scripts/lib/plan.test.mjs`, table-driven, run against the real `apps.json` plus
hand-built fixtures for the nested-directory and registry-edit cases.

## Slice 5 — the target table

Create `scripts/lib/targets.mjs`:

```js
resolveTarget(entry)  // → adapter; throws TargetNotImplemented for workers and aws
```

An adapter **describes** work, it does not perform it:

```js
{ provision(entry) → { kind: 'create-project', project } | { kind: 'attach-domain', project, domain },
  deploy(entry, stage) → { kind: 'pages-deploy', dir, project, branch } }
```

`pages` returns real descriptions. `workers` and `aws` throw `TargetNotImplemented` from
this one place, which is what makes the unimplemented paths fail loudly instead of
silently. Test: an `aws` entry must not produce a Pages project, so that ADR-0005's
grey-cloud rule is enforced by code rather than by memory.

## Slice 6 — retire the six broken workflows

Move these to `docs/retired-workflows/`, unchanged:
`mylifeops-ci.yml`, `mylifeops-preview.yml`, `mylifeops-production.yml`,
`mylifeops-admin-ci.yml`, `mylifeops-admin-preview.yml`, `mylifeops-admin-production.yml`.

Add `docs/retired-workflows/README.md`: why each was retired (link the review doc's defect
table), that they never ran successfully, and that they are the input to the MyLifeOps
spec. Nothing is deleted.

## Verification

Run all of these and paste the output:

```
node --test scripts/
node scripts/validate-apps.mjs
node scripts/plan-changes.mjs --changed 06-Rubik/index.html
node scripts/plan-changes.mjs --changed 05-MyLifeOps/admin/dist/index.html
node scripts/plan-changes.mjs --changed apps.json
```

Expected: tests pass; validation exits 0; the first prints only `rubik` at staging; the
second prints all three MyLifeOps slugs, longest prefix winning; the third prints every
entry in the registry.

Then run `/code-review` against `main` and address findings.

## Report back

- the four commits, one per slice, with the verification output for each
- every place a rule above turned out to be wrong or underspecified
- what you did not verify and why
