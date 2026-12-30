# 更新说明 — 插件管理器（PluginManager）1.0.0.44

更新日期：2026-12-30

## 分割线上下空白统一并收紧

- 首页两条分组交界分割线不再使用 ImGui 默认分隔线（其自带上下内边距导致空白过大、两条线空白高度不一致），改为自绘分割线：
  - 每条分割线只占一个固定 **8px** 高的间隔带，线画在间隔带正中；
  - 上一组末尾元素到分割线、分割线到下一组标题的距离完全相同，两条分割线处空白高度一致且明显更紧凑；
  - 线仍横跨整个内容区宽度，颜色沿用原分割线色。
- 其余布局、条目与窗口高度自动适配保持不变。

## 安装

在卫月插件安装器中添加 MuAi 仓库后搜索「插件管理器」更新；或手动下载：

- 安装包：`dist/PluginManager/1.0.0.44/PluginManager.zip`
- 校验和：`dist/PluginManager/1.0.0.44/SHA256SUMS.txt`
- 构建信息：`dist/PluginManager/1.0.0.44/BUILDINFO.json`（含程序集清单版本）

源码仓库：<https://github.com/SuzukazeYuYa/PluginManager>
