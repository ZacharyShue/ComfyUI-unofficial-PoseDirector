"""Run manually with ComfyUI Python. No server, models or network needed."""
import base64
import importlib.util
import io
import json
from pathlib import Path
import sys
import tempfile
import types
import unittest
from unittest.mock import patch

import torch
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]


def load():
    spec = importlib.util.spec_from_file_location("pd_under_test", ROOT/"__init__.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def png(color):
    stream = io.BytesIO()
    Image.new("RGB", (6,4), color).save(stream, format="PNG")
    return base64.b64encode(stream.getvalue()).decode()


class TestPin(unittest.TestCase):
    def test_isolation(self):
        import importlib
        original = importlib.import_module
        def broken(name, package=None):
            if name == ".prompt_pin":
                raise ImportError("deliberate")
            return original(name, package)
        with patch.object(importlib, "import_module", broken), self.assertLogs(level="ERROR"):
            self.assertEqual(list(load().NODE_CLASS_MAPPINGS), ["PDStage", "PDRegionExport"])

    def test_stage(self):
        node = load().NODE_CLASS_MAPPINGS["PDStage"]()
        with patch.dict(sys.modules, {"comfy_execution.graph": types.SimpleNamespace(ExecutionBlocker=lambda reason: None)}):
            for step,w,h in [("1",1333,777),("8",1336,776),("16",1328,784),("32",1344,768),("64",1344,768)]:
                self.assertEqual(node.render(1333,777,step)["result"], (None,w,h))
            saved = json.dumps(dict(version=1, width=6, height=4, png=png((120,15,2))))
            self.assertEqual(tuple(node.render(6,4,"1",saved)["result"][0].shape),(1,4,6,3))
            self.assertEqual(node.render(4,6,"1",saved)["result"],(None,4,6))
            with self.assertRaises(ValueError):
                node.render(0,1,"1")
            with self.assertRaises(ValueError):
                node.render(8,9,"9")

    def test_stage_background(self):
        stage = load().NODE_CLASS_MAPPINGS["PDStage"]()
        self.assertEqual(stage.INPUT_TYPES()["optional"]["background"], ("IMAGE",))
        image = torch.zeros(1, 3, 5, 3)
        with tempfile.TemporaryDirectory() as temp, patch.dict(sys.modules, {
            "folder_paths": types.SimpleNamespace(get_temp_directory=lambda: temp),
            "comfy_execution.graph": types.SimpleNamespace(ExecutionBlocker=lambda reason: None),
        }):
            first = stage.render(6, 4, background=image)
            source = first["ui"]["pd_stage"][0]
            self.assertFalse(source["ready"])
            self.assertTrue((Path(temp)/source["filename"]).is_file())
            saved = json.dumps(dict(version=1, width=6, height=4, png=png((10,20,30)),
                                    backgroundDigest=source["digest"]))
            self.assertTrue(stage.render(6,4,"1",saved,image)["ui"]["pd_stage"][0]["ready"])
            for new in (None, image+1):
                self.assertEqual(stage.render(6,4,"1",saved,new)["result"], (None,6,4))
            with self.assertRaises(ValueError):
                stage.render(6,4,background=image.expand(2,3,5,3))

    def test_queue(self):
        classes = load().NODE_CLASS_MAPPINGS
        node = classes["PDPromptPin"]()
        export = classes["PDRegionExport"]()
        image = torch.zeros(1,4,6,3)
        with tempfile.TemporaryDirectory() as temp, patch.dict(sys.modules, {
            "folder_paths": types.SimpleNamespace(get_temp_directory=lambda: temp),
            "comfy_execution.graph": types.SimpleNamespace(ExecutionBlocker=lambda reason: None),
        }):
            first = node.apply(image)
            src = first["ui"]["pd_source"][0]
            self.assertEqual(first["result"], (None,)*5)
            self.assertTrue((Path(temp)/src["filename"]).is_file())
            state = dict(version=1, data={}, digest=src["digest"], selected=3,
                         regions=dict(width=6,height=4,regions=[]), moss="{}", prompt="金色",
                         map=png((200,0,1)), mask=png((128,128,128)))
            saved = json.dumps(state)
            for _ in range(2):
                color, mask, moss, prompt, regions = node.apply(image, saved)["result"]
                self.assertEqual(tuple(color.shape), (1,4,6,3))
                self.assertEqual(tuple(mask.shape), (1,4,6))
                self.assertAlmostEqual(color[0,0,0,0].item(), 200/255)
                self.assertAlmostEqual(mask.mean().item(), 128/255)
                self.assertEqual(export.export(regions, "MOSS Layout"), (moss,))
                self.assertEqual(export.export(regions, "Natural language"), (prompt,))
                self.assertEqual(json.loads(export.export(regions, "Region JSON")[0])["selected"], 3)
            self.assertEqual(node.apply(image+1, saved)["ui"]["pd_source"][0]["status"], "changed")
            for broken in ("{", "[]", '{"version":999}'):
                self.assertEqual(node.apply(image, broken)["ui"]["pd_source"][0]["status"], "invalid")
            for invalid in (dict(mask="!"), dict(regions={}), dict(map="")):
                with self.assertRaises(ValueError):
                    node.apply(image, json.dumps(state|invalid))
            with self.assertRaises(ValueError):
                node.apply(image.expand(2,4,6,3))


if __name__ == "__main__":
    unittest.main()
