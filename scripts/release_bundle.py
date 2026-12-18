"""Collect a CI build and assemble its install and corresponding source archives."""
import argparse
import hashlib
import io
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import struct
import subprocess
import tarfile
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parents[1]
VARIANTS = {
    "noavx": ("x64-windows-static-md", None),
    "avx": ("x64-windows-static-md-avx", "AdvancedVectorExtensions"),
    "avx2": ("x64-windows-static-md-avx2", "AdvancedVectorExtensions2"),
    "avx512": ("x64-windows-static-md-avx512", "AdvancedVectorExtensions512"),
}
BINARIES = {
    "hdtsmp64.dll": "src",
    "hdtsmp64.pdb": "src",
    "Settle.dll": "plugins/settle",
    "Settle.pdb": "plugins/settle",
}
DOCS = (
    "LICENSE", "EXCEPTIONS", "README.md", "CHANGELOG.md", "CREDITS.md",
    "PROVENANCE.md", "THIRD_PARTY_NOTICES.md", "BUILD_VERIFICATION.md",
    "COMPATIBILITY.md", "SUPPORT.md", "KNOWN_ISSUES.md", "COMPLIANCE.md",
    "SECURITY.md", "TESTING.md", "VERSION", "docs/seat-collision.md",
    "docs/clothing-recovery.md", "docs/build-windows.md", "CONTRIBUTING.md", "UPSTREAM.md",
    "cmake/ports/bullet3/README.md",
)
NOTICE_FILES = {
    "Settle.txt": "plugins/settle/LICENSE",
    "CommonLibSSE.txt": "extern/CommonLibSSE/COPYING",
    "CommonLibSSE-exceptions.txt": "extern/CommonLibSSE/EXCEPTIONS.md",
    "CommonLibSSE-legacy.txt": "extern/CommonLibSSE/licenses/LICENSE-MIT",
    "nifly.txt": "extern/nifly/LICENSE",
    "OpenVR.txt": "extern/CommonLibSSE/extern/openvr/LICENSE",
    "Roboto-Mono.txt": "configs/fonts/FSMPMono.LICENSE.txt",
    "Dear-ImGui.txt": "fomod tree/DearImGuiLicense.txt",
    "DynamicHDT-original.txt": "fomod tree/DynamicHDTOriginalWorkLicense.txt",
    "SKSE-Menu-Framework.txt": "fomod tree/SKSEMenuFrameworkLicense.txt",
}
CACHE_KEYS = {
    "AVX_VARIANT", "CMAKE_GENERATOR", "CMAKE_GENERATOR_TOOLSET", "ENABLE_SKYRIM_AE",
    "ENABLE_SKYRIM_SE", "ENABLE_SKYRIM_VR", "ENABLE_TRACY", "PROJECT_BUILD_INFO",
    "SKSE_SUPPORT_PATCH_SAFETY", "VCPKG_TARGET_TRIPLET", "COMMONLIB_ENABLE_IPO",
}
PRIVATE_PATH = re.compile(
    rb"(?i)(?:[a-z]:[\\/](?:users[\\/](?!runneradmin[\\/])|development[\\/]|modlists[\\/])|"
    rb"/(?:home/(?!runner/)|Users/(?!runneradmin/)))"
)
FORBIDDEN = {"agents.md", "claude.md", ".git", ".codex", ".claude", "fsmp.dds", "fsmplogo.jpg"}


def command(*args, cwd=ROOT):
    return subprocess.check_output(args, cwd=cwd)


def git(*args, cwd=ROOT):
    return command("git", *args, cwd=cwd).decode().strip()


def revision():
    return git("rev-parse", "HEAD")


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def json_file(path, value):
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def clean_output(path):
    path.mkdir(parents=True, exist_ok=False)


def cache_values(path):
    values = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line or line.startswith(("#", "//")) or ":" not in line or "=" not in line:
            continue
        key, value = line.split("=", 1)
        values[key.split(":", 1)[0]] = value
    return values


def require_file(path):
    if not path.is_file() or not path.stat().st_size:
        raise ValueError(f"Missing or empty file: {path}")
    return path


def scan_paths(name, data):
    if PRIVATE_PATH.search(data) or PRIVATE_PATH.search(data.replace(b"\x00", b"")):
        raise ValueError(f"Private build path detected in {name}")


