# Outstanding bugs and open issues

Snapshot taken 21 October 2026 (Europe/London).

This is a tracker snapshot, not a claim that every report is reproducible. The source status and wording are preserved so reports can be triaged, reproduced, merged, or closed against the original record.

## Scope

- GitHub: all 75 open issues in [DaymareOn/hdtSMP64](https://github.com/DaymareOn/hdtSMP64/issues). GitHub does not provide a single authoritative resolution field for open issues, so labels are copied where present.
- Nexus: the 102 active bug reports in [FSMP's Nexus bug tracker](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs). Active means `New issue`, `Needs more info`, `Being looked at`, or `Known issue`.
- Nexus also exposes 289 historical records: 79 `Fixed`, 78 `Not a bug`, 26 `Won't fix`, and 4 `Duplicate`. Those are not included in the active list.
- Nexus issue links use the stable issue ID as a fragment because the site opens reports in an inline panel rather than exposing a permanent row URL.

## Fixes applied in this worktree

The following source-confirmed issues have focused fixes in the current working tree. The Release plugin build and all three standalone test suites pass; live Skyrim reproduction and upstream issue closure remain separate steps.

- GitHub #78, #196, #273, #389, #427, #435, #438, #439, #441, #442, #443, #444, #445, #446, #447, #448, #449, #451, #452, #453, #454, #455, #457, #459, #460, #461, #462, and #466.
- GitHub #466 now enables and runs all three standalone doctest suites in the Windows build matrix, with a wiring check to prevent drift.
- GitHub #469 is now registered with its three event sources and its nullable event data is guarded.
- GitHub #450 now logs when `gravity-factor` is clamped; the intended upper-bound policy remains open.
- GitHub #442 now warns when XML uses shape defaults or shape `template` attributes that the runtime parser ignores; runtime shape-template semantics remain a separate design decision.
- GitHub #449 no longer hardcodes a default value in the menu tooltip; the reset value remains sourced from the shipped configuration.
- The related current Nexus armor-swap reports #1155016 and #1104574 are covered by the #435 fix.
- `smp dumptree` geometry, bone, and shader-flag lines now route through `dumpLine()` and appear in the menu Output panel (completing the #458 fix; previously only the root node lines were mirrored).
- `smp detail` no longer dereferences `armor.armorWorn->name` without a null guard; armors tracked before `attachArmor` sets the worn node no longer crash the debug command.

## GitHub open issues

| Issue | Labels | Title |
| --- | --- | --- |
| [#476](https://github.com/DaymareOn/hdtSMP64/issues/476) | — | Dynamic physics quality scaling when simulation exceeds the time budget |
| [#474](https://github.com/DaymareOn/hdtSMP64/issues/474) | — | CTD when renting a bed in Ivarstead and Sleeping. |
| [#473](https://github.com/DaymareOn/hdtSMP64/issues/473) | — | Repeated Havok CTD at SkyrimSE.exe+0B4B729 with hkpRigidBody / hdt::SkyrimPhysicsWorld during interior/exterior transition |
| [#469](https://github.com/DaymareOn/hdtSMP64/issues/469) | blocked-cloud-verify; auto-deadcode | EventDebugLogger is dead (never registered) and would crash on its first real run if wired up |
| [#466](https://github.com/DaymareOn/hdtSMP64/issues/466) | auto-consistency; auto-testgap; blocked-cloud-verify | Two of three standalone doctest suites (config_tests, xml_pattern_tests) are never built or run in CI — only BUILD_VALIDATOR_TESTS is ever turned ON |
| [#462](https://github.com/DaymareOn/hdtSMP64/issues/462) | auto-consistency; blocked-cloud-verify | logConfig prints `smp.budgetMS` while the JSON key is budgetMs — the only one of ~25 config log labels that doesn't match its configs.json key |
| [#461](https://github.com/DaymareOn/hdtSMP64/issues/461) | auto-consistency; blocked-cloud-verify | FrameType's AWithXPointToB/AWithYPointToB/AWithZPointToB are implemented in calcFrame but unreachable |
| [#460](https://github.com/DaymareOn/hdtSMP64/issues/460) | auto-consistency; auto-testgap; blocked-cloud-verify | hdtXSDValidator catches std::exception, but XMLReader throws std::string, so reader diagnostics lose their message |
| [#459](https://github.com/DaymareOn/hdtSMP64/issues/459) | auto-consistency; auto-testgap; blocked-cloud-verify | The engine, XSD validator, and hdtTemplateDefaults use three different numeric grammars |
| [#458](https://github.com/DaymareOn/hdtSMP64/issues/458) | auto-consistency; blocked-cloud-verify | `smp dumptree` mirrors only 2 of its 7 emission points into the menu Output panel |
| [#457](https://github.com/DaymareOn/hdtSMP64/issues/457) | auto-consistency; blocked-cloud-verify | castBSTriShape / castBSDynamicTriShape skip the isValidNiObject vtable guard used by sibling casts |
| [#455](https://github.com/DaymareOn/hdtSMP64/issues/455) | auto-consistency; blocked-cloud-verify | SkinAllGeometry hooks skip the a_skeleton null guard and then dereference nullable actor data in debug logging |
| [#454](https://github.com/DaymareOn/hdtSMP64/issues/454) | auto-consistency; blocked-cloud-verify | An unknown child in a compound shape silently truncates the remaining children |
| [#453](https://github.com/DaymareOn/hdtSMP64/issues/453) | auto-consistency; blocked-cloud-verify | The `smp` console help string advertises 3 subcommands while `smp help` documents 10 |
| [#452](https://github.com/DaymareOn/hdtSMP64/issues/452) | auto-consistency; blocked-cloud-verify | scanHead ignores the computed `head.isActive` wig flag when activating head-part physics |
| [#451](https://github.com/DaymareOn/hdtSMP64/issues/451) | auto-consistency; blocked-cloud-verify | DynamicHDT console logging passes `{}` placeholders to printf-style calls |
| [#450](https://github.com/DaymareOn/hdtSMP64/issues/450) | needs-po-input; auto-consistency | `gravity-factor` is clamped to [0,1] while adjacent `wind-factor` values above 1 are accepted |
| [#449](https://github.com/DaymareOn/hdtSMP64/issues/449) | needs-po-input; auto-consistency | Menu tooltip says the maximum physics NPC default is 20, but the shipped and reset default is 5 |
| [#448](https://github.com/DaymareOn/hdtSMP64/issues/448) | auto-consistency; auto-testgap; blocked-cloud-verify | XMLReader::readTransform silently ignores unknown children and can drop later origin/basis elements |
| [#447](https://github.com/DaymareOn/hdtSMP64/issues/447) | auto-consistency; blocked-cloud-verify | An unguarded `remap target` read can throw out of the DefaultBBP singleton constructor |
| [#446](https://github.com/DaymareOn/hdtSMP64/issues/446) | auto-consistency; blocked-cloud-verify | Bone-template collision filters are parsed but never transferred to created bones |
| [#445](https://github.com/DaymareOn/hdtSMP64/issues/445) | auto-consistency; blocked-cloud-verify | `weight-threshold` stops at the first matching skinned bone per vertex but keeps scanning per triangle |
| [#444](https://github.com/DaymareOn/hdtSMP64/issues/444) | auto-consistency; blocked-cloud-verify | Fallback bone creation skips the transform/factor initialization used by createBoneFromNodeName |
| [#443](https://github.com/DaymareOn/hdtSMP64/issues/443) | needs-po-input; auto-consistency | Validator claims shape collision lists replace, while runtime readers are additive |
| [#442](https://github.com/DaymareOn/hdtSMP64/issues/442) | needs-po-input; auto-consistency | Validator models per-vertex/per-triangle shape templates that the runtime parser does not implement |
| [#441](https://github.com/DaymareOn/hdtSMP64/issues/441) | auto-consistency; blocked-cloud-verify | readPerVertexShape's unknown-element warning prints the shape name instead of the offending element |
| [#439](https://github.com/DaymareOn/hdtSMP64/issues/439) | auto-consistency; blocked-cloud-verify | Config-file clamps disagree with menu slider ranges for min-fps and windStrength |
| [#438](https://github.com/DaymareOn/hdtSMP64/issues/438) | auto-consistency; blocked-cloud-verify | Hull collision shapes parse `margin` but silently discard it |
| [#436](https://github.com/DaymareOn/hdtSMP64/issues/436) | — | Recurring ACCESS_VIOLATION from ActorManager::setSkeletonsActive purge |
| [#435](https://github.com/DaymareOn/hdtSMP64/issues/435) | — | attachArmor has a missing return in an empty/has-physics guard, causing heap corruption on runtime armor swaps |
| [#434](https://github.com/DaymareOn/hdtSMP64/issues/434) | — | SMP reins on mounts: kinematic anchors that follow another actor's bones |
| [#429](https://github.com/DaymareOn/hdtSMP64/issues/429) | — | Replace periodic creature discovery sweeps with state-based reconciliation |
| [#427](https://github.com/DaymareOn/hdtSMP64/issues/427) | — | Data race: readTransform runs unlocked against the in-flight background physics step |
| [#423](https://github.com/DaymareOn/hdtSMP64/issues/423) | — | Optional legacy MCM stub so mid-game updates from 3.x do not destroy saves |
| [#417](https://github.com/DaymareOn/hdtSMP64/issues/417) | — | SMP relative to animation-binding pose for CBPC-style coexistence |
| [#414](https://github.com/DaymareOn/hdtSMP64/issues/414) | — | Papyrus LockTranslation: per-axis translation lock for a bone |
| [#413](https://github.com/DaymareOn/hdtSMP64/issues/413) | — | `smp fix xml`: remove provably removable inert bone declarations |
| [#401](https://github.com/DaymareOn/hdtSMP64/issues/401) | — | Expose SMP command dispatch and config reset through the plugin API and Papyrus |
| [#399](https://github.com/DaymareOn/hdtSMP64/issues/399) | — | Public API to attach SMP physics to an externally managed node |
| [#394](https://github.com/DaymareOn/hdtSMP64/issues/394) | — | Experimental SMP collision with nearby static world geometry |
| [#393](https://github.com/DaymareOn/hdtSMP64/issues/393) | refactor | getSkeletonData mixes a cleanHead side effect into a lookup |
| [#391](https://github.com/DaymareOn/hdtSMP64/issues/391) | — | Decouple the hdtSkinnedMesh physics core from CommonLibSSE |
| [#389](https://github.com/DaymareOn/hdtSMP64/issues/389) | bug; Crash | Uncaught exceptions in async physics tasks escape m_tasks.wait() and terminate the game |
| [#387](https://github.com/DaymareOn/hdtSMP64/issues/387) | — | Remove player-character root-rotation clamping/reset guard |
| [#386](https://github.com/DaymareOn/hdtSMP64/issues/386) | — | Reimplement the FaceGen bone-limit fix in C++ at the byte-patch site |
| [#384](https://github.com/DaymareOn/hdtSMP64/issues/384) | — | Single-package delivery with runtime CPU auto-selecting loader for AVX variants |
| [#375](https://github.com/DaymareOn/hdtSMP64/issues/375) | enhancement | Migrate Nexus-Mods/upload-action beta.7 to beta.8 |
| [#374](https://github.com/DaymareOn/hdtSMP64/issues/374) | enhancement | CI Nexus upload does not update the mod page's main version |
| [#372](https://github.com/DaymareOn/hdtSMP64/issues/372) | — | Consolidate and land the PGO/dependency performance-flags work |
| [#344](https://github.com/DaymareOn/hdtSMP64/issues/344) | — | The diff patch on Bullet is not fully applied |
| [#341](https://github.com/DaymareOn/hdtSMP64/issues/341) | — | MCM profile selection no longer shows the confirmation message |
| [#338](https://github.com/DaymareOn/hdtSMP64/issues/338) | — | The debug build does not load into SKSE |
| [#337](https://github.com/DaymareOn/hdtSMP64/issues/337) | — | `smp fix nif` bug |
| [#333](https://github.com/DaymareOn/hdtSMP64/issues/333) | — | Needlessly complex mesh collisions are dropped |
| [#325](https://github.com/DaymareOn/hdtSMP64/issues/325) | — | Dual-bound dagger physics issue |
| [#292](https://github.com/DaymareOn/hdtSMP64/issues/292) | bug | Half-loop dependencies do not work when physics objects connect through single bones |
| [#291](https://github.com/DaymareOn/hdtSMP64/issues/291) | enhancement | Are the arms animated in first person? |
| [#277](https://github.com/DaymareOn/hdtSMP64/issues/277) | enhancement | Integrate Backporter's implementation of SMP Wind |
| [#276](https://github.com/DaymareOn/hdtSMP64/issues/276) | documentation | Document the new version of Dynamic HDT |
| [#273](https://github.com/DaymareOn/hdtSMP64/issues/273) | bug; Crash | Race condition: doUpdate2ndStep runs concurrently with geometry destruction in Main::Update |
| [#239](https://github.com/DaymareOn/hdtSMP64/issues/239) | enhancement; help wanted; refactor | Remove hardcoded exterior world-space IDs from WeatherManager |
| [#198](https://github.com/DaymareOn/hdtSMP64/issues/198) | refactor | Use recursive `**/*.xml` in the .prettierrc.yaml override |
| [#196](https://github.com/DaymareOn/hdtSMP64/issues/196) | bug; Crash | Thread safety: BackupNodes static vector data race between loadConfig and hook iteration |
| [#139](https://github.com/DaymareOn/hdtSMP64/issues/139) | enhancement; good first issue | Add `minimumActiveSkeletons` setting |
| [#119](https://github.com/DaymareOn/hdtSMP64/issues/119) | enhancement; good first issue | Apply turn physics to the last part of an unclamped turn |
| [#106](https://github.com/DaymareOn/hdtSMP64/issues/106) | enhancement | Expand objects that can be declared as bones and allow child inheritance of physics movement |
| [#105](https://github.com/DaymareOn/hdtSMP64/issues/105) | enhancement | Allow direct linking to SMP XML config in weapons |
| [#101](https://github.com/DaymareOn/hdtSMP64/issues/101) | enhancement | Report collisions between actors |
| [#78](https://github.com/DaymareOn/hdtSMP64/issues/78) | bug | Declaring collision bones in a vertex shape removes tag collisions |
| [#56](https://github.com/DaymareOn/hdtSMP64/issues/56) | enhancement | Add a plugin for magnetic force |
| [#55](https://github.com/DaymareOn/hdtSMP64/issues/55) | enhancement | Integrate non-rigid-body wind |
| [#48](https://github.com/DaymareOn/hdtSMP64/issues/48) | enhancement | Improve harmonisation of mass values between SMP systems |
| [#46](https://github.com/DaymareOn/hdtSMP64/issues/46) | bug | Let plugins disable default FSMP wind and log it |
| [#36](https://github.com/DaymareOn/hdtSMP64/issues/36) | Analysis | Armor from different bodies does not appear to collide |
| [#18](https://github.com/DaymareOn/hdtSMP64/issues/18) | bug | AE: confirmed Proteus bug when switching characters with HDT-SMP features |

## Nexus active bug reports

| Report | Status | Priority | Version | Title |
| --- | --- | --- | --- | --- |
| [#1155016](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1155016) | New issue | — | FSMP 4.1.1 | Skyrim SE 1.5.97 version, FSMP v4.1.1, CTD upon equipping armor (slot 32 specifically) |
| [#1152302](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1152302) | New issue | — | FSMP 4.1.1 | HKP errors, Havok engine crashes consistently with FSMP 1.7.104 |
| [#1128811](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1128811) | New issue | — | FSMP 4.1.1 | hdtsmp.dll failed to open address library file |
| [#1126613](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1126613) | New issue | — | FSMP 4.1.1 | No FSMP (4.1.1) menu in SKSE MENU Framework (3.14.1) |
| [#1151256](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1151256) | New issue | — | FSMP 4.1.1 | trap bone alarm physics not working |
| [#1147424](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1147424) | New issue | — | FSMP 4.1.1 | CTD Last Version |
| [#1143773](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1143773) | New issue | — | FSMP 4.1.1 | SMP NPC hair crash still occurring on latest FSMP |
| [#1139945](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1139945) | New issue | — | FSMP 4.1.1 | draugr in (A) pose |
| [#1141065](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1141065) | New issue | — | FSMP 4.1.1 | No FSMP menu in MCM |
| [#1138985](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1138985) | New issue | — | FSMP 4.1.1 | CTD after saving and/or closing pause menu |
| [#1137672](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1137672) | New issue | — | FSMP 4.1.1 | ctd after updating |
| [#1136630](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1136630) | New issue | — | FSMP 4.1.1 | Changing the preset will corrupt the save file. |
| [#1107464](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1107464) | New issue | — | FSMP 4.0.1 | Some HDT-SMP armors no longer have physics |
| [#1128655](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1128655) | New issue | — | FSMP 4.1.1 | Reproducible SkyrimSE.exe+0B4B729 Havok rigid-body crash in FSMP MainHooks::Update |
| [#1132314](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1132314) | New issue | — | FSMP 4.1.1 | draugt A pose |
| [#1131728](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1131728) | Needs more info | — | FSMP 4.1.1 | CTD changing hairs on RaceMenu |
| [#1075940](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1075940) | Being looked at | High | Faster HDT-SMP 3.0.4 | Stretched mouth for some Ube Follower |
| [#1096766](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1096766) | New issue | — | FSMP 3.3.0 | Requirement for another mod |
| [#1100887](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1100887) | Needs more info | — | FSMP 4.0.1 | 发型物理无法作用 |
| [#1100329](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1100329) | Needs more info | — | FSMP 4.0.1 | 4.0.1 CTD |
| [#1100146](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1100146) | Needs more info | — | FSMP 4.0.1 | Still not appearing in SKSE Menu (FSMP 4.1) |
| [#1100136](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1100136) | Needs more info | — | FSMP 4.0.1 | 4.1 CTDs |
| [#1082567](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1082567) | Needs more info | — | Faster HDT-SMP 3.0.5 | Only version 3.0.2 works with game version 1.5.97 |
| [#1068911](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1068911) | Needs more info | — | Faster HDT-SMP 3.0.2 | CTD with HDT-SMP tails |
| [#1087922](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1087922) | Needs more info | — | Faster HDT-SMP 3.0.4 | Crash when loading save after being put in jail |
| [#1088439](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1088439) | Needs more info | — | Faster HDT-SMP 3.1.1 | CTD when NPC near |
| [#1076886](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1076886) | Needs more info | — | Faster HDT-SMP 3.0.4 | CTD on game save |
| [#1087122](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1087122) | Needs more info | — | Faster HDT-SMP 3.1.0 | Crash in MainHooks::Update near water |
| [#1084047](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1084047) | Needs more info | — | Faster HDT-SMP 3.0.6 | CTD upon unticking “Disable SMP When Wig is On” |
| [#1119587](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1119587) | Being looked at | — | FSMP 4.0.1 | CTD on interior-to-exterior cell transition |
| [#1119078](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1119078) | Needs more info | — | FSMP 4.0.1 | Freeze |
| [#1119158](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1119158) | Being looked at | — | FSMP 4.0.1 | Dead bodies flew away |
| [#1116584](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1116584) | Needs more info | — | FSMP 4.0.1 | hdtsmp64.dll creates CTD |
| [#1104340](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1104340) | Known issue | — | FSMP 4.0.1 | 4.0 bricked my saves |
| [#1086769](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1086769) | Being looked at | — | Faster HDT-SMP 3.1.0 | Starting with version 3.0.0, Serana becomes invisible |
| [#1104574](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1104574) | Being looked at | — | FSMP 4.0.1 | Skeleton::attachArmor writes to an empty vector on runtime armor swaps |
| [#1100787](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1100787) | Known issue | — | FSMP 4.0.1 | ERROR: Content not present - FSMPM - The FSMP MCM.esp |
| [#1101673](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1101673) | Known issue | — | FSMP 4.0.1 | “The page is ruined and cannot be read” in versions 4.0+ |
| [#1100864](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1100864) | Known issue | — | FSMP 4.0.1 | Save corruption |
| [#1077787](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1077787) | Needs more info | — | Faster HDT-SMP 3.0.4 | Crash while saving due to an invalid memory address |
| [#1082750](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1082750) | Needs more info | — | Faster HDT-SMP 3.0.5 | Game crash |
| [#1084131](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1084131) | Needs more info | — | Faster HDT-SMP 3.0.6 | FPS drop |
| [#1084577](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1084577) | Being looked at | — | Faster HDT-SMP 3.0.6 | Some SMP clip is caused with updates 3.0.5 and 3.0.6 |
| [#1077616](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1077616) | Needs more info | — | Faster HDT-SMP 3.0.4 | Crashes on interacting with picklock menu |
| [#1083435](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1083435) | Being looked at | — | Faster HDT-SMP 3.0.5 | LOOT error for KS Hairs: DLL casing mismatch |
| [#1089439](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1089439) | Needs more info | — | Faster HDT-SMP 3.1.1 | CTD and severe script lag in major modlists |
| [#1074219](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1074219) | Needs more info | — | Faster HDT-SMP 3.0.4 | Physics CTD |
| [#1085644](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1085644) | Being looked at | — | Faster HDT-SMP 3.0.6 | Very high frametimes since 3.0.0 |
| [#1072765](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1072765) | Needs more info | — | Faster HDT-SMP 3.0.4 | Still have invisible NPCs |
| [#1071543](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1071543) | Needs more info | — | Faster HDT-SMP 3.0.4 | Weapon node scale abnormally large on first load after cold boot |
| [#1068978](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1068978) | Needs more info | — | Faster HDT-SMP 3.0.2 | 奇怪的 bug：人物无法正常转向 |
| [#1074972](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_1074972) | Being looked at | High | Faster HDT-SMP 3.0.4 | Follower's tail scales up abnormally after FSMP3 update |
| [#590311](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_590311) | Being looked at | — | Faster HDT-SMP 1.38 | Half-loop dependencies not working |
| [#644026](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_644026) | Needs more info | — | Faster HDT-SMP 1.49.0 | Cloaks twisting and flapping |
| [#643964](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_643964) | Needs more info | — | Faster HDT-SMP 1.49.0 | Game crash to desktop |
| [#642091](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_642091) | Being looked at | — | Faster HDT-SMP 1.48.0 | Invisible player camera bug |
| [#642312](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_642312) | Needs more info | — | Faster HDT-SMP 1.48.0 | October 2022: Faster HDT-SMP not working |
| [#637974](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_637974) | Needs more info | — | Faster HDT-SMP 1.47 | Vibrating breasts/nipples |
| [#631538](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_631538) | Needs more info | — | Faster HDT-SMP 1.44 | Bow slowdown in third person |
| [#635452](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_635452) | Needs more info | — | Faster HDT-SMP 1.47 | Fatal error |
| [#634567](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_634567) | Needs more info | — | Faster HDT-SMP 1.46 | Cloaks/capes on dead bodies float up |
| [#634384](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_634384) | Needs more info | — | Faster HDT-SMP 1.46 | Gloves stuck in open-hand position |
| [#610099](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_610099) | Needs more info | — | Faster HDT-SMP 1.42 | CTD with the no-AVX version |
| [#601079](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_601079) | Needs more info | — | Faster HDT-SMP 1.40 | Hard freeze when Continue is selected |
| [#608615](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_608615) | Needs more info | — | Faster HDT-SMP 1.42 | Probable culprit of a CTD |
| [#608673](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_608673) | Needs more info | — | Faster HDT-SMP 1.42 | Massive FPS stutter (confirmed mod culprit) |
| [#612485](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_612485) | Needs more info | — | Faster HDT-SMP 1.44 | Crash/no physics with KS Hairdos on 1.6.352 |
| [#579940](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_579940) | Needs more info | — | Faster HDT-SMP 1.35 | Belly bug introduced in 1.25 |
| [#573085](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_573085) | Needs more info | High | Faster HDT-SMP 1.18 | Some outfits need to be re-equipped to have working physics |
| [#616010](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_616010) | Needs more info | — | Faster HDT-SMP 1.44 | CTD when giving arrows to a follower |
| [#626442](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_626442) | Being looked at | — | Faster HDT-SMP 1.44 | HDT/SMP clothes physics reset or stretch on load |
| [#619195](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_619195) | Needs more info | — | Faster HDT-SMP 1.44 | NPC hair SMP in crowded locations causes CTD |
| [#622292](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_622292) | Needs more info | — | Faster HDT-SMP 1.44 | Vibrating breasts |
| [#618265](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_618265) | Needs more info | — | Faster HDT-SMP 1.44 | Hair still stretches to the ground |
| [#607716](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_607716) | Needs more info | — | Faster HDT-SMP 1.42 | Stretchy vagina |
| [#615533](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_615533) | Needs more info | — | Faster HDT-SMP 1.44 | Load CTD |
| [#582117](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_582117) | Needs more info | — | Faster HDT-SMP 1.36 | First-person skeleton impacts performance even when not visible |
| [#581501](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_581501) | Needs more info | — | Faster HDT-SMP 1.36 | SE 1.36 AVX512 no-CUDA stretch bug |
| [#580760](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_580760) | Needs more info | — | Faster HDT-SMP 1.36 | Incompatibility with Proteus |
| [#600296](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_600296) | Needs more info | — | Faster HDT-SMP 1.40 | Physical problems with NPC clothing |
| [#580759](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_580759) | Needs more info | — | Faster HDT-SMP 1.36 | Duplicated outfit causes 55 FPS |
| [#606889](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_606889) | Needs more info | — | Faster HDT-SMP 1.42 | CTDs and low framerate only with hair |
| [#599142](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_599142) | Needs more info | — | Faster HDT-SMP 1.39 | Physics effects are dragged to the ground |
| [#598282](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_598282) | Being looked at | — | Faster HDT-SMP 1.39 | AE no-CUDA crash/freeze when loading save after upgrading |
| [#598140](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_598140) | Needs more info | — | Faster HDT-SMP 1.38 | NPC clothes bugged |
| [#580381](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_580381) | Being looked at | — | Faster HDT-SMP 1.36 | SMP and player-scale issues |
| [#579941](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_579941) | Being looked at | — | Faster HDT-SMP 1.35 | Configurability of unfixed timesteps is needed |
| [#583426](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_583426) | Needs more info | — | Faster HDT-SMP 1.36 | Stretching when exiting menu |
| [#590216](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_590216) | Needs more info | — | Faster HDT-SMP 1.38 | Slow-time bug |
| [#596218](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_596218) | Being looked at | — | Faster HDT-SMP 1.38 | Camera angle issue |
| [#591326](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_591326) | Needs more info | — | Faster HDT-SMP 1.38 | Re-equipping SMP hair wigs/accessories disables physics |
| [#591855](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_591855) | Being looked at | — | Faster HDT-SMP 1.38 | Problems specifically with Faster HDT-SMP and SOS |
| [#590331](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_590331) | Needs more info | — | Faster HDT-SMP 1.38 | Physics bug |
| [#586714](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_586714) | Needs more info | — | Faster HDT-SMP 1.38 | Hard freeze on start-up when Continue is selected |
| [#589189](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_589189) | Being looked at | — | Faster HDT-SMP 1.38 | Immersive First Person View conflict / camera angle issue |
| [#583606](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_583606) | Needs more info | — | Faster HDT-SMP 1.37 | Random stutter |
| [#588001](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_588001) | Needs more info | — | Faster HDT-SMP 1.38 | AE stops working |
| [#586035](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_586035) | Needs more info | — | Faster HDT-SMP 1.37 | AE follower HDT may cause CTD |
| [#583559](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_583559) | Needs more info | — | Faster HDT-SMP 1.37 | New version breaks mod-added hotkeys and other SKSE mods |
| [#583494](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_583494) | Needs more info | — | Faster HDT-SMP 1.37 | Mangles XP32 Maximum Skeleton |
| [#583542](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_583542) | Needs more info | — | Faster HDT-SMP 1.37 | Unequipping clothing breaks body physics |
| [#584001](https://www.nexusmods.com/skyrimspecialedition/mods/57339?tab=bugs#issue_584001) | Needs more info | — | Faster HDT-SMP 1.37 | AE player body resets after loading a save |

## Maintenance notes

Recheck this file against both trackers before using it as a release checklist. A report should be removed from the active list only after its source status is `Fixed`, `Not a bug`, `Duplicate`, or another explicitly resolved state. Do not infer resolution from age, lack of replies, or a title containing words such as “fixed” or “solved”.
