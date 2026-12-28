# Skills: sources and licenses

Skills for agent roles in `.claude/agents/` (#181). Supporting entry points: `AGENTS.md` and its playbooks are canonical and win on any conflict.

Adapted skills are rewritten for this repository from upstream files pinned to a commit. Each starts with an "Adaptation for Subprime" section that says what changed. The selection follows the reference pipeline the maintainer supplied for #181 (mc-ai-flow); no file is copied from that pipeline.

| Skill | Kind | Upstream | Path | Commit | License |
| --- | --- | --- | --- | --- | --- |
| competing-hypotheses | adapted | tjboudreaux/cc-thinking-skills | skills/thinking-scientific-method/SKILL.md | 7b8fece345dfaa11773be7152ccd194589cb5437 | MIT (c) 2025 TJ Boudreaux |
| pre-mortem | adapted | tjboudreaux/cc-thinking-skills | skills/thinking-pre-mortem/SKILL.md | 7b8fece345dfaa11773be7152ccd194589cb5437 | MIT (c) 2025 TJ Boudreaux |
| red-team | adapted | danielmiessler/LifeOS | LifeOS/install/skills/RedTeam/Intents/ParallelAnalysis.md | 94bd8f25a2d4375f7e98be17b3a87acee3691be5 | MIT (c) 2025-2026 Daniel Miessler |
| systems-thinking | adapted | ironyjk/strategy-frameworks | systems-thinking/SKILL.md | 146aa1c4dfe0eccc51a77c25a32f3e1958773f6c | MIT (c) 2026 ironyjk |
| constraint-first | adapted | glebis/claude-skills | the-goal/SKILL.md | ea4ef38c40bb5e1541624e2f333d4c736378ef20 | MIT (c) 2025-2026 Gleb Kalinin |
| control-loop | adapted | humanlayer/skills | plugins/design-control-loop/skills/design-control-loop/SKILL.md (and its references/control-loop-taxonomy.md) | 4d69d20f6e9b57b4fcf0d501ccfb1be961f0f329 | MIT (c) 2026 HumanLayer |
| control-loop | second upstream | K-Dense-AI/scientific-agents | scientific-agents/control-systems-engineer/skills/control-systems-engineer/SKILL.md | 98c7fae46648724e1a43a1f2b207b0c82fcc462e | MIT (c) 2026 K-Dense, Inc. |
| constraint-first | addition (#242) | tjboudreaux/cc-thinking-skills | skills/thinking-theory-of-constraints/SKILL.md | 7b8fece345dfaa11773be7152ccd194589cb5437 | MIT (c) 2025 TJ Boudreaux |
| constraint-first | addition (#242) | BayramAnnakov/systems-thinking-skills | skills/constraint-finder/SKILL.md | a6d11dafd7f45a6ad299d319abc80990e172e2da | MIT (c) 2026 Bayram Annakov |
| systems-thinking | addition (#242) | tjboudreaux/cc-thinking-skills | skills/thinking-systems/SKILL.md | 7b8fece345dfaa11773be7152ccd194589cb5437 | MIT (c) 2025 TJ Boudreaux |
| evidence-scout | original | — | — | — | repository license |
| preregister-hypothesis | original | — | — | — | repository license |
| flow-a-intake | original | — | — | — | repository license |
| independent-review | original | — | — | — | repository license |
| validator-pitfalls | original | — | — | — | repository license |
| approval-request | original | — | — | — | repository license |

Considered and not taken from the reference pipeline: marketing, copywriting, SEO, social and persona skills (out of scope), and its content guard (session rules already treat human and web text as data).

Considered in #242 and not taken for the analyst's skills: product-on-purpose/thinking-framework-skills (Apache-2.0; kept in reserve), zharikovpro/logical-thinking-process-skill (an interview in which a person confirms every step) and DBvc/agent-skill-control-theory (about designing agent skills). The reasons and commits are in [#242](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/242).

## Upstream license texts

```text
MIT License

Copyright (c) 2025 TJ Boudreaux

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

```text
MIT License

Copyright (c) 2025-2026 Daniel Miessler

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

```text
MIT License

Copyright (c) 2026 ironyjk

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

```text
MIT License

Copyright (c) 2025-2026 Gleb Kalinin

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

```text
MIT License

Copyright (c) 2026 HumanLayer

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

```text
MIT License

Copyright (c) 2026 K-Dense, Inc.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

```text
MIT License

Copyright (c) 2026 Bayram Annakov

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
