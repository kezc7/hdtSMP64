# FSMP Community Edition

An independently maintained, unofficial fork of Faster HDT-SMP, focused on stability, physics corrections, compatibility and community-contributed improvements.

Maintained by [KezC7](https://github.com/kezc7). This project has no affiliation with or endorsement from the original Faster HDT-SMP development team. Community Edition does not imply endorsement by the wider FSMP community.

**Pre-release.** The first test target is Skyrim AE 1.6.1170 on Windows. See [compatibility](COMPATIBILITY.md) before installing. No public Community Edition build has been approved.

## What it does

Faster HDT-SMP supplies the physics engine for compatible meshes, configuration, validation and DynamicHDT interfaces. Hair, clothing and armour still require their own SMP assets. This fork integrates [Settle](docs/seat-collision.md) for seated cloth and [Discontinuity Guard](docs/clothing-recovery.md) for sudden actor movement. The fork also contains changes to loading, task ordering and ownership checks. [Provenance](PROVENANCE.md) separates these changes from the original projects.

## Install with Mod Organizer 2

1. Use an isolated profile and a disposable save. Back up user configuration, including userConfigs.json and Settle.ini. Match SKSE and Address Library to the game executable. Install [SKSE Menu Framework](https://www.nexusmods.com/skyrimspecialedition/mods/120352) for the menu.
2. Keep the [base Faster HDT-SMP installation](https://www.nexusmods.com/skyrimspecialedition/mods/57339) enabled, including DynamicHDT scripts and any required support files. This edition is an overlay. The exact base file set must be validated before public release.
3. [Verify the archive](BUILD_VERIFICATION.md), install the MO2 ZIP as a separate mod after the base and choose one CPU variant. Choose No AVX when unsure. Do not select a higher variant without CPU and OS support.
4. Let this overlay supply both hdtsmp64.dll and Settle.dll under SKSE/Plugins, with their matching PDBs. Disable competing replacement DLLs and standalone Settle. Preserve personal overrides separately and compare defaults before applying them.
5. Launch through SKSE. Check the edition and CPU in the menu and log, check Settle.log and run the [smoke tests](TESTING.md). To roll back, close the game, disable this overlay, restore the previous configuration and use your pre-test save.

## Project links

- [Changes](CHANGELOG.md), [known issues](KNOWN_ISSUES.md), [support](SUPPORT.md) and [security](SECURITY.md)
- [Contributing](CONTRIBUTING.md), [build instructions](docs/build-windows.md), [upstream tracking](UPSTREAM.md) and [CI](https://github.com/kezc7/hdtSMP64/actions)
- [Credits](CREDITS.md), [third-party notices](THIRD_PARTY_NOTICES.md) and [distribution conditions](COMPLIANCE.md)

Modified from Faster HDT-SMP in September–December 2026. Distributed under [GNU GPL version 3](LICENSE) with the retained [additional permissions](EXCEPTIONS) where applicable. Provided without warranty. Original copyrights and individual notices remain in force.
