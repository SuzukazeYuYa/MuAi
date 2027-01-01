# 更新说明 — 插件管理器（PluginManager）1.1.0.7

更新日期：2027-01-01

## 桌面悬浮图标

- 右键菜单新增「图标大小」滑块：28–112 px 实时放大/缩小，松手保存，可「重置为默认大小」回到 56 px；新增配置项 `DesktopIconSize`。
- 右键菜单新增「锁定位置」：勾选后不能拖动悬浮图标（也不会误触发打开主界面），仍可左键点击打开主界面；新增配置项 `DesktopIconLocked`。
- 修正悬浮图标默认落点在屏幕右上角，并修正位置坐标换算；1.1.0.6 遗留的异常左上角位置（`DesktopIconX/Y = 0`）升级后自动回到默认位置。

## 快捷操作页（主页）

- 每个分组标题下方新增一行简短的功能说明（情景模式 / 常驻开启 / 快捷方式 / 其他开启）。
- 「情景模式」标题后的顺序调整按钮改为与标题文字同色（浅蓝），快捷方式保持原粉色。

## 安装

在卫月插件安装器中添加 MuAi 仓库后搜索「插件管理器」更新；或手动下载：

- 安装包：`dist/PluginManager/1.1.0.7/PluginManager.zip`
- 校验和：`dist/PluginManager/1.1.0.7/SHA256SUMS.txt`
- 构建信息：`dist/PluginManager/1.1.0.7/BUILDINFO.json`（含程序集清单版本）

源码仓库：<https://github.com/SuzukazeYuYa/PluginManager>
