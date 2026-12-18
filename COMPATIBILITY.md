# Compatibility

The upstream code contains multiple runtime targets. Compiling those paths is separate from establishing runtime compatibility. No Community Edition runtime is independently verified yet.

| Runtime | Inherited target | Community Edition build | In-game status |
| --- | --- | --- | --- |
| Steam AE 1.6.1170 | AE | Multi-runtime | Primary test target, untested on this candidate |
| SE 1.5.97 | SE | Multi-runtime | Untested |
| Other AE builds including later releases | Varies with addresses and hooks | AE code compiled | Verify each exact executable separately |
| GOG including 1.6.1179 | Version metadata present | AE code compiled | Untested, require appropriate SKSE and address data |
| VR | VR | Core path compiled | Untested, Settle inactive |

Use a legal game installation, matching SKSE and Address Library, a compatible Visual C++ x64 runtime, and the base FSMP package with scripts. Install SKSE Menu Framework for configuration UI. Exact minimum versions and base-file compatibility remain open. No SKSE, game or library database files are bundled. Install SMP-enabled meshes and XML separately.

Choose exactly one matching DLL pair. No AVX is the conservative x64 choice. AVX requires OS support as well as CPU features. AVX2 builds require AVX2 and FMA. Verify all required extensions before selecting AVX-512. Automatic CPU detection is unavailable. Do not layer another FSMP DLL replacement or separate Settle over this installation.
