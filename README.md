# ComfyUI-unofficial PoseDirector

**[Open Stage in your browser ↗](https://zacharyshue.github.io/ComfyUI-unofficial-PoseDirector/?lang=en)** · [简体中文](README.zh-CN.md) · [Getting started](docs/GUIDE.md) · [Examples](examples) · [Changes](CHANGELOG.md)

PoseDirector offers a lightweight, visual way to pose people and frame reference images for image generation in ComfyUI.

**0.5.5a · Public preview** — An independent community project, unaffiliated with the ComfyUI team. PoseDirector exports references, masks and text. You choose the image model. Optional third-party AI assistance for more complex tasks is planned.

| 3D reference exported by Stage | AI-generated example · Gemini |
|:--:|:--:|
| ![Two posed figures, a broom and a hat](docs/gallery/flight-reference.png) | ![Generated film still of two characters on a flying broom](docs/gallery/flight-ai.jpeg) |

The broom is a cylinder and a cone. The hat uses the same shapes at different proportions. The tester asked for a realistic film still without naming either object. This selected result illustrates one interpretation. Clothing, setting and character appearance came from the external model. [See the original prompt and a second example](docs/GALLERY.md).

## Try a pose

[Launch the 3D editor](https://zacharyshue.github.io/ComfyUI-unofficial-PoseDirector/?lang=en) in a desktop browser with WebGL 2. No installation or ComfyUI server is needed. You can also download this repository and open [web/stage.html](web/stage.html) offline. The standalone editor processes imported images locally. Save a scene JSON before refreshing or closing the tab.

1. Choose **Open scene** and load [Stage-FollowBar.stage.json](examples/Stage-FollowBar.stage.json).
2. In **Props**, select the bar. Change **Gap Y** from 1.09 to 1.13 m. Both hands should follow the bar.
3. Orbit in **Free view**, choose **Set camera**, then check **Camera preview**. Export a PNG for your image model and save a scene JSON for further editing.

English is the default. Use **中文** in the editor header to switch languages. Save or apply edits first, as this reopens the editor.

## Install in ComfyUI

From your active ComfyUI installation, open a terminal in `custom_nodes` and run the following command.

```sh
git clone https://github.com/ZacharyShue/ComfyUI-unofficial-PoseDirector.git
```

Alternatively, unpack the ZIP into one folder under `custom_nodes`. The plugin folder should contain `__init__.py` directly. Move earlier copies, including `ComfyUI-PoseDirector`, outside `custom_nodes`. Restart ComfyUI and refresh the browser. No additional pip packages, model downloads or API keys are required for the core tools.

| Node | Start here |
|---|---|
| **PD Stage** | Connect the image output to Preview Image. Run once, open Stage, pose a figure, apply and run again. Width and height can come from Get Image Size. |
| **PD Prompt Pin** | Connect one RGB image. Run once, add points or paint regions with local descriptions, apply and run again. |
| **PD Region Export** | Connect the regions output from Prompt Pin. Choose plain text, Region JSON or MOSS Layout. Model support varies. |

[Workflows, shortcuts and troubleshooting](docs/GUIDE.md) · [Reporting issues](CONTRIBUTING.md)

## Updates and limits

Back up scenes, annotation projects and workflows outside the plugin folder. For a Git installation, run `git pull --ff-only` inside the plugin folder. For a ZIP installation replace the old folder. Restart ComfyUI and reload the page.

- Overlap checks are estimates. Follow links have reach and movement limits. The editor does not simulate full-body physics.
- The node uses snapshots. After changing the source or dimensions, run again, reopen and apply. Large images may exhaust browser memory.
- Node mode sends data to your ComfyUI host. Projects can contain original photographs. Inspect saved files and image metadata before sharing. Online gesture import contacts jsDelivr only when requested. There is no AI analysis service in this build.

## License

Original plugin code is licensed under [GPL-3.0-only](LICENSE). Separate terms apply to bundled libraries and demonstration images. See [third-party notices](NOTICE.md).
