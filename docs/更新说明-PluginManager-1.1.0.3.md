# 更新说明 — 插件管理器（PluginManager）1.1.0.3

更新日期：2026-12-31

## 图标加载回退与占位统一

- 图标加载按卫月原生 `TryGetIcon` 的原始流程优先获取；原生未取到图标时，改用本地 `images/icon.png` 独立缓存键兜底。
- 本地图标也不存在时统一显示问号占位，不再出现不同来源的空缺或错乱。

## 安装

在卫月插件安装器中添加 MuAi 仓库后搜索「插件管理器」更新；或手动下载：

- 安装包：`dist/PluginManager/1.1.0.3/PluginManager.zip`
- 校验和：`dist/PluginManager/1.1.0.3/SHA256SUMS.txt`
- 构建信息：`dist/PluginManager/1.1.0.3/BUILDINFO.json`（含程序集清单版本）

源码仓库：<https://github.com/SuzukazeYuYa/PluginManager>