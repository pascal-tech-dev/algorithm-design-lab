# Skills

Agent skills for this repo. Cursor and Codex both read this folder.

- **Cursor:** type `/` in chat, e.g. `/learn BFS`.
- **Codex:** type `$`, e.g. `$learn BFS`, or pick from `/skills`.

**Manual** skills run only when you call them. **Auto** skills can also be picked by the agent when the task fits.

## Learning flow

The main way to work in this repo: you write the algorithm, the agent teaches, writes the tests and reviews.

```mermaid
flowchart TD
    A["New topic?"] -->|yes| B["/teach<br/>lesson + cheat sheet in notes/"]
    A -->|no| C
    B --> C["/learn &lt;algorithm&gt;"]
    C --> D["Explain it back<br/>how, why correct, complexity"]
    D --> E["Agree signature + test slices"]
    E --> F["Agent writes one failing test"]
    F --> G["You write code to make it green"]
    G --> H{"Green?"}
    H -->|"stuck"| I["Hint ladder<br/>question, concept, pseudocode, code"]
    I --> G
    H -->|"unexpected failure"| J["Agent coaches debugging<br/>you find the bug"]
    J --> G
    H -->|yes| K{"More slices?"}
    K -->|yes| F
    K -->|no| L["Review: you refactor"]
    L --> M["Entry in notes/learning-log.md"]
```

Along the way:

- Didn't understand an answer? `/wait-what`
- Conversation too long, or switching between Cursor and Codex? `/handoff`, then start a new chat with the handoff doc.
- Want a cited deep-dive on a topic? `/research`

## Skills

### Learning

| Skill | Type | What it does |
|---|---|---|
| `learn` | Manual | The learning flow above. Never edits `src/`; hints instead of solutions. |
| `teach` | Manual | Multi-session course on a topic: short HTML lessons with quizzes, cheat sheets, learning records. Tell it to use `notes/` as the workspace. |
| `research` | Auto | Researches a question from high-trust sources and writes a cited Markdown note. |

### Coding

| Skill | Type | What it does |
|---|---|---|
| `tdd` | Auto | Red-green loop where the **agent writes the code**. Use `learn` instead when you want to write it yourself. |
| `diagnosing-bugs` | Auto | Disciplined debugging: reproduce, minimise, hypothesise, instrument, fix, add a regression test. |
| `code-review` | Auto | Reviews changes since a commit or branch against coding standards and the spec. |
| `codebase-design` | Auto | Vocabulary for designing modules: small interface, lots of behaviour behind it, testable at clean seams. |

### Thinking and conversation

| Skill | Type | What it does |
|---|---|---|
| `grill-me` | Manual | The agent interviews you about a plan until every decision is resolved. |
| `grilling` | Auto | The interview engine behind `grill-me`; no need to call it directly. |
| `handoff` | Manual | Compacts the conversation into a doc another agent or chat can continue from. |
| `wait-what` | Manual | Re-explains the last message in plain language with the missing context. |

## Maintenance

- All skills except `learn` come from [mattpocock/skills](https://github.com/mattpocock/skills) and are tracked in `skills-lock.json`.
- Update them: `npx skills@latest update`
- Add one back: `npx skills@latest add mattpocock/skills -a cursor`
- Remove one: `npx skills@latest remove <name>`
- `learn` is local, not in the lock file, and safe to edit by hand.
