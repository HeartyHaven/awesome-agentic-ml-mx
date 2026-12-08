# Awesome Agentic ML

> A curated map of tools for agents that read papers, write code, run experiments, and report ML results.

Agentic ML is moving fast. This repo tracks the projects that help agents do useful ML research work without turning every result into a confidence trick.

## What belongs here

- ML research agents
- agent skills for scientific workflows
- MCP servers useful for research and experimentation
- reproducible experiment tools
- benchmark harnesses
- Hugging Face Spaces and demos
- paper-reading and literature-review agents
- model-card, dataset-card, and report generators

## Curated index

### ML research agents

| Project | Type | Language | Why it matters |
| --- | --- | --- | --- |
| [Hugging Face `ml-intern`](https://github.com/huggingface/ml-intern) | Research agent | Python | Reads papers, trains models, and ships ML artifacts in an open workflow. |
| [K-Dense scientific agent skills](https://github.com/K-Dense-AI/scientific-agent-skills) | Skill pack | Markdown / agent skills | Large scientific skill library for research, science, engineering, analysis, finance, and writing. |
| [`ml-researcher-os`](https://github.com/maximussthegreat/ml-researcher-os) | Planned skill pack | Markdown / Python | Focuses on reproducible ML research protocols, not just code generation. |

### Agent skill systems

| Project | Type | Language | Why it matters |
| --- | --- | --- | --- |
| [GitHub agent skills](https://github.blog/changelog/2026-04-16-manage-agent-skills-with-github-cli/) | Skill system | Markdown | Makes skills a first-class installable developer artifact through `gh skill`. |
| [GitHub CLI `gh skill install`](https://cli.github.com/manual/gh_skill_install) | Installer | CLI | Installs agent skills from GitHub repositories or local directories. |
| [K-Dense scientific agent skills](https://github.com/K-Dense-AI/scientific-agent-skills) | Skill collection | Markdown | Useful reference for how a large public skill library is organized. |

### MCP and tool access

| Project | Type | Language | Why it matters |
| --- | --- | --- | --- |
| [Model Context Protocol](https://modelcontextprotocol.io/) | Protocol | TypeScript / Python | Standard interface for connecting agents to tools and data. |
| [MCP Registry](https://modelcontextprotocol.io/registry/about) | Discovery | JSON / metadata | Official metadata repository for publicly accessible MCP servers. |
| [`mcp-safegen`](https://github.com/maximussthegreat/mcp-safegen) | Planned generator | TypeScript | Explores safer OpenAPI-to-MCP generation with endpoint pruning and tool scoring. |

### Agent frameworks and coding agents

| Project | Type | Language | Why it matters |
| --- | --- | --- | --- |
| [LangGraph](https://github.com/langchain-ai/langgraph) | Agent framework | Python / TypeScript | Builds resilient agent workflows as graphs. |
| [Microsoft AutoGen](https://github.com/microsoft/autogen) | Agent framework | Python | Programming framework for agentic AI and multi-agent workflows. |
| [OpenHands](https://github.com/OpenHands/OpenHands) | Coding agent platform | Python / TypeScript | Open platform for AI-driven software development agents. |
| [Aider](https://github.com/Aider-AI/aider) | CLI coding agent | Python | Terminal-based AI pair programming with Git-aware workflows. |

### Reproducible ML

| Project | Type | Language | Why it matters |
| --- | --- | --- | --- |
| [Hugging Face Hub](https://huggingface.co/) | Platform | Python / web | Common home for models, datasets, Spaces, and model cards. |
| [PyTorch Lightning](https://github.com/Lightning-AI/pytorch-lightning) | Framework | Python | Helps structure training loops and reproducible experiments. |
| [Weights and Biases](https://wandb.ai/) | Experiment tracking | Python | Useful for logs, comparisons, and artifact tracking. |
| [DVC](https://github.com/iterative/dvc) | Data and model versioning | Python | Tracks datasets, models, metrics, and pipelines alongside Git. |

### Benchmarks

| Project | Type | Language | Why it matters |
| --- | --- | --- | --- |
| [SWE-Skills-Bench](https://arxiv.org/abs/2603.15401) | Benchmark | Python | Measures whether agent skills improve software engineering tasks. |
| [Bench-DoReMi](https://github.com/HeartyHaven/Bench-DoReMi) | Benchmark | Python | Tests whether LLM agents can repair 65 faulty ML models (bad labels, backdoors, shortcuts, conversion errors) without gradients, and how much missing examples, tools or fault descriptions lower the pass rate. |
| [OpenAI Evals](https://github.com/openai/evals) | Evaluation framework | Python | Framework for evaluating LLMs and LLM systems. |
| `agent-skill-bench` | Planned benchmark | Python | Intended to test research-specific skills against ML workflows. |

## Starter map

| Need | Start here |
| --- | --- |
| Installable skills | GitHub agent skills, K-Dense scientific agent skills |
| Research-agent inspiration | Hugging Face `ml-intern` |
| Tool access | MCP, MCP Registry |
| Agent orchestration | LangGraph, AutoGen |
| Coding-agent baselines | OpenHands, Aider |
| Skill evaluation | SWE-Skills-Bench, OpenAI Evals, `agent-skill-bench` |

## Contribution format

Use this format for new entries:

```markdown
| Project | Type | Language | Why it matters |
| --- | --- | --- | --- |
| Name | Category | Language | One concrete sentence. |
```

If you edit [data/projects.json](data/projects.json), run:

```bash
python scripts/validate_projects.py
```

## Curation rules

- Prefer working projects over announcements.
- Prefer repos with clear licenses.
- Prefer demos with logs, artifacts, or reproducible examples.
- Mark abandoned or inactive projects.
- Do not add paid-only products unless there is a strong open-source component.

## Related repos

- [`ml-researcher-os`](https://github.com/maximussthegreat/ml-researcher-os)
- [`agent-skill-bench`](https://github.com/maximussthegreat/agent-skill-bench)
- [`mcp-safegen`](https://github.com/maximussthegreat/mcp-safegen)

## License

CC0 for the curated list. Code snippets, if added later, may use MIT.
