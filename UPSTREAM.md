# Upstream maintenance

Track [DaymareOn/hdtSMP64](https://github.com/DaymareOn/hdtSMP64) from reference b4b4543102561f4953b10f9afbc38c07345154b3. The local integration is derived from multiple snapshots. Use [provenance](PROVENANCE.md) for exact Settle and Discontinuity Guard inputs. Preserve all existing history.

Before each release and when a security update appears, compare upstream tags, commits, advisories and dependency changes. Review the independent integration projects and the CommonLib, nifly, vcpkg and Actions pins. Record the old and proposed revisions, licence differences and affected runtime paths.

Fetch for review only. Compare the explicit reference trees as well as Git ancestry because imported work may be squashed. Use a temporary integration branch and reviewed merges or focused cherry-picks with attribution. Avoid rebasing shared history. Inspect overlaps in task waits, load callbacks, world API v5, skeleton and constraint ownership, motion recovery, configuration defaults, menu registration, runtime addresses and package workflows. Retain the fork's publishing controls and support links. No automatic upstream merges.

Run all suites, package inspection and relevant in-game cases from TESTING.md. Update references after acceptance. For an independent fix suitable upstream, isolate the smallest patch, describe evidence without private data, check the upstream contribution rules and seek owner approval before offering it. Do not submit automatically.
