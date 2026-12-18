# Source provenance and modification notice

FSMP Community Edition is a modified work maintained by KezC7. The fork changed loading and task handling in September 2026, integrated clothing and furniture code on 16–17 November 2026 and changed branding, build controls, packaging and notices in December 2026. Relevant history includes aadf6ca, ea30b62, ea33718 and integration merge 699dad33f97e0ad1c916cadb0a91f7d8bab09bd8. Imported revisions identify reference snapshots. The integrated files have local changes.

## Faster HDT-SMP

[Ancestry and contributor acknowledgements](CREDITS.md) trace HydrogensaysHDT, aers, Karonar1 and DaymareOn / DaydreamingDay. The reference snapshot is [DaymareOn/hdtSMP64 at b4b4543102561f4953b10f9afbc38c07345154b3](https://github.com/DaymareOn/hdtSMP64/tree/b4b4543102561f4953b10f9afbc38c07345154b3). Core src, configurations, menu, validator, DynamicHDT, builds, tests and presets derive from that project. The reference LICENSE and EXCEPTIONS agree with the retained GPLv3 and additional permissions after line-ending normalisation.

## Seat collision

[Flob26/Settle at 707a920db5428a2a49c614c722f91f8441100223](https://github.com/Flob26/Settle/tree/707a920db5428a2a49c614c722f91f8441100223) supplies Robert's plugin main, configuration, per-outfit examples and swap instructions under plugins/settle. Copyright (C) 2026 Robert. GPL-3.0-or-later per the source header, with no warranty. Upstream LICENSE agrees with plugins/settle/LICENSE. Version 1.0.3 identifies the import. The integrated 1.0.4 build reads the SKSE post-load result as a flag and defers scanning until a successful load. Its CMake project and the r2 change record describe that local revision.

[Flob26/Settle-hdtSMP64 at c0d6cd3e60451938982447dacf154512624a7df6](https://github.com/Flob26/Settle-hdtSMP64/tree/c0d6cd3e60451938982447dacf154512624a7df6) supplies the world collision interface, furniture colliders, seated cloth, constraints and associated options. See src/WorldCollisionAPI.h, hdtWorldCollider.*, hdtSeatHug.* and the associated system and plugin entry points. Its GPLv3 LICENSE and EXCEPTIONS match the base texts. The integration retains interface v5 and adds bounds checks in hdtWorldCollisionValidation.h, system-owned constraints, deferred cleanup, stale-event rejection and failed-swap recovery.

## Clothing recovery

Zorkanne33 / YoucefNabil's [initial changes at ca00c46c3ccf66ac6887915f4ab5f1aa059d318f](https://github.com/YoucefNabil/FSMP-Discontinuity-Guard/tree/ca00c46c3ccf66ac6887915f4ab5f1aa059d318f) and [follow-up at 2482933c2aa0e15d679eb9ffbf1696d45992bf42](https://github.com/YoucefNabil/FSMP-Discontinuity-Guard/tree/2482933c2aa0e15d679eb9ffbf1696d45992bf42) cover teleports, pose changes and initial settling. Both LICENSE and EXCEPTIONS match the base texts. See src/hdtDiscontinuityGuard.*, hdtSkyrimSystem.cpp, GlobalConfig, menu controls, presets and tests/physics. This port separates classification from scene reads and refreshes inertia after rotation.

## Independent work

Loading guards, callback diagnostics and pre-update task waits predate the combined import in this fork. The edition uses a separate version, text-only installer and private testing workflow for local packages. Upstream publishing and branch synchronisation were removed from the edition branch. The installer omits inherited graphics and the compiled Papyrus file. The original history remains available. No new ownership of upstream work is claimed.
