# Code findings from the outstanding-bugs snapshot

Reviewed against the current checkout on 21 October 2026. This is a source audit, not a claim that every report is currently reproducible.

The implementation batches have now been applied in the working tree. The findings below describe the pre-fix source state; the tracker in `docs/outstanding-bugs.md` records the focused changes. The Release plugin build and standalone tests pass, while runtime Skyrim verification remains outstanding.

## Directly supported by the current source

| Issue | Finding | Primary code location |
| --- | --- | --- |
| #469 | `EventDebugLogger` implements handlers but is never registered with any event source. It is dead code unless a caller adds it as a sink. | `src/EventDebugLogger.cpp`; startup sink registration in `src/main.cpp` |
| #466 | The test targets are optional, but CI configures only `BUILD_VALIDATOR_TESTS=ON`; `BUILD_PATTERN_TESTS` and `BUILD_CONFIG_TESTS` are omitted. | `CMakeLists.txt:36-69`, `.github/workflows/build.yml:194` |
| #462 | `logConfig()` emits `smp.budgetMS`, while JSON parsing and serialization use `budgetMs`. | `src/config.cpp:219`, `src/GlobalConfig.cpp:113,187` |
| #449 | The menu tooltip hardcodes `default 20`, but the shipped and Default preset configurations use 5; the reset value comes from `shippedDefaults()`, so the UI text can disagree with the actual reset behavior. | `src/UI/FSMPMenu.cpp:690-692`; `configs/configs.json:14`; `configs/configsPresets/Default.json:13` |
| #461 | `calcFrame()` implements the three `AWith*PointToB` cases, but `parseFrameType()` only accepts `frameInA`, `frameInB`, and `frameInLerp`. XML cannot select those cases. | `src/hdtSkyrimSystem.cpp:1026-1038`, `1201-1234` |
| #460 | `XMLReader` threw `std::string`, while the XSD validator and runtime loader catch `std::exception`; the original parser message was therefore lost. | `src/XmlReader.cpp:11-95`; `src/hdtSkyrimSystem.cpp:364`; `src/Validator/Validators/hdtXSDValidator.cpp:362-366` |
| #459 | Runtime float parsing trims whitespace, accepts comma decimals and a leading `+`; the XSD validator uses `from_chars` directly, and template-default extraction uses a narrower regex. The three paths accept different lexical forms. | `src/XmlReader.cpp:7-24`; `src/Validator/Validators/hdtXSDValidator.cpp:151-160`; `src/Validator/Utils/hdtTemplateDefaults.cpp:58-74,330-344` |
| #457 | `castBSTriShape()` and `castBSDynamicTriShape()` call virtual casts without the `isValidNiObject()` guard used by `castNiNode()`. Invalid or unresolved NIF pointers can fault before the cast returns. | `src/NetImmerseUtils.h:55-63` |
| #455 | `SkinAllGeometryCalls()` and `SkinAllGeometry__Hook()` dereference `a_skeleton` without a null guard. Their debug expressions also call `GetBaseObject()->formID` after checking only `GetUserData()`. | `src/Hooks.cpp:33-70,108-139` |
| #454 | The outer compound-shape reader has no unknown-child branch. An unknown child is not skipped; its end tag can be interpreted as the compound's end, so later children are silently lost. | `src/hdtSkyrimSystem.cpp:630-661` |
| #452 | `scanHead()` creates head physics with `isActive`, ignoring `head.isActive`. A wig-hidden head can therefore be activated during the initial scan and only corrected later by activity reconciliation. | `src/ActorManager.cpp:1329-1336`; later correction at `1209-1223` |
| #451 | Several `RE::ConsoleLog::Print()` calls use `{}` placeholders, although that API is printf-style. Those messages can print literally or consume arguments incorrectly. | `src/dhdtPapyrusFunctions.cpp:419,480`; `src/dhdtOverrideManager.cpp:123` |
| #450 | `<gravity-factor>` is clamped to `[0,1]`, while `<wind-factor>` is only clamped at the lower bound. The parser and the adjacent fields therefore have inconsistent upper-bound semantics. | `src/hdtSkyrimSystem.cpp:501-504` |
| #448 | `XMLReader::readTransform()` ignores unknown child elements without skipping them. A nested unknown element can cause its end tag to terminate the transform early and discard later `origin` or `basis` elements. | `src/XmlReader.cpp:227-248` |
| #447 | The `remap` reader fetches `target` without a guarded lookup. A malformed `<remap>` can throw while constructing the `DefaultBBP` singleton. | `src/hdtDefaultBBP.cpp:61-66` |
| #446 | Bone-template collision lists are parsed into `BoneTemplate` but never copied into `SkyrimBone`; the template collision-filter value is likewise not consumed by runtime collision setup. | `src/hdtSkyrimSystem.cpp:486-500,688-694`; `src/hdtSkinnedMesh/hdtSkinnedMeshBone.cpp:28-35` |
| #442 | The validator models `per-vertex-shape-default` / `per-triangle-shape-default` and shape `template` attributes, but the runtime loader only handles concrete shape elements and ignores those template constructs. The validator now reports them as warnings instead of silently endorsing them. | `src/hdtSkyrimSystem.cpp:297-315`; `src/Validator/Utils/hdtTemplateDefaults.cpp`; `src/Validator/hdtAssetValidator.cpp` |
| #443 | Validator replacement semantics covered shape collision lists even though runtime shape readers only add entries; only bone-template collision lists are replaced. | `src/Validator/Utils/hdtTemplateDefaults.cpp:225-229,669,831`; `src/hdtSkyrimSystem.cpp:874-980` |
| #445 | Per-vertex `weight-threshold` stops after the first matching bone; per-triangle keeps scanning. The two readers have different duplicate-name behavior. | `src/hdtSkyrimSystem.cpp:882-890,981-988` |
| #441 | The unknown-element warning in the per-vertex reader prints the enclosing shape's `name` instead of the offending `nodeName`. | `src/hdtSkyrimSystem.cpp:893-896` |
| #439 | JSON clamps `min-fps` to `[1,300]` and `windStrength` to `[0,1000]`, while the menu exposes `[60,300]` and `[0,100]`. Config-file and UI behavior diverge. | `src/GlobalConfig.cpp:123,128`; `src/UI/FSMPMenu.cpp:751-805` |
| #438 | Hull parsing stores `<margin>` in a local variable but never applies it to the returned `btConvexHullShape`. | `src/hdtSkyrimSystem.cpp:584-601` |
| #435 | `attachArmor()` logs the empty/already-physical guard but falls through to `armors.back()`. An empty vector is an immediate out-of-bounds access; an existing physics entry can also be overwritten. | `src/ActorManager.cpp:942-946` |
| #389 | The background physics task is submitted without an exception boundary. `m_tasks.wait()` can rethrow a task exception on the game thread and terminate the process. | `src/hdtSkyrimPhysicsWorld.cpp:129-130,176-180` |
| #196 | `BackupNodes` is a shared static vector. `applyConfig()` replaces it while the BipedAnim hook iterates it, with no common lock or immutable snapshot. | `src/Hooks.h:149`; `src/config.cpp:54`; `src/Hooks.cpp:319,345` |
| #78 | Body-level tag filtering runs before per-bone filtering. A non-empty bone whitelist can therefore prevent a tag-allowed pair from reaching the bone-level test. | `src/hdtSkinnedMesh/hdtSkinnedMeshBody.cpp:237-253`; `src/hdtSkinnedMesh/hdtDispatcher.cpp:21-36` |

