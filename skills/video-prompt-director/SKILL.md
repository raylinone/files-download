---
name: video-prompt-director
description: Generate high-conversion short-video prompts for AI video tools under real production constraints. Use when creating or revising prompts/scripts for Ray’s video workflow: Chinese prompts, max 15s per generation, food-workshop realism, product-reference consistency, shot-by-shot direction, and feedback-driven iteration after each published video.
---

# Video Prompt Director

Use this skill to produce practical prompts that can be pasted directly into Chinese AI video tools.

## Workflow

1. Confirm production constraints before writing.
2. Produce a shot-by-shot mini script first.
3. Convert script into a single Chinese prompt (or segmented prompts if needed).
4. Enforce hard constraints and negative constraints.
5. Save outputs to `Video/` files.
6. After user feedback/data, update prompt strategy and record what changed.

## Hard Constraints (always enforce)

- Keep each AI generation segment `<= 15s`.
- If concept exceeds 15s, split into Segment A/B/C with explicit cut points.
- Keep prompt in Chinese by default.
- Keep scene grounded in food workshop when requested (stainless tables, turnover baskets, clean uniforms).
- Keep product appearance consistent with reference image; do not redesign product.
- Avoid unrealistic actions that break trust (e.g., repetitive empty-basket weighing with no workflow logic).

## Output Format

For each video draft, output exactly these blocks:

1. `目标与风格` (play/convert goal + style)
2. `分镜脚本（逐秒）`
3. `可直接投喂提示词（中文）`
4. `负面约束` (must-not)
5. `提交方式` (single 15s or segmented)

## File Discipline

Write and update files in:

- `Video/scripts/`
- `Video/prompts/`
- `Video/analysis/`
- `Video/assets/reference_registry.md`

When feedback arrives, update the related script/prompt and log the change reason in `Video/analysis/`.

## Feedback Protocol (mandatory)

- Ask Ray for full performance data after each video if not provided proactively.
- Produce a full review report every video in early stage.
- Keep iteration cadence as: every video -> until pattern stabilizes -> then extend cycle.

## References

- Use `references/objective-priority.md` for business priority decisions.
- Use `references/realism-checklist.md` for scene/action realism checks.
- Use `references/prompt-template.md` for the standard generation template.
- Use `references/iteration-rules.md` for feedback-to-improvement rules.
- Use `references/review-template.md` for full post-publication report format.
