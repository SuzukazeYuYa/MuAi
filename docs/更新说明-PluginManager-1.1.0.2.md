# 更新说明 — 插件管理器（PluginManager）1.1.0.2

更新日期：2026-12-31

## 插件图标加载适配新版卫月接口

- 图标加载优先使用新版 `PluginImageSource` 重载并显式传入插件安装目录，所有带本地 `images/icon.png` 的已安装插件都能直接显示本地图标，不再仅限开发插件；没有本地图标时仍按清单 `IconUrl` 下载。
- 保留旧 `TryGetIcon(LocalPlugin, IPluginManifest, ...)` 重载作为兼容回退，旧版卫月运行时仍可正常显示图标。

## 安装

在卫月插件安装器中添加 MuAi 仓库后搜索「插件管理器」更新；或手动下载：

- 安装包：`dist/PluginManager/1.1.0.2/PluginManager.zip`
- 校验和：`dist/PluginManager/1.1.0.2/SHA256SUMS.txt`
- 构建信息：`dist/PluginManager/1.1.0.2/BUILDINFO.json`（含程序集清单版本）

源码仓库：<https://github.com/SuzukazeYuYa/PluginManager>