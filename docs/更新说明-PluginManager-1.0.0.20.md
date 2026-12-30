# 更新说明 — 卫月插件管理器（PluginManager）1.0.0.20

更新日期：2026-12-30

## 窗口尺寸修正（宽度 = X 轴，高度 = Y 轴，彻底分开）

### 问题原因
- 上一版把运行时测得的 ImGui 像素值直接写进 Dalamud 的 `Window.Size / SizeConstraints`，而 Dalamud 会用 `ImGuiHelpers.GlobalScale`（界面缩放）再乘一次：
  - 在界面缩放 200% 时，按内容算出的最小高度（约 460px）被二次放大成约 **920px（≈922px）**——看起来就像「922px 被当成了高度」；
  - 宽度也被同步二次放大，导致最小宽度明显不对。
- 另外宽度此前带有运行时布局差值/滚动条扣除逻辑，结果容易受瞬时状态影响。

### 本次修正
- **最小宽度改为纯 X 轴公式、直接按实际像素计算**：
  `最小宽度 = 4 个收藏夹条目宽度 + 3 个条目间距 + 窗口左右内边距 + 10px 余量`（不预留滚动条宽度，不掺杂任何高度数据）。
  默认字体（汉字宽 16px、内边距 8px）：`4×218 + 3×8 + 16 + 10 = 922px`，与截图完全一致；最小宽度下收藏夹一行正好 4 个条目再多约 10px。
- **最小高度纯 Y 轴、独立按内容计算**：`快捷操作内容底部 Y +（主窗口实际高 − 子窗口实际高）+ 4px`，即内容总高 + 标题栏/内边距/底部统计行预留；内容换行变多时自动撑高，内容减少时在用户未手动拉过的情况下自动回落。
- **关键修复**：以上所有 ImGui 实际像素在写入 `Window.Size / SizeConstraints` 前统一除以 `ImGuiHelpers.GlobalScale`，换算成 Dalamud 窗口单位，不再被二次放大。界面缩放为 100% 时数值不变（宽度仍为 922px）；缩放为 125% / 150% / 200% 时，实际像素宽度仍能一行放下 4 个收藏夹条目，不会过宽或过高。
- 代码结构上宽度与高度完全分离：`RefreshMinWidth()` 只写 `_minWidth`（X），`UpdateQuickTabMinHeight()` 只写 `_minHeight`（Y）。

## 安装

在卫月插件安装器中添加 MuAi 仓库后搜索「卫月插件管理器」更新；或手动下载：

- 安装包：`dist/PluginManager/1.0.0.20/PluginManager.zip`
- 校验和：`dist/PluginManager/1.0.0.20/SHA256SUMS.txt`
- 构建信息：`dist/PluginManager/1.0.0.20/BUILDINFO.json`（含程序集清单版本）

源码仓库：<https://github.com/SuzukazeYuYa/PluginManager>
