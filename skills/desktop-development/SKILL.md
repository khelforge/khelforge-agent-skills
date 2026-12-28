---
name: desktop-development
description: Build desktop applications, editors and native integrations. Use for multi-window state, privileged IPC, file access, shortcuts, offline work, packaging or update behavior.
license: MIT
---

# Desktop development

Identify the host framework, supported operating systems, window ownership, storage roots and native integrations. Reproduce the requested task in an isolated profile. Preserve existing user settings, open documents and recovery data.

## Define the privilege and state boundaries

1. Map each action from menu, shortcut or view to the process that owns it. Centralize command enablement so the focused document and current permissions determine the target. Give windows, documents and asynchronous requests distinct identities.
2. Keep privileged operations behind narrow typed messages. Validate the sender, current window or frame, action, payload and target in the privileged process. Expose only needed operations. For Electron, consult the project's version of the [security guidance](https://www.electronjs.org/docs/latest/tutorial/security).
3. Bind replies to the initiating document revision. Cancel work on close where possible and discard stale replies after navigation. Bound message size and outstanding tasks. Never let an old completion mark newer edits saved.
4. For file writes, check external modifications, encoding, line endings and metadata. Stage locally and replace safely where the platform supports it. Maintain a recoverable prior copy through migrations. Respect OS permission and credential storage settings. Handle unavailable secure storage explicitly.
5. Keep packaging and update logic separate from editor changes. Verify the packaged asset paths, configuration and update behavior on each available platform without publishing.

## Verify

Open the same document in two windows. Save from one, modify the other, then deliver the first reply late. Check dirty state, conflict handling and focus. Test a read-only directory, non-ASCII paths, interrupted saves, window reload, cancellation and restart. Confirm keyboard navigation and scaling at the supported display densities.

## Deliver

Return the patch, window and storage behavior, tested development and packaged builds, operating systems actually exercised, and recovery instructions. Keep real profiles, signing material and distribution channels untouched unless authorized.
