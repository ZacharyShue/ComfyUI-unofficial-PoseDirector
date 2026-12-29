# From a pose to a reference image

[Home](../README.md) · [中文](GUIDE.zh-CN.md) · [Image examples](GALLERY.md)

## Pick the right file

| File | Open it in | What it does |
|---|---|---|
| [Stage-GetImageSize.json](../examples/Stage-GetImageSize.json) | ComfyUI canvas | Uses an image to set width and height |
| [Stage-Background.json](../examples/Stage-Background.json) | ComfyUI canvas | Supplies a background to Stage |
| [PromptPin.json](../examples/PromptPin.json) | ComfyUI canvas | Demonstrates masks, color maps and region text |
| `*.stage.json` | Stage → Open scene | Editable camera, people, links and props |
| `*.pd.json` | Prompt Pin → Import | Annotation project with the source image. When importing in a node, check alignment against the current input. |

**First run.** Drag a workflow into ComfyUI. For Load Image, choose your own photo or upload [PD-sample.png](../examples/PD-sample.png). Run once. An editor node may pause downstream output while waiting for input. Open the editor from the node, edit, click **Apply to node**, then run again. Save the ComfyUI workflow and keep an editable project separately.

## Pose and frame

![Stage with a figure, joint tools, camera preview and settings](stage-en.png)

1. In **People**, click empty space to leave a text field. Press **I** and drag a large hand or foot marker. While holding it, scroll for depth. Drag a small marker sideways to steer an elbow or knee.
2. Select a joint, press **E**, and drag a colored ring. The figure’s left and right are anatomical. Select **Placement** to enter height in centimeters and position in meters.
3. Orbit with the left button, pan with the right and zoom with the wheel. Hold **Alt** to orbit over controls. **Free view** leaves the shot alone. **Set camera** copies this view to the shot. **Camera** changes the shot directly.
4. Inspect the preview. At the same position compare 35 and 85 mm, then move the camera to match subject size. Watch how the background changes. The focal length controls framing, while the camera position determines perspective.
5. Set the dimensions. A connected node controls them. Optional alignment rounds each side to a multiple of 8, 16, 32 or 64. **Export camera PNG** saves the shot without handles. **Save scene** keeps editable data.

| Key | People | Props |
|---|---|---|
| Q | Hide handles | Free drag |
| W / E / R | Move / rotate joint / turn | Move / rotate / turn |
| S | — | Resize |
| L | Lock viewport selection | Lock viewport selection |
| H | Toggle HUD | Toggle HUD |
| Esc | Cancel current drag | Cancel current drag |
| Ctrl+Z / Ctrl+Y | Undo / redo pose | Undo / redo set edits and links |

### Try hands and contacts

Open [Stage-Rabbit](../examples/Stage-Rabbit.stage.json). Under **Fingers** choose the hand, enable fingers and start with a preset. For individual angles use the two- or three-point controls. Drag to the right to bend. Relink fixed joints to use the whole-finger slider again. Gesture favorites live in browser storage. Export them for backup. **Fetch gesture** requests a selected Handy Work file from jsDelivr. Local JSON and .handpose imports are available.

Try [Stage-HighFive](../examples/Stage-HighFive.stage.json). Select a moving point and target under **Contact snap**. Strict reach keeps the end angle. Flexible wrist permits a turn. Both arms can move two hands. Whole-person mode moves the figure along enabled axes. Check the remaining gap. Airborne poses keep the torso height when the lowest limb changes. A snap that would cross the floor or exceed reach is rejected. Custom anchors follow joints. A one-time snap leaves the next edit free.

## Props, links and overlap checks

- Add primitives under **Props**. Shift-drag changes height. Under **Group props**, choose members and create a group. Select the pivot before rotating or scaling. **Edit one part** edits a member. **Copy group** creates an independent copy. If a group follows a standard joint, you can copy it onto another visible person. Check the fit.
- For a held object, first snap it into place. Expand **Follow links**, choose the driver, point and follower, then **Link at current offset**. Props can rotate with a joint. A lifted person can follow the other person's heading. Unlink to change offsets. Cycles are rejected.
- To move both hands with a bar, use **Props → Snap to prop → Two hands**, choose two targets, **Snap once**, then **Keep following prop**. Try [Stage-FollowBar](../examples/Stage-FollowBar.stage.json). Bring unreachable targets back within reach. A figure accepts one incoming body link or one limb setup. Scenes containing links use schema 9. Unlink before saving for older readers.
- Open [Stage-Collision](../examples/Stage-Collision.stage.json). Expand **Check overlaps** and click a result. Inspect orange and blue outlines from the side. Thresholds are 0, 5, 10 or 30 mm. Optionally ignore hands touching props. Scans skip self-contact and members of the same group. Values estimate overlap from vertex projections. Only the first 24 results are listed. Dense scans may be partial. Close the panel to stop checking.

## Backgrounds

**Set** accepts one PNG, JPEG or WebP by file picker, drop or paste. A backdrop stays in frame. A photo wall is a movable prop. Check the separate export switches. A new background does not relight figures. Test [Stage-PhotoWall](../examples/Stage-PhotoWall.stage.json) from two viewpoints.

Use one RGB image at a time for node input, up to 24 megapixels and 8192 pixels per side. Local backdrops can be up to 40 megapixels and below 27 MiB. Scene imports have a 100 MiB limit. Browser memory and GPU limits can be lower. Start around 1024 pixels.

## Mark regions

![Prompt Pin with an example region on a stage costume](pin-en.png)

Open Prompt Pin and choose **Point**. Click the subject and write a local prompt. Paint, Box and Lasso make new regions. **B** adds to the current layer, **E** erases and **V** moves. Alt-click to cycle through overlapping regions, or click the layer on the left. Use **Mask** to check the edge and select the intended layer before applying.

- `color_map` is an RGB map without labels. Unmarked pixels use RGB (133,133,133). `selected_mask` corresponds to the selected region.
- `prompt` and `moss_layout` provide text. **PD Region Export** reads `regions` and offers plain text, MOSS Layout or Region JSON. A box approximation cannot preserve holes. Put important colors in the description.
- Region JSON describes enabled regions for downstream use. Use **Save project** to resume editing. The tab draft is a convenience, not a backup.

## If something looks wrong

- **No node or stale UI** — Check for two plugin folders, restart the correct server and hard-refresh. Run `python check_env.py` in the plugin folder using the ComfyUI interpreter to list dependencies and files. The script only reports. Do not replace Torch to troubleshoot a missing button.
- **Blank viewport** — Check WebGL 2 and hardware acceleration. Test the local Stage HTML. Lower viewport quality, figure detail or output size. The browser renders Stage even when the ComfyUI host is remote.
- **Missing output** — Run after connecting inputs, reopen, apply and run again. Changing source pixels can invalidate snapshots even when dimensions match. If PreviewAny is missing, use a STRING viewer.
- **Restoring work** — Keep old workflows and scene files outside the installation. Stop ComfyUI, move the current plugin outside custom_nodes, restore one compatible version, restart and open your backup. To uninstall, remove the plugin folder from custom_nodes and restart.
- **Privacy** — Local scenes and projects may embed backgrounds and wall textures. Node mode uses the ComfyUI host, including its temporary input files. Workflows and output metadata may hold snapshots. Review them before sharing. Use a synthetic example for bug reports.
