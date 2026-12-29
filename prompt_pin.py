"""PoseDirector 0.3.1 — PNG snapshots keep browser brush masks reproducible in queues."""
import base64
import hashlib
import io
import json
import os
import uuid






def _encode_input(image):
    import numpy as np
    import folder_paths
    from PIL import Image

    if image.ndim != 4 or image.shape[0] != 1 or image.shape[-1] != 3:
        raise ValueError("Use one RGB image. Select a frame with Image From Batch. / Prompt Pin 目前只接收一张 RGB 图片，请先用 Image From Batch 取一帧。")
    h, w = map(int, image.shape[1:3])
    if min(w,h) < 1 or max(w,h) > 8192 or w*h > 24000000:
        raise ValueError("Use up to 24 megapixels, at most 8192 pixels on either side. / 请缩小图片至 2400 万像素以内，长边不超过 8192。")
    rgb = np.clip(np.rint(image[0].detach().cpu().numpy() * 255), 0, 255).astype(np.uint8)
    digest = hashlib.sha256(f"{w}x{h}:".encode() + rgb.tobytes()).hexdigest()
    name = f"pd_{digest}.png"
    path = os.path.join(folder_paths.get_temp_directory(), name)
    if not os.path.isfile(path):
        tmp = path + "." + uuid.uuid4().hex
        try:
            Image.fromarray(rgb).save(tmp, format="PNG", compress_level=2)
            os.replace(tmp, path)
        finally:
            if os.path.exists(tmp):
                os.unlink(tmp)
    return w, h, digest, name


def _pixels(encoded, w, h, mode):
    import numpy as np
    import torch
    from PIL import Image
    if not isinstance(encoded, str) or len(encoded) > 8*w*h + 65536:
        raise ValueError("Invalid annotation size. Apply again. / 标注快照大小异常，请重新应用。")
    raw = base64.b64decode(encoded, validate=True)
    with Image.open(io.BytesIO(raw), formats=("PNG",)) as im:
        if im.size != (w,h):
            raise ValueError("Annotation size changed. Reopen and edit. / 标注图与底图尺寸不一致，请重新编辑。")
        values = np.array(im.convert(mode), dtype=np.float32) / 255.0
    return torch.from_numpy(values[None])


class PromptPin:
    @classmethod
    def INPUT_TYPES(cls):
        return {"required": {"image": ("IMAGE",),
                             "pd_state": ("STRING", {"default": "", "multiline": False, "dynamicPrompts": False})}}

    CATEGORY = "PoseDirector"
    FUNCTION = "apply"
    OUTPUT_NODE = True
    RETURN_TYPES = ("IMAGE", "MASK", "STRING", "STRING", "PD_REGION")
    RETURN_NAMES = ("color_map", "selected_mask", "moss_layout", "prompt", "regions")
    DESCRIPTION = "Connect one image and run. Edit and apply, then run again. The first run and source changes pause downstream nodes. / 连接单张图片并运行，打开编辑器标注，应用后再次运行。首次或底图变化时暂停下游。"

    def apply(self, image, pd_state=""):
        w, h, digest, name = _encode_input(image)
        try:
            state = json.loads(pd_state) if pd_state else {}
            if not isinstance(state, dict):
                raise ValueError()
        except (ValueError, TypeError, RecursionError):
            state = {"invalid": True}

        status = "ready" if state.get("digest") == digest else ("changed" if state else "new")
        ui = {"pd_source": [{"filename": name, "digest": digest, "width": w, "height": h, "status": status}]}
        if state and (state.get("version") != 1 or not isinstance(state.get("data"),dict)):
            ui["pd_source"][0]["status"] = status = "invalid"
        if status != "ready":
            from comfy_execution.graph import ExecutionBlocker
            return {"ui": ui, "result": tuple(ExecutionBlocker(None) for _ in self.RETURN_TYPES)}
        try:
            meta = state["regions"]
            if (meta["width"], meta["height"]) != (w,h) or not isinstance(meta["regions"],list):
                raise ValueError()
            if not all(isinstance(state[k], str) for k in ("prompt","moss")):
                raise ValueError()
            color = _pixels(state["map"], w, h, "RGB")
            mask = _pixels(state["mask"], w, h, "L")
        except (KeyError, ValueError, TypeError, OSError, SyntaxError) as exc:
            raise ValueError("Invalid Prompt Pin snapshot. Import your project and apply again. / Prompt Pin 快照无效，请从工程恢复标注并重新应用。") from exc
        regions = dict(state["regions"], moss=state["moss"], prompt=state["prompt"],
                       selected=state.get("selected"), digest=digest)
        return {"ui": ui, "result": (color, mask, state["moss"], state["prompt"], regions)}
