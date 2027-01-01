# Tools and Agentic Safety - Typed Tools with an Approval Gate

Synthetic data only; no confidential or company data, and no real side effects.

## Objective

Study the control boundary around model-proposed actions: how typed tool schemas, an allowlist approval gate, and a tamper-evident audit log change the failure modes of an agentic RAG system compared with free-form generation.

## Architecture

Plain Python first (azure_rag_tools.ipynb): typed calibration, mesh-export, and support-ticket draft tools behind an allowlist gate; unknown tools are refused; every decision is written to a hash-chained audit log. Next: a LangGraph wrapper around the same tools, where the model proposes a tool and the graph routes through an approval node before execution.

## Results so far

- Allowlisted typed tools execute with validated arguments; unknown or malformed tool proposals are refused before any side effect.
- A prompt-injection test embedded in retrieved content does not bypass the gate: retrieved text is treated as data, not instructions.
- The hash-chained audit log makes post-hoc tampering with approval records detectable.

## Justification

- Typed schemas move validation from prompt wording (unreliable) to code (deterministic): argument types, ranges, and required fields are checked before execution.
- An approval gate separates proposing from doing. The model can suggest; only the gate can authorise, which bounds blast radius when retrieval returns poisoned or irrelevant chunks.
- Building the gate in plain Python before adding LangGraph keeps the safety mechanism framework-independent and testable; the graph then only orchestrates, it does not define policy.

## Trade-offs and limitations

- Approval gates add latency and human attention cost, so they belong on state-changing tools, not read-only retrieval.
- An allowlist is only as good as its tool definitions; overly broad tools (shell, arbitrary HTTP) would defeat the gate and are excluded by design.
- Draft-only tools (for example support-ticket drafts) prove the boundary but not production integration; real execution needs identity, authorisation, and rollback design.
