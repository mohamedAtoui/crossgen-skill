# CrossGen skill

A reusable agent workflow for exploring a problem through mechanisms from other
fields. It asks the agent to map relationships, explain where an analogy fails,
and turn useful mappings into testable proposals.

The workflow structures exploration. It does not establish that an idea is new,
feasible, safe, or better than an ordinary brainstorming prompt.

## Install

Clone the repository and validate the package:

```bash
git clone https://github.com/mohamedAtoui/crossgen-skill.git
cd crossgen-skill
python3 scripts/validate.py
```

Copy `SKILL.md`, `references/`, and `examples/` together into your agent's skill
folder. For Codex, the default user location is `~/.codex/skills/crossgen/`.
For another host, use its documented skill directory; command syntax varies.
The package has no Python runtime dependency beyond the optional validator.

Then ask your agent to use `crossgen` on a specific problem with clear constraints.
A smaller request works better than an open-ended request for “something novel.”

## Example request

> Use crossgen to reduce missed appointments at a small clinic. Keep the existing
> booking software, avoid collecting more personal data, and propose a pilot that
> can be measured within four weeks.

Expect candidate mechanisms, explicit source-to-target mappings, limitations,
and a small experiment for each proposal. See the [short worked example](examples/clinic.md).
The longer [heat-resilience example](examples/extreme-heat-cities.md) is generated
material, not an experimentally validated engineering design.

## Workflow and lineage

The skill has nine stages: reformulate, decompose, abstract, expand, mine,
synthesize, check prior work, evaluate, and evolve. The related
[Python implementation](https://github.com/mohamedAtoui/CrossGen) currently has
six: decompose, abstract, expand, mine, synthesize, and evaluate.

They share the core analogy workflow. Reformulation, prior-work checking, and
idea evolution are additional instructions in this skill; the two implementations
are not feature-equivalent or empirically shown to produce equivalent results.

## Reading the output

- Scores are model judgements, not calibrated probabilities or independent reviews.
- A prior-work search is limited by the sources and search tools available.
- Unverified references and numerical predictions must be labelled as such.
- Full runs expand several paths and can require many model calls. Token cost and
  duration depend on the host; no measured runtime is claimed here.

Start with one problem and a quick pass to assess usefulness. Use the full
workflow when the additional exploration is worth the effort.

## Files

- [SKILL.md](SKILL.md) — entry point and nine-stage instructions.
- `references/` — mapping rules, prompts, TRIZ tables, rubric, and output template.
- `examples/` — illustration of the expected output and its limitations.
- `scripts/validate.py` — package and local-reference checks.

MIT licensed. Research foundations are listed in the reference documents.
