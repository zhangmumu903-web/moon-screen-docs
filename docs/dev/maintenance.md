# 模块定位与故障排查

先在复现问题的工作区确认[分支与提交](./branches)，再检查未提交文件。下表按触屏功能列出代码入口和回归用例。表内使用文件名。在产品工作区用 `git ls-files "*文件名"` 定位已跟踪文件。

## 从现象找到代码 {#modules}

| 现象 | 先查源码 | 回归测试 |
| --- | --- | --- |
| 软件版本或日期不一致 | `version.dart`、`settings.dart` | `v1_2_15_touchscreen_flow_test.dart` |
| 版本目录排序、重复确认或状态异常 | `screen_catalog.dart`、`screen_catalog_sheet.dart` | `screen_catalog_test.dart` |
| 工时归零或切机后显示旧值 | `api.dart`、`platform_report_io.dart` | `platform_report_test.dart` |
| 工时单位或界面排版有误 | `theme.dart`、`home.dart`、`settings.dart` | `bambu_features_test.dart` |
| 当前任务剩余时间跳变 | `api.dart` 中的 `RemainingTimeEstimator` | `remaining_time_test.dart` |
| 收件后一直提示待解析 | `transfer_card.dart`、`home.dart` | `audit_20261212_touchscreen_test.dart` |
| 访问码显隐、刷新或配对异常 | `lan_access.dart`、`lan_access_card.dart` | `lan_access_test.dart`、`lan_access_widget_test.dart` |
| 型号和设备名称相互覆盖 | `printer_catalog.dart`、`oem.dart`、`lan_access_card.dart` | `oem_model_test.dart`、`model_screen_identity_test.dart` |
| 告警复查与保护停机提示异常 | `robot_guard.dart`、`shell.dart` | `lyx_monitor_ui_test.dart` |
| 热床图标和点动方向不一致 | `control.dart` | `bed_jog_test.dart` |

::: tip 找不到表中的文件
版本目录和平台工时用例出现在较新的开发线上。型号和热床用例还涉及工作区新增文件。用 `git status --short --untracked-files=all` 检查未跟踪项，再用 `git ls-tree -r --name-only HEAD` 核对当前提交实际包含的文件。
:::

## 累计打印突然归零 {#hours}

先同时记录首页和「设置 → 设备信息」的读数。两处都错时向上查数据来源，只有一处错时先查该页面绑定的字段和格式化逻辑。

1. **核对采集。** 在 `host_io.dart` 检查打印历史是否返回有效秒数。历史尚未取得时，应保留“未知”状态。可用 `platform_report_test.dart` 复现辅助配置读取失败但历史仍可用的场景。
2. **核对身份。** 在 `api.dart` 检查当前工时来源。相同设备断线重连时保留上次有效校正。切换设备后，先显示新设备的本机工时。平台明确回传整数零时，零是有效校正值。
3. **核对用途。** 首页和设备信息读取 `displayPrintHours`，保养周期按 `totalPrintHours` 计算。模拟本机累计 650 小时、平台校正为 12 小时，预期页面显示 12 小时，保养计算仍使用 650 小时。

检查单位边界时，直接给测试传入下列秒数。在 1280 × 800 和 1920 × 1080 两种尺寸检查完整显示。

| 输入秒数 | 59 | 60 | 3599 | 3600 |
| --- | --- | --- | --- | --- |
| 页面读数 | 59 秒 | 1 分钟 | 59 分钟 | 1.0 小时 |

## 文件已收件，首页仍显示待解析 {#transfer}

以同一次传输的任务标识和文件名追踪状态。先看 `api.dart` 的 `TransferStatus` 是否已完成收件，再看 `transfer_card.dart` 的 `TransferMetaResolver` 是否取得可用的切片信息。

在模拟测试中让元数据请求首次返回 503，随后恢复成功。首次应看到「已收件 · 待解析」和「重试解析」。点击重试后，应重新获取元数据，成功后恢复就绪状态。若仍显示旧错误，检查重试结果是否更新到当前任务，以及首页是否收到了状态通知。

用 `widget_test.dart` 检查空闲时首页的大卡，用 `audit_1212_remediation_test.dart` 检查打印中的紧凑卡。进入其他页面后，传输提示应留在首页。

## 设备名称变更后型号跟着变化 {#identity}

先核对[两版的命名差异](./versions#patches)。v1.2.31 可以在厂家页面更改设备名称，v1.2.32 改由客户端绑定时命名。以 v1.2.32 为例，在模拟配置中固定标准型号，修改绑定名称后核对型号标识与设备尺寸。再导入一份只有旧名称的配置，预期型号显示「未设置」。

- 保存后型号标识已经变化，先查 `oem.dart` 的配置读写和 `oem_server_io.dart` 的字段处理。
- 保存结果正确，两页显示不同，核对 `lan_access_card.dart` 中的标签逻辑与 `settings.dart` 的取值。
- 仅管理表单复现时，补跑[型号表单回归](./validation#targeted)，检查取消、重复选择和保存失败后的状态。

## 界面版本与构建版本不一致 {#version}

记录触屏「设置 → 系统 → 软件版本」整行内容，和对应构建的 `version.json`、`version.dart` 一起核对。若构建信息与源码不同，先定位打包使用的提交及构建号。若构建信息一致，检查设置页是否使用统一显示值。

变更版本后，按[版本一致性检查](./validation#version)核对更新日志、测试里的版本预期和标签。
