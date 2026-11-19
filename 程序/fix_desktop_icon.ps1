﻿# 修复桌面快捷方式图标为空白文件的问题
# 根因：Windows Shell 对中文路径下的自定义 .ico 取图标不稳定。
# 处理：把图标复制到纯 ASCII 路径，再重建桌面快捷方式。

$ErrorActionPreference = 'Stop'

$appRoot = $PSScriptRoot
$installRoot = Split-Path $appRoot -Parent
$index = Join-Path $appRoot 'resources\app\renderer\index.html'
$profile = Join-Path $appRoot 'edgeprofile'
$sourceIcon = Join-Path $appRoot 'app.ico'

if (-not (Test-Path -LiteralPath $index)) {
    throw "找不到阅读器入口：$index"
}
if (-not (Test-Path -LiteralPath $sourceIcon)) {
    throw "找不到图标文件：$sourceIcon"
}

$edge = $null
foreach ($base in @(${env:ProgramFiles(x86)}, $env:ProgramFiles)) {
    if ($base) {
        $candidate = Join-Path $base 'Microsoft\Edge\Application\msedge.exe'
        if (Test-Path -LiteralPath $candidate) { $edge = $candidate; break }
    }
}
if (-not $edge) { throw '找不到 Microsoft Edge。' }

# 纯 ASCII 路径：避免中文路径造成的 Shell 图标读取失败。
$iconDir = Join-Path $env:PUBLIC 'PhysicsReader'
New-Item -ItemType Directory -Force -Path $iconDir | Out-Null
$iconPath = Join-Path $iconDir 'app.ico'
Copy-Item -LiteralPath $sourceIcon -Destination $iconPath -Force

$uri = ([System.Uri]$index).AbsoluteUri
$arguments = '--app="' + $uri + '"' +
    ' --user-data-dir="' + $profile + '"' +
    ' --allow-file-access-from-files' +
    ' --no-first-run --no-default-browser-check' +
    ' --disable-component-update --disable-background-networking' +
    ' --disable-sync --window-size=1500,950'

$desktop = [Environment]::GetFolderPath('DesktopDirectory')
$lnk = Join-Path $desktop '物理复习提纲阅读器.lnk'

$shell = New-Object -ComObject WScript.Shell
$sc = $shell.CreateShortcut($lnk)
$sc.TargetPath = $edge
$sc.Arguments = $arguments
$sc.WorkingDirectory = $appRoot
$sc.IconLocation = "$iconPath,0"
$sc.Description = '物理复习提纲阅读器（Edge 应用窗口）'
$sc.WindowStyle = 1
$sc.Save()

# 让 Explorer 立即刷新图标缓存。
try { Start-Process -FilePath 'ie4uinit.exe' -ArgumentList '-show' -WindowStyle Hidden } catch { }
try {
    Add-Type -TypeDefinition @'
using System;
using System.Runtime.InteropServices;
public class IconRefresh {
    [DllImport("shell32.dll")]
    public static extern void SHChangeNotify(uint eventId, uint flags, IntPtr item1, IntPtr item2);
}
'@ -ErrorAction Stop
    [IconRefresh]::SHChangeNotify(0x08000000, 0x0000, [IntPtr]::Zero, [IntPtr]::Zero)
} catch { }

Write-Host ''
Write-Host '已修复桌面快捷方式：' -ForegroundColor Green
Write-Host "  $lnk"
Write-Host "  图标：$iconPath"
Write-Host '如果桌面图标仍是旧样子，按 F5 刷新桌面，或注销后重新登录。'
