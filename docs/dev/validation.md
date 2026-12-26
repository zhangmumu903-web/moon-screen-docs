# 离线验证与合并检查

以下命令在 Moon Screen **产品仓库根目录**执行。文档站的 `npm test` 负责静态页面和链接检查。产品代码使用 Flutter 的分析与测试结果。

## 确认工作区和工具链 {#environment}

在新终端中记录当前分支、提交和可见改动。同一提交上的未跟踪文件也会影响本地测试结果。

```sh
git status --short --branch --untracked-files=all
git log -1 --format="%h %s"
flutter --version
```

已核对的产品工作流 `release.yml` 使用 Flutter 3.47.9，`pubspec.yaml` 声明 Dart SDK 约束 `^3.13.7`。切换分支后重新查看这两处。离线环境需预先准备对应 SDK、引擎缓存和锁文件指定的包。

## 配置模拟环境 {#mock}

选择当前终端对应的命令，后续测试继续在同一个终端执行。第一项启用开发模拟数据，第二项关闭应用默认的 OEM 监听。用例仍可创建临时本地回环服务。

::: code-group
```powershell [PowerShell]
$env:MOON_SCREEN_MOCK = '1'
$env:MOON_SCREEN_OEM_PORT = '0'
```

```sh [Bash]
export MOON_SCREEN_MOCK=1
export MOON_SCREEN_OEM_PORT=0
```
:::

本机缓存齐全时，按锁文件离线恢复依赖。

```sh
flutter pub get --offline --enforce-lockfile
```

如果提示缺失依赖，在允许联网的构建环境用 `flutter pub get --enforce-lockfile` 准备缓存。若锁文件与依赖声明冲突，先核对两者是否来自同一版本。

## 按改动运行针对性测试 {#targeted}

按[模块定位表](./maintenance#modules)挑选文件。在产品仓库根目录用 `git ls-files "*screen_catalog_test.dart"` 一类命令查相对位置。对已跟踪和新增的实际文件分别核对。

| 修改内容 | 测试文件 |
| --- | --- |
| 版本显示、更新日志顺序 | `v1_2_15_touchscreen_flow_test.dart` |
| 语言资源、版本一致性 | `audit_1212_remediation_test.dart` |
| 收件后元数据重试 | `audit_20261212_touchscreen_test.dart` |
| 平台工时和设备身份 | `platform_report_test.dart` |
| 版本目录与重复提交 | `screen_catalog_test.dart` |
| 型号表单 | `oem_model_page.cjs` |

Dart 测试使用 `flutter test --no-pub <测试文件相对路径>`，型号表单脚本使用 `node <脚本相对路径>`。尖括号内的内容连同括号替换为实际文件路径。修改表单时，还需运行对应的 Dart 配置与界面用例。

::: warning Windows 的跳过项
在 v1.2.30 功能线上，`platform_report_test.dart` 有 5 个用例在 Windows 跳过，涉及身份切换、断线保留、回环通信和多机隔离。改动这些功能时，用具备 OpenSSL 和 `chmod` 的 Linux 环境补跑，记录实际通过、失败和跳过数量。
:::

## 版本一致性检查 {#version}

产品版本提交需递增版本号并补齐更新说明。按下表核对各处预期。

| 位置 | 检查项 |
| --- | --- |
| `version.dart` | 版本、构建日期、构建号和显示值彼此一致。 |
| `pubspec.yaml` | `version` 使用三段版本号加 `+` 和构建号。 |
| `CHANGELOG.md` | 在顶部新增 `## v版本号 (日期)`。本版正文应超过 40 个字符，说明改动和影响范围，保留历史顺序。 |
| `v1_2_15_touchscreen_flow_test.dart` | 检查固定版本、日期和构建号预期，新增对应版本的顺序断言。 |
| 触屏与构建产物 | 触屏版本统一显示在「设置 → 系统 → 软件版本」。核对 OEM 版本字段和 `version.json`。 |

例如，v1.2.30 的构建日期是 `2026.12.23`，构建号是 `20261230`，因此包版本为 `1.2.30+20261230`。从版本定义读取构建号，避免按日历日期推算。

新增翻译词条时，检查全部 23 套语言文件。各文件的键集合应一致，译文非空，编号占位符及其出现次数应与原文匹配。

## 执行完整验证 {#full}

先逐项核对准备合入的文件，再对实际候选版本运行全部检查。每条命令成功后继续下一条。

```sh
git diff --check
git diff --cached --check
flutter analyze --no-pub
flutter test --no-pub
git status --short --branch --untracked-files=all
```

静态分析应为零问题，全套测试应全部通过。检查结束后再次核对文件清单，查看是否多出生成文件、是否遗漏新增模块或测试。合并解决冲突后，对最终候选提交重新验证。

## 合并前记录 {#review}

- 按[合入检查](./integration)记录源分支、目标分支、候选提交和未提交改动。用干净的检出副本复验新增文件是否齐全。
- 写明 SDK 版本、操作系统、测试通过数、失败数、跳过项及补验结果。涉及界面时附两种分辨率的脱敏记录。
- 核对版本、更新日志和变更范围。产品发布工作流会比对发布标签与版本定义，文档发布记录只对应文档站。
- 写明未覆盖范围、可回退的提交和复现步骤。设备端验证结果另附对应构建与验收记录。
