# 更新说明 — 插件管理器（PluginManager）1.0.0.42

更新日期：2026-12-30

## 分割线改为位于两元素之间垂直居中

- 首页两条分组交界分割线改为上下等距布局：分割线上方与下方各留 16px 垂直间距，使其垂直居中于上一组末尾元素与下一组标题之间，不再紧贴上一组或下一组。
- 由上到下布局为：上一组内容 → 16px → 分割线 → 16px → 下一组标题（情景模式 ↔ 常驻开启、常驻开启 ↔ 快捷方式同样处理）。
- 其余内容（标题、条目、居中的关闭按钮、当前模式插件列表等）与窗口高度自动适配保持不变。

## 安装

在卫月插件安装器中添加 MuAi 仓库后搜索「插件管理器」更新；或手动下载：

- 安装包：`dist/PluginManager/1.0.0.42/PluginManager.zip`
- 校验和：`dist/PluginManager/1.0.0.42/SHA256SUMS.txt`
- 构建信息：`dist/PluginManager/1.0.0.42/BUILDINFO.json`（含程序集清单版本）

源码仓库：<https://github.com/SuzukazeYuYa/PluginManager>
