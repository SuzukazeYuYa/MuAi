# MuAi 卫月插件库

一个库链就能装齐下面全部插件，不需要为每个插件分别添加仓库地址。

## 添加方式

卫月（Dalamud）→ 设置 → 实验性功能 → 自定义插件仓库，粘贴：

```
https://raw.githubusercontent.com/SuzukazeYuYa/MuAiPlugins/main/pluginmaster.json
```

保存后在「插件安装器」里搜索插件名即可。

## 库内插件

| 插件 | InternalName | 版本 | 用途 | 源码仓库 |
| --- | --- | --- | --- | --- |
| 角色配置同步 | `DataAysnc` | 1.9.0.0 | 逐项勾选同步 HUD 布局、键位、操作设置，支持手动 / 实时监听 / 登出三种触发 | [DataAysnc](https://github.com/SuzukazeYuYa/DataAysnc) |
| 自动交易 | `AutoTrade` | 1.0.0.0 | 按背包物品与金币清单对目标玩家自动交付，并自动接受他人交易 | [AutoTrade](https://github.com/SuzukazeYuYa/AutoTrade) |
| 世界分组 | `WorldGrouping` | 1.0.0.0 | 恢复国服「跨界传送」的四大区分组（莫古力 / 猫小胖 / 豆豆柴） | [WorldGrouping](https://github.com/SuzukazeYuYa/WorldGrouping) |

全部插件适用于国服卫月 API 15。

## 仓库结构

```
pluginmaster.json              插件清单（客户端读这个）
assets/<插件>/icon.png          插件列表图标
dist/<插件>/<版本>/<插件>.zip    安装包，固定版本归档，历史版本不删
dist/<插件>/<版本>/SHA256SUMS.txt  包与 dll 的校验和
dist/<插件>/<版本>/BUILDINFO.json  构建时间与源码提交
docs/发布说明-<插件>-<版本>.md    每次发布的变更说明
scripts/package-release.ps1     本地打包脚本
```

## 本地出包

三个插件工程分别位于 `D:\Projects\Dalamud\<插件目录>`，先改版本号再打包：

```powershell
# 用现有 Release 产物打包
pwsh -File scripts\package-release.ps1

# 先编译再打包
pwsh -File scripts\package-release.ps1 -Build
```

脚本会核对清单 `AssemblyVersion` 与实际 dll 版本，不一致直接报错中止，避免发出客户端永远提示更新的包。

## 说明

- 库链里 `IconUrl` 与下载链接都指向本仓库的固定提交号，避免 raw 的 CDN 缓存导致图标或包更新滞后。
- 新版本发布 = 新增 `dist/<插件>/<新版本>/` 目录 + 更新 `pluginmaster.json` 对应条目，旧版本目录保留。