def verify_symbols(dll, pdb, filename):
    # The PDB info stream starts with the version, signature, age and GUID.
    if not pdb.startswith(b"Microsoft C/C++ MSF 7.00"):
        raise ValueError(f"Invalid MSF header: {filename}")
    page, _, _, size, _, index = struct.unpack_from("<6I", pdb, 32)
    if page not in (512, 1024, 2048, 4096, 8192, 16384, 32768) or size > len(pdb):
        raise ValueError(f"Invalid stream directory: {filename}")
    count = (size + page - 1) // page
    pages = struct.unpack_from(f"<{count}I", pdb, index * page)
    directory = b"".join(pdb[p * page:(p + 1) * page] for p in pages)
    streams, first, second = struct.unpack_from("<III", directory)
    if streams < 2 or second < 28 or second > len(pdb):
        raise ValueError(f"Missing PDB info: {filename}")
    skip = 0 if first == 0xffffffff else (first + page - 1) // page
    block = struct.unpack_from("<I", directory, (1 + streams + skip) * 4)[0]
    age, guid = struct.unpack_from("<4s16s", pdb, block * page + 8)
    if b"RSDS" + guid + age + filename.encode("ascii") + b"\x00" not in dll:
        raise ValueError(f"Symbol identity or filename mismatch: {filename}")


def collect(build, variant, target):
    triplet, arch = VARIANTS[variant]
    cache = cache_values(build / "CMakeCache.txt")
    if cache.get("VCPKG_TARGET_TRIPLET") != triplet or cache.get("AVX_VARIANT") != variant:
        raise ValueError(f"Unexpected build triplet or variant for {variant}")
    if cache.get("ENABLE_TRACY") != "OFF":
        raise ValueError("Release candidates must use the standard non-profiling preset")
    commit = revision()
    if cache.get("PROJECT_BUILD_INFO") != commit:
        raise ValueError("Build stamp differs from the checked-out commit")
    if any(cache.get(f"ENABLE_SKYRIM_{runtime}") != "ON" for runtime in ("SE", "AE", "VR")):
        raise ValueError("Expected the multi-runtime preset")
    project_files = (build / "src/hdtsmp64.vcxproj", build / "plugins/settle/Settle.vcxproj")
    for project in project_files:
        tags = set(re.findall(
            r"<EnableEnhancedInstructionSet>([^<]+)</EnableEnhancedInstructionSet>",
            project.read_text(encoding="utf-8-sig"),
        ))
        if arch and tags != {arch} or not arch and any("VectorExtensions" in tag for tag in tags):
            raise ValueError(f"Instruction set does not match {variant}: {project.name}")
    clean_output(target)
    for name, folder in BINARIES.items():
        source = require_file(build / folder / "Release" / name)
        if name == "hdtsmp64.dll" and commit.encode("utf-16-le") not in source.read_bytes():
            raise ValueError("DLL version resource lacks the checkout revision")
        if os.environ.get("CI") == "true":
            scan_paths(name, source.read_bytes())
        shutil.copyfile(source, target / name)
    for plugin in ("hdtsmp64", "Settle"):
        verify_symbols((target / f"{plugin}.dll").read_bytes(),
                       (target / f"{plugin}.pdb").read_bytes(), f"{plugin}.pdb")
    installed = Path(cache["VCPKG_INSTALLED_DIR"])
    ports = target / "ports"
    ports.mkdir()
    status = require_file(installed / "vcpkg/status")
    packages = set()
    for paragraph in status.read_text(encoding="utf-8").split("\n\n"):
        fields = dict(re.findall(r"^([\w-]+): (.+)$", paragraph, re.M))
        if fields.get("Architecture") == triplet and fields.get("Status") == "install ok installed":
            packages.add(fields["Package"])
    for package in sorted(packages):
        port = installed / triplet / "share" / package
        spdx = require_file(port / "vcpkg.spdx.json")
        destination = ports / port.name
        destination.mkdir()
        shutil.copyfile(require_file(port / "copyright"), destination / "copyright")
        shutil.copyfile(spdx, destination / spdx.name)
    if not (ports / "bullet3").is_dir() or not (ports / "fmt").is_dir():
        raise ValueError("Required installed-port notices and SPDX records are missing")
    shutil.copyfile(status, target / "vcpkg-status.txt")
    if cache.get("SKSE_SUPPORT_PATCH_SAFETY") == "ON":
        decoder = Path(cache.get("FETCHCONTENT_SOURCE_DIR_HDE64") or build / "_deps/hde64-src")
        if git("rev-parse", "HEAD", cwd=decoder) != "c3fcafdc10146beb5919319d0683e44e3c30d537":
            raise ValueError("Unexpected patch safety decoder revision")
        shutil.copyfile(require_file(decoder / "LICENSE.txt"), target / "MinHook.txt")
        (target / "decoder.tar").write_bytes(command(
            "git", "archive", "--format=tar", "HEAD", "src/hde", "LICENSE.txt", cwd=decoder
        ))
    compiler = {}
    for report in sorted((build / "CMakeFiles").glob("*/CMakeCXXCompiler.cmake")):
        compiler = dict(re.findall(
            r'set\((CMAKE_CXX_COMPILER_(?:ID|VERSION)) "([^"]+)"\)',
            report.read_text(encoding="utf-8"),
        ))
    if not compiler:
        raise ValueError("CMake compiler version was not recorded")
    match = re.search(r"<VCToolsVersion>([^<]+)</VCToolsVersion>", project_files[0].read_text(encoding="utf-8-sig"))
    record = {
        "commit": commit,
        "variant": variant,
        "configuration": "Release",
        "compiler": compiler,
        "msvc_tools_requested": match.group(1) if match else None,
        "cmake": command("cmake", "--version").decode().splitlines()[0],
        "vcpkg_baseline": json.loads((ROOT / "vcpkg.json").read_text())["builtin-baseline"],
        "settings": {key: cache[key] for key in sorted(CACHE_KEYS) if key in cache},
        "github_run_id": os.environ.get("GITHUB_RUN_ID"),
        "github_run_attempt": os.environ.get("GITHUB_RUN_ATTEMPT"),
        "runner_image_version": os.environ.get("ImageVersion"),
        "sha256": {name: sha256((target / name).read_bytes()) for name in BINARIES},
    }
    json_file(target / "build.json", record)


