# Notices

Hound is an independent MIT-licensed implementation. No source files were copied from the upstream reference projects listed below.

- [LazyCodex](https://github.com/code-yeongyu/lazycodex) — commit `10f95587d3aeacf208cc1fee88a91315962d31e8`, MIT License, Copyright Yeongyu Kim.
- [oh-my-openagent](https://github.com/code-yeongyu/oh-my-openagent) (referenced via LazyCodex `src` submodule) — commit `65715d1c2c35e27ccf2195ef688b0909dddb403c`, Sustainable Use License 1.0 (`SUL-1.0`).
- [AgentFlow](https://github.com/agentenv/agentflow) — commit `ac59fa429b9dd0067933e1cb14b560fa32363be3`, MIT License, Copyright Bera Buddies.

Their durable-loop, verification, bounded-concurrency, artifact, and cancellation concepts informed Hound's clean-room design. When AgentFlow is installed separately by the user, Hound invokes it strictly as an external CLI.
