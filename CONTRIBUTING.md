# Contributing · 参与测试

Reports in English or Chinese are welcome. Start with a small example. Include the plugin version, ComfyUI and frontend versions, OS, browser, editor language and the first error message. Tell us what you clicked and what happened. A screenshot of the controls is often more useful than the final PNG.

For a failed person-to-person snap, use **Save failed snap JSON** only after inspecting the contents. A scene can embed photos and an annotation project can embed the full source image. Replace private inputs with simple geometry. Keep tokens, server addresses, private paths and user data out of issues. Do not submit someone else’s photo.

Before proposing a change, describe the use case. Keep existing node IDs and serialization stable where possible. Test both languages, save and reopen a scene, and compare the exported shot. Run `python tests/test_nodes.py` with the ComfyUI interpreter. Document any new dependency and its purpose. Contributions must be compatible with [GPL-3.0-only](LICENSE).

欢迎用中文或英文反馈。请写明插件、ComfyUI 和前端版本，以及系统、浏览器、界面语言、复现步骤和第一条报错。尽量提供带操作面板的截图。

人物吸附失败后可用「导出最近失败现场 JSON」。场景可能包含照片，标注工程也可能包含原图。请先检查内容，尽量替换为简单几何体。不要提交令牌、服务器地址、私人路径、他人照片或个人数据。

建议改动前先说明场景，尽量保留节点 ID 和数据格式。提交前检查两种语言、场景重载和导出图。可在 ComfyUI 解释器中运行 `python tests/test_nodes.py`。请说明新增依赖与用途，贡献需兼容 GPL-3.0-only。
