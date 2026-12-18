# Seat collision and seated cloth

FSMP Community Edition includes Settle by Robert / Flob26. The companion provides furniture collision for SMP cloth, thigh and calf constraints for seated short skirts, an optional settle lock, outfit overrides and seated physics-file swaps.

The imported source declares Settle 1.0.3. This fork builds its companion as 1.0.4 because it includes the local fix for SKSE's save-load result handling. See [provenance](../PROVENANCE.md) for the source revisions.

The implementation is adapted from [Settle](https://github.com/Flob26/Settle/tree/707a920db5428a2a49c614c722f91f8441100223) (`707a920`) and its [FSMP changes](https://github.com/Flob26/Settle-hdtSMP64/commit/c0d6cd3e60451938982447dacf154512624a7df6) (`c0d6cd3`). See the [Nexus page](https://www.nexusmods.com/skyrimspecialedition/mods/199431) for the original mod. Both projects use GPL-3.0; the companion plugin's license is included in `plugins/settle/LICENSE`.

## Installation

Install the MO2 archive after the base FSMP installation and earlier clothing-recovery overlay. Select one CPU variant; Ryzen 5000 supports AVX2. The package supplies matching `hdtsmp64.dll`, `Settle.dll` and PDBs. Let this package win file conflicts with standalone Settle or clipping-fix packages that replace FSMP. Keep the normal SKSE, Address Library and SKSE Menu Framework requirements.

Settle runs on SE/AE. The author's testing targets AE 1.6.1170; other runtimes still need game testing. The FSMP DLL retains VR support, but the companion plugin is inactive in VR. Horses and general world-geometry collision are outside this feature.

## Settings

Edit `Data/SKSE/Plugins/Settle.ini`, then stand up and sit again. Defaults apply to the player and nearby NPCs. Upward seat surfaces push cloth onto chairs; higher armrest surfaces are filtered. Furniture without usable collision has no seat collider. Primitive collision may use a bounding-box approximation.

Short skirts gain leg constraints while seated. Long skirts retain ordinary physics and seat collision. After 2.5 seconds seated, the constraints lock at their settled relative position; standing removes them. Outfit-dependent classification can need tuning, especially slit skirts or unusual bone layouts.

- `bAutoHug=0`: seat collision without automatic leg constraints.
- `fHugFreezeDelay=0`: keep seated cloth moving instead of locking it.
- `bPlayerOnly=1`: limit the feature to the player.
- `bEnabled=0`: disable the feature on the next sit.
- `Settle/HugOverrides/*.ini`: change hug settings for a specific physics XML path.
- `Settle/SeatSwap/*.ini`: map a standing XML path to a hand-tuned seated XML.

The example override file is commented out. Diagnostics go to `Settle.log` alongside the SKSE logs. `bHugDebug=1` records per-bone selection decisions; `bDebugObj=1` writes the player's extracted furniture mesh for inspection.

## Integration checks

The r2 package fixes a crash after loading a save. Settle now reads SKSE's post-load result as a flag and schedules the seated-actor scan after a successful load.

The world-collision API remains compatible with Settle interface v5. Collider input and hug parameters reject non-finite values and invalid solver limits. Hug constraints belong to their physics system, so replacing an outfit cannot leave a delayed freeze holding references to its destroyed bones. One main-thread tick handles freeze timing, stale-actor cleanup and a deferred seated-actor scan after loading; queued furniture events from an older load are discarded. A failed XML rebuild retains the previous system.

The standalone physics tests cover collider validation, older parameter structures and invalid hug settings alongside the discontinuity guard. Runtime acceptance still needs Skyrim: test chairs/benches/thrones, short and long skirts, multiple seated NPCs, outfit replacement, standing during settling, and loading twice while seated. Confirm ordinary movement, teleport recovery and transitions between sitting and standing remain stable. Builds and unit tests do not establish visual collision quality.
