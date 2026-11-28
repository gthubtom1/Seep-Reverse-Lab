#Requires -Version 5.1
<#
  Seep —— 本机工具速查表（累积式，写智能体根目录）

  为什么需要它
    工作台要跨电脑分发，仓库里不能含任何本机路径；但每台机器的工具装在哪、
    装了哪些，只有本机知道。所以：
      · 仓库只带「通用规则」与「注册表定义」（setup/tool-registry.json）
      · 本机的真实路径写在这里：<agent 根目录>/tools.json，不进 git

  和 tool-registry.json 的分工
    tool-registry.json  上游维护的工具探测规则与候选路径，随仓库分发
    tools.json          本机实际扫到/被告知的任意工具，可累积，只在本机
    两侧不冲突：注册表负责「怎么找」，本表负责「这台机器上是什么」。

  路径从哪来（★ 不硬编码任何盘符）
    由用户当场告知。命令只是执行器：
      · 用户说「我 D:\Tools 里还有一堆工具」→ -ScanRoot 'D:\Tools'
      · 隔天说「E 盘又装了几个」       → -ScanRoot 'E:\Tools'（增量合并，不覆盖）
      · 用户只给单个程序               → -Add x64dbg -Path 'D:\Tools\x64dbg\x64dbg.exe'
    从没被指名过的目录不会被访问。

  用法
    powershell -File Tool\scripts\tool-index.ps1 -List
    powershell -File Tool\scripts\tool-index.ps1 -Lookup x64dbg -Json  # 只读检查一个已登记名称
    powershell -File Tool\scripts\tool-index.ps1 -ScanRoot 'D:\Tools' -DryRun
    powershell -File Tool\scripts\tool-index.ps1 -ScanRoot 'D:\Tools'
    powershell -File Tool\scripts\tool-index.ps1 -ScanRoot 'D:\Tools','E:\Reverse'
    powershell -File Tool\scripts\tool-index.ps1 -Add x64dbg -Path 'D:\Tools\x64dbg\x64dbg.exe'
    powershell -File Tool\scripts\tool-index.ps1 -Prune      # 标出已卸载的路径
    powershell -File Tool\scripts\tool-index.ps1 -Json       # 机读输出
#>
[CmdletBinding(DefaultParameterSetName = 'Manage')]
param(
    [Parameter(ParameterSetName = 'Manage')]
    [string[]]$ScanRoot = @(),
    [Parameter(ParameterSetName = 'Manage')]
    [string]$Add = '',
    [Parameter(ParameterSetName = 'Manage')]
    [string]$Path = '',
    [ValidateScript({ -not [string]::IsNullOrWhiteSpace($_) })]
    [string]$AgentDir = '',
    [Parameter(ParameterSetName = 'Manage')]
    [ValidateSet('cli', 'headless', 'mcp', 'gui', 'unknown')]
    [string]$Control,
    [Parameter(ParameterSetName = 'Manage')]
    [ValidateSet('unverified', 'declared', 'documented', 'help_checked')]
    [string]$ControlStatus,
    [Parameter(ParameterSetName = 'Manage')]
    [string]$ControlEvidence,
    [Parameter(ParameterSetName = 'Manage')]
    [AllowEmptyString()]
    [string]$Notes,
    [Parameter(ParameterSetName = 'Manage')]
    [switch]$List,
    [Parameter(ParameterSetName = 'Manage')]
    [switch]$Prune,
    [switch]$Json,
    [Parameter(ParameterSetName = 'Manage')]
    [switch]$DryRun,
    [Parameter(ParameterSetName = 'Manage')]
    [ValidateRange(0, 64)]
    [int]$MaxDepth = 3,
    [Parameter(ParameterSetName = 'Manage')]
    [ValidateRange(1, 10000)]
    [int]$MaxPerDir = 10,
    [Parameter(ParameterSetName = 'Manage')]
    [string[]]$Extension = @('.exe', '.bat', '.cmd', '.ps1', '.jar', '.py'),
    [Parameter(Mandatory, ParameterSetName = 'Lookup')]
    [ValidateScript({ -not [string]::IsNullOrWhiteSpace($_) })]
    [string]$Lookup
)

$ErrorActionPreference = 'Stop'
try { [Console]::OutputEncoding = [Text.Encoding]::UTF8 } catch { }

