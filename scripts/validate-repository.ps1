# 发布库自检：pluginmaster.json 与 dist 产物是否对得上
# 用法：pwsh -File scripts\validate-repository.ps1
[CmdletBinding()]
param([string]$RepoRoot = (Split-Path -Parent $PSScriptRoot))

$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.IO.Compression.FileSystem

$errors = [System.Collections.Generic.List[string]]::new()
$manifestPath = Join-Path $RepoRoot 'pluginmaster.json'
if (-not (Test-Path -LiteralPath $manifestPath)) { throw "缺少 pluginmaster.json" }

$entries = Get-Content -LiteralPath $manifestPath -Raw -Encoding utf8 | ConvertFrom-Json
if ($entries -isnot [array] -or $entries.Count -eq 0) { throw 'pluginmaster.json 必须是非空数组' }

# raw 链接形如 https://raw.githubusercontent.com/<owner>/<repo>/<ref>/<path>
function Resolve-RepoPath([string]$url) {
    if ([string]::IsNullOrWhiteSpace($url)) { return $null }
    $m = [regex]::Match($url, '^https://raw\.githubusercontent\.com/[^/]+/[^/]+/[^/]+/(?<path>.+)$')
    if (-not $m.Success) { return $null }
    return $m.Groups['path'].Value
}

$sep = [System.IO.Path]::DirectorySeparatorChar
$seen = @{}
foreach ($e in $entries) {
    $name = $e.InternalName
    if (-not $name) { $errors.Add('有条目缺少 InternalName'); continue }
    if ($seen.ContainsKey($name)) { $errors.Add("$name 在 pluginmaster 中重复出现") }
    $seen[$name] = $true

    foreach ($field in 'Name', 'Punchline', 'AssemblyVersion', 'DownloadLinkInstall', 'DownloadLinkUpdate', 'IconUrl') {
        if (-not $e.$field) { $errors.Add("$name 缺少字段 $field") }
    }

    # 图标与安装包必须真实存在于本仓库
    foreach ($pair in @(@('IconUrl', $e.IconUrl), @('DownloadLinkInstall', $e.DownloadLinkInstall), @('DownloadLinkUpdate', $e.DownloadLinkUpdate))) {
        $rel = Resolve-RepoPath $pair[1]
        if (-not $rel) { $errors.Add("$name 的 $($pair[0]) 不是本仓库 raw 直链：$($pair[1])"); continue }
        $local = Join-Path $RepoRoot $rel.Replace('/', $sep)
        if (-not (Test-Path -LiteralPath $local)) { $errors.Add("$name 的 $($pair[0]) 指向的文件不存在：$rel") }
    }

    # 版本号必须与包内清单一致
    $zipRel = Resolve-RepoPath $e.DownloadLinkInstall
    if ($zipRel) {
        $zip = Join-Path $RepoRoot $zipRel.Replace('/', $sep)
        if (Test-Path -LiteralPath $zip) {
            $archive = [System.IO.Compression.ZipFile]::OpenRead($zip)
            try {
                $inner = $archive.Entries | Where-Object { $_.FullName -eq "$name.json" }
                if (-not $inner) { $errors.Add("$name 的安装包内没有 $name.json") }
                else {
                    $reader = New-Object System.IO.StreamReader($inner.Open())
                    $innerJson = $reader.ReadToEnd() | ConvertFrom-Json
                    $reader.Dispose()
                    if ($innerJson.AssemblyVersion -ne $e.AssemblyVersion) {
                        $errors.Add("$name 版本不一致：pluginmaster $($e.AssemblyVersion) / 包内清单 $($innerJson.AssemblyVersion)")
                    }
                }
                if (-not ($archive.Entries | Where-Object { $_.FullName -eq 'images/icon.png' -or $_.FullName -eq 'images\icon.png' })) {
                    $errors.Add("$name 的安装包内没有 images/icon.png")
                }
            } finally { $archive.Dispose() }
        }
    }
}

# 每个发行目录都要有校验和文件，且与实际文件一致
foreach ($dir in Get-ChildItem -LiteralPath (Join-Path $RepoRoot 'dist') -Directory) {
    foreach ($verDir in Get-ChildItem -LiteralPath $dir.FullName -Directory) {
        $sumFile = Join-Path $verDir.FullName 'SHA256SUMS.txt'
        if (-not (Test-Path -LiteralPath $sumFile)) { $errors.Add("缺少校验和：$($dir.Name)/$($verDir.Name)/SHA256SUMS.txt"); continue }
        foreach ($line in Get-Content -LiteralPath $sumFile) {
            if ([string]::IsNullOrWhiteSpace($line)) { continue }
            $parts = $line -split '\s+', 2
            $expected = $parts[0].Trim().ToLowerInvariant()
            $file = Join-Path $verDir.FullName $parts[1].Trim()
            if (-not (Test-Path -LiteralPath $file)) { $errors.Add("校验和引用的文件不存在：$file"); continue }
            $actual = (Get-FileHash -LiteralPath $file -Algorithm SHA256).Hash.ToLowerInvariant()
            if ($actual -ne $expected) { $errors.Add("校验和不匹配：$file") }
        }
    }
}

if ($errors.Count -gt 0) {
    Write-Host "自检失败，共 $($errors.Count) 项：" -ForegroundColor Red
    $errors | ForEach-Object { Write-Host " - $_" -ForegroundColor Red }
    exit 1
}

Write-Host "自检通过：$($entries.Count) 个插件条目，产物与校验和一致。" -ForegroundColor Green