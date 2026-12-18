# Security

No stable Community Edition version is currently supported. Triage applies to the latest proposed build and maintained development branch. Public distribution is planned through KezC7 on Modhold with source and builds on [GitHub](https://github.com/kezc7/hdtSMP64). [Verify downloads](BUILD_VERIFICATION.md) before installing native code.

## Reporting

Use [private vulnerability reporting](https://github.com/kezc7/hdtSMP64/security/advisories/new) if available. If unavailable, request a private channel from KezC7 through [the fork](https://github.com/kezc7/hdtSMP64/issues) without disclosing exploit steps or private data. Provide the affected commit, runtime, variant and a minimal reproduction privately. Never post credentials, unredacted dumps or saves.

## Trust boundaries

- Native SKSE plugins share the game process. Engine hooks, addresses, vtables, mesh pointers and callbacks depend on correct runtime layouts and the lifetime of other plugins. Pointer checks and load guards cannot isolate a hostile or incompatible plugin.
- Review XML, JSON, INI, NIF and save-side files from trusted sources. Validation reduces malformed input risk. XML expansion, external node lifetime, queued work and repeated load behaviour still need runtime stress testing. Keep save backups.
- Menu links open a browser on request. The report helper writes a ZIP locally and can open Explorer. It may include config, a validation report and a recent crash log with personal paths. Inspect and redact a separate copy before sharing. Settle debug exports may include furniture geometry.
- Source review found no automatic report upload or general telemetry in the standard plugin. Optional Tracy profiling exposes a profiler endpoint and runtime data. Use it only on a trusted network. Candidate builds require profiling off. No network capture was performed.
- Installer mappings are declarative. CI downloads pinned actions, submodules, vcpkg recipes and dependencies. Treat third-party code, caches, compilers and runner images as inputs requiring review. Hosted builds check for common private path patterns, which cannot identify all sensitive strings. Review PDBs and archive contents before approval.

See [known issues](KNOWN_ISSUES.md) and the release audit for the current limits of testing.
