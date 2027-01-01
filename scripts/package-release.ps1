# 把各插件工程 Release 产物打包进统一发布仓库的 dist 目录
# 用法：pwsh -File scripts\package-release.ps1            （用现有 Release 产物打包）
#       pwsh -File scripts\package-release.ps1 -Build     （先各跑一次 dotnet build -c Release）
[CmdletBinding()]
param(
    [string]$RepoRoot = (Split-Path -Parent $PSScriptRoot),
    [string]$ProjectsRoot = 'D:\Projects\Dalamud',
    [switch]$Build
)

$ErrorActionPreference = 'Stop'

$plugins = @('DataAysnc', 'AutoTrade', 'WorldGrouping', 'PluginManager')
$summary = @()

foreach ($name in $plugins) {
    $projectDir = Join-Path $ProjectsRoot $name
    $project = Join-Path $projectDir "$name.csproj"
    if (-not (Test-Path -LiteralPath $project)) { throw "找不到工程：$project" }

    if ($Build) {
        Write-Host "==> 编译 $name"
        & dotnet build $project -c Release --nologo | Select-Object -Last 4 | Out-Host
        if ($LASTEXITCODE -ne 0) { throw "$name 编译失败，退出码 $LASTEXITCODE" }
    }

    $bin = Join-Path $projectDir 'bin\Release'
    $dll = Join-Path $bin "$name.dll"
    $manifestPath = Join-Path $bin "$name.json"
    if (-not (Test-Path -LiteralPath $dll)) { throw "$name 缺少 Release 产物：$dll" }
    if (-not (Test-Path -LiteralPath $manifestPath)) { throw "$name 缺少清单：$manifestPath" }

    $dllVersion = [System.Reflection.AssemblyName]::GetAssemblyName($dll).Version.ToString()
    $manifest = Get-Content -LiteralPath $manifestPath -Raw -Encoding utf8 | ConvertFrom-Json
    if ($manifest.AssemblyVersion -ne $dllVersion) {
        throw "$name 版本不一致：清单 $($manifest.AssemblyVersion) / dll $dllVersion"
    }

    $outDir = Join-Path $RepoRoot "dist\$name\$dllVersion"
    if (Test-Path -LiteralPath $outDir) { Remove-Item -LiteralPath $outDir -Recurse -Force }
    New-Item -ItemType Directory -Force -Path $outDir | Out-Null

    $stage = Join-Path ([System.IO.Path]::GetTempPath()) "muaiplug-stage-$name"
    if (Test-Path -LiteralPath $stage) { Remove-Item -LiteralPath $stage -Recurse -Force }
    New-Item -ItemType Directory -Force -Path (Join-Path $stage 'images') | Out-Null

    # 主程序集与全部运行时依赖：第三方库（AddonToolkit / OmenTools / FFXIVClientStructs.Expansion 等）
    # 必须随包分发，否则客户端加载时报「依赖不全」。pdb / xml 不打包。
    Get-ChildItem -LiteralPath $bin -File | Where-Object { $_.Extension -in '.dll', '.so', '.dylib' } |
        Copy-Item -Destination $stage
    $deps = Join-Path $bin "$name.deps.json"
    if (Test-Path -LiteralPath $deps) { Copy-Item -LiteralPath $deps -Destination $stage }
    Copy-Item -LiteralPath $manifestPath -Destination $stage
    $icon = Join-Path $bin 'images\icon.png'
    if (-not (Test-Path -LiteralPath $icon)) { throw "$name 产物里没有 images\icon.png" }
    # images 目录下的全部图片随包分发（如 PluginManager 的 desktop-icon.png 桌面悬浮图标）
    Get-ChildItem -LiteralPath (Join-Path $bin 'images') -File | Copy-Item -Destination (Join-Path $stage 'images')

    $zip = Join-Path $outDir "$name.zip"
    Compress-Archive -Path (Join-Path $stage '*') -DestinationPath $zip -CompressionLevel Optimal
    Remove-Item -LiteralPath $stage -Recurse -Force

    $zipHash = (Get-FileHash -LiteralPath $zip -Algorithm SHA256).Hash.ToLowerInvariant()
    $dllHash = (Get-FileHash -LiteralPath $dll -Algorithm SHA256).Hash.ToLowerInvariant()
    $builtAt = (Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz')
    $sourceCommit = (git -C $projectDir rev-parse --short HEAD 2>$null)

    $sha = "$zipHash  $name.zip"
    Set-Content -LiteralPath (Join-Path $outDir 'SHA256SUMS.txt') -Value $sha -Encoding utf8

    $buildInfo = [ordered]@{
        plugin       = $name
        version      = $dllVersion
        builtAt      = $builtAt
        sourceCommit = $sourceCommit
        package      = "$name.zip"
        packageSha256 = $zipHash
        dllSha256    = $dllHash
    }
    $buildInfo | ConvertTo-Json -Depth 4 | Set-Content -LiteralPath (Join-Path $outDir 'BUILDINFO.json') -Encoding utf8

    Write-Host "==> $name $dllVersion -> $zip ($([math]::Round((Get-Item $zip).Length / 1MB, 2)) MB)"
    $summary += [pscustomobject]@{ Plugin = $name; Version = $dllVersion; Zip = $zip; Sha256 = $zipHash }
}

$summary | Format-Table -AutoSize