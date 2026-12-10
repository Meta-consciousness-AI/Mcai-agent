# WPS UAC 诊断（只读，不改任何东西）
# 用法（管理员 PowerShell 窗口）：
#   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass -Force
#   & "C:\Users\HP\Documents\deepseek-harness\default-workspace\mca-agent\deploy\diag-wps-uac.ps1"
# 产出：屏幕 + 文件 %TEMP%\wps-uac-diag.txt

$ErrorActionPreference = "SilentlyContinue"
$out = New-Object System.Collections.ArrayList
function Add-Line($s) { [void]$out.Add($s) }

Add-Line "===== WPS UAC 诊断 $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') ====="
Add-Line ""

Add-Line "----- 1. 名称或路径含 wps / kingsoft 的服务 -----"
$svc = Get-CimInstance Win32_Service | Where-Object { $_.Name -match 'wps|kingsoft' -or $_.DisplayName -match 'WPS|Kingsoft|金山' -or $_.PathName -match 'Kingsoft' }
if ($svc) {
    foreach ($s in $svc) {
        Add-Line ("  名称={0}  状态={1}  启动类型={2}  账户={3}" -f $s.Name, $s.State, $s.StartMode, $s.StartName)
        Add-Line ("     路径={0}" -f $s.PathName)
    }
} else { Add-Line "  (无)" }

Add-Line ""
Add-Line "----- 2. 计划任务：名称含 wps / kingsoft / update，且要求最高权限的那些 -----"
$tasks = Get-ScheduledTask | Where-Object { $_.TaskName -match 'wps|kingsoft|金山|office' }
if ($tasks) {
    foreach ($t in $tasks) {
        $run = $t.Principal.RunLevel
        $state = $t.State
        $act = ($t.Actions | ForEach-Object { "$($_.Execute) $($_.Arguments)" }) -join " | "
        Add-Line ("  {0}{1}  状态={2}  运行级别={3}" -f $t.TaskPath, $t.TaskName, $state, $run)
        Add-Line ("     动作={0}" -f $act)
        $trig = ($t.Triggers | ForEach-Object { $_.CimClass.CimClassName }) -join ","
        Add-Line ("     触发={0}" -f $trig)
    }
} else { Add-Line "  (无)" }

Add-Line ""
Add-Line "----- 3. 启动项（注册表 Run + 启动文件夹）-----"
$sc = Get-CimInstance Win32_StartupCommand
if ($sc) {
    foreach ($s in $sc) { Add-Line ("  [{0}] {1} = {2}" -f $s.Location, $s.Name, $s.Command) }
} else { Add-Line "  (无)" }

Add-Line ""
Add-Line "----- 4. WPS 安装目录与最近改动的可执行文件 -----"
foreach ($d in @("C:\Program Files (x86)\Kingsoft", "C:\Program Files\Kingsoft", "$env:LOCALAPPDATA\Kingsoft")) {
    if (Test-Path $d) {
        Add-Line ("  -- {0}" -f $d)
        Get-ChildItem $d -Directory | ForEach-Object { Add-Line ("     目录 {0}  {1}" -f $_.Name, $_.LastWriteTime) }
        $exes = Get-ChildItem $d -Filter *.exe -Recurse -Depth 2 |
                Sort-Object LastWriteTime -Descending | Select-Object -First 12
        foreach ($e in $exes) { Add-Line ("     exe  {0}  {1}" -f $e.FullName, $e.LastWriteTime) }
    } else { Add-Line ("  -- {0} (不存在)" -f $d) }
}

Add-Line ""
Add-Line "----- 5. 服务注册表键（启动类型与写入时间）-----"
$k = "HKLM:\SYSTEM\CurrentControlSet\Services\wpscloudsvr"
if (Test-Path $k) {
    $p = Get-ItemProperty $k
    Add-Line ("  Start={0} (2=自动 3=手动 4=禁用)   ImagePath={1}" -f $p.Start, $p.ImagePath)
    $kd = (Get-Item $k).LastWriteTime
    Add-Line ("  键最后写入={0}" -f $kd)
} else { Add-Line "  (服务键不存在)" }

Add-Line ""
Add-Line "----- 6. 最近 7 天与 WPS 有关的应用错误/更新痕迹 -----"
$ev = Get-WinEvent -FilterHashtable @{LogName='Application'; StartTime=(Get-Date).AddDays(-7)} -MaxEvents 300 |
      Where-Object { $_.Message -match 'wps|Kingsoft|金山' }
if ($ev) {
    foreach ($e in ($ev | Select-Object -First 15)) {
        Add-Line ("  {0}  [{1}] {2}" -f $e.TimeCreated, $e.ProviderName, ($e.Message -split "`n")[0])
    }
} else { Add-Line "  (无)" }

Add-Line ""
Add-Line "===== 诊断结束。请把下面这个文件的内容发回 ====="
$path = Join-Path $env:TEMP "wps-uac-diag.txt"
$out -join "`r`n" | Set-Content -Path $path -Encoding UTF8
$out | ForEach-Object { Write-Host $_ }
Write-Host ""
Write-Host "已写入: $path" -ForegroundColor Green
