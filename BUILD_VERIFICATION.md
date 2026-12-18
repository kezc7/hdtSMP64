# Verify a Community Edition build

A local test ZIP, CPack output or pull-request artifact is unsuitable for public distribution. The owner must approve an exact, reviewed revision built by [the fork's workflow](https://github.com/kezc7/hdtSMP64/actions/workflows/build.yml). There is no approved public version yet.

## Check a download

1. Follow the version-specific source and run links beside the Modhold file. Confirm repository kezc7/hdtSMP64, commit, workflow file, successful matrix and package job. Download the GitHub artifact named community-edition-candidate and extract its outer transport ZIP. Keep the inner MO2 ZIP intact. Obtain SHA256SUMS.txt from that same trusted GitHub run, independently of Modhold.
2. Run the commands below from a directory containing the downloaded ZIP files and manifest. Check each full digest against its named line. A different filename can be compared manually. The manifest also names each DLL and PDB by path within the installer.

~~~powershell
Get-FileHash -Algorithm SHA256 -LiteralPath (Get-ChildItem -File *.zip).FullName
Get-Content -LiteralPath SHA256SUMS.txt
Get-ChildItem -Recurse -File -Path ./variants -Include *.dll,*.pdb | Get-FileHash -Algorithm SHA256
~~~

The last command applies after extraction to a temporary directory. Compare only the selected variant when checking an installed mod. Stop on any mismatch. Preserve both files and report the digests. If a host repacks a file, investigate all members, document what changed and resolve the archive mismatch before approving publication. Matching DLLs alone cannot establish archive identity.

3. Where the run includes an attestation, verify each inner ZIP and the manifest against the repository identity using GitHub CLI.

~~~powershell
Get-ChildItem -File *.zip,SHA256SUMS.txt | ForEach-Object {
    gh attestation verify $_.FullName --repo kezc7/hdtSMP64 --signer-workflow kezc7/hdtSMP64/.github/workflows/build.yml
    if ($LASTEXITCODE) { throw 'Attestation failed' }
}
~~~

Review the reported identity and revision. A checksum compares bytes. BUILD-INFO.json associates source, submodule pins, CMake, compiler, CPU, flags, hashes and run. An attestation binds a build identity to particular bytes. None proves independent bit-for-bit reproducibility or safety. A missing attestation must be reported as such.

## Inspect or rebuild source

The source ZIP expands required submodule files, includes HDE sources for patch checking and records installed ports in dependency-inventory. The vcpkg baseline and overlay files select the remaining dependencies. Follow docs/build-windows.md, skipping Git checkout when using the expanded archive. Use a short extraction directory, initialise VCPKG_ROOT outside it, and pass a full path to the extracted extern/minhook via -DFETCHCONTENT_SOURCE_DIR_HDE64 if present. Set PROJECT_BUILD_INFO to the full revision from BUILD-INFO.json. Compare behaviour and inputs independently. A new local compilation cannot replace a CI artifact.

## Maintainer checks

Use the reviewed dev push for attestation. Confirm the run used the desired commit rather than a synthetic PR merge. Download and retain the exact two inner ZIPs, external manifest, build record, inventory, verification results and public log link. Provide durable equivalent source access next to the Modhold binary. Keep the original ZIP unchanged, redownload and compare it. Any content change requires a new reviewed build and new digests. CI performs no uploads to a mod platform and creates no release.
