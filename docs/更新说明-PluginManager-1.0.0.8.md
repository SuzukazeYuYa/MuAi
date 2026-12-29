# 更新说明 — 卫月插件管理器（PluginManager）1.0.0.8

更新日期：2026-12-30

## 收藏夹固定宽度与英文名缩写

- 收藏夹条目改为**固定宽度**：名称栏固定为 **8 个汉字宽**（按当前字体实际像素计算，字体缩放时同步变化），所有条目等宽、排列整齐。
- 名称放不下时：
  - **英文名改用首字母缩写**：驼峰取大写字母（`AutoRetainer` → `AR`、`SomethingLongName` → `SLN`）；按空格 / 下划线 / 连字符等分词取各词首字母（`auto_retainer_plus` → `ARP`、`vnavmesh-helper` → `VH`）；全小写单词退回词首大写（`vnavmesh` → `V`）；缩写仍放不下才省略。
  - **中文等非英文名**直接以省略号截断。
- 名称被缩写或截断时，悬停条目名称区域显示完整插件名（管理模式下悬停条目同时显示全名与拖动提示）。

## 安装

在卫月插件安装器中添加 MuAi 仓库后搜索「卫月插件管理器」更新；或手动下载：

- 安装包：`dist/PluginManager/1.0.0.8/PluginManager.zip`
- 校验和：`dist/PluginManager/1.0.0.8/SHA256SUMS.txt`
- 构建信息：`dist/PluginManager/1.0.0.8/BUILDINFO.json`（含程序集清单版本）

源码仓库：<https://github.com/SuzukazeYuYa/PluginManager>
