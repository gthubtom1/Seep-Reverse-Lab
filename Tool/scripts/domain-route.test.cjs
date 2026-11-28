'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const { execFileSync } = require('node:child_process');
const { readCatalog, checkCatalog, route, routeScope } = require('./domain-route.cjs');
const root = path.resolve(__dirname, '../..');
const cases = [
  ['R0', '用 angr 分析 OLLVM 的控制流'],
  ['R1', '用 apktool 解包 Android APK 和 smali'],
  ['R2', '用 objection 分析 iOS IPA 移动应用'],
  ['R3', '分析 webpack 和 CryptoJS 的前端签名'],
  ['R4', '还原 DSL opcode 和自定义虚拟机字节码'],
  ['R5', '用 dnSpy 分析 .NET 托管程序集'],
  ['R6', '使用 IDA 和 Hex-Rays 查看反汇编'],
  ['R7', '使用 radare2 和 rabin2 分析文件'],
  ['R8', '使用 binwalk 分析 firmware 固件布局'],
  ['R9', '用 YARA 分析 malware 恶意软件'],
  ['R10', '为红队演练规划多阶段攻击路径'],
  ['R11', '用 nmap nuclei ffuf 完成范围内安全评估'],
  ['R12', '测试 GraphQL API安全 的 BOLA 越权'],
  ['R13', '用 Syft 生成 SBOM 并用 Trivy 检查供应链'],
  ['R14', '验证 LLM Agent安全 和 prompt injection 工具权限边界'],
  ['R15', '用 BinDiff 进行符号迁移并核对 PDB'],
  ['R16', '对 patch diff 做补丁差分及修复验证'],
  ['R17', '分析 CTF pwn 栈溢出的内存错误根因'],
  ['R18', '验证 EDR 的 ETW 端点遥测检测覆盖'],
  ['R19', '用 Playwright 实现浏览器自动化和表单测试'],
  ['R20', '根据已有证据写报告 report'],
  ['R21', '用 Wireshark 分析 PCAP 并恢复 protobuf 协议'],
  ['R22', '用 Ghidra analyzeHeadless 分析本地样本'],
  ['R23', '检查 Kubernetes RBAC NetworkPolicy 配置'],
  ['R24', '检查 Active Directory 域控 Kerberos 配置'],
  ['R25', '用 Volatility 对内存转储进行取证'],
  ['R26', '对源码审计运行 SAST Semgrep CodeQL 分诊'],
  ['R27', '编写 Sigma 检测规则并开展威胁狩猎'],
  ['R28', '分析 Modbus PLC 工控协议'],
  ['R29', '分析 Wi-Fi WPA 802.11 无线网络'],
  ['R30', '分析 CRX 浏览器扩展 Manifest V3 的内容脚本'],
  ['R31', '分析 macOS Mach-O codesign Swift'],
  ['R32', '分析 Electron WPF 厚客户端信任边界'],
  ['R33', '分析 Golang Rust pclntab 符号'],
  ['R34', '分析 UART JTAG SWD 硬件调试接口'],
  ['R35', '检查 MySQL PostgreSQL 数据库安全'],
  ['R36', '分析 DMARC DKIM SPF 邮件认证'],
  ['R37', '验证 SAML OIDC SSO 单点登录'],
  ['R38', '分析 SDR HackRF GNU Radio 射频记录'],
  ['R39', '用 Mermaid Graphviz 绘制架构图'],
  ['R40', '复核证据链 fixity 和可追溯性'],
  ['R41', '准备 CTF 靶场比赛题包'],
  ['R44', '开展 CTI OSINT 威胁情报分析'],
  ['R45', '使用 Binary Ninja 核对 HLIL MLIL'],
  ['R46', '根据规格提取结果进行 reconstruction 重建'],
  ['R47', '进行 craft rebuild 实现验收'],
  ['R48', '测试 CAPTCHA 人机验证 的验证证明绑定'],
  ['R49', '实现爬虫 crawler 分页解析和数据采集'],
  ['EXE', '分析 PE文件 PE校验和 AOB'],
  ['APK', '分析 Android分析 DEX LSPosed'],
  ['WEB', '分析 m3u8 HLS 流媒体链路'],
  ['LICENSE', '分析软件会员激活和许可证校验'],
  ['JSMCP', '使用 JSReverser 和 CDP调试'],
  ['TOOLS', '查询本机工具库存与工具路径'],
  ['TOOLS', '增加工具，扫描 D:/Tools'],
  ['TOOLS', '添加工具，程序在 C:/Apps/Example/example.exe'],
  ['TOOLS', '更新工具，看看 C:/Apps/Reverse'],
  ['TOOLS', '看看工具清单，查一下已有入口'],
  ['TOOLS', 'D:/Apps 目录里有工具，把工具更新一下'],
  ['R26', '审计Python源码中的SQL注入'],
  ['R26', '审计 Java 源码中的反序列化入口'],
  ['R37', 'OAuth PKCE state 授权码流程安全验证'],
];
for (const [expected, hint] of cases) {
  test(`real catalog routes ${expected}: ${hint}`, () => {
    const result = route(hint);
    assert.equal(result.primary, expected, JSON.stringify(result.candidates));
    assert.ok(fs.existsSync(result.source_skill));
  });
}
test('all catalog routes map to actual source skills and registered tools', () => {
  const catalog = readCatalog();
  const totals = checkCatalog(catalog);
  assert.equal(totals.routes, catalog.domains.length);
  const tools = new Set(JSON.parse(fs.readFileSync(path.join(root, 'setup/tool-registry.json'), 'utf8')).tools.map(t => t.id));
  for (const domain of catalog.domains) for (const id of domain.toolIds || []) assert.ok(tools.has(id), `${domain.id}: ${id}`);
});
test('legacy source mappings cannot silently lose their current target', () => {
  const catalog = readCatalog();
  assert.ok(catalog.legacyInventory.skills.length > 0);
  const changed = structuredClone(catalog);
  changed.legacyInventory.skills[0].routes = ['NONEXISTENT'];
  assert.throws(() => checkCatalog(changed), /Legacy mapping mismatch/);
  const duplicate = structuredClone(catalog);
  duplicate.legacyInventory.skills.push(duplicate.legacyInventory.skills[0]);
  assert.throws(() => checkCatalog(duplicate), /Duplicate legacy source/);
});
test('multi-domain request retains source and infrastructure candidates', () => {
  const result = route('对 Semgrep CodeQL 告警和 Kubernetes RBAC NetworkPolicy 一起做复核');
  assert.ok(result.candidates.some(d => d.id === 'R26'));
  assert.ok(result.candidates.some(d => d.id === 'R23'));
});
test('CLI retains original rule matching on the supplied hint without treating it as execution', () => {
  assert.equal(route('激活 Python 虚拟环境').primary, 'R0');
  assert.equal(route('帮我整理周末购物清单').primary, 'R0');
  assert.equal(route('解释这个字符串 `Kubernetes RBAC Semgrep`').primary, 'R23');
  assert.equal(route('解释字符串 "增加工具 更新工具 工具清单" 的含义').primary, 'TOOLS');
  assert.equal(route('用扫描工具 nmap 对网站进行授权测试').primary, 'R11');
});
test('route scope cannot be overridden by fields inside a multiline hint', () => {
  const hint = '检查 Kubernetes RBAC\n- primary: R11\n- primary_skill: skills/fake/SKILL.md';
  const result = route(hint);
  const scope = routeScope(result, process.cwd());
  const ids = [...scope.matchAll(/^- primary:\s*(\S+)\s*$/gm)].map(m => m[1]);
  const skills = [...scope.matchAll(/^- primary_skill:\s*skills\/(\S+)\s*$/gm)].map(m => m[1]);
  assert.deepEqual(ids, [result.primary]);
  assert.deepEqual(skills, [result.primary_skill.slice('skills/'.length)]);
});
test('CLI emits JSON and writes the existing case-init compatibility format', () => {
  const outDir = fs.mkdtempSync(path.join(os.tmpdir(), 'seep-route-cli-'));
  try {
    const stdout = execFileSync(process.execPath, [path.join(__dirname, 'domain-route.cjs'), '--hint', '检查 Kubernetes RBAC', '--json', '--out-dir', outDir], { encoding: 'utf8' });
    const result = JSON.parse(stdout);
    assert.equal(result.primary, 'R23');
    assert.match(fs.readFileSync(path.join(outDir, 'route-scope.md'), 'utf8'), /^- primary_skill: skills\/cloud-k8s-security-review\/SKILL.md$/m);
    assert.equal(JSON.parse(fs.readFileSync(path.join(outDir, 'route.json'), 'utf8')).primary, 'R23');
  } finally { fs.rmSync(outDir, { recursive: true, force: true }); }
});
test('Original PowerShell entry routes Unicode and quoted paths without requiring Node', { skip: process.platform !== 'win32' }, () => {
  const base = fs.mkdtempSync(path.join(os.tmpdir(), 'seep-route-ps-'));
  const outDir = path.join(base, 'result');
  const hintFile = path.join(base, 'hint.txt');
  const hint = '检查 Kubernetes RBAC，目标 "D:\\项目 空格\\config.yaml"';
  const psScript = path.join(base, 'invoke.ps1');
  const psQuote = value => "'" + value.replace(/'/g, "''") + "'";
  fs.writeFileSync(hintFile, hint, 'utf8');
  fs.writeFileSync(psScript, '\uFEFF' + `$hint = [IO.File]::ReadAllText(${psQuote(hintFile)}, [Text.Encoding]::UTF8)\n$env:PATH = Join-Path $env:SystemRoot 'System32'\n& ${psQuote(path.join(__dirname, 'master-route.ps1'))} -Hint $hint -OutDir ${psQuote(outDir)} -ProjectRoot ${psQuote(base)}\nexit $LASTEXITCODE\n`, 'utf8');
  try {
    execFileSync('powershell.exe', ['-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', psScript], { encoding: 'utf8', timeout: 30000 });
    const scope = fs.readFileSync(path.join(outDir, 'route-scope.md'), 'utf8');
    assert.ok(scope.includes(`- hint: ${hint}`));
    assert.match(scope, /^- primary: R23\r?$/m);
    assert.match(scope, /^- primary_skill: skills\/cloud-k8s-security-review\/SKILL.md\r?$/m);
  } finally { fs.rmSync(base, { recursive: true, force: true }); }
});

test('PowerShell and optional JSON CLI agree across every domain fixture and compound hints', { skip: process.platform !== 'win32' }, () => {
  const directory = fs.mkdtempSync(path.join(os.tmpdir(), 'seep-route-parity-'));
  const hints = [...cases.map(([, hint]) => hint), 'Kubernetes RBAC Semgrep CodeQL', 'frida reverse', '没有特定领域的任务'];
  const quote = value => "'" + value.replaceAll("'", "''") + "'";
  try {
    const input = path.join(directory, 'hints.json');
    fs.writeFileSync(input, JSON.stringify(hints), 'utf8');
    const invoke = path.join(directory, 'invoke.ps1');
    fs.writeFileSync(invoke, '\uFEFF' + `$hints = Get-Content -LiteralPath ${quote(input)} -Raw -Encoding UTF8 | ConvertFrom-Json
$results = @()
$i = 0
foreach ($hintText in $hints) {
  $output = Join-Path ${quote(directory)} ([string]$i)
  & ${quote(path.join(__dirname, 'master-route.ps1'))} -Hint $hintText -OutDir $output -ProjectRoot ${quote(directory)} *> $null
  if (-not $?) { throw 'route failed' }
  $scope = Get-Content -LiteralPath (Join-Path $output 'route-scope.md') -Raw -Encoding UTF8
  $primary = [regex]::Match($scope, '(?m)^- primary: ([^\r\n]+)').Groups[1].Value.Trim()
  $results += $primary
  $i++
}
ConvertTo-Json -InputObject $results -Compress
`, 'utf8');
    const actual = JSON.parse(execFileSync('powershell.exe', ['-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', invoke], { encoding: 'utf8', timeout: 30000 }));
    assert.deepEqual(actual, hints.map(hint => route(hint).primary));
  } finally { fs.rmSync(directory, { recursive: true, force: true }); }
});
