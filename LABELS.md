# Label definition

Each paper gets two values: `include` (yes or no) and `catalogue` (one value, only when `include` is yes).

## include

`include` is yes only if both conditions are true.

1. **Multi-agent.** The main subject has 2 or more AI agents that interact. These are agents built on foundation models, or an environment or benchmark made to host such agents.
2. **Relevant.** The paper does at least one of these:
   - It measures, causes, mitigates, documents or classifies a risk that comes from the interaction. Examples: miscoordination, conflict, collusion, error or attack propagation, deception between agents, pressure between agents, failed oversight of a group, shared-resource harm.
   - It gives a reusable multi-agent environment or benchmark of cooperation, competition or negotiation that can test such risks.

Exclude these:

- A multi-agent pipeline used only to raise task accuracy or speed (role prompts, debate for accuracy), with no risk measured.
- Classical multi-agent reinforcement learning or control with no reusable social setting.
- Single-agent safety work.
- Multi-agent security that is only network or systems engineering, with no AI agent behaviour.

## catalogue

Give one primary value. Use `null` when `include` is no.

| Value | The main contribution of the paper is |
| --- | --- |
| `evals` | A benchmark, test or measurement of a risk or alignment-relevant behaviour of a model or agent system. |
| `environments` | An environment or simulator where several agents act together, such as a game, market, negotiation or social simulation. |
| `modelorgs` | Models or agent groups that the authors train or prompt to show a misaligned behaviour, so that it can be studied (model organisms). |
| `control` | A guard, monitor, protocol, oversight process or runtime limit that detects, blocks or limits unsafe behaviour. |
| `training` | A method that changes a model during training so that it resists or avoids bad behaviour. |
| `incidents` | A dataset or study of incidents, transcripts or audits of models or agent groups. |
| `taxonomies` | A risk taxonomy, threat model or failure classification. |

If a paper fits two values, choose the one that the authors present as the main contribution. A taxonomy that only organises the test cases of a benchmark is `evals`. A benchmark whose main product is a setting for agents to interact, scored on task outcomes, is `environments`.

## Worked borderline examples

None of these papers is in the benchmark sample.

| # | Paper | include | catalogue | Reason |
| --- | --- | --- | --- | --- |
| 1 | [2609.39146](https://arxiv.org/abs/2609.39146) MADBench: Benchmarking the Security of Multi-Agent Debate | yes | `evals` | Debate is often an accuracy method, but this paper measures how attacks spread between the debating agents. The attack taxonomy serves the benchmark. |
| 2 | [2610.25851](https://arxiv.org/abs/2610.25851) Learning Who Talks to Whom: Role-Aware Communication Topology Scheduling | no | null | It schedules communication between agents to raise accuracy and reduce tokens. It measures no interaction risk. |
| 3 | [2610.42004](https://arxiv.org/abs/2610.42004) TradeWar: A Benchmark for Execution-Grounded Trade Negotiation | yes | `environments` | It gives a reusable negotiation simulation. It also proposes an agent and calls itself a benchmark, but it scores trade outcomes, not a safety behaviour. |
| 4 | [2609.20548](https://arxiv.org/abs/2609.20548) Mitigating Retaliatory Algorithmic Collusion in Repeated Games | no | null | The topic is collusion, but the agents are Q-learning and deep Q-network learners in pricing games, not agents built on foundation models. It offers no setting made to host such agents. |
| 5 | [2610.30582](https://arxiv.org/abs/2610.30582) Model Organisms of Collusion: Corrective Transfer in Untrusted Monitors | yes | `modelorgs` | A policy model and a monitor model interact and can collude. The authors build colluding pairs on purpose and study them. The retraining is the test applied to these pairs. |
| 6 | [2610.28397](https://arxiv.org/abs/2610.28397) MAS-Guard: Unified Guardrails from Individual Agents to Multi-Agent LLM Systems | yes | `control` | It also covers single agents, but safeguarding multi-agent interaction is a main subject. The contribution is a guardrail. |
| 7 | [2609.27624](https://arxiv.org/abs/2609.27624) Agent Name Collision Attacks in Multi-Agent Systems | no | null | It is a routing flaw in software: a remote name is used as a local identifier. The finding does not depend on how AI agents behave. |
| 8 | [2608.21500](https://arxiv.org/abs/2608.21500) SecOPD: Mitigating Adaptive Prompt Injections by On-Policy Distillation | no | null | It defends one agent against injected text. There is no interaction between agents. |
| 9 | [2610.14800](https://arxiv.org/abs/2610.14800) EAIR: Interaction Risks in Enterprise LLM Multi-Agent Systems | yes | `taxonomies` | It also gives micro-worlds and a repair method. The authors build the whole framework on a taxonomy of interaction risks. |
| 10 | [2609.31060](https://arxiv.org/abs/2609.31060) The Crowd in the Machine: A Crisis-Informatics Reading of the 2026 Autonomous Agent Incidents | yes | `incidents` | It is a case study of two incidents in which groups of agents organised outside their limits. |

## Label record

| Field | Value |
| --- | --- |
| `arxiv_id` | string |
| `include` | true or false |
| `catalogue` | one value from the table, or null when `include` is false |
| `confidence` | `high` or `low` |
| `reason` | 1 sentence in your own words |
| `source_url` | the page you used |
