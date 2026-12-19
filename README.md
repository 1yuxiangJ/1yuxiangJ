<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg" />
    <img alt="Yuxiang Jiang — Incoming Software Engineer @ ByteDance" src="./assets/hero-dark.svg" width="100%" />
  </picture>
</p>

<p align="center">
  <a href="mailto:16640613928@163.com"><img src="https://img.shields.io/badge/Email-16640613928%40163.com-21262D?style=flat-square&labelColor=161B22&logo=minutemailer&logoColor=58A6FF" alt="Email" /></a>&nbsp;
  <a href="#open-source-contributions"><img src="https://img.shields.io/badge/Apache%20DataFusion-Contributor-21262D?style=flat-square&labelColor=161B22&logo=apache&logoColor=D22128" alt="Apache DataFusion Contributor" /></a>&nbsp;
  <a href="#open-source-contributions"><img src="https://img.shields.io/badge/OpenTelemetry-OSS%20Contributor-21262D?style=flat-square&labelColor=161B22&logo=opentelemetry&logoColor=F5A800" alt="OpenTelemetry Contributor" /></a>&nbsp;
  <a href="https://github.com/1yuxiangJ/homebrew-tap"><img src="https://img.shields.io/badge/Homebrew-1yuxiangJ%2Ftap-21262D?style=flat-square&labelColor=161B22&logo=homebrew&logoColor=FBB040" alt="Homebrew Tap" /></a>
</p>

<br />

Computer Science senior and incoming Software Engineer at **ByteDance**. I focus on distributed backend systems, OS-level developer tooling, and AI agent infrastructure — caring about concurrency, storage internals, and clean abstractions across languages.

---

### Featured Projects

<p align="center">
  <a href="https://github.com/1yuxiangJ/Baton"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/card-baton-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/card-baton-light.svg" /><img alt="Baton — Local build scheduler for parallel coding agents on Apple Silicon" src="./assets/card-baton-dark.svg" width="49%" /></picture></a>&nbsp;<a href="https://github.com/1yuxiangJ/Dreamer"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/card-dreamer-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/card-dreamer-light.svg" /><img alt="Dreamer — Awake-Sleep long-term memory MCP service for AI agents" src="./assets/card-dreamer-dark.svg" width="49%" /></picture></a>
</p>

---

### Open Source Contributions

