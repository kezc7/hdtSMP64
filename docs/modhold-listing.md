# Modhold listing draft

**Internal preparation. Hold for approval.** Confirm category and tags in the live form, test the exact base dependency and add the final source, SHA-256 manifest and run links beside the download. Never use a LOCAL archive.

## Listing fields

| Field | Draft value |
| --- | --- |
| Title | FSMP Community Edition |
| Maintainer | [KezC7](https://modholdmods.com/u/KezC7) |
| Game and proposed category | Skyrim Special Edition / Frameworks |
| Proposed tags | SKSE, SMP, Physics, Stability, Framework, Beta |
| Version | 0.1.0-beta.1 |
| Access | Free, proposed beta, MO2 archive |
| Permission text | GNU GPL version 3 with retained additional permissions where applicable. You may use, modify and redistribute covered code under the included terms. Preserve component notices. |

## Short description

An independently maintained, unofficial fork of Faster HDT-SMP, focused on stability, physics corrections, compatibility and community-contributed improvements.

## Description

This edition brings two community projects together with the existing Faster HDT-SMP engine. It gives players and mod authors a place to test these integrations together and report problems against a specific build. KezC7 maintains this fork independently. It is unaffiliated with the original Faster HDT-SMP development team and has no endorsement from that team or the wider community.

The original engine provides mesh physics, XML configuration, validation, scripting and the configuration menu. You still need SMP-enabled hair, clothing or armour. Robert / Flob26's Settle adds furniture collision for cloth, seated constraints for short skirts and outfit overrides. Zorkanne33 / YoucefNabil's Discontinuity Guard handles abrupt changes in position or pose and the initial settling of new systems.

The fork includes changes to loading callbacks and task waits, handling of the post-load result in Settle 1.0.4, checks on collider data, and cleanup when outfits change. The first beta groups these changes with a four-option installer, separate version information and build verification instructions.

## Requirements and installation

1. Back up settings and use a separate MO2 profile with a disposable save. The primary test target is Skyrim AE 1.6.1170. Install matching SKSE, Address Library and Visual C++ x64 runtime, plus [SKSE Menu Framework](https://www.nexusmods.com/skyrimspecialedition/mods/120352) for the menu.
2. Install and keep [Faster HDT-SMP by DaymareOn / DaydreamingDay and contributors](https://www.nexusmods.com/skyrimspecialedition/mods/57339) enabled for the base scripts and support files.
3. Compare the downloaded ZIP's SHA-256 with the independently obtained GitHub manifest. Install as a separate mod after the base. Choose No AVX if unsure. Use AVX, AVX2 with FMA or AVX-512 only with appropriate hardware and OS support.
4. Confirm that Community Edition wins both hdtsmp64.dll and Settle.dll. Disable separate Settle and competing FSMP replacements. Verify settings, launch through SKSE and check the log and menu version. To remove, disable the overlay and restore the previous settings and save.

## Limitations

Beta testing is pending. Other runtime versions, GOG and VR have no Community Edition in-game sign-off. Settle is inactive in VR. Furniture geometry, skeletons and outfit XML vary. Some chairs lack collision and some outfits need overrides. Clipping, instability and conflicts remain possible.

## Credits, source and help

Original ancestry includes HydrogensaysHDT, aers, Karonar1 and DaymareOn / DaydreamingDay. See [full installer credits](https://github.com/kezc7/hdtSMP64/blob/feature/community-edition-readiness/CREDITS.md), [Settle](https://github.com/Flob26/Settle), [its engine integration](https://github.com/Flob26/Settle-hdtSMP64) and [Discontinuity Guard](https://github.com/YoucefNabil/FSMP-Discontinuity-Guard).

[Source repository](https://github.com/kezc7/hdtSMP64) · [Builds](https://github.com/kezc7/hdtSMP64/actions) · [Report a problem](https://github.com/kezc7/hdtSMP64/issues)

Covered code is available under GPLv3 without warranty. See LICENSE, EXCEPTIONS and THIRD_PARTY_NOTICES.md in the archive. Use BUILD_VERIFICATION.md to check the archive, individual files and build provenance. Include the edition, commit, CPU choice, game version and redacted logs in reports.
