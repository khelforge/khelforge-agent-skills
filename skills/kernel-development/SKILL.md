---
name: kernel-development
description: Implement or review operating system kernels, boot paths, memory management, interrupts, scheduling and device drivers. Use for a bounded low-level change with host checks and isolated emulator or VM verification.
license: MIT
---

# Kernel development

Identify the target architecture, boot protocol, ABI, toolchain, linker layout and known working image. Read the subsystem's invariants and existing emulator harness before editing. Consult the matching architecture and device specifications for version-sensitive behavior. Preserve the recovery image and build in a separate output directory.

## Define the transition

Write down the entry state, the owner of each resource, the first instruction or event that changes that state, and what must hold on every exit. Select the relevant checks.

| Area                      | Evidence to collect                                                                                        |
| ------------------------- | ---------------------------------------------------------------------------------------------------------- |
| Boot and ABI              | Section placement, alignment, stack state, preserved registers, handoff lifetime and early diagnostics     |
| Memory                    | Address spaces, checked range arithmetic, alignment, overlap, ownership, map permissions and invalidation  |
| Interrupts and scheduling | Entry context, interrupt state, lock ordering, wakeup visibility, CPU locality and safe points             |
| Driver lifecycle          | Resource acquisition, width and ordering of accesses, DMA ownership, completion, cancellation and teardown |

Keep the early diagnostic path usable before normal services start. Model partial initialization explicitly. Quiesce ongoing work and release only owned resources in a safe dependency order. Explain required barriers using the actual architecture and device contract.

## Verify

Run the repository's reproducible cross-build. Inspect the linked image and relevant disassembly. Test pure logic on the host, then exercise the affected path in an isolated VM with temporary storage, bounded timeout, captured serial output and a positive success marker. Cover resource exhaustion, boundary sizes, partial failure and repeated startup where applicable. A clean emulator exit alone does not prove the kernel reached the intended state.

## Deliver

Record source revision, image digest, build flags, machine model, CPU count, memory, observed milestones, failures and rollback image. Distinguish host, VM and hardware evidence. Keep physical boot, persistent disk writes, passthrough and firmware changes outside the task unless specifically authorized.
