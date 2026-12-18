# Windows build

This repository builds the native `hdtsmp64.dll` SKSE plugin with CMake, Visual Studio 2022, and vcpkg manifest mode. The repository pins the vcpkg dependency baseline in `vcpkg.json` and supplies overlay ports/triplets in `cmake/`.

The `vs2022-windows-ae-1170` preset compiles the Skyrim AE runtime configuration used by Skyrim AE 1.6.1170. The runtime version is selected by Address Library at runtime; the preset does not bundle Skyrim or Address Library files.

## Clean checkout

Open **Developer PowerShell for VS 2022** or a regular PowerShell with Visual Studio 2022 Desktop development with C++ installed:

```powershell
git clone https://github.com/kezc7/hdtSMP64.git
Set-Location hdtSMP64
git switch dev
git submodule update --init --recursive
```

Install CMake 3.22 or newer and Visual Studio 2022 with:

- Desktop development with C++
- MSVC v143 build tools
- Windows 10 or 11 SDK

Install vcpkg outside the repository. Any stable path is supported; `C:\src\vcpkg` is only an example:

```powershell
New-Item -ItemType Directory -Force C:\src | Out-Null
git clone https://github.com/microsoft/vcpkg.git C:\src\vcpkg
$env:VCPKG_ROOT = 'C:\src\vcpkg'
& "$env:VCPKG_ROOT\bootstrap-vcpkg.bat"
```

For future shells, set `VCPKG_ROOT` persistently if desired:

```powershell
[Environment]::SetEnvironmentVariable('VCPKG_ROOT', 'C:\src\vcpkg', 'User')
```

Do not clone vcpkg into this repository. The CMake preset reads `VCPKG_ROOT` and uses the repository's manifest, overlay ports, and overlay triplets automatically.

## Configure and build Release

From the repository root:

```powershell
cmake --preset vs2022-windows-ae-1170
cmake --build --preset windows-ae-1170-release
```

The first configure installs the manifest dependencies and may take time. The build is x64 Release and uses the v143 toolset.

The resulting files are available in both locations:

```text
out/build/vs2022-windows-ae-1170/src/Release/hdtsmp64.dll
out/build/vs2022-windows-ae-1170/src/Release/hdtsmp64.pdb
out/build/vs2022-windows-ae-1170/plugins/SKSE/Plugins/hdtsmp64.dll
out/build/vs2022-windows-ae-1170/plugins/SKSE/Plugins/hdtsmp64.pdb
```

The optional `plugins/SKSE/Plugins/` copy is for local testing. CI disables this copy and collects files directly from the Release directories.

The same build also produces `plugins/settle/Release/Settle.dll` and its PDB. The companion shares the selected runtime libraries and CPU variant with FSMP; its furniture handling is inactive in VR. `cmake --install` includes both plugins and Settle's INI/example files.

## Tests

CI builds six standalone suites. To run them locally, use these commands.

```powershell
cmake --preset vs2022-windows-ae-1170 -DBUILD_VALIDATOR_TESTS=ON -DBUILD_PATTERN_TESTS=ON -DBUILD_CONFIG_TESTS=ON -DBUILD_PHYSICS_TESTS=ON -DBUILD_OWNER_TESTS=ON -DBUILD_TRACE_TESTS=ON
cmake --build --preset windows-ae-1170-release
ctest --test-dir out/build/vs2022-windows-ae-1170 -C Release --output-on-failure
```

Alternatively, `scripts/build.ps1` performs the tool checks, configures the AE preset, builds Release, and prints the artifact paths:

```powershell
.\scripts\build.ps1
```

Use `-VcpkgRoot D:\tools\vcpkg` when the vcpkg installation is not exposed through `VCPKG_ROOT`.

## CPU variants and MO2 packaging

The multi-runtime presets build SE, AE and VR support into each DLL. Configure `vs2022-windows`, `vs2022-windows-avx`, `vs2022-windows-avx2` and `vs2022-windows-avx512`, then use the matching build presets `noavx-release`, `avx-release`, `avx2-release` and `avx512-release`. Each preset selects the corresponding vcpkg triplet as well as the plugin's instruction set.

Run CTest with `-C Release` for each variant supported by the host CPU. Build AVX-512 tests but do not run them on a host without AVX-512 support.

For packaging, use a clean checkout and add `"-DPROJECT_BUILD_INFO=$(git rev-parse HEAD)" -DCOPY_OUTPUT=OFF` to each configure command. Rebuild all variants at that revision. Run these checks with Python 3.10 or later.

```powershell
python -B -m unittest discover -s tests/packaging
.\scripts\package-mo2.ps1
```

The local wrapper writes two LOCAL-prefixed ZIPs, a manifest and build records under `out/packages/`. These files may contain machine paths. Keep them private. See [build verification](../BUILD_VERIFICATION.md) for the hosted workflow and [installation](../README.md) for the base dependency.