## Likely related, but not proven from the title alone

| Issue | Assessment |
| --- | --- |
| #436 | The issue discussion correlates the crash with Immersive Equipment Displays and does not establish an FSMP fault. The purge path remains a lifetime-sensitive area, but it should be retested without IED before changing ownership logic. |
| #473 and Nexus #1128655 | The GitHub report's follow-up identifies Dova Jump as the trigger, and the reporter says removing it stopped the crashes. No FSMP source change is justified by that report. |
| #474 | The report's follow-up points to DynamicShader/DynamicSnow as likely graphics-mod causes. The stack alone does not establish an FSMP fault. |
| #427 and #273 | The current code serializes frame simulation through `m_lock`, and the current branch also waits for outstanding physics tasks before Skyrim's update. These issues appear mitigated here, although setup/removal paths still deserve a stress test. |
| #1143773, #1116584, and older hair/scene CTD reports | They plausibly overlap #436 and the scene-node lifetime path, but old Nexus titles do not identify a unique source cause. |

## Appears fixed or no longer matches this checkout

- #444: `getOrCreateBone()` now calls `createBoneFromNodeName()`, which initializes transforms, margin, gravity, and wind factors.
- #449: the menu tooltip no longer claims a hardcoded default that can drift from `configs/configs.json`.
- #458: current `smp dumptree` output routes through `smpEcho()`, which mirrors the output into the menu ring buffer.

## Nexus triage

The most useful current Nexus reports are the 4.1.1 reports that map to the source findings above:

- Armor/equipment CTDs (#1155016 and #1104574) map directly to #435.
- Havok/`MainHooks::Update` CTDs (#1152302 and #1128655) need mod-isolation testing; #1128655 is correlated with the external Dova Jump mod in the GitHub follow-up.
- Hair/NPC CTDs (#1143773 and #1116584) are candidates for #436, but are not independently diagnosable from their titles.

Most remaining Nexus entries are for 1.35–4.0.x or describe environment, packaging, UI, or asset-specific behavior. They should not be treated as current FSMP code bugs without a reproduction on this checkout.

## Priority order

1. Fix or reproduce #435 first; it contains a direct out-of-bounds path and is also represented by current Nexus armor-swap reports.
2. Resolve the scene/task lifetime cluster: #436, #427, #273, #389, plus the newer Havok CTDs.
3. Fix the parser/validator correctness cluster: #447, #448, #459, #460, #441, and #438.
4. Fix the smaller deterministic issues: #443, #446, #445, #450, #451, #452, #455, #457, #462, and #469.
