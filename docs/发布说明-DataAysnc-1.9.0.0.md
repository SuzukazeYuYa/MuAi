# 发布说明 · 角色配置同步（DataAysnc）1.9.0.0

发布日期：2026-12-24

## 本次变更

- 首次在 MuAi 插件库发布，此前只在本机开发环境使用。
- 工程版本号与清单 `AssemblyVersion` 统一为 `1.9.0.0`：原来 csproj 是 `1.0.0.0`、清单是 `1.9.0.0`，客户端会一直把插件判为「有新版本」，现在两边一致。

## 功能

- 逐项勾选要同步的配置：HUD 布局、键位、操作设置等，不想要的项直接不勾。
- 三种触发方式：手动同步、实时监听、登出时同步。
- 套装、物品栏等角色私有数据默认排除，不会写到别的角色上。
- 配置存放于 `%APPDATA%\XIVLauncherCN\pluginConfigs\DataAysnc.json`，运行时数据在存档根目录下的 `_FfxivDataSync`。

## 安装

库链添加后搜索「角色配置同步」，或直接从本页下载：

- 安装包：`dist/DataAysnc/1.9.0.0/DataAysnc.zip`
- 校验和：`dist/DataAysnc/1.9.0.0/SHA256SUMS.txt`