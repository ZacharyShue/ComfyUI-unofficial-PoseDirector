# ComfyUI-unofficial PoseDirector

**[在线体验三维编辑器 ↗](https://zacharyshue.github.io/ComfyUI-unofficial-PoseDirector/?lang=zh)** · [English](README.md) · [上手教程](docs/GUIDE.zh-CN.md) · [示例文件](examples) · [版本记录](CHANGELOG.md)

PoseDirector 希望为不容易用文字描述人物动作的创作者，提供一种轻量、直观的摆姿和构图方式。

**0.5.5a 公开预览版**。这是社区独立开发的项目，与 ComfyUI 官方团队没有隶属关系。插件可输出参考图、遮罩和提示词，生图模型由你选择。后续计划通过可选的第三方 AI 接口辅助复杂操作。

| Stage 导出的灰模参考图 | 外部 AI 生成示例 · Gemini |
|:--:|:--:|
| ![两个人物、扫把和帽子的灰模](docs/gallery/flight-reference.png) | ![AI 生成的双人飞行电影剧照](docs/gallery/flight-ai.jpeg) |

扫把和帽子都由圆柱与圆锥组成，区别在于比例和摆放方式。测试时只要求把参考图转换成真实的电影剧照，提示词没有指定扫把或帽子。右图是一次选出的结果，服装、环境和人物外观由外部模型补充。[查看原提示词及花滑案例](docs/GALLERY.md)

## 先试一个动作

用支持 WebGL 2 的桌面浏览器[直接打开中文版 Stage](https://zacharyshue.github.io/ComfyUI-unofficial-PoseDirector/?lang=zh)，无需安装或启动 ComfyUI。也可以下载仓库后打开本地 [web/stage.html](web/stage.html) 离线使用。独立编辑器在浏览器本地处理导入的图片。刷新、切换语言或关闭页面前，请先保存场景 JSON。

1. 点击「打开场景」，选择 [Stage-FollowBar.stage.json](examples/Stage-FollowBar.stage.json)。
2. 在「道具」中选择横杆，把「离地 Y」从 1.09 米改成 1.13 米，观察两只手是否一起抬高。
3. 在「自由视角」环绕观察，点击「设为机位」，核对右上角预览。导出 PNG 用于生图，另存场景 JSON 方便下次编辑。

## 安装到 ComfyUI

在你实际启动的 ComfyUI 的 `custom_nodes` 目录打开终端，执行以下命令。

```sh
git clone https://github.com/ZacharyShue/ComfyUI-unofficial-PoseDirector.git
```

也可下载 ZIP，把插件文件夹解压到 `custom_nodes` 下。打开插件文件夹应能直接看到 `__init__.py`。如果安装过旧版，请将旧目录（包括 `ComfyUI-PoseDirector`）移到 `custom_nodes` 之外。重启 ComfyUI 并刷新浏览器。基础功能沿用 ComfyUI 环境，无需额外安装 Python 包、下载模型或填写 API 密钥。

| 节点 | 第一次使用 |
|---|---|
| **PD Stage · 三维视窗** | 图像输出接预览节点。运行一次，再打开视窗摆姿，应用后重新运行。宽高可以接 Get Image Size。 |
| **PD Prompt Pin · 空间标注** | 接入一张 RGB 图片。运行后点选或涂画区域，填写局部描述，应用后重新运行。 |
| **PD Region Export · 区域导出** | 接入 Prompt Pin 的 regions 输出，选择自然语言、Region JSON 或 MOSS Layout。具体格式能否使用取决于下游模型。 |

[工作流、快捷键和排错](docs/GUIDE.zh-CN.md) · [反馈问题](CONTRIBUTING.md)

## 更新及限制

先在插件目录外备份场景、标注工程和工作流。Git 安装用户可在插件目录执行 `git pull --ff-only`。ZIP 安装用户请替换旧目录。更新后重启 ComfyUI 并刷新页面。

- 穿模提示是近似估算，持续吸附受肢体长度和场景范围限制，目前没有全身物理模拟。
- 节点保存编辑快照。更换底图或尺寸后，请先运行，再重新打开编辑器并应用。大分辨率图片可能占用较多浏览器内存。
- 节点模式会向你的 ComfyUI 主机传输数据。工程可能保留原始照片，请在分享前检查文件和图片元数据。手势库的「在线导入」会按需访问 jsDelivr。当前版本没有外部 AI 分析服务。

## 许可证

项目原创插件代码使用 [GPL-3.0-only](LICENSE)。内嵌组件和演示图片的适用范围见[第三方说明](NOTICE.md)。
