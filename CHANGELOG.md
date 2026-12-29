# Changes · 发布说明

## 0.5.5a · Public preview candidate / 公开预览候选版

English and Simplified Chinese editors, bilingual setup guides and feedback templates. The package name changes to ComfyUI-unofficial PoseDirector. Node IDs remain `PDStage`, `PDPromptPin` and `PDRegionExport`. Move the earlier plugin folder outside custom_nodes before installing. No new Python packages. The editor snapshot format is unchanged.

Stage corrects the ground clearance calculation for aerial limb snaps. Groups can be copied independently or attached to a matching joint on another person. Follow links are stored in scene schema 9. Make a backup before downgrading.

编辑器提供中英文切换。新增双语指南和反馈模板。更新时把旧插件目录移出 custom_nodes，节点 ID 和快照格式保持不变，无新增 Python 依赖。修复悬空吸附，增加整组复制与同部位绑定。含持续吸附的场景使用第 9 版数据格式，降级前请先备份。

## Earlier milestones · 历史里程碑

| Version | Main change | 主要变化 |
|---|---|---|
| 0.5.5 | Follow links and coordinated two-hand reach | 持续吸附及双手联动 |
| 0.5.4 | Optional overlap estimates | 可选穿模检查 |
| 0.5.3–0.5.3a | Group transforms and figure handle fixes | 道具编组与人物操作柄修复 |
| 0.5.0–0.5.2 | Backgrounds, photo walls, props and grip anchors | 背景、照片墙、道具和握点 |
| 0.4.x | Camera, multi-person posing, gestures and contacts | 机位、多人摆姿、手势、接触吸附 |
| 0.3.x | Prompt Pin and Region Export | 空间标注与区域导出 |

[中文历史开发记录](docs/ARCHIVE.zh-CN.md) · Older notes describe earlier builds.
