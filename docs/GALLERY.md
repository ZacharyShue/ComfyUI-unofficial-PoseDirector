# Reference studies · 参考图案例

[English home](../README.md) · [中文首页](../README.zh-CN.md)

The left column shows Stage exports. The right column shows selected AI-generated images from separate tools. Each example used one reference. Prompts are quoted in their original language with translations. Results depend on the tool, settings and sampling. This set does not measure success rates.

左侧是 Stage 导出的参考图，右侧是另行使用外部模型生成的 AI 图片。每组只提供一张参考图。这里只展示选出的结果，未统计成功率。

## A lift on ice · 冰上托举

| Stage | AI-generated · OpenAI |
|---|---|
| ![Two figures in a one-arm lift with four narrow props under the feet](gallery/skating-reference.png) | ![Synthetic photograph of a figure-skating lift](gallery/skating-ai.png) |

> 将建模参考图转换为真实的照片

*Turn the 3D reference into a realistic photograph.*

The upper figure reaches for one foot. Four thin wall props stand in for skate blades. The output retained the supporting arm and the raised leg, while the model supplied the costumes, light and ice. Look closely at where the hand holds the ankle.

上方人物向后抓脚，四块薄墙板表示冰刀。成图保留了单手托举和抬腿关系，冰面、服装和光线由模型补充。可以对比抓脚位置的变化。

**Try it / 练习** — Start with [two figures](../examples/Stage-HighFive.stage.json). Raise one figure using Placement. Place a palm under the other figure, then link palm to pelvis under Follow links. Check the position from the side before setting the camera. This exercise uses a separate practice scene.

打开[双人练习场景](../examples/Stage-HighFive.stage.json)，在「身高与站位」抬高一名角色。把下方人物的掌心摆到上方人物身下，再用持续吸附让骨盆跟随掌心。先从侧面检查支撑位置，再设为机位。练习文件与展示场景不同。

## A flying broom · 双人飞行

| Stage | AI-generated · Google Gemini |
|---|---|
| ![One figure on a broom, a second holding a foot](gallery/flight-reference.png) | ![AI-generated fantasy still of two flying characters](gallery/flight-ai.jpeg) |

> 将建模参考图转换为真实的电影剧照

*Turn the 3D reference into a realistic film still.*

Notice the gap between the two bodies and where their hand and foot meet. The model added a landscape and clothing. The hands, shoe and hat brim are useful places to inspect for differences.

注意两人的相对高度和手脚接触位置。成图中的服装和远景来自模型补充。手指、鞋和帽檐的形状仍有差别。

**Try it / 练习** — Group a long cylinder with a cone for a broom. Make a separate group with a flattened cylinder and a tall cone for the hat. Place it on the head, then choose Head as the driver point for that group. Rotate the head to test the link.

用长圆柱与圆锥组成扫把。再用压扁的圆柱和较高的圆锥组成帽子。先把帽子摆到头顶，再将「头部」设为该组的带动点，转头检查绑定效果。

The models are identified by service for attribution. Exact model builds and settings were not independently verified. No image generation is performed by these nodes. [Media notice](../NOTICE.md)

按生成服务标注来源，具体模型构建版本和参数未经独立核验。插件本身不执行生图。