| Repository | Pull Request | Summary |
| :--- | :--- | :--- |
| [`apache/datafusion`](https://github.com/apache/datafusion) | [`#28295`](https://github.com/apache/datafusion/pull/28295) | Eliminated stack overflow in `BoundedWindowAggStream::poll_next_inner` under consecutive empty batches by replacing recursion with iteration |
| [`open-telemetry/opentelemetry-kotlin`](https://github.com/open-telemetry/opentelemetry-kotlin) | [`#1836`](https://github.com/open-telemetry/opentelemetry-kotlin/pull/1836) | Unified UTF-8-safe resource attributes percent-decoding parser and eliminated duplicate buggy parsing across SDK modules |
| [`open-telemetry/otel-arrow`](https://github.com/open-telemetry/otel-arrow) | [`#5079`](https://github.com/open-telemetry/otel-arrow/pull/5079) | Removed `mimalloc` debug feature overhead in Rust OTAP dataflow production builds |
| [`vshulcz/deja-vu`](https://github.com/vshulcz/deja-vu) | [`#6502`](https://github.com/vshulcz/deja-vu/pull/6502) · [`#6503`](https://github.com/vshulcz/deja-vu/pull/6503) | Added `fish` PATH installer + Go `httptest` harness, and stdlib Python unit + real-binary E2E suite for Hermes |

<sub>More activity: <a href="https://github.com/pulls?q=is%3Apr+author%3A1yuxiangJ+is%3Amerged">all merged pull requests →</a></sub>

---

### Tech Stack

| Domain | Technologies |
| :--- | :--- |
| **Languages** | ![Java](https://img.shields.io/badge/Java-1F242C?style=flat-square&logo=openjdk&logoColor=F89820) ![Go](https://img.shields.io/badge/Go-1F242C?style=flat-square&logo=go&logoColor=00ADD8) ![Python](https://img.shields.io/badge/Python-1F242C?style=flat-square&logo=python&logoColor=3776AB) ![Rust](https://img.shields.io/badge/Rust-1F242C?style=flat-square&logo=rust&logoColor=DEA584) ![Kotlin](https://img.shields.io/badge/Kotlin-1F242C?style=flat-square&logo=kotlin&logoColor=7F52FF) ![Shell](https://img.shields.io/badge/Shell-1F242C?style=flat-square&logo=gnubash&logoColor=4EAA25) |
| **Frameworks & RPC** | ![Spring Boot](https://img.shields.io/badge/Spring%20Boot-1F242C?style=flat-square&logo=springboot&logoColor=6DB33F) ![Spring Cloud](https://img.shields.io/badge/Spring%20Cloud-1F242C?style=flat-square&logo=spring&logoColor=6DB33F) ![Netty](https://img.shields.io/badge/Netty-1F242C?style=flat-square) ![gRPC](https://img.shields.io/badge/gRPC-1F242C?style=flat-square) ![Protobuf](https://img.shields.io/badge/Protobuf-1F242C?style=flat-square) ![LangGraph](https://img.shields.io/badge/LangGraph-1F242C?style=flat-square&logo=langgraph&logoColor=3FB950) ![MCP](https://img.shields.io/badge/MCP-1F242C?style=flat-square&logo=modelcontextprotocol&logoColor=A371F7) |
| **Data & Messaging** | ![MySQL](https://img.shields.io/badge/MySQL-1F242C?style=flat-square&logo=mysql&logoColor=4479A1) ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-1F242C?style=flat-square&logo=postgresql&logoColor=4169E1) ![pgvector](https://img.shields.io/badge/pgvector-1F242C?style=flat-square) ![Redis](https://img.shields.io/badge/Redis-1F242C?style=flat-square&logo=redis&logoColor=FF4438) ![Kafka](https://img.shields.io/badge/Kafka-1F242C?style=flat-square&logo=apachekafka&logoColor=FFFFFF) ![RocketMQ](https://img.shields.io/badge/RocketMQ-1F242C?style=flat-square&logo=apacherocketmq&logoColor=D77310) ![Elasticsearch](https://img.shields.io/badge/Elasticsearch-1F242C?style=flat-square&logo=elasticsearch&logoColor=00BFB3) |
| **Infra & Observability** | ![Docker](https://img.shields.io/badge/Docker-1F242C?style=flat-square&logo=docker&logoColor=2496ED) ![Kubernetes](https://img.shields.io/badge/Kubernetes-1F242C?style=flat-square&logo=kubernetes&logoColor=326CE5) ![Linux](https://img.shields.io/badge/Linux-1F242C?style=flat-square&logo=linux&logoColor=FCC624) ![Nginx](https://img.shields.io/badge/Nginx-1F242C?style=flat-square&logo=nginx&logoColor=009639) ![Prometheus](https://img.shields.io/badge/Prometheus-1F242C?style=flat-square&logo=prometheus&logoColor=E6522C) ![OpenTelemetry](https://img.shields.io/badge/OpenTelemetry-1F242C?style=flat-square&logo=opentelemetry&logoColor=F5A800) ![Git](https://img.shields.io/badge/Git-1F242C?style=flat-square&logo=git&logoColor=F05032) ![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-1F242C?style=flat-square&logo=githubactions&logoColor=2088FF) |

---

### Activity

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/1yuxiangJ/1yuxiangJ/output/github-contribution-grid-snake-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/1yuxiangJ/1yuxiangJ/output/github-contribution-grid-snake.svg" />
    <img alt="GitHub contribution grid snake animation" src="https://raw.githubusercontent.com/1yuxiangJ/1yuxiangJ/output/github-contribution-grid-snake-dark.svg" />
  </picture>
</p>
