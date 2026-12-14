[CmdletBinding()]
param(
    [string]$BuildRoot = (Join-Path $PSScriptRoot '../out/build'),
    [string]$OutputRoot = (Join-Path $PSScriptRoot '../out/packages'),
    [string]$Name = 'FSMP-Settle-20261117-r2'
)

$ErrorActionPreference = 'Stop'
$repo = (Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '..')).Path
if ($Name -notmatch '^[A-Za-z0-9._-]+$') { throw 'Name must be a simple archive name.' }
$variants = [ordered]@{
    noavx = 'vs2022-windows'
    avx = 'vs2022-windows-avx'
    avx2 = 'vs2022-windows-avx2'
    avx512 = 'vs2022-windows-avx512'
}
foreach ($preset in $variants.Values) {
    foreach ($extension in @('dll', 'pdb')) {
        $binary = Join-Path $BuildRoot "$preset/src/Release/hdtsmp64.$extension"
        if (!(Test-Path -LiteralPath $binary -PathType Leaf)) { throw "Missing artifact: $binary" }
        $companion = Join-Path $BuildRoot "$preset/plugins/settle/Release/Settle.$extension"
        if (!(Test-Path -LiteralPath $companion -PathType Leaf)) { throw "Missing artifact: $companion" }
    }
}
foreach ($variant in $variants.Keys) {
    $header = Get-Content -LiteralPath (Join-Path $BuildRoot "$($variants[$variant])/src/src/Plugin.h") -Raw
    if (!$header.Contains("AVX_VARIANT = `"$variant`"")) {
        throw "CPU variant does not match package selection: $variant"
    }
    $project = Get-Content -LiteralPath (Join-Path $BuildRoot "$($variants[$variant])/src/hdtsmp64.vcxproj") -Raw
    foreach ($runtime in @('SE', 'AE', 'VR')) {
        if (!$project.Contains("ENABLE_SKYRIM_$runtime=1")) { throw "Missing $runtime support: $variant" }
    }
    $companionProject = Get-Content -LiteralPath (Join-Path $BuildRoot "$($variants[$variant])/plugins/settle/Settle.vcxproj") -Raw
    $expectedArch = @{ noavx = ''; avx = 'AdvancedVectorExtensions'; avx2 = 'AdvancedVectorExtensions2'; avx512 = 'AdvancedVectorExtensions512' }[$variant]
    foreach ($candidate in @($project, $companionProject)) {
        $archs = @([regex]::Matches($candidate, '<EnableEnhancedInstructionSet>(.*?)</EnableEnhancedInstructionSet>') | ForEach-Object { $_.Groups[1].Value } | Select-Object -Unique)
        if ($expectedArch) {
            if ($archs.Count -ne 1 -or $archs[0] -ne $expectedArch) { throw "Incorrect instruction set: $variant" }
        } elseif ($archs | Where-Object { $_ -match 'VectorExtensions' }) {
            throw 'No AVX package contains an AVX build.'
        }
    }
}
New-Item -ItemType Directory -Force -Path $OutputRoot | Out-Null
$OutputRoot = (Resolve-Path -LiteralPath $OutputRoot).Path
$stage = Join-Path $OutputRoot $Name
$archive = Join-Path $OutputRoot "$Name-MO2.zip"
$sourceArchive = Join-Path $OutputRoot "$Name-Source.zip"
foreach ($target in @($stage, $archive, $sourceArchive)) {
    if (Test-Path -LiteralPath $target) { throw "Output already exists: $target" }
}
New-Item -ItemType Directory -Path $stage | Out-Null
$hashes = [ordered]@{}
foreach ($variant in $variants.Keys) {
    $dest = Join-Path $stage "variants/$variant/SKSE/Plugins"
    New-Item -ItemType Directory -Force -Path $dest | Out-Null
    foreach ($extension in @('dll', 'pdb')) {
        $binary = Join-Path $BuildRoot "$($variants[$variant])/src/Release/hdtsmp64.$extension"
        Copy-Item -LiteralPath $binary -Destination $dest
        $hashes["$variant/hdtsmp64.$extension"] = (Get-FileHash -LiteralPath $binary -Algorithm SHA256).Hash
        $companion = Join-Path $BuildRoot "$($variants[$variant])/plugins/settle/Release/Settle.$extension"
        Copy-Item -LiteralPath $companion -Destination $dest
        $hashes["$variant/Settle.$extension"] = (Get-FileHash -LiteralPath $companion -Algorithm SHA256).Hash
    }
}

$shared = Join-Path $stage 'shared'
New-Item -ItemType Directory -Path $shared | Out-Null
$configDest = Join-Path $shared 'SKSE/Plugins/hdtSkinnedMeshConfigs'
New-Item -ItemType Directory -Force -Path $configDest | Out-Null
foreach ($asset in @('configs.json', 'FSMP.dds', 'configsPresets', 'localization')) {
    Copy-Item -LiteralPath (Join-Path $repo "configs/$asset") -Destination $configDest -Recurse
}
Copy-Item -LiteralPath (Join-Path $repo 'configs/fonts') -Destination (Join-Path $shared 'SKSE/Plugins/Fonts') -Recurse
Copy-Item -Path (Join-Path $repo 'plugins/settle/data/*') -Destination $shared -Recurse -Force
foreach ($license in @('LICENSE', 'EXCEPTIONS')) {
    Copy-Item -LiteralPath (Join-Path $repo $license) -Destination $shared
}
foreach ($license in @('SKSEMenuFrameworkLicense.txt', 'DearImGuiLicense.txt', 'DynamicHDTOriginalWorkLicense.txt')) {
    Copy-Item -LiteralPath (Join-Path $repo "fomod tree/$license") -Destination $shared
}
Copy-Item -LiteralPath (Join-Path $repo 'docs/clothing-recovery.md') -Destination (Join-Path $shared 'FSMP-Clothing-Recovery.md')
Copy-Item -LiteralPath (Join-Path $repo 'docs/seat-collision.md') -Destination (Join-Path $shared 'FSMP-Settle.md')
$licenses = Join-Path $shared 'Licenses'
New-Item -ItemType Directory -Path $licenses | Out-Null
Copy-Item -LiteralPath (Join-Path $repo 'plugins/settle/LICENSE') -Destination (Join-Path $licenses 'Settle.txt')
Copy-Item -LiteralPath (Join-Path $repo 'extern/CommonLibSSE/COPYING') -Destination (Join-Path $licenses 'CommonLibSSE.txt')
Copy-Item -LiteralPath (Join-Path $repo 'extern/nifly/LICENSE') -Destination (Join-Path $licenses 'nifly.txt')
Copy-Item -LiteralPath (Join-Path $BuildRoot 'vs2022-windows-avx2/_deps/hde64-src/LICENSE.txt') -Destination (Join-Path $licenses 'MinHook-hde64.txt')
$dependencyShare = Join-Path $BuildRoot 'vs2022-windows/vcpkg_installed/x64-windows-static-md/share'
Get-ChildItem -LiteralPath $dependencyShare -Directory | ForEach-Object {
    $copyright = Join-Path $_.FullName 'copyright'
    if (Test-Path -LiteralPath $copyright) {
        Copy-Item -LiteralPath $copyright -Destination (Join-Path $licenses "$($_.Name).txt")
    }
}
$hashes | ConvertTo-Json | Set-Content -LiteralPath (Join-Path $stage 'SHA256.json') -Encoding utf8

$fomod = Join-Path $stage 'fomod'
New-Item -ItemType Directory -Path $fomod | Out-Null
@'
<?xml version="1.0" encoding="utf-8"?>
<fomod>
  <Name>FSMP Settle and Clothing Recovery</Name>
  <Author>FSMP contributors; Settle by Robert / Flob26; discontinuity guard by Zorkanne33 / YoucefNabil</Author>
  <Version>2026.11.17.2</Version>
  <Description>FSMP fork with Settle seat collision, clothing recovery and existing local fixes. Install after base FSMP and earlier overlays. Choose one CPU variant. Settle is inactive in VR. Requires SKSE, Address Library, and SKSE Menu Framework.</Description>
</fomod>
'@ | Set-Content -LiteralPath (Join-Path $fomod 'info.xml') -Encoding utf8
@'
<?xml version="1.0" encoding="utf-8"?>
<config xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:noNamespaceSchemaLocation="http://qconsulting.ca/fo3/ModConfig5.0.xsd">
  <moduleName>FSMP Settle and Clothing Recovery</moduleName>
  <requiredInstallFiles>
    <folder source="shared" destination="" priority="0"/>
  </requiredInstallFiles>
  <installSteps order="Explicit">
    <installStep name="CPU variant">
      <optionalFileGroups order="Explicit">
        <group name="Select exactly one CPU variant" type="SelectExactlyOne">
          <plugins order="Explicit">
            <plugin name="No AVX (compatible fallback)">
              <description>Use if unsure which instructions your CPU supports. Includes matching crash-debugging symbols.</description>
              <files><folder source="variants/noavx" destination="" priority="1"/></files>
              <typeDescriptor><type name="Recommended"/></typeDescriptor>
            </plugin>
            <plugin name="AVX">
              <description>Requires AVX CPU and OS support. Includes matching crash-debugging symbols.</description>
              <files><folder source="variants/avx" destination="" priority="1"/></files>
              <typeDescriptor><type name="Optional"/></typeDescriptor>
            </plugin>
            <plugin name="AVX2">
              <description>Requires AVX2 and FMA CPU and OS support. Suitable for Ryzen 5000. Includes matching symbols.</description>
              <files><folder source="variants/avx2" destination="" priority="1"/></files>
              <typeDescriptor><type name="Optional"/></typeDescriptor>
            </plugin>
            <plugin name="AVX-512">
              <description>Requires AVX-512 CPU and OS support. Ryzen 5000 does not support this variant. Includes matching symbols.</description>
              <files><folder source="variants/avx512" destination="" priority="1"/></files>
              <typeDescriptor><type name="Optional"/></typeDescriptor>
            </plugin>
          </plugins>
        </group>
      </optionalFileGroups>
    </installStep>
  </installSteps>
</config>
'@ | Set-Content -LiteralPath (Join-Path $fomod 'ModuleConfig.xml') -Encoding utf8

# Ship the exact working source, including dependency sources and local changes.
Push-Location -LiteralPath $repo
try {
    $sources = @(git -c submodule.recurse=false -c core.quotepath=false ls-files --cached --others --exclude-standard)
    if ($LASTEXITCODE -ne 0) { throw 'Could not enumerate source files.' }
    $sources = @($sources | Where-Object { $_ -notin @('AGENTS.md', 'CLAUDE.md') })
    $sourceList = Join-Path $OutputRoot "$Name-source-files.txt"
    [System.IO.File]::WriteAllLines($sourceList, $sources, [System.Text.UTF8Encoding]::new($false))
    & tar -a -cf $sourceArchive --exclude=.git --exclude=AGENTS.md --exclude=CLAUDE.md -T $sourceList
    if ($LASTEXITCODE -ne 0) { throw 'Source archive creation failed.' }
} finally { Pop-Location }

Compress-Archive -Path (Join-Path $stage '*') -DestinationPath $archive -CompressionLevel Optimal
Get-Item -LiteralPath $archive, $sourceArchive | Select-Object FullName, Length
