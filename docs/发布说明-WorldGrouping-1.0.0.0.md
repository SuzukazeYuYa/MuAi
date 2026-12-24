# 发布说明 · 世界分组（WorldGrouping）1.0.0.0

发布日期：2026-12-24

## 本次变更

- 首个公开发布版本。

## 功能

- 在游戏加载或读取 World 表时，把 23 台服务器的 `DataCenter` / `LogicalDataCenter` 从合并后的 `101` 恢复为莫古力 `102`、猫小胖 `103`、豆豆柴 `104`。
- 同步 WorldHelper 运行时缓存，让游戏自带的「跨界传送」窗口重新按大区分组显示。
- 只改写游戏内存，不改动任何游戏文件；关闭插件时自动还原。

## 安装

库链添加后搜索「世界分组」，或直接从本页下载：

- 安装包：`dist/WorldGrouping/1.0.0.0/WorldGrouping.zip`
- 校验和：`dist/WorldGrouping/1.0.0.0/SHA256SUMS.txt`