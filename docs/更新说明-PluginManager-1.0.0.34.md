# 更新说明 — 插件管理器（PluginManager）1.0.0.34

更新日期：2026-12-30

## 更换 MuAi 统一风格图标

- 插件图标更换为与角色配置同步、自动交易、世界分组一致的 MuAi 统一风格：深蓝到深紫的对角渐变底、紫色细描边、青色霓虹发光圆环，圆环中心为一块金色发光的横向胶囊开关（右侧亮白滑块），对应插件管理器「开关插件」的核心功能。
- 新图标已同步写入插件内 `images/icon.png`、源码仓库 `docs/icon.png` 与本仓库 `assets/PluginManager/icon.png`；四枚图标统一由 `scripts/icons-source-sheet.png` 四联母版经 `scripts/build-icons.py` 裁切生成。

## 安装

在卫月插件安装器中添加 MuAi 仓库后搜索「插件管理器」更新；或手动下载：

- 安装包：`dist/PluginManager/1.0.0.34/PluginManager.zip`
- 校验和：`dist/PluginManager/1.0.0.34/SHA256SUMS.txt`
- 构建信息：`dist/PluginManager/1.0.0.34/BUILDINFO.json`（含程序集清单版本）

源码仓库：<https://github.com/SuzukazeYuYa/PluginManager>