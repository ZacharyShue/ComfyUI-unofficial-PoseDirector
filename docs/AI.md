# Optional scene review · Design note

This is a proposal. The current version does not send scenes to an AI service. Ordinary node execution still uses the ComfyUI host. [中文设计约定](AI.zh-CN.md)

A future assistant should start with the user's stated goal, suggest at most three steps and explain what to look for. Beginners can start with **I** to drag a hand or foot, orbit to inspect the pose, then choose **Set camera**. Users can skip the introduction. Never claim to have inspected or changed a scene without the corresponding access.

- Default off. Enabling review must be separate from permission to send a request. No activation by importing a scene, loading a workflow, entering a key or running a queue.
- Display the destination service, model, domain, proxy if applicable, purpose and known retention terms. Explain unknowns. Preview the exact outgoing images, text and scene fields. Select references, renders, geometry and prompts independently, starting empty.
- A render can reveal a private backdrop or wall image. Offer a clean preview before sending. Exclude hidden notes, photos, paths, image metadata, secrets and unrelated workflow data. Use authentication credentials for the intended endpoint only.
- Confirm each request, including retries or a changed destination. Cancel without affecting local work. Do not store consent in shared files. The client must enforce this independently of the assistant.
- Describe observable pose, framing and ambiguities. Do not infer the creator's identity or motives. Leave the scene unchanged unless the user explicitly requests an edit.
