# 更新说明 — 卫月插件管理器（PluginManager）1.0.0.1

更新日期：2026-12-30

## 问题修复

- 修复常驻集合 / 情景模式列表中集合名称显示不全（只剩首字加省略号）的问题：名称列宽度计算时把屏幕坐标与列表内坐标混用，导致可用宽度被严重低估。
- 集合列表宽度改为按最长集合名称自适应（名称、插件数、操作按钮三栏均完整显示）；名称、数量与按钮列不再被压缩，只有极长名称在窄窗口下才会省略并可用悬停提示看全文。

## 安装

在卫月插件安装器中添加 MuAi 仓库后搜索「卫月插件管理器」更新；或手动下载：

- 安装包：`dist/PluginManager/1.0.0.1/PluginManager.zip`
- 校验和：`dist/PluginManager/1.0.0.1/SHA256SUMS.txt`
- 构建信息：`dist/PluginManager/1.0.0.1/BUILDINFO.json`（含程序集清单版本）

源码仓库：<https://github.com/SuzukazeYuYa/PluginManager>
