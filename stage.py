"""Stage camera snapshot. Upstream dimensions are authoritative."""
import json


def resolve_size(width, height, alignment):
    if alignment not in ("1", "8", "16", "32", "64"):
        raise ValueError("Alignment must be 1, 8, 16, 32 or 64. / 对齐倍数须为 1、8、16、32 或 64")
    multiple = int(alignment)
    if any(type(v) is not int or v < 1 for v in (width, height)):
        raise ValueError("Width and height must be positive integers. / Stage 输入宽高必须是正整数。")
    return tuple(max(1, (v + multiple // 2) // multiple) * multiple for v in (width, height))


class Stage:
    CATEGORY = "PoseDirector"
    FUNCTION = "render"
    OUTPUT_NODE = True
    RETURN_TYPES = ("IMAGE", "INT", "INT")
    RETURN_NAMES = ("image", "width", "height")
    DESCRIPTION = "Connect Get Image Size or set width and height. Optional background accepts one RGB image. Run once to initialize or refresh inputs, then edit and apply. / width / height 可接 Get Image Size。可选 background 接单张 RGB 背景图。首次、画幅或背景变化时先运行，再打开视窗并应用。"

    @classmethod
    def INPUT_TYPES(cls):
        return {"required": {
            "width": ("INT", {"default": 1920, "min": 1, "max": 2147483647, "step": 1}),
            "height": ("INT", {"default": 1080, "min": 1, "max": 2147483647, "step": 1}),
            "alignment": (["1", "8", "16", "32", "64"], {"default": "1"}),
            "stage_state": ("STRING", {"default": "", "multiline": False, "dynamicPrompts": False}),
        }, "optional": {"background": ("IMAGE",)}}

    def render(self, width, height, alignment="1", stage_state="", background=None):
        w, h = resolve_size(width, height, alignment)
        try:
            state = json.loads(stage_state) if stage_state else {}
            if not isinstance(state, dict) or (state and state.get("version") != 1):
                raise ValueError()
        except (TypeError, ValueError) as exc:
            raise ValueError("Invalid Stage snapshot. Load your scene in a new Stage node. / Stage 快照不可用，请新建节点后导入场景。") from exc
        digest = filename = None
        if background is not None:
            from .prompt_pin import _encode_input
            if background.ndim != 4 or background.shape[0] != 1 or background.shape[-1] != 3:
                raise ValueError("Stage takes one RGB image. Select one frame first. / Stage 背景请传入一张 RGB 图片，批量输入请先选取一帧。")
            _, _, digest, filename = _encode_input(background)
        ready = ((state.get("width"), state.get("height")) == (w,h)
                 and state.get("backgroundDigest") == digest)
        ui = {"pd_stage": [{"width": w, "height": h, "requested": [width,height],
                            "filename": filename, "digest": digest,
                            "align": int(alignment), "ready": ready}]}
        if not ready:
            from comfy_execution.graph import ExecutionBlocker
            return {"ui": ui, "result": (ExecutionBlocker(None), w, h)}
        from .prompt_pin import _pixels
        return {"ui": ui, "result": (_pixels(state["png"], w, h, "RGB"), w, h)}
