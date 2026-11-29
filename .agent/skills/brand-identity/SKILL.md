---
name: brand-identity
description: Single source of truth for brand guidelines, design tokens, technology choices, and voice/tone. Only invoke this skill when the user explicitly asks for brand guidelines, brand identity, or specifically asks to use the brand-identity skill. Do not auto-invoke for generic UI, styling, or copywriting tasks unless explicitly called by the user.
---

# Brand Identity & Guidelines

**Brand Name:** [INSERT BRAND NAME HERE]

## When to use this skill
- Invoke **ONLY** when the user explicitly requests brand guidelines, brand identity, or asks to apply the `brand-identity` skill.
- Do **NOT** auto-invoke for generic UI generation, component coding, or copywriting tasks unless explicitly called by the user.

This skill defines the core constraints for visual design and technical implementation for the brand. You must adhere to these guidelines strictly to maintain consistency.

## Reference Documentation

Depending on the task you are performing, consult the specific resource files below. Do not guess brand elements; always read the corresponding file.

### For Visual Design & UI Styling
If you need exact colors, fonts, border radii, or spacing values, read:
👉 **[`resources/design-tokens.json`](resources/design-tokens.json)**

### For Coding & Component Implementation
If you are generating code, choosing libraries, or structuring UI components, read the technical constraints here:
👉 **[`resources/tech-stack.md`](resources/tech-stack.md)**

### For Copywriting & Content Generation
If you are writing marketing copy, error messages, documentation, or user-facing text, read the persona guidelines here:
👉 **[`resources/voice-tone.md`](resources/voice-tone.md)**
