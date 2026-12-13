# Content Preservation: Migration Notes Pattern

When refining an existing Epic, the canonical format may not have a natural home for everything that was in the old description. This file defines what to do with that orphan content.

## Default rule: never silently delete

Content from an old Epic represents real thinking by the Driver and the team — even when it's poorly structured. Deleting it without preservation breaks the team's trust in the refinement skill and loses information that may have been the only documentation of a decision or context.

**The default is preservation, not deletion.** When in doubt, preserve.

## How to decide what to preserve

For each block of content in the old Epic, ask:

1. **Does it map cleanly to one of the canonical sections?** → Map it. Done.
2. **Is it implementation detail that belongs in a child Story, not the Epic?** → Mention in the diff message that this content should be moved to a story; preserve in Migration Notes for now with a "→ should move to story" annotation.
3. **Is it a decision without clear attribution?** → Preserve in Migration Notes with "Inferred decision" note; surface as a candidate for the Open Questions table.
4. **Is it context, history, or rationale that doesn't fit any section?** → Preserve in Migration Notes.
5. **Is it clearly stale (e.g., references a deprecated approach, a cancelled story, an old quarter)?** → Preserve in Migration Notes with "Possibly stale" annotation; ask the user once, in the message that presents the draft, whether to keep or remove it. Never as a question in an interview round (shared rules, section 4: "Not asked").
6. **Is it duplicate of content already in the new format?** → This is the only case where deletion without preservation is acceptable. Mention it in the diff so the user can verify the dedup was correct.

## The Migration Notes block

Add this as the final section of the refined Epic description, after the Status & Roadmap footer:

```markdown
---

## Migration Notes

> Content preserved from the previous Epic description that doesn't fit the canonical sections. Review and either promote to a proper section, move to a child story, or remove once obsolete.

### [Topic / category — short label]

[The preserved content, lightly reformatted for readability but content-preserving.]

_Annotation:_ [e.g., "Should move to story BE-XXXX", "Possibly stale — verify with Driver", "Inferred decision — needs attribution"]

### [Next preserved block]

[...]
```

## When the Migration Notes block grows large

If the old Epic was very prose-heavy (e.g., a long-running Epic with months of "First steps" sections), the Migration Notes block can become large. That's acceptable on first refinement — preservation is the priority.

**Cleanup is a separate concern.** The skill's job is to extract structure and preserve everything else. Subsequent refinement runs can then progressively promote Migration Notes content into proper sections as it gets refined further.

## Annotations to use

Use these consistently in the Migration Notes block so the user can scan for action items:

- **→ should move to story** — Implementation detail that belongs in a child Story, not the Epic
- **Possibly stale** — References something that may no longer apply (cancelled story, deprecated approach, etc.)
- **Inferred decision** — Reads like a decision but lacks attribution; needs a named decider before promoting to the Decisions section
- **Cross-team context** — Information about a team's contribution that didn't fit the structured Cross-Team section
- **Historical** — Background or rationale that's still relevant for context but doesn't belong in any active section

## What goes back to the user in the diff

When presenting the refinement diff, list the Migration Notes content explicitly:

> **Preserved in Migration Notes (5 items):**
> - "First steps" block → 3 items annotated "should move to story"
> - Email Campaign IDs table → annotated "Cross-team context"
> - Deprecated "PriceMatch" reference → annotated "Possibly stale — verify"

This makes preservation visible. The user shouldn't have to scroll to the bottom of the new description to discover that nothing was lost.

## When NOT to use Migration Notes

If the refinement is for a **new Epic** (Creation mode), there's no old content to preserve. The Migration Notes block doesn't exist on newly-created Epics.

If the user explicitly says "remove this content, don't preserve" for a specific block, honor that — but confirm once: "Remove [block summary] without preserving — correct?"
