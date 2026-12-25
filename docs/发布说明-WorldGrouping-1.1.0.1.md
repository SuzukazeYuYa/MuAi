# 发布说明 · 世界分组（WorldGrouping）1.1.0.1

发布日期：2026-12-26

## 本次变更

- 修复安装后报「依赖不全」：1.1.0.0 的安装包里只有插件本体，缺少 AddonToolkit、OmenTools、FFXIVClientStructs.Expansion 等运行时程序集，装好后插件无法加载。
- 1.1.0.1 的包内补齐运行必需依赖，共 11 个文件、约 2.1 MB：
  AddonToolkit、OmenTools、FFXIVClientStructs.Expansion、GuerrillaNtp、Jeffijoe.MessageFormat、Markdig、Microsoft.Extensions.DependencyInjection、TinyPinyin，加上插件本体、清单与图标。
- 功能与 1.1.0.0 完全一致。

## 1.1.0.0 带来的功能

- 角色选择界面新增四大区分组覆盖层：按陆行鸟 / 莫古力 / 猫小胖 / 豆豆柴 分页显示服务器，一页一区。
- 覆盖层头部改为大区下拉切换，还原原生节标题样式，分页与分组两种模式统一列宽与行间距。
- 支持隐藏当前无人的世界。
- 修复反复切换插件开关后服务器列表丢失的问题：弹层按钮缓存随旧下拉释放，重建时重新反射并加空值守卫。

## 升级说明

在插件安装器里点更新即可，配置项保留。如果之前装过 1.1.0.0 且报依赖错误，卸载后重装 1.1.0.1。

## 安装

库链添加后搜索「世界分组」，或直接从本页下载：

- 安装包：`dist/WorldGrouping/1.1.0.1/WorldGrouping.zip`
- 校验和：`dist/WorldGrouping/1.1.0.1/SHA256SUMS.txt`
- 构建信息：`dist/WorldGrouping/1.1.0.1/BUILDINFO.json`（含完整依赖清单）