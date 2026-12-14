# Clothing recovery

Added 16 November 2026. The discontinuity guard follows Zorkanne33 / YoucefNabil's GPL-3.0 [FSMP Discontinuity Guard](https://github.com/YoucefNabil/FSMP-Discontinuity-Guard), commits `ca00c46c3ccf66ac6887915f4ab5f1aa059d318f` and `2482933c2aa0e15d679eb9ffbf1696d45992bf42`.

Sudden skeleton movement can sweep animated collision bones through simulated clothing, leaving cloth trapped on the wrong side. The guard carries bodies and their motion through root teleports, resets a system when at least half of its animated bones jump relative to the root, and holds a fresh system at its rest shape while its pose settles. It runs before bone velocities are calculated, on the same transform-read path as the existing resets.

The port keeps the original thresholds and separates motion classification from scene-node access so recovery can be tested without Skyrim. Carried bodies also refresh their world inertia tensor after rotation. Existing loading suspension, task waits, and player rotation limits still apply.

## Settings

The Performance page has a Clothing recovery section. Settings are stored under `smp` in `userConfigs.json`; shipped defaults and presets enable the guard.

| Key | Default | Meaning |
| --- | --- | --- |
| `guardDiscontinuities` | `true` | Enable recovery for all simulated actors. |
| `teleportSpeedLimit` | `1500` | Root translation threshold, Skyrim units per simulated second. |
| `teleportTurnLimit` | `2000` | Root rotation threshold, degrees per simulated second. |
| `poseSnapSpeedLimit` | `1200` | Animated-bone displacement threshold relative to root motion, units per simulated second. |
| `settleSpeedLimit` | `100` | Maximum relative bone speed for a calm pose. |
| `settleTimeLimit` | `1.5` | Maximum settling hold in simulated seconds; zero disables the hold. |

A fresh system is released after 0.25 seconds of continuous calm or at the settling deadline. A long frame compressed by the solver's substep limit can trigger recovery. Debug logging records carries, pose restarts, and settling release.

This addresses discontinuous motion. It cannot add missing collision shapes, repair an outfit's XML, or guarantee that fast normal animations never clip.

## Verification

Enable `BUILD_PHYSICS_TESTS` alongside the existing test options. The suite checks root translation/rotation, root-relative pose detection, the half-bone threshold, settling/deadline behaviour, disabled/invalid-step handling, velocity carry, and rotated inertia.

In Skyrim, test equipping an outfit during movement, follower teleportation, fast travel, sitting/standing, animation scene entry/exit, and save loading. Check hair, skirts and capes on both player and NPCs, plus scaled actors and the existing player rotation options. Compiling and running unit tests does not replace these visual checks.

## MO2 packages

`scripts/package-mo2.ps1` produces a FOMOD installer with one CPU selection and matching PDB symbols, plus a corresponding source archive. Install it after the base FSMP mod and let it overwrite the DLL and shipped configuration. Retain the base mod for its scripts and physics assets, and retain your existing `userConfigs.json`.

Choose one CPU variant: No AVX, AVX, AVX2, or AVX-512. AVX-512 requires a supported CPU and OS; building that variant does not establish that it can execute on the build machine. SKSE, Address Library and SKSE Menu Framework remain separate requirements. The DLLs are built with SE, AE and VR enabled; the code changes introduce no new runtime addresses.
