# Standing subagent prompts

Versioned prompts for the subagent tool, so a review or sweep is a
repeatable procedure, not an improvised one. Each file is self-contained:
paste it as the subagent prompt, replacing the angle-bracket inputs.

| File | Role | When |
|---|---|---|
| `santa-reviewer.md` | independent adversarial reviewer | before shipping anything with numbers or legal claims |
| `doc-sweep.md` | bounded documentation sweep | after a model change stales figures in docs |

Rules that make these work:

- **Independence**: run two reviewers with the same prompt, never showing
  either the other's output. Agreement is signal; disagreement is a finding.
- **Disjoint scopes**: when several agents run at once, give each an
  explicit file list. Overlapping ownership corrupts edits.
- **Read-only unless told otherwise**: reviewers report, they do not edit.
- **Fresh every round**: after fixes, re-run with new agents; memory of
  the previous round anchors them.
