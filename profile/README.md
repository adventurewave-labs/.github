<div align="center">

![Adventure Wave Labs — Public repositories, stars, forks and filtered public and private commits over 90 days](https://raw.githubusercontent.com/adventurewave-labs/.github/profile-graphics/overview.svg?v=4)

Every day, [GitHub Actions](https://github.com/adventurewave-labs/.github/blob/main/.github/workflows/profile.yml) runs [a Python script in this repository](https://github.com/adventurewave-labs/.github/blob/main/scripts/profile.py) that combines public GitHub data with filtered commit counts to build the animated charts. The embedded demos are recordings of actual runs.

The [overview](https://github.com/adventurewave-labs/.github/blob/main/scripts/README.md) shows **90 days of commits** from all contributors on the default branches of @adventurewave-labs’s public and private repositories. We exclude forks, known bots and recurring automated updates. All other metrics and project rows cover public repositories only.

**We build open-source developer tooling for the Claude and agentic AI ecosystem.**

*Founded by [Marcus Patman](https://github.com/marcuspat) — creator of [Turbo Flow](https://github.com/marcuspat/turbo-flow), a developer tool that is the rules layer for AI-written code, and [Turbo Rig](https://github.com/adventurewave-labs/turbo-rig), the lab's DevOps tool for AI coding agents.*

[Website](https://adventurewavelabs.space) · [LinkedIn](https://linkedin.com/in/marcuspatman) · [YouTube](https://youtube.com/@marcuspatmanagentics) · [X](https://x.com/marcuspat)

</div>

---

## What is Adventure Wave Labs?

Adventure Wave Labs (AWL) is the open-source lab behind [Turbo-Flow](https://github.com/marcuspat/turbo-flow) and its supporting toolchain — CLIs, agentic loop runners, and code-intelligence engines that let a single engineer operate a full agentic development workflow on top of Claude Code. Everything here is Rust-first, MCP-native, and built to run in real terminals against real codebases — not demos.

## The Turbo Rig Stack — A DevOps Tool for AI Coding Agents

![Turbo Rig — animated review loop and GitHub releases, stars, forks and commits over 90 days](https://raw.githubusercontent.com/adventurewave-labs/.github/profile-graphics/rig.svg?v=4)

[Turbo Rig architecture diagram](https://github.com/adventurewave-labs/.github/blob/main/profile/turbo-rig-stack.svg)

[**Turbo Rig Kit**](https://github.com/adventurewave-labs/turbo-rig) is the public release of Turbo Rig, a DevOps tool for AI coding agents. It uses isolated Git worktrees, independent cross-model review, and a fail-closed gate. Humans control merges. The builder, reviewer, and reserve work under a shared constitution, with git-versioned memory and scheduled automations.

| Repository | Languages | Purpose |
|---|---|---|
| [**turbo-rig**](https://github.com/adventurewave-labs/turbo-rig) | Shell / Python | The open-source kit for setting up isolated work, review gates, and session handoffs in your own repo. |
| [**gate-run**](https://github.com/adventurewave-labs/gate-run) | Rust | Ships `gate-run` to run a follow-up action only after a gate succeeds, and `strand` to detect commits left behind by an early merge. |
| [**Turbo Brain v2**](https://github.com/adventurewave-labs/turbo-brain-v2) (private) | Python / Shell | A Git-backed Markdown vault that serves project context over read-only MCP. |

[Turbo Rig website](https://turbo-rig.com) · [Architecture deep dive](https://turbo-rig-deep-dive.vercel.app) · [Interactive 3D deep dive](https://turbo-rig-deep-dive-3d.vercel.app)

---

## The Turbo-Flow Stack — A Developer Tool for AI-Written Code (v5)

![Turbo Flow — animated review workflow and GitHub releases, stars, forks and commits over 90 days](https://raw.githubusercontent.com/adventurewave-labs/.github/profile-graphics/flow.svg?v=4)

[Turbo Flow architecture diagram](https://github.com/adventurewave-labs/.github/blob/main/profile/turbo-flow-stack.svg)

| Tool | Lang | Purpose |
|---|---|---|
| [turbo-flow](https://github.com/marcuspat/turbo-flow) | Shell / Python | A developer tool — the rules layer for AI-written code. Versions 1–4 (2025–2026): full agentic dev environment — 215+ MCP tools (via [Ruflo v3.5](https://github.com/ruvnet/ruflo) by [ruvnet](https://github.com/ruvnet)), cross-session memory (Beads), codebase knowledge graph (GitNexus), per-agent git-worktree isolation, one-command bootstrap on DevPod, Codespaces, or Rackspace Spot. Since v5: rig-lite — a portable bash-only governance kit (fail-closed cross-model review gate, constitution, git-versioned memory) for any repo and any coding agent. Site: [turboflow.online](https://www.turboflow.online) · Academy: [Turbo Flow University](https://www.turboflowuniversity.space) |
| [turbo-flow-wizard](https://github.com/adventurewave-labs/turbo-flow-wizard) | Shell | Guided Interactive generator for project-specific CLAUDE.md configs. 12 app types, 7 methodologies, 19 feature sets. |
| [loopgen-rs](https://github.com/adventurewave-labs/loopgen-rs) | Rust | Agentic loop runner for Claude Code — compiles a goal into a structured harness and drives `claude -p` around a PLAN → ACT → VERIFY → REPORT cycle until a parsed `LOOP_STATUS` contract trips: `DONE` (optionally gated on a real verify command), `BLOCKED`, or a hard `--max` iteration cap |
| [gate-run](https://github.com/adventurewave-labs/gate-run) | Rust | Edge tools for gated flows: gate-run runs your review gate with the push inside the verdict — a pipe can never ship a REVISE; strand detects commits stranded by early merges (merge-commit and squash aware, read-only) |
| [turbo-brain-v2](https://github.com/adventurewave-labs/turbo-brain-v2) | Python / Shell | The stack's knowledge vault — the same Turbo Brain v2 listed in the Turbo Rig Stack table above; one repo, serving Claude Code, Cowork and Turbo Flow over read-only MCP (`brain_search`, `brain_context`, `brain_verify`). *Private repo — v1.2.0.* |

### In motion

| ![Turbo Flow installation](https://raw.githubusercontent.com/marcuspat/marcuspat/main/demos/turbo-flow-demo.gif) | ![Wizard walkthrough](https://raw.githubusercontent.com/marcuspat/marcuspat/main/demos/turbo-flow-wizard-demo.gif) |
|:---:|:---:|
| [Turbo Flow installation](https://raw.githubusercontent.com/marcuspat/marcuspat/main/demos/turbo-flow-demo.gif) | [Wizard walkthrough](https://raw.githubusercontent.com/marcuspat/marcuspat/main/demos/turbo-flow-wizard-demo.gif) |

![Loopgen dry run](https://raw.githubusercontent.com/adventurewave-labs/loopgen-rs/main/demo.gif)

---

## What We Build

### DevOps / Infrastructure

Autonomous agents, reliability tooling, and infrastructure posture scanning. These projects sit between your CI/CD pipeline and your fleet — they watch, diagnose, heal routine failures, and gate deployments on cluster posture without human intervention.

![DevOps — Releases, stars, forks and commits over 90 days](https://raw.githubusercontent.com/adventurewave-labs/.github/profile-graphics/ops.svg?v=4)

![Watch ansible-heal-agent repair three failures](https://raw.githubusercontent.com/adventurewave-labs/ansible-heal-agent/main/docs/demo.svg)

| Repo | Lang | What it does |
|---|---|---|
| [ansible-heal-agent](https://github.com/adventurewave-labs/ansible-heal-agent) | Python | Autonomous agent that scans Ansible logs, diagnoses routine failures (stale hostname, removed module, undefined variable), patches the playbook / inventory / vars, commits via conventional commits, and re-runs the pipeline. LLM-first (GLM-4-Plus via `z-ai-web-dev-sdk`) with a deterministic rule-based fallback, YAML validation before write, and a full Markdown transcript for human audit. `make demo` heals a broken baseline end-to-end in about 7 seconds. |
| [noip-scanner](https://github.com/adventurewave-labs/noip-scanner) | TypeScript | NOIP — read-only Kubernetes posture scanner. 15 deterministic checks (pod security, NetworkPolicy, RBAC, CIS L1 workload subset) with NSA/CISA and NIST reference mappings; live cluster, offline manifest, or multi-context fleet scans; JSON / MD / SARIF / HTML reports in EN/ES; `--fail-on` pipeline gating; audit evidence bundles with DSSE signing; ValidatingAdmissionPolicy generation. Golden-tested against a real kind cluster in CI. |

#### In motion

![Watch noip-scanner inspect a Kubernetes cluster](https://raw.githubusercontent.com/adventurewave-labs/noip-scanner/main/docs/demo.gif)

### Developer Tooling

CLIs and engines that plug into the agentic workflow — an agentic loop runner, a CI secret scanner, a code-intelligence engine, and a pre-deploy test harness.

![Developer tooling — Releases, stars, forks and commits over 90 days](https://raw.githubusercontent.com/adventurewave-labs/.github/profile-graphics/tools.svg?v=4)

| Repo | Lang | What it does |
|---|---|---|
| [loopgen-rs](https://github.com/adventurewave-labs/loopgen-rs) | Rust | Agentic loop runner for Claude Code — compiles a goal into a structured harness and drives `claude -p` around a PLAN → ACT → VERIFY → REPORT cycle until a parsed `LOOP_STATUS` contract trips: `DONE` (optionally gated on a real verify command), `BLOCKED`, or a hard `--max` iteration cap |
| [secret-scan](https://github.com/adventurewave-labs/secret-scan) | Rust | Regex-based secret scanner for CI pipelines |
| [codescope](https://github.com/adventurewave-labs/codescope) | Rust | Single-binary code intelligence engine for AI coding agents — tree-sitter, MCP, CLI |
| [preflight-integration-tester](https://github.com/adventurewave-labs/preflight-integration-tester) | Python | Pre-deploy integration test harness |

#### In motion

| ![Loopgen](https://raw.githubusercontent.com/adventurewave-labs/loopgen-rs/main/demo.gif) | ![Codescope](https://raw.githubusercontent.com/adventurewave-labs/codescope/main/demo.gif) |
|:---:|:---:|
| [Loopgen](https://raw.githubusercontent.com/adventurewave-labs/loopgen-rs/main/demo.gif) | [Codescope](https://raw.githubusercontent.com/adventurewave-labs/codescope/main/demo.gif) |

| ![Secret Scan](https://raw.githubusercontent.com/adventurewave-labs/secret-scan/main/docs/secretscan-demo.gif) | ![Preflight integration tester](https://raw.githubusercontent.com/adventurewave-labs/preflight-integration-tester/main/demo.gif) |
|:---:|:---:|
| [Secret Scan](https://raw.githubusercontent.com/adventurewave-labs/secret-scan/main/docs/secretscan-demo.gif) | [Preflight integration tester](https://raw.githubusercontent.com/adventurewave-labs/preflight-integration-tester/main/demo.gif) |

### Lab / Demos

Experiments, proofs of concept, and agentic demos.

![Lab projects — Releases, stars, forks and commits over 90 days](https://raw.githubusercontent.com/adventurewave-labs/.github/profile-graphics/lab.svg?v=4)

| Repo | What it explores |
|---|---|
| [agentic-powered-golden-path-demo](https://github.com/adventurewave-labs/agentic-powered-golden-path-demo) | NL → GitOps deployment via golden-path workflows (ArgoCD + OpenRouter) |
| [AI-Kubernetes-API-Generator-Demo](https://github.com/adventurewave-labs/AI-Kubernetes-API-Generator-Demo) | NL → Kubernetes API generation |
| [agentic-devops-extravaganza](https://github.com/adventurewave-labs/agentic-devops-extravaganza) · [live demo](https://agentic-devops-extravaganza.vercel.app/) | Working demo of K8sGPT and Robusta running against a real Kubernetes API + GLM-4.5 LLM |
| [agentic-platform-engineering-extravaganza](https://github.com/adventurewave-labs/agentic-platform-engineering-extravaganza) · [live demo](https://agentic-platform-engineering-extravaganza.vercel.app/) | Golden path + Score → Crossplane + real OPA policy gates + an authz-gated MCP server — 42 policy violations without a platform, 0 with one |
| [aops-sre-pipeline](https://github.com/adventurewave-labs/aops-sre-pipeline) · [live demo](https://aops-sre-pipeline.vercel.app/) | Alert-driven autonomous SRE pipeline — Prometheus → n8n → Popeye → Dify-lite → Ollama → Slack |
| [gitops-progressive-delivery-demo](https://github.com/adventurewave-labs/gitops-progressive-delivery-demo) · [live demo](https://gitops-progressive-delivery-demo.vercel.app/) | Argo CD + Argo Rollouts + Prometheus + K8sGPT progressive delivery — a canary trips an SLO violation, an AI SRE diagnoses it, and the rollout auto-rolls back in ~20s |
| [moor](https://github.com/adventurewave-labs/moor) · [live demo](https://moor-devops-demo.vercel.app) | Desired-state control plane for docker-compose — OBSERVE → DIFF → PLAN → ACT drift detection with real auto-remediation against the live Docker Engine API |
| [cloudtrim](https://github.com/adventurewave-labs/cloudtrim) · [live demo](https://cloud-trim-demo.vercel.app/) | 22-rule AWS cost-waste audit & remediation engine — read-only scan, verified fixes, and CUR-reconciled savings reporting demoed against a pinned AWS API emulator |

---

## FAQ

**What is Adventure Wave Labs?**
An open-source lab building developer tooling for the Claude and agentic AI ecosystem — CLIs, agentic loop runners, and code-intelligence tools used alongside Claude Code.

**What is Turbo-Flow?**
Turbo-Flow is Marcus Patman's open-source project (MIT). Versions 1–4 (2025–2026) were an agentic development environment — 215+ MCP tools, cross-session memory, per-agent git-worktree isolation. Since v5 it is the rules layer for AI-written code: rig-lite, a portable bash-only governance kit that works in any repo with any coding agent. See [marcuspat/turbo-flow](https://github.com/marcuspat/turbo-flow).

**Is this tooling used in production?**
The toolchain is dogfooded daily inside Turbo-Flow, and most repos have their own CI (see each repo's Actions tab). `preflight-integration-tester` is explicitly marked **pre-alpha** in its own README — it's a real, working tool, just not yet positioned as a production dependency for outside teams.

---

## Stack

Rust · Shell · Python · Claude Code · MCP · Kubernetes · Terraform

Founder-published crates on [crates.io](https://crates.io/users/marcuspat):

[secretscan](https://crates.io/crates/secretscan) · [cargo-forge](https://crates.io/crates/cargo-forge) · [netrain](https://crates.io/crates/netrain) · [cargocrypt](https://crates.io/crates/cargocrypt) · [k8s-netinspect](https://crates.io/crates/k8s-netinspect) · [file-hasher](https://crates.io/crates/file-hasher)

---

<div align="center">

**Built & Presented by Adventure Wave Labs**

Built by [Marcus Patman](https://github.com/marcuspat) — Principal Agentic Engineer
LATAM AI solutions at [creandotumatrix-labs](https://github.com/creandotumatrix-labs)

📧 marcus@adventureonthewave.com · [adventurewavelabs.space](https://adventurewavelabs.space) · [LinkedIn](https://linkedin.com/in/marcuspatman) · [X @marcuspat](https://x.com/marcuspat) · [YouTube](https://youtube.com/@marcuspatmanagentics)

</div>
