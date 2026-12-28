# Acceptance revision 1.1

Run from AI Configs with Python 3.10+ in UTF-8 mode and PyYAML installed. Choose a fresh export directory outside the package.

```sh
python -B Tests/packages.py
python -B Tests/export.py ../export
python -B Tests/registry.py ../export
python -B "AI Skills/Durable Skills/Packaged Skill Files/local-ai-stack/scripts/validate-and-export.py" --qa
python -B -c "import shutil; shutil.copytree('../export','../historical',ignore=shutil.ignore_patterns('skill-local-ai-stack','skill-permission-asker','skill-app-cloner','skill-cybersec-pentester-specialist','skill-video-creator'))"
python -B "AI Skills/Durable Skills/Packaged Skill Files/persistent-memory/scripts/isolation.py" ../historical
python -B Tests/acceptance.py -v
```

The source check reads specialist frontmatter and includes the two Markdown controls. Export supplies their YAML headers, AIO invocation mapping, directives and bundled memory runtime. Use the source tree alongside the export for linked manuals. The export is a portable test fixture, not evidence of installation. For an independent installed inventory pass its parent directory to registry.py. The route probes always use trusted package code. Validate an external engine separately.

The approved inventory in AIO must be reviewed independently of discovered files. Update mirrored inventories together only after approval. The engine suite chains regression, expanded and isolation. Preserve its historical inputs separately when the active inventory changes. Never add intermediate totals to the cumulative 717. Memory 1.2.0 retains its serialized version and integration contract 1.2. The Windows cleanup patch closes the exclusive lock before removal.

The additional tests cover registry mutations, protected punctuation and SMS boundaries, fixture branching, a fixed-work Amdahl reference calculation, exclusive locking and a synthetic worker handoff. These probes do not evaluate a language model. The SMS pictograph sample is not a full Unicode emoji classifier.

## Independent trials

Freeze prompts, material decision facts, answer keys, units, tolerances, permissions and evidence separately before running. Withhold keys from respondents. Reject repeated facts, contradictory keys and ambiguity pairs with unchanged outcomes. Require review of semantic uniqueness beyond exact matches. Grade actual outputs against results and methods. For each identity run six core cases, ten distinct method applications and one preference case. Add 36 ownership cases and 36 handoffs using real upstream outputs. Record failures, exclusions, unavailable targets and reproducible evidence separately. Never count the target as completed coverage.


## Maintaining both formats

See the [configuration map](../_INDEX.md). Edit unified Markdown first. Run `python -B Tests/packages.py --write` to refresh generated specialist entries and bundled references, then run the checks above. Persistent Memory scripts and schemas stay in the durable package. Its unified edition carries an additional distribution locator. Reconcile the compiled manual in the same change. Export retains the legacy skill- prefix for the test harness only.

Local AI Stack 4.2.0 uses the portable core. Keep its six manuals inline in the unified source and master, and compare package edits with both. Host profiles and local sync helpers are private. The validator uses generic host checks and requires fresh export paths. Run the 24-identity registry separately from the frozen memory suite. The 480 behavioral cases are a target.

## Approval and version history (2026-12-28)

Run `python -B Tests/version_history.py -v` and `python -B Tests/permission_cases.py -v` from AI Configs. Keep the 717 historical assertions separate. The additional tests use synthetic private ledgers and classified approval decisions. They do not validate every live host, scheduling service or model. The optional versions extension remains local and is stripped from normal export. Never test on real private records.

## App Cloner 1.0.1 integration

The package compiler is authoritative for the unified App Cloner edition. Run its QA and compile to a fresh temporary path; compare bytes with the unified source and master section. Run `python -B Tests/app_cloner_checks.py -v`. The helper tests use synthetic JSON only and the exporter tests use disposable folders. No live OS/app clone, account, credential, provider or scheduler is modified by the tests. Retain all 717 legacy memory assertions and the previous 19 version-history and 4 approval-distribution checks. The current behavioral target is 480, separate from actual scenario results.

## App Cloner 1.1.1 update

Run `python -B Tests/app_cloner_badges.py -v` in addition to all previous checks. The badge helper uses synthetic PNG inputs and exclusive external SVG writes; it does not test native shell display. Verify both user-confirmed Windows outcomes separately from automated fixture coverage. Other applications, versions, devices and operating systems remain open for device testing.

## App Cloner 1.1.2 simulation and sandbox qualification

Run `python -B Tests/app_cloner_simulations.py -v` from AI Configs. The twenty policy scenarios and eight application-named workloads are synthetic reference fixtures, not actual vendor schemas or app launches. Six toy file-transaction tests inject failures and check preserved baseline/identity. Linux Bubblewrap tests run only with its required capabilities; report skips. Raster tests require installed Pillow and an explicitly trusted test font selected through APP_CLONER_TEST_FONT; report skips rather than treating them as passes. No dependency downloads or native app installations are performed. Keep this suite separate from the full 480-case model behavioral target.
