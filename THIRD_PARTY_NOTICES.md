# Third-party notices

Review basis is the four Windows static-md presets, vcpkg baseline [60b06921c7c7ac787b23a222dfab5cdd3911712e](https://github.com/microsoft/vcpkg/tree/60b06921c7c7ac787b23a222dfab5cdd3911712e) and repository overlays. Installed port copyright files and SPDX records were checked against the local AVX2 tree. Each assembled build supplies its own inventory. Compare those records before distribution.

## How to read the tables

Static and header components can contribute code to distributed DLLs even when the linker discards unused functions. Treat them as included for notices. Test and host tools are excluded from the installation. MIT and BSD notices include copyright, terms and disclaimer. BSD-3 also forbids use of contributors' names for endorsement. Retain zlib attribution, mark altered sources and preserve notices. Apache-2.0 requires the licence, applicable attribution and NOTICE text, and change notices for modified files. These permissive terms generally allow combination under GPLv3. GPL components retain their own grants, notices, warranty exclusions and corresponding-source obligations. See [compliance](COMPLIANCE.md) for unresolved scope questions.

| Installed component and source | Author or notice holder | Licence and use |
| --- | --- | --- |
| [Bullet 3.25 port 3](https://github.com/bulletphysics/bullet3/tree/3.25) | Erwin Coumans and Bullet contributors | zlib core, static. Altered springs by blake-fm and patches in cmake/ports/bullet3. Extras and example libraries excluded. |
| [Detours 2025-06-20](https://github.com/microsoft/Detours/tree/9764cebcb1a75940e68fa83d6730ffaf0f669401) | Microsoft | MIT, static |
| [DirectXMath 2026-03-12](https://github.com/microsoft/DirectXMath/tree/apr2025) | Microsoft | MIT, transitive headers. Port version differs from source tag. |
| [DirectXTK 2026-03-31](https://github.com/microsoft/DirectXTK/tree/mar2026) | Microsoft | MIT, static dependency |
| [doctest 2.5.1](https://github.com/doctest/doctest/tree/v2.5.1) | Viktor Kirilov | MIT, tests only |
| [fmt 12.1.0](https://github.com/fmtlib/fmt/tree/12.1.0) | Victor Zverovich and contributors | MIT with upstream exception, static and headers |
| [miniz 3.1.1](https://github.com/richgel999/miniz/tree/3.1.1) | RAD Game Tools, Valve Software, Rich Geldreich and Tenacious Software | MIT, static |
| [pugixml 1.15 port 1](https://github.com/zeux/pugixml/tree/v1.15) | Arseny Kapoulkine | MIT, static |
| [rapidcsv 8.92](https://github.com/d99kris/rapidcsv/tree/v8.92) | Kristofer Berggren | BSD-3-Clause, headers |
| [RapidJSON 2023-07-17 overlay](https://github.com/thorsten-klein/rapidjson/tree/e38f585dc7a174a6664860986dcaaed959957cf0) | THL A29 Limited and Milo Yip, msinttypes by Alexander Chemeris | MIT headers and BSD notices. Exclude bin/jsonchecker, whose JSON licence adds restrictions. |
| [spdlog 1.17.0](https://github.com/gabime/spdlog/tree/v1.17.0) | Gabi Melman and contributors | MIT, static |
| [oneTBB 2022.3.0](https://github.com/oneapi-src/oneTBB/tree/v2022.3.0) | Intel and contributors | Apache-2.0, static. Check separate NOTICE material on release restore. |
| [vcpkg-cmake 2024-04-23 and vcpkg-cmake-config 2024-05-23](https://github.com/microsoft/vcpkg) | Microsoft | MIT host build helpers, no runtime payload |
| [Tracy 0.15.0](https://github.com/wolfpld/tracy/blob/v0.15.0/LICENSE) | Bartosz Taudul | BSD-3-Clause. Optional linked profiler only, excluded from candidates. |

## Submodules, embedded code and assets

| Source | Author or notice holder | Terms and distribution |
| --- | --- | --- |
| [CommonLibSSE NG / CommonLibVR 3d81614617910e7f34b33d8750881811b5e36445](https://github.com/alandtse/CommonLibVR/tree/3d81614617910e7f34b33d8750881811b5e36445) | Ryan-rsm-McKenzie, alandtse and contributors | Static, GPL-3.0-or-later with EXCEPTIONS.md. Original MIT text retained for attribution. |
| [OpenVR 60eb187801956ad277f1cae6680e3a410ee0873b](https://github.com/ValveSoftware/openvr/tree/60eb187801956ad277f1cae6680e3a410ee0873b) | Valve Corporation | BSD-3-Clause. Headers, source and Win64 import library in source bundle. VR runtime separate. |
| [nifly 8e98192ebd1307962b1a9d5df36d1214808a840c](https://github.com/ousnius/nifly/tree/8e98192ebd1307962b1a9d5df36d1214808a840c) | ousnius and contributors | GPLv3, static. Source includes external/half.hpp 2.2.1 by Christian Rau (MIT) and Miniball.hpp dated 2021-11-12 by Bernd Gaertner (GPL-3.0-or-later). Both header notices retained. |
| [MinHook c3fcafdc10146beb5919319d0683e44e3c30d537](https://github.com/TsudaKageyu/minhook/tree/c3fcafdc10146beb5919319d0683e44e3c30d537) | Tsuda Kageyu and Vyacheslav Patkov | BSD-2-Clause. CommonLib compiles HDE64 for patch checks. Decoder sources and full notice included when enabled. |
| [Settle, FSMP integration and Discontinuity Guard](PROVENANCE.md) | Robert / Flob26 and Zorkanne33 / YoucefNabil | Exact revisions and terms in provenance. Settle is a separate distributed DLL under GPL-3.0-or-later. Integration and guard code are built into hdtsmp64 under GPLv3 with retained exceptions where applicable. |
| [SKSE Menu Framework](https://github.com/QTR-Modding/SKSE-Menu-Framework-3/tree/24c40c925650c033b42fea2f61bd5a0382e03e74) and [Dear ImGui](https://github.com/ocornut/imgui) | A. Thiago Kaqiue and Omar Cornut | FSMP SDK Git blob 1d218ccdcf24bb207c73594e8bfdd2c5a79cce1b calls a separately installed DLL. Compared with resources/SKSEMenuFramework.h at the linked revision, it adds a filesystem include and omits the GetMainWindow wrapper and typedef. The bundled LGPL-2.1 and MIT notices match that revision. Confirm exact derivation and any relinking requirements. Font Awesome glyphs use the external framework, no icon font is bundled. |
| [Roboto Mono Regular 3.001](https://github.com/googlefonts/RobotoMono/tree/7bf0b33178844cc7d0c9915b746ece1be7f46bea) | Copyright 2015 The Roboto Mono Project Authors. Historical FSMP credit retained here, Copyright 2015 Google Inc. All Rights Reserved. Designed by Christian Robertson. | SIL Open Font License 1.1, separate font asset. Unmodified fonts/ttf/RobotoMono-Regular.ttf under the installed filename FSMPMono.ttf, SHA-256 af0bff7599c3df3831755c16e39b3c496df74b8c8d8a1161b14dc8461be17cb4. Include the copyright and full OFL, retain the font's separate licence and never sell the font by itself. |
| [DynamicHDT](https://www.nexusmods.com/skyrimspecialedition/mods/63017) | SesamePaste credited in inherited readme, MIT text names DaymareOn 2022 | GPLv3 script source retained at FSMP base with original MIT text. Resolve attribution difference. Compiled PEX supplied by user's base installation. |

Configs, localisation, presets, physics XML fixtures, example files, documentation and Papyrus declarations retain project or component notices. No inherited logos, installer art, game binaries, graphic replacements, profiler, standalone Menu Framework, SKSE loader or Address Library database ship in the installer. Obtain the matching game, SKSE, Address Library and base files separately. The setup references the system Windows and Visual C++ runtimes.

Installed notices are under Licenses, with port-specific files under Licenses/vcpkg. The source archive also contains dependency-inventory with per-variant SPDX files and installed status. A reference or declared version alone does not settle missing permission evidence.
