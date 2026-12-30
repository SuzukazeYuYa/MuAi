# 更新说明 — 卫月插件管理器（PluginManager）1.0.0.21

更新日期：2026-12-30

## 界面微调

- **情景模式按钮统一宽度加宽 1px**：`ScenarioButtonWidth()` 由 `CalcTextSize(6 个汉字) + 28px` 改为 `+ 29px`。
- 所有情景模式按钮保持完全等宽（随界面字体缩放同步变化），其余布局（左对齐自动换行、文字居中、带边框圆角长方形、当前项绿色高亮）不变。
- 窗口最小宽度仍按 4 个收藏夹条目计算（不随情景按钮宽度变化），最小高度仍按快捷操作内容动态计算。

## 安装

在卫月插件安装器中添加 MuAi 仓库后搜索「卫月插件管理器」更新；或手动下载：

- 安装包：`dist/PluginManager/1.0.0.21/PluginManager.zip`
- 校验和：`dist/PluginManager/1.0.0.21/SHA256SUMS.txt`
- 构建信息：`dist/PluginManager/1.0.0.21/BUILDINFO.json`（含程序集清单版本）

源码仓库：<https://github.com/SuzukazeYuYa/PluginManager>
