---
name: game-development
description: Create and iterate original playable 2D or 3D games, mechanics, levels, controls and simulation. Use when the requested result is interactive play or a change to game behavior.
license: MIT
---

# Game development

Identify the player's goal, moment-to-moment choice, feedback, stakes and recovery. Check the existing engine, target devices, permitted assets and input methods. Use familiar mechanics as references for original levels, characters and presentation. Keep a record of rights for reused art, sound and code.

## Build a playable slice

1. Establish one complete loop. The player can start, learn the controls, make a meaningful choice, progress, encounter a consequence and retry or finish. Expose controls in the game and make the first objective readable without a separate manual.
2. Separate simulation state from rendering and menus. Define input sampling, simulation time, collision order, camera updates and score changes. For physics that depends on timing, use the engine's fixed update and bound catch-up. Clear held input and handle lost focus without advancing a paused game.
3. Tune movement through acceleration, stopping, turning and contact. Compare travel per update with thin obstacles. Use the engine's swept tests or appropriate substeps where needed. Ensure each event awards points or damage once. Keep visual feedback, effects and sound synchronized with the resolved event.
4. Compose the level around readable paths, landmarks and recovery space. Distinguish hazards without relying on color. Respect reduced motion and mute settings. Match pointer, keyboard, gamepad and touch affordances to the supported platforms.

## Verify

Play from a clean start through each outcome and restart twice. Test held inputs across menus, simultaneous events, pause, focus loss, resizing and a slow frame. Repeat a recorded input sequence at different display rates. Compare meaningful outcomes within the simulation's intended tolerance. Check that restarting clears timers, entities, audio and listeners while preserving intended progress.

## Deliver

Provide the playable build or requested patch, launch instructions, controls, tested platforms, observations and remaining gameplay or asset issues. Keep prototypes distinguishable from tested release builds. Never report playability from a screenshot alone.