# 与 Pi 校验脚本一致，库存根目录与脚本位置无关。
$OnWindows = [Environment]::OSVersion.Platform -eq [PlatformID]::Win32NT
$ProfileHome = if ($OnWindows -and $env:USERPROFILE) { $env:USERPROFILE }
               elseif (-not $OnWindows -and $env:HOME) { $env:HOME }
               else { $HOME }
if (-not $AgentDir) {
    $AgentDir = if ($env:SEEP_AGENT_DIR) { $env:SEEP_AGENT_DIR }
                elseif ($env:PI_CODING_AGENT_DIR) { $env:PI_CODING_AGENT_DIR }
                else { Join-Path (Join-Path $ProfileHome '.pi') 'agent' }
}
if ($AgentDir -eq '~') {
    $AgentDir = $ProfileHome
} elseif ($AgentDir.StartsWith('~/') -or ($OnWindows -and $AgentDir.StartsWith('~\'))) {
    $AgentDir = Join-Path $ProfileHome $AgentDir.Substring(2)
}
$AgentDir = $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($AgentDir)
$ToolsJson = Join-Path $AgentDir 'tools.json'

# 扫描时跳过的目录名：依赖树、缓存、版本库。
$SkipDirNames = @(
    'node_modules', '.git', '__pycache__', '.venv', 'venv', 'site-packages',
    '.pytest_cache', 'dist-info', '.mypy_cache', '.tox',
    'win32', 'win32com', 'tests', 'test', 'docs', 'doc', 'samples', 'example', 'examples',
    'backup', '.cache', 'mingw64', 'usr', 'share', 'include', 'etc',
    'tamper', 'payloads', 'support', 'modules', '_internal', 'resources',
    'locales', 'languages', 'themes', 'icons', 'fonts', 'wizard_templates',
    'lib', 'lib64', 'contrib', 'zenmap', 'plugins', 'extensions', 'nsis' , 'licenses'
)

# 运行时 / 开发框架目录：里面动辄几百个 exe（Git 自己的工具链、JDK 的
# java/javac/jshell、Android SDK 的 build-tools、Python 的 Scripts），
# 记进来只会把真正的逆向工具淹没。这些目录本身不是「工具」，略过。
$SkipTopDirPatterns = @(
    '^git$', '^runtime$', '^jdk\d*$', '^node-?\d.*$', '^python\d*$',
    '^android-sdk$', '^platform-tools$', '^adb-driver$', '^es$', '^cli$',
    '^_archive$', '^_setup$', '^_tools$', '^kb-open-reverselab$'
)

# 同一个目录里这些名字是附属件，排序时往后放，不丢但不当主入口。
function Get-EntryRank($fullPath) {
    $rank = 0.0
    $lower = $fullPath.ToLowerInvariant().Replace('\', '/')
    if ($lower -match '/(debug|test|samples?|examples?|deps|third[_-]?party|binaries)/') { $rank += 5.0 }
    if ($lower -match '/(x86|win32|i386)/') { $rank += 1.5 }
    $file = [System.IO.Path]::GetFileNameWithoutExtension($lower)
    # ★ 主程序优先：路径里有一级目录名与文件名相同（Wireshark\Wireshark.exe,
    # radare2\bin\radare2.exe），就是这工具的主入口。不给这个负分，
    # 一个目录里 8 个辅助件就能把主程序挤出 MaxPerDir。
    if ($file.Length -ge 3 -and $lower -match ('/' + [regex]::Escape($file) + '/')) { $rank -= 10.0 }
    if ($file -match '(unsigned|debug|console|static|nodep|test)$') { $rank += 3.0 }
    # 编译产物/附属件：保留但排后
    if ($file -match '(server|injector|createdump|dumpproxy|tool|helper|genpat|updater|cert|bsim)$') { $rank += 2.5 }
    # 带点的名字多半是变体/测试件（test.rename），排后不删
    if ($file -match '\.') { $rank += 2.0 }
    if ($file -match '^(unins|setup|install|vc_?redist|crashpad|elevate)') { $rank += 4.0 }
    $rank += ([regex]::Matches($lower, '/')).Count * 0.1
    $rank += $fullPath.Length * 0.001
    return $rank
}

function Write-Ok($m)   { if (-not $Json) { Write-Host "  [OK]   $m" -ForegroundColor Green } }
function Write-Warn2($m){ if (-not $Json) { Write-Host "  [!!]   $m" -ForegroundColor Yellow } }
function Write-Info($m) { if (-not $Json) { Write-Host "  [..]   $m" -ForegroundColor DarkGray } }
function Write-Step($m) { if (-not $Json) { Write-Host "`n[$m]" -ForegroundColor Cyan } }

function New-EmptyTable {
    return [PSCustomObject]@{
        version   = 1
        updatedAt = (Get-Date).ToString('s')
        scanRoots = @()
        tools     = [PSCustomObject]@{}
    }
}

# 保守限制为 100 层 JSON 容器（含根），确保 Depth 100 不会截断未知字段。
# 先去掉 JSON 字符串，避免把文本或转义字符中的括号算作结构。
function Assert-JsonDepth([string]$Text) {
    $structure = [regex]::Replace($Text, '"(?:[^"\\]|\\.)*"', '""')
    $depth = 0
    foreach ($character in $structure.ToCharArray()) {
        if ($character -eq '{' -or $character -eq '[') {
            $depth++
            if ($depth -gt 100) { throw 'JSON exceeds the supported limit of 100 container levels; inventory was preserved.' }
        } elseif ($character -eq '}' -or $character -eq ']') { $depth-- }
    }
}

function ConvertTo-ToolsJson($Value) {
    $warnings = @()
    $text = ConvertTo-Json -InputObject $Value -Depth 100 -WarningVariable warnings -WarningAction SilentlyContinue
    if ($warnings.Count -gt 0) { throw 'Cannot serialize inventory completely; inventory was preserved.' }
    return $text
}

function Test-SameToolPath([string]$Left, [string]$Right) {
    $comparison = if ($OnWindows) { [StringComparison]::OrdinalIgnoreCase } else { [StringComparison]::Ordinal }
    return [string]::Equals($Left, $Right, $comparison)
}

function Read-ToolsTable([switch]$ForLookup) {
    if (-not $ForLookup -and -not (Test-Path -LiteralPath $ToolsJson)) { return (New-EmptyTable) }
    try {
        $utf8 = New-Object System.Text.UTF8Encoding($false, $true)
        $raw = $utf8.GetString([System.IO.File]::ReadAllBytes($ToolsJson))
        if ($raw.Length -gt 0 -and [int]$raw[0] -eq 0xFEFF) { $raw = $raw.Substring(1) }
        Assert-JsonDepth $raw
        $obj = ConvertFrom-Json -InputObject $raw -ErrorAction Stop
        if ($obj -isnot [PSCustomObject] -or $obj.tools -isnot [PSCustomObject]) {
            throw 'Invalid tools.json: expected an object with a tools map.'
        }
        if ($ForLookup) { return $obj }
        if (-not $obj.PSObject.Properties['scanRoots'] -or $obj.scanRoots -isnot [array]) {
            $obj | Add-Member -NotePropertyName 'scanRoots' -NotePropertyValue @() -Force
        }
        return $obj
    } catch {
        if ($ForLookup) { throw }
        throw "Cannot read tools.json; existing inventory was preserved: $ToolsJson. $($_.Exception.Message)"
    }
}

function Save-ToolsTable($table) {
    if ($DryRun) {
        Write-Info "[DRY RUN] 不写入 $ToolsJson"
        return
    }
    $table | Add-Member -NotePropertyName 'updatedAt' -NotePropertyValue ((Get-Date).ToString('s')) -Force
    $json = ConvertTo-ToolsJson $table
    $dir = Split-Path -Parent $ToolsJson
    if (-not (Test-Path -LiteralPath $dir)) { New-Item -ItemType Directory -Path $dir -Force | Out-Null }
    [System.IO.File]::WriteAllText($ToolsJson, $json, (New-Object System.Text.UTF8Encoding $false))
    Write-Ok "已写入 $ToolsJson"
}

function Get-ToolEntries($table) {
    return @($table.tools.PSObject.Properties)
}

# 只补内存中的平铺字段。读取旧库存不写盘，不访问 root/also 或本地说明。
# Hint 仅供新登记/入口切换使用；文件名只是未验证线索，扩展名不代表控制方式。
function Initialize-Control($Entry, [switch]$Reset, [switch]$Hint) {
    $mode = 'unknown'
    $evidence = 'not_assessed'
    if ($Hint) {
        $base = [IO.Path]::GetFileNameWithoutExtension($Entry.path)
        $mode = if ($base -match '(?i)(?:^|[-_.])headless(?:$|[-_.])|^analyzeHeadless$') { 'headless' }
                elseif ($base -match '(?i)(?:^|[-_.])cli(?:$|[-_.])') { 'cli' }
                elseif ($base -match '(?i)(?:^|[-_.])mcp(?:$|[-_.])') { 'mcp' }
                elseif ($base -match '(?i)(?:^|[-_.])gui(?:$|[-_.])') { 'gui' }
                else { 'unknown' }
        if ($mode -ne 'unknown') { $evidence = "entry_name_candidate: $base" }
    }
    foreach ($field in @{'control' = $mode; 'controlEvidence' = $evidence; 'controlStatus' = 'unverified'}.GetEnumerator()) {
        if ($Reset -or -not $Entry.PSObject.Properties[$field.Key]) {
            $Entry | Add-Member -NotePropertyName $field.Key -NotePropertyValue $field.Value -Force
        }
    }
    # root 是主入口的所在目录；仅做字符串解析，不检查目录或候选路径。
    try {
        if ($Entry.path -is [string] -and [IO.Path]::IsPathRooted($Entry.path)) {
            $Entry | Add-Member -NotePropertyName 'root' -NotePropertyValue ([IO.Path]::GetDirectoryName($Entry.path)) -Force
        }
    } catch { }
    if (-not $Entry.PSObject.Properties['root']) {
        $Entry | Add-Member -NotePropertyName 'root' -NotePropertyValue $null
    }
}

function Show-Control($Entry) {
    Write-Host ("              root: {0}" -f $Entry.root)
    Write-Host ("              control: {0}; controlStatus: {1}; controlEvidence: {2}" -f $Entry.control, $Entry.controlStatus, $Entry.controlEvidence)
    if ($Entry.PSObject.Properties['notes']) { Write-Host ("              notes: {0}" -f $Entry.notes) }
}

# 手动逐层枚举，在进入依赖目录前剪枝；不沿符号链接或 junction 越出扫描树。
function Get-ScanFiles([string]$RootPath) {
    $pending = New-Object System.Collections.Stack
    $pending.Push([PSCustomObject]@{ path = $RootPath; depth = 0 })
    while ($pending.Count -gt 0) {
        $current = $pending.Pop()
        foreach ($item in (Get-ChildItem -LiteralPath $current.path -ErrorAction SilentlyContinue)) {
            if ($item.Attributes -band [IO.FileAttributes]::ReparsePoint) { continue }
            if ($item.PSIsContainer) {
                if ($current.depth -ge $MaxDepth) { continue }
                if ($SkipDirNames -contains $item.Name -or $item.Name -match '\.dist-info$') { continue }
                $skipTop = $false
                if ($current.depth -eq 0) {
                    foreach ($pattern in $SkipTopDirPatterns) {
                        if ($item.Name -match $pattern) { $skipTop = $true; break }
                    }
                }
                if (-not $skipTop) {
                    $pending.Push([PSCustomObject]@{ path = $item.FullName; depth = $current.depth + 1 })
                }
                continue
            }
            if ($item -isnot [IO.FileInfo] -or $Extension -notcontains $item.Extension.ToLowerInvariant()) { continue }
            $base = $item.BaseName
            if ($base -match '^__' -or $base.Length -le 1) { continue }
            if ($base -match '^(unins|uninstall|npcap-installer|installer)') { continue }
            $item
        }
    }
}

function Invoke-Scan([string[]]$roots, $table) {
    $added = 0; $updated = 0; $skipped = 0
    foreach ($root in $roots) {
        if ([string]::IsNullOrWhiteSpace($root)) { continue }
        $expanded = [Environment]::ExpandEnvironmentVariables($root.Trim().Trim('"').Trim("'"))
        if (-not (Test-Path -LiteralPath $expanded -PathType Container)) {
            Write-Warn2 "目录不存在，跳过：$expanded"
            continue
        }
        $resolved = (Resolve-Path -LiteralPath $expanded).Path
        Write-Step "扫描 $resolved（深度 $MaxDepth，每目录最多 $MaxPerDir 条）"
        if ((Split-Path -Parent $resolved) -eq $resolved) {
            Write-Warn2 "这是盘符根目录，全盘扫描会很慢；建议给具体目录（如 D:\Tools）"
        }

        $rawFiles = @(Get-ScanFiles $resolved)

        # 按一级目录归并，每组只留最像「主入口」的前 MaxPerDir 条。
        # 一个工具目录里常躺着几十个编译辅助件（sqlmap 的 tamper、Git 的工具链、
        # AndroidKiller 的 dex2jar），全记进来表就没法读了。
        $groups = @{}
        foreach ($f in $rawFiles) {
            $rel = $f.FullName.Substring($resolved.Length).TrimStart([char[]]'\/')
            $parts = $rel -split '[\\/]'
            $key = if ($parts.Count -ge 2) { $parts[0].ToLowerInvariant() } else { '(root)' }
            if (-not $groups.ContainsKey($key)) { $groups[$key] = New-Object System.Collections.ArrayList }
            [void]$groups[$key].Add($f)
        }

        $pickedFiles = @()
        foreach ($key in ($groups.Keys | Sort-Object)) {
            $ranked = $groups[$key] | Sort-Object -Property @{ Expression = { Get-EntryRank $_.FullName } }, FullName
            $pickedFiles += @($ranked | Select-Object -First $MaxPerDir)
        }
        Write-Info ("命中 {0} 个候选文件，归并后取 {1} 个候选入口（未验证启动）" -f @($rawFiles).Count, @($pickedFiles).Count)

        foreach ($f in $pickedFiles) {
            $id = $f.BaseName.ToLowerInvariant()
            if ([string]::IsNullOrWhiteSpace($id)) { continue }
            $existing = $table.tools.PSObject.Properties[$id]
            $rank = Get-EntryRank $f.FullName

            if (-not $existing) {
                $table.tools | Add-Member -NotePropertyName $id -NotePropertyValue ([PSCustomObject]@{
                    name      = $f.BaseName
                    path      = $f.FullName
                    root      = (Split-Path -Parent $f.FullName)
                    scanRoot  = $resolved
                    ext       = $f.Extension.ToLowerInvariant()
                    state     = 'ok'
                    firstSeen = (Get-Date).ToString('s')
                    lastSeen  = (Get-Date).ToString('s')
                    also      = @()
                }) -Force
                Initialize-Control $table.tools.PSObject.Properties[$id].Value -Hint
                $added++
            }
            else {
                $entry = $existing.Value
                if (Test-SameToolPath $entry.path $f.FullName) {
                    Initialize-Control $entry -Hint
                    $entry | Add-Member -NotePropertyName 'lastSeen' -NotePropertyValue ((Get-Date).ToString('s')) -Force
                    $entry | Add-Member -NotePropertyName 'state' -NotePropertyValue 'ok' -Force
                    $updated++
                }
                else {
                    # 同名不同路径：只有当新命中明显更「正」时才换主路径，否则只记候选
                    $oldRank = Get-EntryRank $entry.path
                    if ($rank + 0.5 -lt $oldRank) {
                        $also = @($entry.also) + @($entry.path)
                        $entry | Add-Member -NotePropertyName 'path' -NotePropertyValue $f.FullName -Force
                        $entry | Add-Member -NotePropertyName 'root' -NotePropertyValue (Split-Path -Parent $f.FullName) -Force
                        $entry | Add-Member -NotePropertyName 'scanRoot' -NotePropertyValue $resolved -Force
                        $entry | Add-Member -NotePropertyName 'ext' -NotePropertyValue $f.Extension.ToLowerInvariant() -Force
                        Initialize-Control $entry -Reset -Hint
                        $entry | Add-Member -NotePropertyName 'state' -NotePropertyValue 'ok' -Force
                        $entry | Add-Member -NotePropertyName 'also' -NotePropertyValue @($also | Select-Object -Unique) -Force
                        $entry | Add-Member -NotePropertyName 'lastSeen' -NotePropertyValue ((Get-Date).ToString('s')) -Force
                        $updated++
                    }
                    else {
                        $also = @($entry.also) + @($f.FullName)
                        $entry | Add-Member -NotePropertyName 'also' -NotePropertyValue @($also | Select-Object -Unique) -Force
                        $skipped++
                    }
                }
            }
        }

        # scanRoots 是历史：用户今天说 D 盘、明天说 E 盘，两个都留着
        if (@($table.scanRoots) -notcontains $resolved) {
            $table.scanRoots = @($table.scanRoots) + @($resolved)
        }
    }
    return @{ added = $added; updated = $updated; skipped = $skipped }
}

function Invoke-Prune($table) {
    $missing = 0; $alive = 0
    foreach ($p in (Get-ToolEntries $table)) {
        $entry = $p.Value
        if (Test-Path -LiteralPath $entry.path) {
            $entry | Add-Member -NotePropertyName 'state' -NotePropertyValue 'ok' -Force
            $alive++
        }
        else {
            $entry | Add-Member -NotePropertyName 'state' -NotePropertyValue 'missing' -Force
            $missing++
            Write-Warn2 ("{0,-22} 路径已失效: {1}" -f $p.Name, $entry.path)
        }
    }
    return @{ alive = $alive; missing = $missing }
}

function Show-Table($table) {
    $entries = Get-ToolEntries $table
    Write-Step "本机工具速查表（$ToolsJson）"
    if ($entries.Count -eq 0) {
        Write-Info '表是空的。告诉我你的工具装在哪个目录，我来扫：'
        Write-Info "  powershell -File Tool\scripts\tool-index.ps1 -ScanRoot 'X:\你的目录'"
        return
    }
    $ok      = @($entries | Where-Object { $_.Value.state -eq 'ok' }).Count
    $missing = @($entries | Where-Object { $_.Value.state -eq 'missing' }).Count
    Write-Info ("共 {0} 项：保存为存在 {1}，失效 {2}；保存状态不代表启动已验证" -f $entries.Count, $ok, $missing)
    if (@($table.scanRoots).Count -gt 0) {
        Write-Info ("已扫过的根：{0}" -f (@($table.scanRoots) -join ' | '))
    }
    Write-Host ''
    foreach ($p in ($entries | Sort-Object Name)) {
        $e = $p.Value
        $mark = if ($e.state -eq 'ok') { '[PRESENT]' } else { '[MISSING]' }
        $color = if ($e.state -eq 'ok') { 'Green' } else { 'Yellow' }
        Write-Host ("  {0} {1,-22} {2}" -f $mark, $p.Name, $e.path) -ForegroundColor $color
        Show-Control $e
        $also = @($e.also)
        if ($also.Count -gt 0) {
            foreach ($a in $also) { Write-Host ("              also: {0}" -f $a) -ForegroundColor DarkGray }
        }
    }
    Write-Host ''
}

# 检查 Windows PE 的签名与类型标志。只读文件头，不调用加载器。
function Test-WindowsExecutable([IO.Stream]$Stream) {
    $reader = [IO.BinaryReader]::new($Stream)
    if ($Stream.Length -lt 64 -or $reader.ReadUInt16() -ne 0x5A4D) { return $false }
    $Stream.Position = 60
    $peOffset = $reader.ReadUInt32()
    if ($peOffset -lt 64 -or $peOffset -gt ($Stream.Length - 26)) { return $false }
    $Stream.Position = $peOffset
    if ($reader.ReadUInt32() -ne 0x4550) { return $false }
    $Stream.Position = $peOffset + 20
    $headerSize = $reader.ReadUInt16()
    $flags = $reader.ReadUInt16()
    if ($headerSize -lt 2 -or $peOffset + 24 + $headerSize -gt $Stream.Length) { return $false }
    return ($flags -band 0x2002) -eq 0x0002 -and $reader.ReadUInt16() -in @(0x10B, 0x20B)
}

function Get-StoredPathStatus($ToolPath) {
    if ($ToolPath -isnot [string] -or [string]::IsNullOrWhiteSpace($ToolPath)) { return 'invalid_path' }
    $absolute = if ($OnWindows) { $ToolPath -match '^(?:[a-z]:[\\/]|[\\/]{2}[^?./\\])' }
                else { $ToolPath.StartsWith('/') }
    if (-not $absolute) { return 'invalid_path' }
    try {
        $item = Get-Item -LiteralPath $ToolPath -Force -ErrorAction Stop
        # Windows PowerShell may return nothing for a missing literal name containing brackets.
        if ($null -eq $item) { return 'path_missing' }
        if ($item -isnot [IO.FileInfo]) { return 'not_file' }
        $ext = $item.Extension.ToLowerInvariant()
        if ($OnWindows) {
            if ($ext -notin @('.exe', '.bat', '.cmd', '.ps1', '.jar', '.py')) { return 'unsupported_type' }
            $stream = [IO.File]::OpenRead($item.FullName)
            try {
                if ($ext -eq '.exe' -and -not (Test-WindowsExecutable $stream)) { return 'invalid_executable' }
            } finally { $stream.Dispose() }
        }
        else {
            if ($item.Attributes -band [IO.FileAttributes]::ReparsePoint) {
                $target = [IO.File]::ResolveLinkTarget($item.FullName, $true)
                $item = Get-Item -LiteralPath $target.FullName -Force -ErrorAction Stop
                if ($null -eq $item) { return 'path_missing' }
            }
            # UnixMode 在部分早期 PowerShell 7 中不可用；保守返回 stale。
            $mode = $item.UnixMode
            if ($ext -in @('.exe', '.bat', '.cmd')) { return 'unsupported_type' }
            $stream = [IO.File]::OpenRead($item.FullName)
            $stream.Dispose()
            if ($ext -notin @('.ps1', '.jar', '.py')) {
                if (-not $mode) { return 'file_mode_unavailable' }
                if ($mode -notlike '-*') { return 'not_file' }
                if ($mode -cnotmatch '[xst]') { return 'not_executable' }
            }
        }
    } catch [System.Management.Automation.ItemNotFoundException], [IO.FileNotFoundException], [IO.DirectoryNotFoundException] {
        return 'path_missing'
    } catch {
        return 'path_unreadable'
    }
    return 'path_checked'
}

function Find-ToolByName([string]$Name) {
    $result = [PSCustomObject]@{
        name      = $Name
        status    = 'unknown'
        path      = $null
        reason    = 'name_not_registered'
        inventory = $ToolsJson
        root      = $null
        control   = 'unknown'
        controlEvidence = 'not_assessed'
        controlStatus = 'unverified'
    }
    try {
        $table = Read-ToolsTable -ForLookup
    } catch [IO.FileNotFoundException], [IO.DirectoryNotFoundException] {
        $result.reason = 'inventory_missing'
        return $result
    } catch {
        $result.reason = 'inventory_unreadable'
        return $result
    }
    $entry = $table.tools.PSObject.Properties[$Name]
    if (-not $entry) { return $result }
    Initialize-Control $entry.Value
    foreach ($field in @('root', 'control', 'controlEvidence', 'controlStatus', 'notes')) {
        if ($entry.Value.PSObject.Properties[$field]) {
            $result | Add-Member -NotePropertyName $field -NotePropertyValue $entry.Value.$field -Force
        }
    }
    $result.path = $entry.Value.path
    $result.reason = Get-StoredPathStatus $result.path
    $result.status = switch ($result.reason) {
        'path_checked' { 'ok' }
        'path_missing' { 'missing' }
        default        { 'stale' }
    }
    return $result
}

# ---------------------------------------------------------------- 主流程
if ($PSCmdlet.ParameterSetName -eq 'Lookup') {
    $result = Find-ToolByName $Lookup
    if ($Json) { ConvertTo-ToolsJson $result }
    else {
        Write-Host ('[{0}] {1} ({2})' -f $result.status, $result.name, $result.reason)
        if ($null -ne $result.path) { Write-Host "  路径: $($result.path)" }
        Show-Control $result
        Write-Info "表位置: $ToolsJson"
    }
    exit 0
}
if (-not $Json) { Write-Host "`n  === Seep 本机工具速查表 ===" -ForegroundColor Cyan }
Write-Info "表位置: $ToolsJson"

# 元数据只随显式 Add 写入。先验证参数，避免组合扫描时产生部分操作。
$hasMetadata = @('Control', 'ControlStatus', 'ControlEvidence', 'Notes' | Where-Object { $PSBoundParameters.ContainsKey($_) }).Count -gt 0
if ($hasMetadata -and [string]::IsNullOrWhiteSpace($Add)) { throw 'Control metadata requires -Add and -Path.' }
if (($PSBoundParameters.ContainsKey('ControlStatus') -or $PSBoundParameters.ContainsKey('ControlEvidence')) -and -not $Control) {
    throw '-ControlStatus / -ControlEvidence requires -Control.'
}
if ($ControlStatus -in @('documented', 'help_checked') -and [string]::IsNullOrWhiteSpace($ControlEvidence)) {
    throw 'documented / help_checked requires non-empty -ControlEvidence.'
}

$table = Read-ToolsTable
Write-Info ("当前已登记 {0} 项" -f (Get-ToolEntries $table).Count)

$didSomething = $false

if ($ScanRoot.Count -gt 0) {
    $didSomething = $true
    $stat = Invoke-Scan $ScanRoot $table
    Write-Ok ("扫描完成：新增 {0}，刷新 {1}，同名候选 {2}" -f $stat.added, $stat.updated, $stat.skipped)
}

if (-not [string]::IsNullOrWhiteSpace($Add)) {
    if ([string]::IsNullOrWhiteSpace($Path)) {
        Write-Warn2 '-Add 需要同时给 -Path'
        exit 1
    }
    else {
        $expanded = [Environment]::ExpandEnvironmentVariables($Path.Trim().Trim('"').Trim("'"))
        if (-not (Test-Path -LiteralPath $expanded -PathType Leaf)) {
            Write-Warn2 "文件不存在，未登记：$expanded"
            exit 1
        }
        else {
            $didSomething = $true
            $resolved = (Resolve-Path -LiteralPath $expanded).Path
            $id = $Add.ToLowerInvariant()
            $existing = $table.tools.PSObject.Properties[$id]
            $now = (Get-Date).ToString('s')
            if ($existing) {
                $pathChanged = -not (Test-SameToolPath $existing.Value.path $resolved)
                $existing.Value | Add-Member -NotePropertyName 'path' -NotePropertyValue $resolved -Force
                $existing.Value | Add-Member -NotePropertyName 'ext' -NotePropertyValue ([IO.Path]::GetExtension($resolved).ToLowerInvariant()) -Force
                Initialize-Control $existing.Value -Reset:$pathChanged -Hint
                $existing.Value | Add-Member -NotePropertyName 'state' -NotePropertyValue 'ok' -Force
                $existing.Value | Add-Member -NotePropertyName 'lastSeen' -NotePropertyValue $now -Force
                Write-Ok "已更新 $Add -> $resolved"
            }
            else {
                $table.tools | Add-Member -NotePropertyName $id -NotePropertyValue ([PSCustomObject]@{
                    name      = $Add
                    path      = $resolved
                    root      = (Split-Path -Parent $resolved)
                    ext       = ([System.IO.Path]::GetExtension($resolved)).ToLowerInvariant()
                    state     = 'ok'
                    firstSeen = $now
                    lastSeen  = $now
                    also      = @()
                }) -Force
                Write-Ok "已登记 $Add -> $resolved"
            }
            $entry = $table.tools.PSObject.Properties[$id].Value
            Initialize-Control $entry -Hint
            if ($Control) {
                $entry | Add-Member -NotePropertyName 'control' -NotePropertyValue $Control.ToLowerInvariant() -Force
                $status = if ($ControlStatus) { $ControlStatus.ToLowerInvariant() } else { 'declared' }
                $basis = if (-not [string]::IsNullOrWhiteSpace($ControlEvidence)) { $ControlEvidence } else { 'manual_declaration' }
                $entry | Add-Member -NotePropertyName 'controlStatus' -NotePropertyValue $status -Force
                $entry | Add-Member -NotePropertyName 'controlEvidence' -NotePropertyValue $basis -Force
            }
            if ($PSBoundParameters.ContainsKey('Notes')) {
                $entry | Add-Member -NotePropertyName 'notes' -NotePropertyValue $Notes -Force
            }
        }
    }
}

if ($Prune) {
    $didSomething = $true
    $stat = Invoke-Prune $table
    Write-Ok ("失效检查：路径存在 {0}，失效 {1}（未验证启动）" -f $stat.alive, $stat.missing)
}

# 旧格式按需补默认值；List/Json 仅在内存中补充，管理操作才保存。
foreach ($item in (Get-ToolEntries $table)) { Initialize-Control $item.Value }
if ($didSomething) { Save-ToolsTable $table }

if ($Json) {
    ConvertTo-ToolsJson $table
    exit 0
}

if ($List -or -not $didSomething) { Show-Table $table }

if (-not (Test-Path -LiteralPath $ToolsJson) -and -not $DryRun -and $didSomething) {
    Write-Info '提示：表文件将在下次成功写入时创建。'
}

exit 0