def safe_name(name):
    path = PurePosixPath(name)
    if (
        not name or path.is_absolute() or ".." in path.parts or "\\" in name or ":" in name
        or str(path) != name or any(part.endswith((" ", ".")) for part in path.parts)
        or any(part.lower() in FORBIDDEN for part in path.parts)
    ):
        raise ValueError(f"Unexpected archive member: {name}")
    return path


def write_zip(path, files):
    names = set()
    with zipfile.ZipFile(path, "x", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
        for name, data in sorted(files.items()):
            safe_name(name)
            if name.casefold() in names:
                raise ValueError(f"Case-insensitive duplicate: {name}")
            names.add(name.casefold())
            archive.writestr(name, data)
    with zipfile.ZipFile(path) as archive:
        failed = archive.testzip()
        if failed:
            raise ValueError(f"ZIP integrity check failed: {failed}")


def source_tree():
    paths = [(".", revision())]
    for directory, commit in paths:
        for line in git("ls-tree", "-r", commit, cwd=ROOT / directory).splitlines():
            if not line.startswith("160000 "):
                continue
            ref, name = line.split("\t", 1)
            child = (PurePosixPath(directory) / safe_name(name)).as_posix()
            expected = ref.split()[2]
            if git("rev-parse", "HEAD", cwd=ROOT / child) != expected:
                raise ValueError(f"Submodule does not match its gitlink: {child}")
            paths.append((child, expected))
    return paths


def source_files(paths):
    files = {}
    for directory, commit in paths:
        prefix = "" if directory == "." else directory + "/"
        include = []
        if directory.endswith("/openvr"):
            include = ["headers", "lib/win64/openvr_api.lib", "src", "LICENSE", "CMakeLists.txt"]
        elif directory == "extern/CommonLibSSE":
            include = ["CMakeLists.txt", ".clang-format", "cmake", "include", "res", "src", "licenses",
                       "COPYING", "EXCEPTIONS.md", "README.md", "vcpkg.json", "CommonLibSSE.natvis"]
        elif directory == "extern/nifly":
            include = ["CMakeLists.txt", "cmake", "external", "include", "src", "LICENSE", "README.md"]
        raw = command("git", "archive", "--format=tar", commit, *include, cwd=ROOT / directory)
        with tarfile.open(fileobj=io.BytesIO(raw)) as tree:
            for entry in tree:
                if entry.isdir():
                    continue
                if not entry.isfile():
                    raise ValueError(f"Unexpected source archive entry type: {entry.name}")
                name = prefix + entry.name
                path = safe_name(name)
                if path.suffix.lower() in {".exe", ".dll", ".pdb", ".pex", ".zip", ".7z"}:
                    raise ValueError(f"Unexpected binary in source archive: {name}")
                with tree.extractfile(entry) as source:
                    files[name] = source.read()
    for name in ("CMakeLists.txt", "src/main.cpp", "plugins/settle/main.cpp",
                 "extern/CommonLibSSE/.clang-format", "extern/CommonLibSSE/CommonLibSSE.natvis",
                 "extern/CommonLibSSE/include/REL/Relocation.h", "extern/nifly/include/NifFile.hpp",
                 "extern/CommonLibSSE/extern/openvr/lib/win64/openvr_api.lib"):
        if not files.get(name):
            raise ValueError(f"Missing source input: {name}")
    return files


def verify_overlay(files):
    config = ET.fromstring(files["fomod/ModuleConfig.xml"])
    entries = config.findall("./installSteps/installStep/optionalFileGroups/group/plugins/plugin")
    groups = config.findall("./installSteps/installStep/optionalFileGroups/group")
    variants = [entry.find("./files/folder").get("source") for entry in entries]
    if len(groups) != 1 or groups[0].get("type") != "SelectExactlyOne":
        raise ValueError("FOMOD must require exactly one CPU selection")
    if sorted(variants) != sorted(f"variants/{variant}" for variant in VARIANTS):
        raise ValueError("FOMOD variant paths are incomplete or duplicated")
    if config.find("./requiredInstallFiles/folder").get("source") != "shared":
        raise ValueError("FOMOD shared payload is not mapped")
    if any(folder.get("destination") != "" for folder in config.iter("folder")):
        raise ValueError("FOMOD folders must install at the data root")
    if len(list(config.iter("folder"))) != 5 or list(config.iter("file")):
        raise ValueError("Unexpected FOMOD file mapping")
    for name in ("configs.json", "configsPresets/Default.json", "localization/en.json"):
        json.loads(files[f"shared/SKSE/Plugins/hdtSkinnedMeshConfigs/{name}"])
    if "shared/SKSE/Plugins/Settle.ini" not in files:
        raise ValueError("Settle settings are missing")
    for variant in VARIANTS:
        for name in BINARIES:
            if not files.get(f"variants/{variant}/SKSE/Plugins/{name}"):
                raise ValueError(f"Missing {variant}/{name}")


def assemble(inputs, output):
    if git("status", "--porcelain", "--untracked-files=no"):
        raise ValueError("Package source must match the checked-out revision")
    version = (ROOT / "VERSION").read_text().strip()
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+(?:-[a-z0-9.]+)?", version):
        raise ValueError("Invalid edition version")
    commit = revision()
    hosted = os.environ.get("GITHUB_ACTIONS") == "true"
    prefix = ("" if hosted else "LOCAL-") + f"FSMP-Community-Edition-{version}-{commit[:12]}"
    paths = source_tree()
    source = source_files(paths)
    pack = {}
    records = {}
    dependency_material = {}
    for variant in VARIANTS:
        path = inputs / f"build-{variant}"
        record = json.loads(require_file(path / "build.json").read_text(encoding="utf-8"))
        if record["commit"] != commit or record["variant"] != variant:
            raise ValueError(f"Stale or mismatched build input for {variant}")
        if hosted and (record.get("github_run_id") != os.environ["GITHUB_RUN_ID"]
                       or record["settings"]["PROJECT_BUILD_INFO"] != commit):
            raise ValueError("Cross-run artifacts cannot be packaged")
        records[variant] = record
        for name in BINARIES:
            data = require_file(path / name).read_bytes()
            if record["sha256"][name] != sha256(data):
                raise ValueError(f"Build artifact digest mismatch: {variant}/{name}")
            if os.environ.get("CI") == "true":
                scan_paths(name, data)
            pack[f"variants/{variant}/SKSE/Plugins/{name}"] = data
        for port in (path / "ports").iterdir():
            notice = require_file(port / "copyright").read_bytes()
            notice_path = f"shared/Licenses/vcpkg/{port.name}-{sha256(notice)[:12]}.txt"
            pack[notice_path] = notice
            dependency_material[f"{variant}/{port.name}/vcpkg.spdx.json"] = (
                port / "vcpkg.spdx.json"
            ).read_bytes()
        dependency_material[f"{variant}/vcpkg-status.txt"] = (path / "vcpkg-status.txt").read_bytes()
        if record["settings"].get("SKSE_SUPPORT_PATCH_SAFETY") == "ON":
            pack["shared/Licenses/MinHook.txt"] = require_file(path / "MinHook.txt").read_bytes()
            with tarfile.open(require_file(path / "decoder.tar")) as decoder:
                for entry in decoder:
                    if entry.isdir():
                        continue
                    if not entry.isfile() or not (entry.name.startswith("src/hde/") or entry.name == "LICENSE.txt"):
                        raise ValueError("Unexpected decoder archive member")
                    key = f"extern/minhook/{safe_name(entry.name)}"
                    data = decoder.extractfile(entry).read()
                    if source.setdefault(key, data) != data:
                        raise ValueError("Decoder sources differ between CPU builds")
            if "extern/minhook/src/hde/hde64.c" not in source:
                raise ValueError("Missing decoder source")
    for doc in DOCS:
        pack[f"shared/{doc}"] = source[doc]
    for name, src in NOTICE_FILES.items():
        pack[f"shared/Licenses/{name}"] = source[src]
    for header in ("half", "Miniball"):
        text = source[f"extern/nifly/external/{header}.hpp"]
        pack[f"shared/Licenses/{header}.txt"] = b"\n".join(text.splitlines()[:15]) + b"\n"
    for name, data in source.items():
        if name == "configs/configs.json" or name.startswith(("configs/configsPresets/", "configs/localization/")):
            pack[name.replace("configs/", "shared/SKSE/Plugins/hdtSkinnedMeshConfigs/", 1)] = data
        elif name.startswith("configs/fonts/"):
            pack[name.replace("configs/fonts/", "shared/SKSE/Plugins/Fonts/", 1)] = data
        elif name.startswith("plugins/settle/data/"):
            pack[name.replace("plugins/settle/data/", "shared/", 1)] = data
        elif name.startswith("fomod tree/fomod/"):
            pack[name.removeprefix("fomod tree/")] = data
    info = ET.fromstring(pack["fomod/info.xml"])
    if info.findtext("Version") != version:
        raise ValueError("FOMOD metadata and VERSION disagree")
    build_info = {
        "product": "FSMP Community Edition", "version": version,
        "revision": commit, "source_archive": f"{prefix}-Source.zip",
        "origin": "GitHub Actions" if hosted else "local test only",
        "source_revisions": dict(paths), "builds": records,
    }
    info_bytes = (json.dumps(build_info, indent=2, sort_keys=True) + "\n").encode()
    pack["shared/BUILD-INFO.json"] = info_bytes
    source["BUILD-INFO.json"] = info_bytes
    for name, data in dependency_material.items():
        source[f"dependency-inventory/{name}"] = data
    for name, data in pack.items():
        if name.startswith("shared/Licenses/"):
            source[name.replace("shared/", "", 1)] = data
    verify_overlay(pack)
    clean_output(output)
    binary_archive = output / f"{prefix}-MO2.zip"
    source_archive = output / f"{prefix}-Source.zip"
    write_zip(binary_archive, pack)
    write_zip(source_archive, source)
    (output / "BUILD-INFO.json").write_bytes(info_bytes)
    for name, data in dependency_material.items():
        path = output / "dependency-inventory" / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    (output / "SHA256SUMS.txt").write_text(
        "".join(f"{sha256(path.read_bytes())}  {path.name}\n" for path in (binary_archive, source_archive))
        + "".join(f"{sha256(data)}  {name}\n" for name, data in sorted(pack.items()) if name.startswith("variants/")),
        encoding="ascii",
    )
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as summary:
            print(f"prefix={prefix}", file=summary)
    print(f"Verified {binary_archive.name} and {source_archive.name}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="operation", required=True)
    collect_args = commands.add_parser("collect")
    collect_args.add_argument("--build", type=Path, required=True)
    collect_args.add_argument("--variant", choices=VARIANTS, required=True)
    collect_args.add_argument("--output", type=Path, required=True)
    assemble_args = commands.add_parser("assemble")
    assemble_args.add_argument("--inputs", type=Path, required=True)
    assemble_args.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.operation == "collect":
        collect(args.build.resolve(), args.variant, args.output.resolve())
    else:
        assemble(args.inputs.resolve(), args.output.resolve())


if __name__ == "__main__":
    main()
