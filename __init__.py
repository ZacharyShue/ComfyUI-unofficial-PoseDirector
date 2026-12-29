"""ComfyUI-unofficial PoseDirector · lightweight registration only. No automatic dependency management."""
import logging
from importlib import import_module

WEB_DIRECTORY = "./web"
__version__ = "0.5.5a"
NODE_CLASS_MAPPINGS = {}
NODE_DISPLAY_NAME_MAPPINGS = {}

for module, name, node_id, title in (
    ("prompt_pin", "PromptPin", "PDPromptPin", "PD Prompt Pin · 空间标注"),
    ("stage", "Stage", "PDStage", "PD Stage · 三维视窗"),
    ("region_export", "RegionExport", "PDRegionExport", "PD Region Export · 区域导出"),
):
    try:
        cls = getattr(import_module("." + module, __name__), name)
    except Exception:
        logging.exception("PoseDirector: failed to register %s", node_id)
        continue
    NODE_CLASS_MAPPINGS[node_id] = cls
    NODE_DISPLAY_NAME_MAPPINGS[node_id] = title
