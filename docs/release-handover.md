# FSMP Community Edition handover for KezC7

**NOT READY FOR RELEASE** · Proposed 0.1.0-beta.1 · Private local test build · No public release approved

The [audited revision](https://github.com/kezc7/hdtSMP64/commit/758f445abb1456e3050be2f57fa717265d39f744) includes both corrected build inputs and the verified font. The report and handover follow the build commit. Always use a new CI build for a different revision. Do not distribute local builds.

## Private output record

Files are under `out/packages/check-758f445a/local/` in the readiness checkout. Earlier outputs are superseded and unsuitable for distribution.

| File | Size in bytes | SHA-256 |
| --- | --- | --- |
| LOCAL-FSMP-Community-Edition-0.1.0-beta.1-758f445abb14-MO2.zip | 101289382 | `997837cf31583c4fa48257d5fb0f20170e26e3d04f2ece7ce71cfc64c69dd776` |
| LOCAL-FSMP-Community-Edition-0.1.0-beta.1-758f445abb14-Source.zip | 4062799 | `3ed6591ffe5d41e33b0f1a5ee19efcafa3655fb43d01841ac05142a7461d7b9e` |

SHA256SUMS.txt includes the two ZIPs and all sixteen variant DLL and PDB entries. BUILD-INFO.json identifies the local origin, compiler, revision and dependency pins. dependency-inventory contains status files and 48 SPDX records. No hosted provenance or signature was generated.

## Verification record

| Check | Result |
| --- | --- |
| No AVX, AVX and AVX2 | Both Release plugins compiled on each. All six native suites passed per build. |
| AVX-512 | Both plugins compiled. No execution on the test host. |
| Extracted source | All 3000 members compared against extraction. Fresh AVX2 configuration restored 14 packages from vcpkg cache. Both DLLs built. Six suites passed again. |
| Packaging | Ten tests passed. ZIP CRC checks, all 18 hashes, four FOMOD selections, eight PDB identities and all shipped JSON checked. |
| Privacy | Local path matches in every DLL and PDB. Private use only. |
| Public checks | No run available. GitHub returned HTTP 422 on explicit workflow dispatch. |
| Game and installer | MO2, in-game, long-session and independent tests pending. |

## Release material

- [Release notes](../CHANGELOG.md) and [Modhold listing draft](modhold-listing.md)
- [Installation and rollback](../README.md), [runtime requirements](../COMPATIBILITY.md), [Settle](seat-collision.md), [clothing recovery](clothing-recovery.md) and [known issues](../KNOWN_ISSUES.md)
- [Verification instructions](../BUILD_VERIFICATION.md), [source map](../PROVENANCE.md), [licences](../THIRD_PARTY_NOTICES.md), [support](../SUPPORT.md) and [security](../SECURITY.md)
- [Compliance report](audits/pre-release-compliance.md), [distribution review](../COMPLIANCE.md), [platform review](modhold-review.md) and [manual checklist](../TESTING.md)

## Owner decisions in order

1. Secure the live repository first. Retire the inherited publication and synchronisation workflows, review historical publishing credentials and guard other refs that retain those workflows. Review the feature changes before integration. Keep master unchanged.
2. Resolve the Actions dispatch restriction. Confirm no inherited job can publish before restoring execution. Run the reviewed workflow, check logs, obtain trusted provenance on the accepted dev revision, inspect the symbols and verify all hashes again.
3. Confirm corresponding source for all required code, SDK and script provenance, applicable exceptions, platform hosting rights and public GPL permissions. Provide durable matching source access alongside the archive. Confirm the precise required upstream version and script set.
4. Perform the MO2 and game tests with the actual candidate. Record details, account for any failed checks and decide the tested scope. Keep unverified runtimes out of support claims.
5. Confirm author account, free beta terms, category, tags, native file handling, archive size limit, artwork and the Dovah information link. Add the actual CI, source and manifest links to the listing.
6. Seek explicit approval for each publication. Only then upload the unchanged verified inner MO2 ZIP manually and check the platform download against its GitHub manifest. Keep the source available. No automated publishing or upstream submission is intended.
