# Regression record

Record commit, archive hashes, game/store, CPU, OS, SKSE, Address Library, Menu Framework, base FSMP version, load order and exact equipment for each run. Record expected and observed behaviour, duration or cycle count, pass/fail and redacted evidence. Separate upstream documentation, compiled code, automated tests, game observations and independent verification. See [compatibility](COMPATIBILITY.md).

## Automated checks

Run all six CTest suites for each host-supported instruction set and the Python packaging suite per docs/build-windows.md. Configuration, physics helpers, validator, mesh ownership, trace and XML pattern tests exercise isolated components. Check archive hashes, version metadata, source extraction and every variant mapping. Compilation alone cannot exercise a game hook.

## KezC7 manual matrix

All boxes are pending. Start on AE 1.6.1170 in an isolated MO2 profile with backup configuration and disposable saves. Run the same scenario with the prior known-good profile. Stop on save corruption, repeated crashes, unexpected data writes or a trapped actor. Retain evidence and roll back.

- [ ] Install clean over the required base. Check each FOMOD option in MO2 and verify winning paths and four file hashes. Launch only CPU-compatible options. Check version, symbols, logs, scripts, menu, links, report creation and Explorer selection.
- [ ] Upgrade with modified defaults, presets, userConfigs.json, Settle.ini and per-outfit overrides. Compare before and after. Reload XML and configuration, try invalid input, then uninstall and verify restoration of the base profile.
- [ ] Player and NPCs with hair, capes, robes, short and long skirts and armour. Change equipment, actor scale and number of active systems. Compare resting, walking, sprinting and rotation. Check for persistent stretching, clipping or frozen systems.
- [ ] Start a game and load an existing disposable save. Repeat loading at least ten times. Cross cells, fast travel, teleport followers, unload NPCs, observe NPC death and shut down. Run an extended session and record duration, memory trend and shutdown behaviour.
- [ ] Sit and stand at chairs, benches, thrones and furniture without usable collision. Check multiple seated NPCs, standing during settling, swapping outfits while seated, loading a seated save and ten repeated seated reloads. Look for stale colliders and constraints after departure.
- [ ] Compare short-skirt constraints, long-skirt behaviour, delayed lock, player-only mode, XML swaps, overrides, disabled auto-hug and disabled Settle. Compare logs and verify controls recover after re-enabling.
- [ ] Exercise sudden movement, teleportation, rapid root rotation, abrupt animation and pose changes, outfit replacement, manual reset, velocity recovery and initial settling. Compare guard on and off with identical equipment.
- [ ] Try representative upstream-compatible mods and a minimal setup. Check separate editions for SE 1.5.97, other AE builds, GOG and VR with their matching dependencies. Verify the VR companion remains inactive. Record each untested combination explicitly.
- [ ] Ask an independent tester to verify the downloaded hashes, source access and the primary runtime checklist on separate hardware before expanding compatibility claims.
