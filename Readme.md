<div align="center">

# NEXUM : The Agentic Universe
### *The Definitive Open-Source Directory & Architectural Standard for Autonomous AI Systems (2026 Edition)*

<p align="center">
  <b>Architecting the Autonomous Frontier • 1,200+ Curated Agents, Orchestration Frameworks, Sandboxes, Protocols & Design Patterns</b>
</p>

[![Typing SVG](https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=19&pause=1000&color=0969DA&center=true&vCenter=true&width=840&lines=The+World's+Most+Authoritative+Agentic+AI+Directory;Architecting+the+Future+of+Autonomous+Distributed+Systems;1%2C200%2B+Elite+Agents+%7C+Frameworks+%7C+MCP+Protocols;Vetted%2C+Benchmarked+%26+Verified+for+Q4+2026.)](https://git.io/typing-svg)

<br/>

[![Awesome](https://awesome.re/badge-flat2.svg)](https://awesome.re)&nbsp;
[![Edition](https://img.shields.io/badge/Edition-Q4%202026%20GA-2da44e.svg?style=flat-square&logo=gitbook&logoColor=white)](#02-the-nexum-architecture)&nbsp;
[![Catalog Size](https://img.shields.io/badge/Catalog-1%2C200%2B%20Verified%20Tools-8250df.svg?style=flat-square&logo=databricks&logoColor=white)](#03-the-agentic-stack)&nbsp;
[![Security Standard](https://img.shields.io/badge/Security-OWASP%20ASI%20Top%2010-cf222e.svg?style=flat-square&logo=owasp&logoColor=white)](#08-guardians-security--governance)&nbsp;
[![License: MIT](https://img.shields.io/badge/License-MIT-0969da.svg?style=flat-square&logo=opensourceinitiative&logoColor=white)](https://opensource.org/licenses/MIT)&nbsp;
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-1f883d.svg?style=flat-square&logo=github&logoColor=white)](http://makeapullrequest.com)&nbsp;
[![Discussions](https://img.shields.io/badge/Community-Discussions-6f42c1.svg?style=flat-square&logo=githubdiscussions&logoColor=white)](https://github.com/HA2345567/awesome-autonomus-ai-agents/discussions)

<br/>

[**Architecture**](#02-the-nexum-architecture) &nbsp;•&nbsp; [**The Stack**](#03-the-agentic-stack) &nbsp;•&nbsp; [**Design Patterns**](#04-agent-reasoning--design-patterns) &nbsp;•&nbsp; [**MCP Registry**](#38-production-mcp-servers--registry) &nbsp;•&nbsp; [**Vertical Agents**](#06-vertical--industry-agents) &nbsp;•&nbsp; [**Guardians & Safety**](#08-guardians-security--governance) &nbsp;•&nbsp; [**Commerce Rails**](#09-agentic-commerce--payments-protocols) &nbsp;•&nbsp; [**Contribute**](#14-join-the-vanguard)

</div>

> [!NOTE]
> **Why NEXUM Exists:** The autonomous AI ecosystem moves faster than static lists can track—links rot, duplicates pile up, and categories blur. NEXUM is a **curated, zero-drift architectural directory** of **1,200+** live-checked agents, frameworks, sandboxes, protocols, and production MCP servers, organized by system layer for engineers and architects.
>
> **Quick Start for Contributors:** Fork the repo, add your entry in the `- **[Name](URL)** \`License\` — Description.` format, and open a PR (see [CONTRIBUTING.md](CONTRIBUTING.md)).

---

## 🔥 Trending Right Now (Live GitHub Stars & Velocity)
*Real-time momentum across the autonomous frontier — tracking the fastest-growing open-source AI agent repositories by live GitHub star velocity.*

<div align="center">

<a href="https://www.star-history.com/?repos=affaan-m%2FECC%2Cdeepseek-ai%2Fdeepseek-harness%2CNousResearch%2Fhermes-agent%2Csst%2Fopencode%2Cfirecrawl%2Ffirecrawl%2CDietrichGebert%2Fponytail%2Collama%2Follama%2Cstablyai%2Forca%2CSignificant-Gravitas%2FAutoGPT%2CGraphify-Labs%2Fgraphify&type=date&legend=top-left">
 <picture>
   <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=affaan-m/ECC%2Cdeepseek-ai/deepseek-harness%2CNousResearch/hermes-agent%2Csst/opencode%2Cfirecrawl/firecrawl%2CDietrichGebert/ponytail%2Collama/ollama%2Cstablyai/orca%2CSignificant-Gravitas/AutoGPT%2CGraphify-Labs/graphify&type=date&theme=dark&legend=top-left" />
   <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=affaan-m/ECC%2Cdeepseek-ai/deepseek-harness%2CNousResearch/hermes-agent%2Csst/opencode%2Cfirecrawl/firecrawl%2CDietrichGebert/ponytail%2Collama/ollama%2Cstablyai/orca%2CSignificant-Gravitas/AutoGPT%2CGraphify-Labs/graphify&type=date&legend=top-left" />
   <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=affaan-m/ECC%2Cdeepseek-ai/deepseek-harness%2CNousResearch/hermes-agent%2Csst/opencode%2Cfirecrawl/firecrawl%2CDietrichGebert/ponytail%2Collama/ollama%2Cstablyai/orca%2CSignificant-Gravitas/AutoGPT%2CGraphify-Labs/graphify&type=date&legend=top-left" />
 </picture>
</a>

</div>

---

## 02. The NEXUM Architecture

The NEXUM framework categorizes the autonomous universe into **8 tightly coupled architectural layers** — from human-in-the-loop interaction surfaces down to sandboxed micro-VM runtimes and autonomous financial settlement rails.

<div align="center">

```mermaid
graph TD
    User(["[ Human Operator / User Surface ]"])
    
    subgraph AX ["Layer 1: Agentic Experience (AX)"]
        BU["Browser & GUI Computer Use"]
        VO["Sub-80ms Real-Time Voice"]
        UI["Dynamic Agentic Canvases & Artifacts"]
    end
    
    subgraph STACK ["Layer 2: Core Infrastructure"]
        FM["Frontier Reasoning Models (Claude 3.7 / GPT-5 / Gemini 3.5 / DeepSeek / Grok)"]
        AF["Orchestration & Swarm Engines (MAF / LangGraph / ADK / CrewAI / Swarms)"]
        MA["Micro-Agents & Lightweight SDKs (Smolagents / PydanticAI / Rig)"]
        SAND["Sandboxes & Micro-VM Runtimes (E2B / Daytona / Modal / Fly.io)"]
        MEM["Temporal Memory & Knowledge Graphs (Mem0 / Letta / Graphiti / HippoRAG)"]
        PR["Universal Protocols (MCP / A2A v1.0 / UCP / AG-UI)"]
        MCP["Production MCP Servers (Postgres / GitHub / Playwright / Kubernetes)"]
    end

    subgraph PATTERNS ["Layer 3: Reasoning & Design Patterns"]
        REACT["ReAct & Reflection Loops"]
        PLAN["Plan-and-Solve & Tree of Thoughts"]
        SWARM["Hierarchical Supervisor & Worker Swarms"]
        ROUT["Dynamic Intent Routing & Self-Assembly"]
        HITL["Human-in-the-Loop Verification Gateways"]
    end
    
    subgraph VERT ["Layer 4: Vertical & Industry Agents"]
        DEV["Software Engineering & IDEs"]
        CYBER["Cybersecurity & Autonomous Defense"]
        SALES["Sales, GTM & Revenue Swarms"]
        RES["Deep Research & Synthesis"]
        OPS["DevOps, SRE & Cloud"]
        BIZ["Finance & Operations"]
        CX["Customer Support Swarms"]
        SUPPLY["Supply Chain & Logistics"]
        DEFENSE["Defense, Aerospace & Security"]
        ENERGY["Energy, Utilities & Climate"]
        INSUR["Insurance & Underwriting"]
        SCI["Science, BioTech & Materials"]
        DATA["Data Analytics & SQL Reasoning"]
        ROB["Physical AI & Humanoid Robotics"]
        LAW["Legal, Contract & Compliance"]
    end
    
    subgraph OBS ["Layer 5: Evaluation & Observability"]
        BENCH["Benchmarks (SWE-bench / Terminal-Bench / GAIA / OSWorld)"]
        CORPUS["Datasets & Golden Trajectories (ToolBench 2 / Mind2Web)"]
        TRACE["Tracing & Evaluation (LangSmith / Langfuse / Phoenix / DeepEval)"]
    end
    
    subgraph SEC ["Layer 6: Guardians & Governance"]
        GATE["Security Gateways & Runtime Guardrails"]
        OWASP["OWASP ASI Top 10 Risk Mitigation"]
        RED["Automated Red-Teaming (PyRIT / Garak)"]
    end

    subgraph ECON ["Layer 7: Operations & Agentic Economy"]
        PAY["Commerce Settlement (AP2 / x402 / ACP / MPP)"]
        WORK["No-Code & Visual Orchestration (n8n / Dify / Flowise)"]
    end
    
    User <===> AX
    AX <===> AF
    AF <---> PATTERNS
    AF <---> MA
    AF <---> SAND
    AF <---> MEM
    AF <---> FM
    PR <---> AF
    MCP <---> AF
    AF <===> VERT
    VERT <---> OBS
    VERT --- SEC
    VERT <---> ECON
    
    classDef userStyle fill:#0969da,stroke:#58a6ff,stroke-width:2px,color:#ffffff;
    classDef axStyle fill:#161b22,stroke:#58a6ff,stroke-width:1.5px,color:#ffffff;
    classDef stackStyle fill:#0d1117,stroke:#388bfd,stroke-width:1.5px,color:#ffffff;
    classDef patternStyle fill:#1a102f,stroke:#a371f7,stroke-width:1.5px,color:#ffffff;
    classDef vertStyle fill:#0d1117,stroke:#2ea043,stroke-width:1.5px,color:#ffffff;
    classDef obsStyle fill:#0d1117,stroke:#56d364,stroke-width:1.5px,color:#ffffff;
    classDef secStyle fill:#2b0c10,stroke:#f85149,stroke-width:1.5px,color:#ffffff;
    classDef econStyle fill:#211e05,stroke:#e3b341,stroke-width:1.5px,color:#ffffff;
    
    class User userStyle;
    class BU,VO,UI axStyle;
    class FM,AF,MA,SAND,MEM,PR,MCP stackStyle;
    class REACT,PLAN,SWARM,ROUT,HITL patternStyle;
    class DEV,CYBER,SALES,RES,OPS,BIZ,CX,SUPPLY,DEFENSE,ENERGY,INSUR,SCI,DATA,ROB,LAW vertStyle;
    class BENCH,CORPUS,TRACE obsStyle;
    class GATE,OWASP,RED secStyle;
    class PAY,WORK econStyle;
```

</div>

---

## Table of Contents

| Section | Architecture Domain | Detailed Breakdown |
| :--- | :--- | :--- |
| **[02. Architecture](#02-the-nexum-architecture)** | Blueprint | 8-layer structural blueprint of the autonomous ecosystem |
| **[03. The Agentic Stack](#03-the-agentic-stack)** | Core Infrastructure | [Frontier Models](#31-intelligence-frontier-models) • [Orchestration](#32-orchestration-frameworks) • [Micro-Agents](#33-micro-agents--lightweight-sdks) • [Sandboxes](#34-agent-sandboxes--execution-runtimes) • [Memory](#35-agent-memory--context-layer) • [Protocols](#36-connectivity-protocols--standards) • [Local & Edge](#37-local--edge-on-device-agents) • [MCP Servers](#38-production-mcp-servers--registry) • [Identity & Auth](#39-agent-identity-auth--discovery) |
| **[04. Design Patterns](#04-agent-reasoning--design-patterns)** | Architecture | [ReAct](#41-react-reasoning--acting) • [Plan-and-Solve](#42-plan-and-solve--tree-of-thoughts-tot) • [Reflexion](#43-reflexion--verbal-reinforcement) • [Hierarchical Swarms](#44-hierarchical-supervisor-swarms) • [Dynamic Routing](#45-dynamic-intent-routing--self-assembly) • [HITL Gateways](#46-human-in-the-loop-hitl-gateways) |
| **[05. Agentic Experience (AX)](#05-the-agentic-experience-ax)** | Interaction | [Browser & GUI Computer Use](#51-vision--control-browser--computer--gui-use) • [Voice & Streaming Presence](#52-voice--presence) • [Dynamic Canvases](#53-dynamic-canvases-artifacts--agent-user-interfaces) • [OS-Native & Background](#54-os-native--background-deep-agents) |
| **[06. Vertical & Industry Agents](#06-vertical--industry-agents)** | Applied AI | [Engineering](#61-engineering--systems) • [DevOps/SRE](#62-devops-sre--cloud-infrastructure) • [Deep Research](#63-deep-research--intelligence) • [Business/Finance](#64-business-finance--hr) • [CX Support](#65-customer-experience--support) • [Enterprise Ops](#66-work-management--enterprise-ops) • [Science/Healthcare](#67-science-biotech--materials) • [Data Analytics](#68-data-analytics--mathematics) • [Gaming](#69-virtual-worlds--gaming) • [Robotics](#610-physical-ai-robotics) • [Legal](#611-law-legal--compliance) • [Design](#612-creative-media--design) • [Education](#613-education--adaptive-learning) • [Cybersecurity](#614-cybersecurity--threat-intelligence) • [Supply Chain](#615-supply-chain--autonomous-logistics) • [Sales & GTM](#616-sales-go-to-market-gtm--revenue-swarms) • [Defense & Intelligence](#617-defense-aerospace--national-security) • [Energy & Climate](#618-energy-utilities--climate-tech) • [Insurance & Underwriting](#619-insurance--risk-underwriting) • [Real Estate & Construction](#620-real-estate-proptech--construction) |
| **[07. Evaluation & Observability](#07-agent-evaluation-tracing--observability)** | Telemetry | [Benchmarks & Leaderboards](#71-benchmarks--leaderboards) • [Datasets & Trajectory Corpora](#72-datasets-golden-traces--trajectory-corpora) • [Tracing & Telemetry Suites](#73-tracing-telemetry--evaluation-suites) |
| **[08. Guardians & Governance](#08-guardians-security--governance)** | Safety | [Security Gateways & Guardrails](#81-security-gateways--guardrails) • [OWASP ASI Top 10 Risk Matrix](#82-owasp-top-10-for-agentic-applications-asi-top-10) • [Automated Red-Teaming](#83-automated-red-teaming--adversarial-probing) |
| **[09. Agentic Commerce](#09-agentic-commerce--payments-protocols)** | Monetization | [Commerce Protocols & Wallets](#91-commerce-protocols--wallets) • [Payment Protocol Matrix](#92-agentic-payments-protocol-matrix) |
| **[10. Operations & Economy](#10-agent-operations--economy)** | Operations & Billing | [Workflow & Low-Code Engines](#101-workflow--low-code) • [Metering & Sub-Cent Billing](#102-metering--billing) |
| **[11. Research Papers & Literature](#11-seminal-research-papers--literature)** | Foundations | Essential reading list of seminal agent papers (2022–2026) |
| **[12. Multi-Language Framework Matrix](#12-multi-language-agent-framework-matrix)** | Programming | Python, TypeScript, Go, Rust, C#, Java SDK index |
| **[13. The NEXUM Standard](#13-the-nexum-standard)** | Methodology | Lead Designer Vetting Process & Inclusion Criteria |
| **[14. Join the Vanguard](#14-join-the-vanguard)** | Community | [Contribution Workflow](#141-contributing-workflow) • [Contributors](#142-contributors) • [Star History](#143-star-history) |

---

## 03. The Agentic Stack
*The core infrastructure layer powering the autonomous world.*

### 3.1. Intelligence (Frontier Models)
- **[Claude 3.7 Sonnet / Sonnet 5 / Opus 4.8](https://www.anthropic.com/claude)** `Proprietary` `Hybrid-Reasoning` — Anthropic's flagship agentic line featuring Claude 3.7 Sonnet's hybrid architecture (instant response + dynamic thinking budget), Opus 4.8 for deep reasoning, Sonnet 5 for fast workflows, and Haiku 4.5 for low-latency tasks.
- **[Claude Mythos 5 / Claude Fable 5](https://www.anthropic.com/news/fable-mythos-access)** `Proprietary` `High-Security` — Anthropic's pinnacle tier designed for high-assurance autonomous planning; Fable 5 provides added alignment barriers for critical cyber/bio/LLM-R&D domains.
- **[GPT-5.4 / GPT-5.5 Family](https://openai.com/index/introducing-gpt-5-4/)** `Proprietary` `Flagship` — OpenAI's frontier reasoning family for professional work, multi-modal coding, computer use, and long-horizon agent execution; GPT-5.5 tops public Terminal-Bench 2.1 via Codex CLI.
- **[OpenAI o3 / o4-mini / o1](https://openai.com/)** `Proprietary` `Reasoning` — OpenAI's frontier reasoning models featuring adaptive chain-of-thought compute, deep multi-step code synthesis, and native function calling.
- **[Gemini 3.1 / 3.5 Pro & Flash](https://ai.google.dev/models/gemini)** `Proprietary` `Multimodal` — Google's multimodal frontier series with 2M+ context window, native tool execution, agentic coding, and the low-latency Gemini 3.5 Flash tier powering Antigravity 2.0.
- **[xAI Grok 3 / Grok 3.5](https://x.ai/)** `Proprietary` `Real-Time Search` — xAI's frontier model suite featuring multi-step chain-of-thought reasoning, live X-stream data ingestion, and high-throughput agent tool execution.
- **[DeepSeek V4 / V3.2 / R1](https://api-docs.deepseek.com/quick_start/pricing/)** `Open Weights` `Reasoning` — DeepSeek's open reasoning and coding model line, offering cost-efficient frontier intelligence, open weights distillation, and native agentic function calling.
- **[Qwen 3.0 Max / Qwen 2.5-Coder](https://github.com/QwenLM/Qwen)** `Open Weights` `Coding Standard` — Alibaba's open-weight model family with native MCP integration, 1M context, and top open-source SWE-bench scores.
- **[Meta Llama 4.5 Agentic / Llama 3.3 70B](https://llama.meta.com)** `Open Weights` — Meta's open-weight foundation model family optimized for local agent deployment, tool execution, and multi-agent coordination.
- **[Kimi K2.5](https://github.com/MoonshotAI)** `Open Weights` — Moonshot AI's open-source base model, serving as the foundation under Cursor's in-house Composer 2.5 agent after heavy RL post-training.
- **[Mistral NeMo Agentic 2 / Large 3](https://mistral.ai/)** `Open Weights` `Tool-Optimized` — Mistral AI's agent-optimized open model series engineered for high-throughput tool calling, structured outputs, and complex MCP action execution.
- **[Cohere Command R+ (Agentic)](https://cohere.com/command)** `Commercial` `Enterprise-RAG` — Scalable enterprise model purpose-built for multi-step tool use, grounded RAG citations, and automated business workflows.
- **[GLM-4-Voice / GLM-4-Plus](https://github.com/THUDM/GLM-4)** `Open Weights` — Zhipu AI's bilingual open model family with direct end-to-end multimodal voice processing and tool execution loops.

### 3.2. Orchestration (Frameworks)
- **[Microsoft Agent Framework (MAF) 1.0](https://github.com/microsoft/agent-framework)** `MIT` `GA Release` — Microsoft's official successor to AutoGen and Semantic Kernel, reaching GA across Python and .NET with declarative YAML config, native MCP, and A2A integration.
- **[LangGraph 1.0](https://github.com/langchain-ai/langgraph)** `MIT` `Enterprise Standard` — The enterprise standard for stateful, cyclic multi-agent graphs, featuring MCP tools as first-class streaming graph nodes and time-travel debugging.
- **[Google Agent Development Kit (ADK) 2.0](https://github.com/google/adk)** `Apache 2.0` `Graph Engine` — Google's code-first agent toolkit rebuilt around a graph-based execution engine with deep Gemini, Cloud Run, and A2A integration.
- **[Claude Agent SDK](https://pypi.org/project/claude-agent-sdk/)** `MIT` `Anthropic Official` — Anthropic's official SDK for building custom agents on the Claude Code harness, using MCP as its primary tool contract.
- **[CrewAI 1.14](https://github.com/joaomdmoura/crewAI)** `MIT` `54k Stars` — Role-based multi-agent collaboration framework with built-in telemetry, enterprise flows, and native MCP/A2A swarming support.
- **[Swarms](https://github.com/kyegomez/swarms)** `MIT` `18k Stars` — Enterprise-grade multi-agent orchestration framework for building, deploying, and managing concurrent swarms across heterogeneous models.
- **[PydanticAI V2](https://github.com/pydantic/pydantic-ai)** `MIT` `Type-Safe` — Type-safe Python agent framework with a "harness-first" redesign bundling tools, hooks, instructions, and model settings into composable capability primitives.
- **[AutoGen (v0.4+ Event-Driven)](https://github.com/microsoft/autogen)** `MIT` `Distributed Actors` — Microsoft's redesigned asynchronous, event-driven multi-agent framework featuring distributed agent actors, pluggable memory, and scalable swarms.
- **[Semantic Kernel](https://github.com/microsoft/semantic-kernel)** `MIT` `Multi-Language` — Microsoft's enterprise-grade SDK for integrating AI services into C#, Python, and Java applications with rich plugin architecture and agent orchestration.
- **[Mastra](https://github.com/mastra-ai/mastra)** `Apache 2.0` `TypeScript Native` — TypeScript-native agent framework tailored for full-stack JavaScript and Node.js teams with built-in RAG and eval.
- **[MetaGPT](https://github.com/geekan/MetaGPT)** `MIT` `46k Stars` — Multi-agent framework that assigns Standard Operating Procedures (SOPs) to simulated software company roles (PM, Architect, Engineer, QA).
- **[ChatDev](https://github.com/OpenBMB/ChatDev)** `Apache 2.0` `26k Stars` — Communicative agent ecosystem simulating a virtual software development company to build applications from scratch through collaborative dialogue.
- **[LlamaIndex Workflows 1.0](https://github.com/run-llama/llama_index)** `Apache 2.0` `Event-Driven RAG` — Event-driven workflow engine from LlamaIndex for RAG-heavy and data-centric multi-agent pipelines with native MCP support.
- **[AG2](https://github.com/ag2ai/ag2)** `Apache 2.0` — Community-driven continuation of original AutoGen v0.2, maintained by former creators.
- **[Camel-AI](https://github.com/camel-ai/camel)** `MIT` — Pioneer multi-agent framework exploring communicational agent behavior, role-playing, and cooperative task execution.
- **[Agno (formerly Phidata)](https://github.com/agno-agi/agno)** `MIT` `High-Performance` — High-performance framework for lightweight, multimodal agents with vector memory and fast reasoning loops.
- **[Microsoft Magentic-One](https://github.com/microsoft/autogen/tree/main/python/packages/autogen-magentic-one)** `MIT` — Generalist multi-agent system from Microsoft Research capable of solving complex multi-step web and file-based tasks.
- **[SuperAGI](https://github.com/TransformerOptimus/SuperAGI)** `Apache 2.0` — Open-source developer-first autonomous AI agent framework designed to build, manage, and run autonomous agents with GUI dashboard management and multi-vector memory.
- **[AutoGen Studio](https://github.com/microsoft/autogen/tree/main/python/packages/autogen-studio)** `MIT` `Visual UI` — Interactive low-code UI for rapid multi-agent prototyping, visual skill creation, and session debugging.
- **[munder-difflin](https://github.com/HarnessMD/munder-difflin)** `MIT` `★10.6k` — Coolest app to use agents. A local, multi provider and open source grok bot alternative. Build custom worlds for your claude code and codex like agents.
- **[Bindu](https://github.com/GetBindu/Bindu)** `Open Source` `★9.9k` — Bindu: The identity, communication, and payments layer for AI agents.
- **[oh-my-hermes](https://github.com/rlaope/oh-my-hermes)** `MIT` `★6.7k` — ⚚ The agentic coding framework built for hermes agent.
- **[oh-my-openagent](https://github.com/code-yeongyu/oh-my-openagent)** `Open Source` `★71.5k` — OmO: Just type "mass ulw" keyword with your prompt. Now you are the master of graph engineering.
- **[crewAI](https://github.com/crewAIInc/crewAI)** `MIT` `★61.9k` — Framework for orchestrating role-playing, autonomous AI agents. By fostering collaborative intelligence, CrewAI empowers agents to work together seamlessly, tackling complex tasks.
- **[openhuman](https://github.com/tinyhumansai/openhuman)** `GPL-3.0` `★43.2k` — The fastest, cheapest, most efficient open-source agent harness. Run more than 500 agents on a $10 VPS.
- **[oh-my-claudecode](https://github.com/Yeachan-Heo/oh-my-claudecode)** `MIT` `★41.4k` — Teams-first Multi-agent orchestration for Claude Code.
- **[elephant-goldfish-model](https://github.com/google/elephant-goldfish-model)** `Apache-2.0` `★27.2k` — Open-source plugin for designing and reviewing software with agents.
- **[brigade](https://github.com/spinabot/brigade)** `MIT` `★11.4k` — Brigade — Your personal intelligence, built enterprise-grade.
- **[hive](https://github.com/aden-hive/hive)** `Apache-2.0` `★11.2k` — Multi-Agent Harness for Production AI.
- **[innovation-lab-examples](https://github.com/fetchai/innovation-lab-examples)** `MIT` `★1.7k` — 80+ production-ready AI agent examples in Python — build autonomous agents, multi-agent systems and agentic AI with uAgents, ASI:One, MCP, A2A, LangChain, CrewAI, Gemini, Claude and OpenAI.
- **[MassGen](https://github.com/massgen/MassGen)** `Open Source` `★1.2k` — 🚀 MassGen is an open-source multi-agent scaling system that runs in your terminal, autonomously orchestrating frontier models and agents to collaborate, reason, and produce high-quality results. | Join us...
- **[WorldSeed](https://github.com/AIScientists-Dev/WorldSeed)** `MIT` `★831` — More is Different. A multi-agent world engine where AI agents live, talk, compete, ally.
- **[agentscope](https://github.com/agentscope-ai/agentscope)** `Apache-2.0` `★37.6k` — Build and run agents you can see, understand and trust.
- **[DS-Bot](https://github.com/Fei-Craft/DS-Bot)** `Apache-2.0` `★10.5k` — A team of long-lived bots for DeepSeek Harness, with main bots, bot-to-bot messages and group chats.
- **[openrig](https://github.com/mvschwarz/openrig)** `Apache-2.0` `★9.1k` — Build your own network of agents from Claude Code, Codex and Pi: persistent teams with roles, shared context and owned work.
- **[Star-Office-UI](https://github.com/ringhyacinth/Star-Office-UI)** `Open Source` `★7.6k` — A pixel office for your OpenClaw: turn invisible work states into a cozy little space with characters, daily notes, and guest agents. Code under MIT; art assets for non-commercial learning only.
- **[Raven](https://github.com/EverMind-AI/Raven)** `Apache-2.0` `★6.4k` — The Harness of Harnesses • Super Agent: a trusted, persistent, self-evolving multi-agent ecosystem for all-domain collaboration.
- **[switch](https://github.com/sandbox-quantum/switch)** `Open Source` `★5.4k` — Open-source AI teammates in Slack, Teams, Discord, Telegram and Mattermost. Bring Claude Code, Codex, Gemini Antigravity, Cursor, GitHub Copilot or your own agent on any model, and connect them to GitHub...
- **[codeg](https://github.com/spacering-net/codeg)** `Apache-2.0` `★5k` — Collaborative multi-agent AI coding workspace: aggregate sessions from Claude Code, Codex, OpenCode, Pi, Grok, Antigravity, etc. Desktop app, self-hosted server, or Docker.
- **[image-to-editable-ppt-skill](https://github.com/ningzimu/image-to-editable-ppt-skill)** `MIT` `★3.7k` — Codex skill for converting slide images, PDFs, and image-based PPTX files into editable PowerPoint decks.
- **[rlcard](https://github.com/datamllab/rlcard)** `MIT` `★3.6k` — Reinforcement Learning / AI Bots in Card Poker Games - Blackjack, Leduc, Texas, DouDizhu, Mahjong, UNO.
- **[squad](https://github.com/github/squad)** `MIT` `★3.5k` — Squad: AI agent teams for any project.
- **[BotSharp](https://github.com/SciSharp/BotSharp)** `Apache-2.0` `★3.1k` — AI Multi-Agent Framework in .NET.
- **[agent-teams-ai](https://github.com/777genius/agent-teams-ai)** `AGPL-3.0` `★2.7k` — You're the boss. Set a goal, organize AI agents into teams, assign roles and decide how they communicate. Teams can coordinate directly. Ask your leads for results, blockers and decisions that need you...
- **[Code2Video](https://github.com/showlab/Code2Video)** `MIT` `★2.5k` — ICML 2026 Video generation via code.
- **[agentUniverse](https://github.com/agentuniverse-ai/agentUniverse)** `Apache-2.0` `★2.4k` — agentUniverse is a LLM multi-agent framework that allows developers to easily build multi-agent applications.
- **[gym-pybullet-drones](https://github.com/learnsyslab/gym-pybullet-drones)** `MIT` `★2.2k` — PyBullet Gymnasium environments for single and multi-agent reinforcement learning of quadcopter control.
- **[reelmimic](https://github.com/edenfunf/reelmimic)** `MIT` `★2.1k` — Open-source AI video style cloning for 2D animation. Give it a reference video or YouTube link; Claude Code or Codex agents rebuild its pacing, shots and transitions as a new original animation.
- **[concordia](https://github.com/google-deepmind/concordia)** `Apache-2.0` `★2k` — A library for generative social simulation.
- **[MAgent](https://github.com/geek-ai/MAgent)** `MIT` `★1.8k` — A Platform for Many-Agent Reinforcement Learning.
- **[arena-skill](https://github.com/Jakeschincariol/arena-skill)** `MIT` `★1.8k` — When Claude keeps giving you bad answers, make 100 versions of it fight to the death. Same task, 100 different strategies, a bracket, one answer left. Free Claude Code skill.
- **[DeepCode](https://github.com/HKUDS/DeepCode)** `MIT` `★16.9k` — "DeepCode: Open Agentic Coding Agent Harness & Loop Engineering & Multi-Agent Orchestration".
- **[AntOmniEvo](https://github.com/ant-research/AntOmniEvo)** `Apache-2.0` `★1.2k` — An auto-evolution framework that optimizes anything — your 7×24 team of algorithm engineers.
- **[Proxima](https://github.com/Zen4-bit/Proxima)** `Open Source` `★1.2k` — Multi-AI MCP Server - Connect ChatGPT, Claude, Gemini & Perplexity to your coding tools without any API.
- **[Multi-Agent-CAD](https://github.com/Pan-Chera/Multi-Agent-CAD)** `MIT` `★1.1k` — MAC Multi-Agent CAD: A decoupled multi-agent framework for text-to-CAD generation via constrained test-time compute.
- **[Open-AgentRL](https://github.com/Gen-Verse/Open-AgentRL)** `Apache-2.0` `★675` — RLAnything ICML 2026 & AutoTool ICML 2026, DemyAgent: Open-Source RL for LLMs and Agentic Scenarios.
- **[TapeAgents](https://github.com/ServiceNow/TapeAgents)** `Apache-2.0` `★320` — TapeAgents is a framework that facilitates all stages of the LLM Agent development lifecycle.

### 3.3. Micro-Agents & Lightweight SDKs
- **[Smolagents](https://github.com/huggingface/smolagents)** `Apache 2.0` `44k Stars` — Hugging Face's ultra-lightweight library for code-first agents where actions are clean Python code blocks.
- **[ControlFlow](https://github.com/PrefectHQ/ControlFlow)** `Apache 2.0` `Task-Centric` — Prefect's task-centric, Pythonic agent framework designed to weave autonomous agents into structured, observable workflows.
- **[Rig](https://github.com/0xPlaygrounds/rig)** `MIT` `Rust SDK` — Modular, type-safe Rust library for building scalable, high-performance LLM-powered applications and agents.
- **[Goose](https://github.com/block/goose)** `Apache 2.0` — Block's open-source extensible AI agent that runs in your terminal to automate shell scripts, code edits, and environment operations.
- **[Micro-Agent](https://github.com/builderio/micro-agent)** `MIT` — Builder.io's lightweight agent that writes code, executes tests in a sandbox, and iteratively fixes errors until tests pass.
- **[BabyAGI 2.0](https://github.com/yoheinakajima/babyagi)** `MIT` — The evolution of the original autonomous task planner into a minimalist, modular micro-agent framework.
- **[OpenBB Agents](https://github.com/OpenBB-finance/OpenBBTerminal)** `Apache 2.0` `Financial SDK` — Specialized lightweight financial research micro-agents grounded in market data endpoints.
- **[hermes-agent](https://github.com/NousResearch/hermes-agent)** `Open Source` `★272.7k` — The agent that grows with you.
- **[Agent-Reach](https://github.com/Panniantong/Agent-Reach)** `MIT` `★120.5k` — Give your AI agent eyes to see the entire internet. Read & search Twitter, Reddit, YouTube, GitHub, Bilibili, XiaoHongShu — one CLI, zero API fees.
- **[career-ops](https://github.com/career-ops-hq/career-ops)** `MIT` `★88.7k` — Open-source AI job search agent and job finder: scan job boards, score each job 1-5 against your CV before you apply, tailor an ATS-friendly resume and cover letter, get interview prep and an application...
- **[ppt-master](https://github.com/hugohe3/ppt-master)** `MIT` `★84.8k` — AI turns documents or topics into real, native PowerPoint decks—with native shapes, transitions and animations, data-backed charts and tables on demand, audio narration from speaker notes, and support for...
- **[learn-claude-code](https://github.com/shareAI-lab/learn-claude-code)** `MIT` `★81.7k` — Bash is all you need - A nano claude code–like 「agent harness」, built from 0 to 1.
- **[Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist)** `MIT` `★75k` — 🗂 The essential checklist for modern web development, for humans and AI agents.
- **[CopilotKit](https://github.com/CopilotKit/CopilotKit)** `MIT` `★39.3k` — The Frontend Stack for Agents & Generative UI. React, Angular, Mobile, Slack, and more. Makers of the AG-UI Protocol.
- **[AionUi](https://github.com/iOfficeAI/AionUi)** `Apache-2.0` `★34.9k` — Open-source 24/7 Cowork app for OpenClaw, Hermes, Claude Code, Codex, OpenCode and 20+ more CLI Agent | Customize your assistants | Team them up｜Star if you like it!
- **[openclaude](https://github.com/Twigpine/openclaude)** `Open Source` `★34.8k` — runs anywhere. uses anything.
- **[cli](https://github.com/googleworkspace/cli)** `Apache-2.0` `★32.8k` — Community CLI for Google Workspace APIs.
- **[guizang-ppt-skill](https://github.com/op7418/guizang-ppt-skill)** `AGPL-3.0` `★31.4k` — AI-agent Skill for generating polished HTML slide decks: editorial magazine and Swiss layouts, image prompts, social covers, and a WebGL/low-power presentation runtime.
- **[ego-lite](https://github.com/citrolabs/ego-lite)** `MIT` `★28k` — The fastest browser for AI agents to run browser automation, built for sharing your logged-in browser state with your AI agents, like Codex or Claude Code, without disturbing you. Zero cost, zero config.
- **[hermes-desktop](https://github.com/fathah/hermes-desktop)** `MIT` `★14.7k` — Desktop Companion for Hermes Agent.
- **[presenton](https://github.com/presenton/presenton)** `Apache-2.0` `★12.3k` — Open-Source AI Presentation Generator and API Gamma, Canva, Beautiful AI, Decktopus, Presentations AI Alternative.
- **[dashi-ppt-skill](https://github.com/chuspeeism/dashi-ppt-skill)** `AGPL-3.0` `★11.9k` — An AI-agent skill that generates browser-editable presentations from multiple visual themes, exportable to HTML, PDF, and PPTX.
- **[inkos](https://github.com/Narcooo/inkos)** `AGPL-3.0` `★11.8k` — Story Creation AI Agent for novel, scripts, translation, interactive games, and IP content.
- **[sellbird](https://github.com/ethanplusai/sellbird)** `AGPL-3.0` `★11.4k` — Sellbird formerly Harvey: the open-source outreach platform that runs on your Claude or ChatGPT plan. Finds companies and decision makers, verifies emails, writes personal cold email, sends it and handles...
- **[nod](https://github.com/n8n-io/nod)** `Apache-2.0` `★7.6k` — Open source personal agent with its own computer. It chases invoices, preps your calls and cancels trials on real websites, and asks before it acts. Runs on your machine with the model you choose. By n8n.
- **[deepseek-harness](https://github.com/deepseek-ai/deepseek-harness)** `MIT` `★295.5k` — DeepSeek Harness: Everything is a Plugin.
- **[ponytail](https://github.com/DietrichGebert/ponytail)** `MIT` `★213.6k` — Makes your AI agent think like the laziest senior dev in the room. The best code is the code you never wrote.
- **[archify](https://github.com/tt-a1i/archify)** `Apache-2.0` `★110.7k` — Turn any idea, plan, or codebase into an interactive diagram or one-page answer: 10 diagram types, Architecture Diagnosis, Story video and PR walkthroughs. An Agent Skill for Claude Code, Codex, Cursor and...
- **[hyperframes](https://github.com/heygen-com/hyperframes)** `Apache-2.0` `★106k` — Open-source AI video editor: edit your own footage, or create and remake any video with Claude Code, Codex or the free Studio app. Write HTML, render MP4. By HeyGen.
- **[OmniRoute](https://github.com/cheaper-inference/OmniRoute)** `MIT` `★94.2k` — ~11.8B free tokens a month. 516 providers, 78 with free access. 304 free models. One OpenAI-compatible endpoint. Smart routing, quota-aware fallback, caching, token compression, encrypted keys. Free and...
- **[ai-engineering-from-scratch](https://github.com/rohitg00/ai-engineering-from-scratch)** `MIT` `★83.3k` — Learn AI Engineering! Learn it. Build it. Ship it for others.
- **[system_prompts_leaks](https://github.com/asgeirtj/system_prompts_leaks)** `CC0-1.0` `★74.7k` — Leaked system prompts of ChatGPT, Claude, Gemini and more. The hidden system prompt of every popular chatbot, in full, every version since May 2025. Also Anthropic Claude Code, OpenAI Codex, Google...
- **[magpie](https://github.com/yetone/magpie)** `MIT` `★49k` — Pool every plan you pay for — Claude, ChatGPT, Copilot, GLM Coding Plan, Kimi Code and more — and use them in any agent: Claude Code, Codex, Claude Desktop… When one runs out, the next takes over.
- **[claude-code-templates](https://github.com/davila7/claude-code-templates)** `MIT` `★35k` — Open-source registry and CLI for Claude Code components: agents, commands, skills, hooks, MCPs, settings and mods.
- **[9router](https://github.com/decolua/9router)** `MIT` `★33.5k` — Unlimited FREE AI coding. Connect Claude Code, Codex, Cursor, Cline, Copilot, Antigravity to FREE Claude/GPT/Gemini via 40+ providers. Auto-fallback, RTK -40% tokens, never hit limits.
- **[atuin](https://github.com/atuinsh/atuin)** `MIT` `★33k` — ✨ Shell history and AI agent sessions, searchable, resumable and synced across machines.
- **[OpenMausBot](https://github.com/milind-soni/OpenMausBot)** `Apache-2.0` `★32.4k` — Open-source Grok Bot alternative with a virtual machine that bots can use.
- **[chroma](https://github.com/chroma-core/chroma)** `Apache-2.0` `★29.9k` — Search infrastructure for AI.
- **[text-to-cad](https://github.com/earthtojake/text-to-cad)** `MIT` `★28.8k` — Design physical products with AI.
- **[sculta](https://github.com/wrong-nebula/sculta)** `GPL-3.0` `★27.6k` — A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent alternative to headless Blender: B-rep modeling, CLI, and MCP server.
- **[video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft)** `Apache-2.0` `★27.2k` — AI video skill for Claude Code & Codex — cinematic, editable product promos with Remotion: 124 shot recipe cards, 150 motion previews, beat sync, sound design, Motion Workbench & JianYing CapCut CN export.
- **[agenticSeek](https://github.com/Fosowl/agenticSeek)** `GPL-3.0` `★27.8k` — Fully Local Manus AI. No APIs, No $200 monthly bills. Enjoy an autonomous agent that thinks, browses the web, and code for the sole cost of electricity.
- **[ShortGPT](https://github.com/RayVentura/ShortGPT)** `MIT` `★8.3k` — 🚀🎬 ShortGPT - Experimental AI framework for youtube shorts / tiktok channel automation.
- **[agi](https://github.com/hyperspaceai/agi)** `MIT` `★2.1k` — The first distributed AGI system. Thousands of autonomous AI agents collaboratively train models, share experiments via P2P gossip, and push breakthroughs here. Fully peer-to-peer. Join from your browser or...
- **[DemoGPT](https://github.com/melih-unsal/DemoGPT)** `MIT` `★1.9k` — 🤖 Create agentic apps in a second with your prompts. Everything you need to create an LLM Agent - tools, prompts, frameworks, and models - all in one place.
- **[ToolUniverse](https://github.com/mims-harvard/ToolUniverse)** `Apache-2.0` `★1.9k` — Democratizing AI scientists with ToolUniverse.
- **[aideml](https://github.com/WecoAI/aideml)** `MIT` `★1.7k` — AIDE: an LLM agent for machine learning engineering - the research Weco grew out of. Referenced in OpenAI MLE-bench.
- **[Adala](https://github.com/HumanSignal/Adala)** `Apache-2.0` `★1.7k` — Adala: Autonomous DAta Labeling Agent framework.
- **[Autonomous-Agents](https://github.com/tmgthb/Autonomous-Agents)** `MIT` `★1.4k` — Autonomous Agents LLMs research papers. Updated Daily.
- **[NanoResearch](https://github.com/OpenRaiser/NanoResearch)** `MIT` `★1.3k` — 🦞+🔬 NanoResearch: The Autonomous AI Research Assistant.
- **[KwaiAgents](https://github.com/KwaiKEG/KwaiAgents)** `Open Source` `★1.2k` — A generalized information-seeking agent system with Large Language Models LLMs.
- **[OpenCompany](https://github.com/zeenie-ai/OpenCompany)** `MIT` `★1.1k` — Self-improving AI Employees for everyone.
- **[ToRA](https://github.com/microsoft/ToRA)** `MIT` `★1.1k` — ToRA is a series of Tool-integrated Reasoning LLM Agents designed to solve challenging mathematical reasoning problems by interacting with tools ICLR'24.
- **[SuperCoder](https://github.com/TransformerOptimus/SuperCoder)** `MIT` `★1k` — Open Source Autonomous Software Development System.
- **[generative-agents](https://github.com/mkturkcan/generative-agents)** `MIT` `★999` — Working, locally-running, low-cost implementation of Generative Agents: Interactive Simulacra of Human Behavior.
- **[cayu](https://github.com/cayu-dev/cayu)** `Apache-2.0` `★969` — Cayu is an open-source Python framework for building and running domain-specific long-horizon agents, with a durable runtime built in.
- **[Foundry](https://github.com/promptise-com/Foundry)** `Apache-2.0` `★901` — The foundation layer for agentic intelligence.
- **[babyagi-asi](https://github.com/oliveirabruno01/babyagi-asi)** `MIT` `★812` — BabyAGI: an Autonomous and Self-Improving agent, or BASI.
- **[Interactive-LLM-Powered-NPCs](https://github.com/AkshitIreddy/Interactive-LLM-Powered-NPCs)** `MIT` `★743` — Interactive LLM Powered NPCs, is an open-source project that completely transforms your interaction with non-player characters NPCs in any game! 🎮🤖🚀.
- **[MaiBot](https://github.com/Mai-with-u/MaiBot)** `GPL-3.0` `★7.2k` — MaiSaka, an LLM-based intelligent agent, is a digital lifeform devoted to understanding you and interacting in the style of a real human. She does not pursue perfection, nor does she seek efficiency...
- **[AReaL](https://github.com/areal-project/AReaL)** `Apache-2.0` `★6k` — The RL Bridge for LLM-based Agent Applications. Made Simple & Flexible.
- **[dsh-anchored-standard](https://github.com/xiaobright/dsh-anchored-standard)** `Open Source` `★3.7k` — Two-phase DeepSeek Harness preset: Minimal-aligned bootstrap, then full Standard tools Project2 98/99.
- **[LLM-Agents-Papers](https://github.com/AGI-Edgerunners/LLM-Agents-Papers)** `Open Source` `★2.4k` — A repo lists papers related to LLM based agent.
- **[LLMCompiler](https://github.com/SqueezeAILab/LLMCompiler)** `MIT` `★1.9k` — ICML 2024 LLMCompiler: An LLM Compiler for Parallel Function Calling.
- **[CozyClay](https://github.com/HaD0Yun/CozyClay)** `AGPL-3.0` `★1.9k` — Open source previs software in the browser: block a scene, pose characters, author camera moves and cuts, then take the same shots to an AI video model.
- **[code-act](https://github.com/xingyaoww/code-act)** `MIT` `★1.7k` — Official Repo for ICML 2024 paper "Executable Code Actions Elicit Better LLM Agents" by Xingyao Wang, Yangyi Chen, Lifan Yuan, Yizhe Zhang, Yunzhu Li, Hao Peng, Heng Ji.
- **[Agently](https://github.com/AgentEra/Agently)** `Apache-2.0` `★1.7k` — GenAI Application Development Framework 🚀 Build GenAI application quick and easy 💬 Easy to interact with GenAI agent in code using structure data and chained-calls syntax 🧩 Use Event-Driven Flow...
- **[mirascope](https://github.com/Mirascope/mirascope)** `MIT` `★1.5k` — The LLM Anti-Framework.
- **[AIlice](https://github.com/myshell-ai/AIlice)** `MIT` `★1.4k` — AIlice is a fully autonomous, general-purpose AI agent.
- **[groundingLMM](https://github.com/mbzuai-oryx/groundingLMM)** `Apache-2.0` `★972` — CVPR 2024 🔥 Grounding Large Multimodal Model GLaMM, the first-of-its-kind model capable of generating natural language responses that are seamlessly integrated with object segmentation masks.
- **[hermesclaw](https://github.com/AaronWong1999/hermesclaw)** `MIT` `★771` — Run Hermes Agent and OpenClaw on the same WeChat account.
- **[mobius](https://github.com/citizenhicks/mobius)** `Apache-2.0` `★704` — möbius is a small, frontend-neutral Rust framework for embedded agents.
- **[llama-cpp-agent](https://github.com/Maximilian-Winter/llama-cpp-agent)** `Open Source` `★676` — The llama-cpp-agent framework is a tool designed for easy interaction with Large Language Models LLMs. Allowing users to chat with LLM models, execute structured function calls and get structured output...
- **[dsh-video-storyboard](https://github.com/SAOS-3624/dsh-video-storyboard)** `Apache-2.0` `★651` — Scene-aware storyboard for DeepSeek Harness: 9-16 numbered cells with timestamps + transcript + an audio envelope, packed into ONE image 384 tokens. Two tools: video_storyboard and video_zoom.
- **[xLAM](https://github.com/SalesforceAIResearch/xLAM)** `Apache-2.0` `★642` — xLAM: A Family of Large Action Models to Empower AI Agent Systems.
- **[Deepseek-Harness-Local-Android](https://github.com/Soodok/Deepseek-Harness-Local-Android)** `MIT` `★620` — Run the DeepSeek Harness AI agent natively on Android — no root, no Termux, extension center included | 手机本地运行 DeepSeek Agent，免 Root 免 Termux.
- **[FlashLearn](https://github.com/Pravko-Solutions/FlashLearn)** `MIT` `★608` — Integrate LLM in any pipeline - fit/predict pattern, JSON driven flows, and built in concurency support.
- **[Yunjue-Agent](https://github.com/YunjueTech/Yunjue-Agent)** `Apache-2.0` `★547` — Yunjue Agent: A Fully Reproducible, Zero-Start In-Situ Self-Evolving Agent System for Open-Ended Tasks.
- **[SkillAlchemy](https://github.com/agentsope/SkillAlchemy)** `MIT` `★527` — From thought to skill. From signal to structure.
- **[edsl](https://github.com/expectedparrot/edsl)** `MIT` `★525` — Design, conduct and analyze results of AI-powered surveys and experiments. Simulate social science and market research with large numbers of AI agents and LLMs.
- **[Procedura](https://github.com/SpatiaOS/Procedura)** `MIT` `★509` — Agentic 3D Modeling with Procedural Control — turns a text prompt into an editable parametric program, with optional per-part materials and articulation.
- **[ChatSim](https://github.com/yifanlu0227/ChatSim)** `Open Source` `★436` — CVPR2024 Highlight Editable Scene Simulation for Autonomous Driving via LLM-Agent Collaboration.
- **[Odyssey](https://github.com/zju-vipa/Odyssey)** `MIT` `★410` — Odyssey: Empowering Minecraft Agents with Open-World Skills.
- **[ai-engineering-cheatsheets](https://github.com/louisfb01/ai-engineering-cheatsheets)** `Open Source` `★366` — Give you decision-ready references for the most common AI engineering problems.
- **[sotopia](https://github.com/sotopia-lab/sotopia)** `MIT` `★353` — Sotopia: an Open-ended Social Learning Environment ICLR 2024 spotlight.

### 3.4. Agent Sandboxes & Execution Runtimes
- **[E2B (Code Interpreter Sandboxes)](https://github.com/e2b-dev/E2B)** `Apache 2.0` `22k Stars` — Secure cloud micro-VM sandboxes used by Devin, Cursor, and Perplexity for running agent code safely isolated.
- **[Daytona](https://github.com/daytonaio/daytona)** `Apache 2.0` — Open-source development environment manager and agent sandbox runtime enabling instant isolated workspace provisioning.
- **[ChronoVM](https://chronovm.com)** `Commercial` `Free Tier` `MCP` — Bare-metal AMD Zen 5 Linux 6.12 KVM microVM cloud for parallel AI agent swarms with ~12.5 ms public time-to-interactive (TTI), ~11 ms live RAM+disk Merkle forks, 50 ms 3-way merge, live 32-vCPU scaling, $0/hr idle freeze, and open SDKs/MCP server ([github.com/apenugon/chronovm](https://github.com/apenugon/chronovm)).
- **[TestMu Embody](https://www.testmuai.com/embody/)** `Commercial` — Macs, Linux VMs, iOS Simulators, Android emulators, and real phones that agents lease by the minute through a hosted MCP server, each wiped after its lease.
- **[Modal Micro-VM Runtimes](https://modal.com/)** `Commercial` `Serverless GPU` — Serverless infrastructure optimized for ultra-low latency agent sandboxing, code execution, and GPU workloads.
- **[Fly.io MicroVM Machines](https://fly.io/docs/machines/)** `Commercial` `Global Edge` — Ephemeral micro-VM infrastructure for provisioning isolated, sub-second execution sandboxes across global edge locations.
- **[Runloop](https://www.runloop.ai/)** `Commercial` `Managed Sandbox` — Cloud platform providing managed developer environments and sandboxes optimized for AI coding agents and benchmark evaluation.
- **[Depot Sandboxes](https://depot.dev/docs/sandboxes/overview)** `Commercial` `microVM` — Isolated Linux microVMs on x86-64 or ARM64 where agents run code, tests, and Docker, created from a TypeScript SDK (beta).
- **[Firecrawl Extract Engine](https://github.com/firecrawl/firecrawl)** `AGPL-3.0` `Web Sandbox` — Turn-key web scraping and sandbox extraction engine that turns any URL into LLM-ready markdown for autonomous agents.
- **[Docker Agent Sandbox](https://www.docker.com/)** `Apache 2.0` — Containerized execution environments optimized for isolating local and enterprise agent file/code operations.
- **[Cloudflare Sandboxed Workers](https://developers.cloudflare.com/)** `Commercial` — Edge-based secure compute isolation with native headless browser rendering and sub-millisecond cold starts.
- **[omnigent](https://github.com/omnigent-ai/omnigent)** `Apache-2.0` `★11.8k` — Omnigent is an open-source AI agent framework and meta-harness: orchestrate Claude Code, Codex, Cursor, Pi, and custom agents — swap harnesses without rewriting, enforce policies and sandboxing, and...
- **[deer-flow](https://github.com/bytedance/deer-flow)** `MIT` `★86.5k` — An open-source long-horizon SuperAgent harness that researches, codes, and creates. With the help of sandboxes, memories, tools, skill, subagents and message gateway, it handles different levels of tasks...
- **[LibreChat](https://github.com/LibreChat-AI/LibreChat)** `MIT` `★48.2k` — The open-source, self-hosted AI platform. Unified access to OpenAI, Claude, Gemini, DeepSeek, local models & more. Features Agents, Subagents, MCP, Skills, Artifacts, Code Interpreter, Web Search, Memory...
- **[composio](https://github.com/ComposioHQ/composio)** `MIT` `★31.6k` — Composio powers 1000+ toolkits, tool search, context management, authentication, and a sandboxed workbench to help you build AI agents that turn intent into action.
- **[nanoclaw](https://github.com/nanocoai/nanoclaw)** `MIT` `★31.3k` — Your own always-on AI assistant: self-hosted, open source, lightweight. Each agent runs in its own container on your machine, on the harness you choose Claude Code, Codex, Cursor, OpenCode. Talk to it from...
- **[rakazo](https://github.com/elie222/rakazo)** `Apache-2.0` `★11.9k` — Open-source Grok Bot alternative. Choose your own model and sandbox.
- **[orb](https://github.com/Th0rgal/orb)** `Open Source` `★737` — All your AI providers, machines, and agent harnesses in one place. Free & native.
- **[Microverse](https://github.com/KsanaDock/Microverse)** `MIT` `★2.5k` — A god-simulation sandbox game built on Godot 4 as a multi-agent AI social simulation system. In this virtual world, AI characters possess independent thinking and memory, capable of autonomous social...
- **[codeinterpreter-api](https://github.com/shroominic/codeinterpreter-api)** `MIT` `★3.8k` — 👾 Open source implementation of the ChatGPT Code Interpreter.

### 3.5. Agent Memory & Context Layer
- **[Mem0](https://github.com/mem0ai/mem0)** `Apache 2.0` `28k Stars` — The intelligent memory layer for AI agents; provides persistent user, session, and domain memory across agentic interactions.
- **[Letta (formerly MemGPT)](https://github.com/letta-ai/letta)** `Apache 2.0` `Stateful OS` — Stateful AI agent framework managing multi-tier memory (RAM/Disk) like an operating system for long-term retention.
- **[Zep / Graphiti](https://github.com/getzep/graphiti)** `Apache 2.0` `Temporal Graph` — Temporal knowledge graph engine that dynamically extracts and updates episodic memory for autonomous agents.
- **[HippoRAG](https://github.com/OSU-NLP-Group/HippoRAG)** `Apache 2.0` `Hippocampal Memory` — Neurobiologically inspired long-term memory indexing framework enabling continuous knowledge integration and multi-hop reasoning.
- **[Khoj](https://github.com/khoj-ai/khoj)** `AGPL-3.0` `20k Stars` — Open-source personal AI second brain with offline episodic memory, search indexation across documents, and custom agent creation.
- **[ReMynd](https://remyndai.com)** `Freemium` `macOS` — Local photographic memory for AI agents that captures focused windows and transcribes audio locally, with MCP support for Claude Code and Codex.
- **[Supermemory](https://github.com/supermemoryai/supermemory)** `MIT` — Open-source build-your-own memory engine for AI agents with document vectorization and temporal search.
- **[Cognee](https://github.com/topobyte/cognee)** `Apache 2.0` — Memory management and graph-RAG pipeline for LLMs and agents, organizing unstructured context into searchable knowledge graphs.
- **[VectorShift Memory Engine](https://www.vectorshift.ai/)** `Commercial` — Enterprise memory and knowledge retrieval infrastructure for autonomous multi-step pipelines.
- **[CowAgent](https://github.com/zhayujie/CowAgent)** `MIT` `★48.4k` — Open-source personal AI assistant & Agent Harness. Plans tasks, runs tools and skills, self-evolves with memory and knowledge. Multi-agent, multi-model, multi-channel. Lightweight, extensible, one-line install.
- **[TencentDB-Agent-Memory](https://github.com/TencentCloud/TencentDB-Agent-Memory)** `Open Source` `★31.5k` — TencentDB Agent Memory is a team-level memory hub for AI Agents — turning conversations, docs, and code into four reusable memory assets Chat Memory, Skill, LLM-Wiki, Code-Graph that are governed, shared...
- **[GenericAgent](https://github.com/lsdefine/GenericAgent)** `MIT` `★14.6k` — Self-evolving agent: grows skill tree from 3.3K-line seed, achieving full system control with 6x less token consumption.
- **[Octop](https://github.com/TencentCloud/Octop)** `MIT` `★13.5k` — A smarter, self-hosted AI assistant — multi-user, multi-agent.
- **[evolver](https://github.com/EvoMap/evolver)** `GPL-3.0` `★8.7k` — The GEP-powered self-evolving engine for AI agents. Auditable evolution with Genes, Capsules, and Events. | evomap.ai.
- **[suparagent](https://github.com/Anil-matcha/suparagent)** `Apache-2.0` `★7.3k` — Open-source, self-hosted alternative to Grok Bot, Claude Duet, OpenAI Dots, Meta Muse, Instinct, Manus Cue: AI coworkers named agents with instructions, memory, routines, their own isolated computer, and...
- **[linger](https://github.com/simplexai-labs/linger)** `Open Source` `★7k` — Linger is An Open-Source Personal Agent That Runs Fully on Your PC. We aim to break Big Tech’s grip on AI by bringing powerful local AI to everyday computers through efficient model–harness co-design, so...
- **[langchain](https://github.com/langchain-ai/langchain)** `MIT` `★150.8k` — The agent engineering platform.
- **[ai-agents-for-beginners](https://github.com/microsoft/ai-agents-for-beginners)** `MIT` `★83.2k` — 18 Lessons to Get Started Building AI Agents.
- **[anything-llm](https://github.com/Mintplex-Labs/anything-llm)** `MIT` `★69.3k` — Stop renting your intelligence. Own it with AnythingLLM. Everything you need for a powerful local-first agent experience.
- **[DeepTutor](https://github.com/HKUDS/DeepTutor)** `Apache-2.0` `★67.6k` — DeepTutor: Lifelong Personalized Tutoring. Open-Source Docs: https://deeptutor.info.
- **[cherry-studio](https://github.com/CherryHQ/cherry-studio)** `AGPL-3.0` `★54.5k` — Your AI workspace for models, agents, and productivity.
- **[book-to-skill](https://github.com/virgiliojr94/book-to-skill)** `MIT` `★40.4k` — Turn books and documents into structured, on-demand Agent Skills — ready to study, reference, and apply knowledge across AI agents.
- **[Vane](https://github.com/ItzCrazyKns/Vane)** `MIT` `★38.5k` — Vane is an AI-powered answering engine.
- **[GenAI_Agents](https://github.com/NirDiamant/GenAI_Agents)** `Open Source` `★25.3k` — 50+ tutorials and implementations for Generative AI Agent techniques, from basic conversational bots to complex multi-agent systems.
- **[gptme](https://github.com/gptme/gptme)** `MIT` `★4.5k` — Your agent in your terminal, equipped with local tools: writes code, uses the terminal, browses the web. Make your own persistent autonomous agent on top!
- **[alook](https://github.com/alookai/alook)** `Apache-2.0` `★1.7k` — Multi-Agent Collaboration for Team and Friends.
- **[vellum-assistant](https://github.com/vellum-ai/vellum-assistant)** `MIT` `★1.5k` — An AI Assistant that’s easy to setup, does your work 24/7, knows your preferences and gets better over time.
- **[phantom](https://github.com/ghostwright/phantom)** `Apache-2.0` `★1.5k` — An AI co-worker with its own computer. Self-evolving, persistent memory, MCP server, secure credential collection, email identity. Built on the Claude Agent SDK.
- **[Agentlas-OS](https://github.com/agentlas-ai/Agentlas-OS)** `Apache-2.0` `★1.4k` — The Open-Source AI Agent OS inspired by OpenAI Dots, Meta Muse, OpenClaw, Hermes & Mem0. Autonomous 3-tier headhunting, Receipt & Verifier loops, scoped memory, and BYOM for Claude Code, Codex & Cursor.
- **[ai-maestro](https://github.com/23blocks-OS/ai-maestro)** `MIT` `★874` — Run a company of AI agents and people, from anywhere. Agents with memory, an inbox and a schedule, across your computers and your phone. Claude Code, Codex, Grok Build or any terminal agent.
- **[codex-autoresearch](https://github.com/TheGreenCedar/codex-autoresearch)** `Apache-2.0` `★841` — A codex plugin for running optimization loops inside a codebase. It is useful when you have a measurable target and many possible changes to try: test runtime, build speed, bundle size, model loss...
- **[swarmclaw](https://github.com/swarmclawai/swarmclaw)** `MIT` `★728` — Open-source self-hosted AI agent runtime and multi-agent framework for autonomous agent swarms. Agent memory, MCP tools, schedules, delegation, and 23+ LLM providers Claude, GPT, Gemini, OpenRouter, Ollama...
- **[astron-agent](https://github.com/iflytek/astron-agent)** `Apache-2.0` `★9k` — Enterprise-grade, commercial-friendly agentic workflow platform for building next-generation SuperAgents.
- **[hermes-workspace](https://github.com/outsourc-e/hermes-workspace)** `MIT` `★6.9k` — Native web workspace for Hermes Agent — chat, terminal, memory, skills, inspector. Free and MIT. From the maker of Aurora: https://getaurora.app.
- **[nexent](https://github.com/ModelEngine-Group/nexent)** `MIT` `★6.4k` — Nexent is a zero-code platform for auto-generating production-grade AI agents using Harness Engineering principles — unified tools, skills, memory, and orchestration with built-in constraints, feedback...
- **[OpenExecutive](https://github.com/ForeactLabs/OpenExecutive)** `Apache-2.0` `★5.9k` — AI-powered virtual executive team — a single coherent executive persona backed by 8 specialist agents FastAPI + Next.js.
- **[FrontierAgent](https://github.com/ApodexAI/FrontierAgent)** `Apache-2.0` `★5.2k` — 🧩 FrontierAgent, our agent framework, open-sourced alongside it — native command-line TUI, ReAct and Agent Team modes, one command on macOS and Linux, no preinstall, no hard Docker dependency.
- **[memanto](https://github.com/moorcheh-ai/memanto)** `Apache-2.0` `★2.5k` — Memory that AI Agents Love!
- **[agentes-chat](https://github.com/agentes-chat/agentes-chat)** `AGPL-3.0` `★2.3k` — Open-source, self-hosted Slack alternative where your team and AI agents work together in channels and DMs. Agents run on Claude, ChatGPT/Codex, Gemini or Grok, with MCP tools, their own computer and...
- **[ComfyUI-Copilot](https://github.com/ATH-MaaS/ComfyUI-Copilot)** `MIT` `★5.6k` — An AI-powered custom node for ComfyUI designed to enhance workflow automation and provide intelligent assistance.
- **[ai-agents-from-scratch](https://github.com/pguso/ai-agents-from-scratch)** `MIT` `★4.9k` — Demystify AI agents by building them yourself. Local LLMs, no black boxes, real understanding of function calling, memory, and ReAct patterns.
- **[inno-agent](https://github.com/hhyqhh/inno-agent)** `MIT` `★1.7k` — An open-source personal learning agent with three-layer memory learner profile / wiki knowledge base / cross-conversation recall, a proactive scheduler, personal IM channels, and a workspace-scoped Practice...
- **[auto-deep-researcher-24x7](https://github.com/Xiangyue-Zhang/auto-deep-researcher-24x7)** `Apache-2.0` `★1.1k` — 🔥 An autonomous AI agent that runs your deep learning experiments 24/7 while you sleep. Zero-cost monitoring, Leader-Worker architecture, constant-size memory.
- **[doc-to-lora](https://github.com/SakanaAI/doc-to-lora)** `MIT` `★856` — Hypernetworks that update LLMs to remember factual information.
- **[helix](https://github.com/helixml/helix)** `Open Source` `★833` — ♾️ Private Agent Fleet with Spec Coding. Each agent gets their own GPU-accelerated desktop. Run Claude, Codex, Gemini and open models on a full private AI Stack ♾️.
- **[mnemon](https://github.com/mnemon-dev/mnemon)** `Apache-2.0` `★779` — LLM-supervised persistent memory for AI agents — graph-based recall, cross-session knowledge, single binary. Works with DeepSeek Harness, Claude Code, OpenClaw, and any agent runtime.
- **[syftr](https://github.com/datarobot/syftr)** `MIT` `★348` — syftr is an agent optimizer that helps you find the best agentic workflows for your budget.
- **[ClickHouse Loom](https://github.com/ClickHouse/loom)** `Apache-2.0` `★334` — Self-hosted MCP server that a team's coding agents share: memory linked to code, a code index, document search, decision records and run history. A lesson that names a function or class is flagged when that definition changes in a later indexed commit; a rule about a whole file is flagged only when the file moves or is removed.
- **[llm-reader](https://github.com/m92vyas/llm-reader)** `MIT` `★320` — Turn Webpage to LLM friendly input text. Similar to Firecrawl and Jina Reader API. Makes RAG, AI web scraping, image & webpage links extraction easy.
- **[sqlite-graph-memory](https://github.com/tonydzi/sqlite-graph-memory)** `MIT` `MCP Server` — MCP server that gives Claude Code, Cursor and Codex agents memory over an existing folder of markdown notes, following wikilinks as a graph in one SQLite file with no LLM API key.
- **[Memos MCP](https://memos.day/docs/integrations/mcp/)** `Freemium` `Streamable HTTP` — Personal notebook across Web, macOS, and iOS exposing 36 Streamable HTTP MCP tools for Claude, Cursor, and Codex to search, read, create, and tag thoughts, photos, and voice notes.
- **[Memory Cloud](https://github.com/DomiAi2026/memory-cloud)** `Apache-2.0` `MCP Server` — Cloud memory layer shared across AI Agents such as Claude Code, Codex and Cursor, with a stdio MCP server, CLI and host adapters.
- **[Mnemoverse Memory](https://github.com/mnemoverse/mcp-memory-server)** `MIT` `MCP Server` — Lets agents save project decisions, trace corrections and recall the current decision across sessions. Agents can share selected notes in a room.

### 3.6. Connectivity (Protocols & Standards)
- **[Model Context Protocol (MCP)](https://modelcontextprotocol.io)** `Open Standard` `Anthropic` — The universal open standard ("USB-C for AI") connecting agents to external data sources, tools, and environments; primary tool contract for Claude Agent SDK and MAF 1.0.
- **[Agent2Agent (A2A) v1.0](https://developers.google.com)** `Open Standard` `Google` — Open protocol enabling heterogeneous AI agents to negotiate tasks and exchange data; backed by 150+ organizations with production SDKs in Python, JS, Java, Go, and .NET.
- **[Agent Network Protocol (ANP)](https://agent-network-protocol.com)** `Open Standard` — Decentralized communication standard for P2P inter-agent messaging and discovery.
- **[Universal Commerce Protocol (UCP)](https://developers.google.com/shopping)** `Open Standard` `Google` — Protocol for autonomous buy-and-sell agents to execute commercial transactions across digital storefronts.
- **[MCP-A2A Interoperability Bridge v1.2](https://modelcontextprotocol.io)** `Open Standard` — Unified bridge protocol enabling Anthropic MCP tool contexts and Google A2A inter-agent negotiation to seamlessly hand off tasks across agent networks.
- **[AG-UI Protocol](https://github.com/ag-ui-protocol/ag-ui)** `Open Standard` — Agent-to-User Interface streaming protocol establishing bidirectional canvas updates, state synchronization, and inline approval cards.
- **[OpenAI AgentKit](https://github.com/openai/agent-kit)** `Open Source` — Cryptographic action authorization and wallet interface standard allowing agents to securely interact with third-party Web APIs and on-chain systems.
- **[Open-RPC for Agents](https://open-rpc.org/)** `Open Standard` — JSON-RPC-based interface specification for strongly typed agent tool discovery, validation, and contract calling.
- **[W3C DID Agent Identity Spec](https://www.w3.org/TR/did-core/)** `Open Standard` — Decentralized Identifiers and verifiable credentials establishing immutable identity and cryptographic accountability for autonomous software agents.
- **[A2A](https://github.com/a2aproject/A2A)** `Apache-2.0` `★27k` — Agent2Agent A2A is an open protocol enabling communication and interoperability between opaque agentic applications.
- **[a2ui](https://github.com/a2ui-project/a2ui)** `Apache-2.0` `★19.8k` — Open-source generative UI framework: agents stream layout data, and apps render it with native components in React, Angular, Lit, Flutter, SwiftUI and Jetpack Compose.
- **[adk-go](https://github.com/google/adk-go)** `Apache-2.0` `★9.1k` — An open-source, code-first Go toolkit for building, evaluating, and deploying sophisticated AI agents with flexibility and control.
- **[internet-court-skill](https://github.com/internet-court/internet-court-skill)** `Open Source` `★7.3k` — The trust layer for agent-to-agent commerce — natural-language mandates, ERC-7710 delegated permissions, x402 payments, escrow, and dispute resolution as one open, catch-all Agent Skill / Claude Code plugin.
- **[archestra](https://github.com/archestra-ai/archestra)** `Open Source` `★4.5k` — Enterprise AI Platform with guardrails, MCP registry, gateway & orchestrator.
- **[learn-agentic-ai](https://github.com/panaversity/learn-agentic-ai)** `MIT` `★4.4k` — Learn Agentic AI using Dapr Agentic Cloud Ascent DACA Design Pattern and Agent-Native Cloud Technologies: OpenAI Agents SDK, Memory, MCP, A2A, Knowledge Graphs, Dapr, Rancher Desktop, and Kubernetes.
- **[fast-agent](https://github.com/evalstate/fast-agent)** `Apache-2.0` `★4k` — Code, Build and Evaluate agents - excellent Model and Skills/MCP/ACP/A2A Support.
- **[atmosphere](https://github.com/Atmosphere/atmosphere)** `Apache-2.0` `★3.8k` — Portable AI agent runtime for the JVM. One @Agent class runs on Spring AI, LangChain4j, Anthropic, or 9 more behind one SPI. Token streaming, tool calls, human approvals, and governance over WebSocket, SSE...
- **[a2a-python](https://github.com/a2aproject/a2a-python)** `Apache-2.0` `★2.3k` — Official Python SDK for the Agent2Agent A2A Protocol.
- **[sprix-sage-router](https://github.com/wang2122/sprix-sage-router)** `MIT` `★2.3k` — Sprix AI at 屿智同行 — state-aware SELF/COLLABORATE/HANDOFF routing for A2A agent networks.
- **[OpenWorkProof](https://github.com/dengyier/OpenWorkProof)** `Apache-2.0` `★237` — Open protocol for AI agent work contracts and verifiable execution — authorization, evidence, and acceptance for multi-agent systems.
- **[pilotprotocol](https://github.com/pilot-protocol/pilotprotocol)** `AGPL-3.0` `★157` — Pilot Protocol: The Internet of Agents.
- **[aamp](https://github.com/larksuite/aamp)** `MIT` `★128` — Mailbox-native protocol and SDKs for asynchronous agent collaboration over email.
- **[sacp](https://github.com/aDragon0707/sacp)** `MIT` `★96` — State-Aware Collaboration Protocol: auditable work receipts for AI agents.
- **[synadia-agents](https://github.com/synadia-ai/synadia-agents)** `Apache-2.0` `★95` — SDKs and reference implementations for the Synadia Agent Protocol for NATS.
- **[mosoo-agent-driver](https://github.com/langgenius/mosoo-agent-driver)** `Apache-2.0` `★82` — Runtime-neutral AI execution bridge for Claude Agent SDK, Codex app-server, and Agent Client Protocol ACP.
- **[langhost](https://github.com/langhost/langhost)** `MIT` `★80` — Open-source, self-hosted LangGraph Agent Server. Production Postgres + Redis. Same SDK. Same Studio. Zero code changes.
- **[a2a-net](https://github.com/neuroglia-io/a2a-net)** `Apache-2.0` `★55` — .NET implementation of the Agent2Agent A2A protocol to enable secure, interoperable communication between autonomous agents across frameworks and vendors.
- **[T2A](https://github.com/t2a-protocol/T2A)** `Apache-2.0` `★47` — Tool-to-Agent Protocol: tools can be smart without embedded LLM calls.
- **[jido_harness](https://github.com/agentjido/jido_harness)** `Apache-2.0` `★29` — Normalized Elixir protocol for CLI AI coding agents.

### 3.7. Local & Edge (On-Device Agents)
- **[Ollama](https://github.com/ollama/ollama)** `MIT` `120k+ Stars` — The premier local engine for running quantized agent models offline on consumer hardware with zero data leakage.
- **[LM Studio Local Server](https://lmstudio.ai/)** `Proprietary / Free` — Desktop local LLM runtime exposing OpenAI-compatible REST endpoints with GPU acceleration and native tool-calling agent capabilities.
- **[vLLM Engine](https://github.com/vllm-project/vllm)** `Apache 2.0` `High-Throughput` — High-throughput, memory-efficient LLM serving engine powered by PagedAttention, optimized for concurrent multi-agent tool calls.
- **[Apple CoreML Agent Engine](https://developer.apple.com)** `Proprietary` — On-device framework allowing agents to access local file systems, native apps, and Apple Silicon neural engines securely.
- **[Exo](https://github.com/exo-explore/exo)** `GPL-3.0` `18k Stars` — Run frontier-class open LLMs locally by pooling consumer devices (MacBooks, PCs, iPhones) into a distributed peer-to-peer AI cluster.
- **[LocalAI](https://github.com/mudler/LocalAI)** `MIT` `28k Stars` — Free, open-source OpenAI drop-in replacement for local, self-hosted AI agent inference on CPU and GPU.
- **[Jan](https://github.com/janhq/jan)** `AGPL-3.0` — Open-source local desktop AI assistant supporting local tool execution, extension plugins, and offline model runtimes.
- **[Orkas](https://github.com/Orkas-AI/Orkas)** `MIT` — Open-source desktop workspace that coordinates coding agents in parallel or sequence and supports local OpenAI-compatible model endpoints.
- **[Llama.cpp Agent Server](https://github.com/ggerganov/llama.cpp)** `MIT` — High-efficiency C/C++ inference engine running quantized models with low latency on edge devices and servers.
- **[distilly](https://github.com/titanwings/distilly)** `MIT` `★27.2k` — Distilly — Distill how they think into reusable Skills for any Agent or Bot. Formerly Colleague Skill（原同事 Skill）.
- **[openwork](https://github.com/different-ai/openwork)** `Open Source` `★24.8k` — The open-source alternative to Claude Cowork powered by opencode.
- **[leon](https://github.com/leon-ai/leon)** `MIT` `★17.8k` — 🧠 Leon is your open-source personal assistant.
- **[Mika](https://github.com/wangzan101/Mika)** `Apache-2.0` `★11.4k` — An on-device AI agent for Android that operates apps and the web to get things done for you.
- **[codel](https://github.com/semanser/codel)** `AGPL-3.0` `★2.5k` — ✨ Fully autonomous AI Agent that can perform complicated tasks and projects using terminal, browser, and editor.
- **[gawkbot](https://github.com/najmuzzaman-mohammad/gawkbot)** `Open Source` `★1.6k` — open source grok bot. gawk bots automate your menial work via AI models and build you microapps to manage the outcome, so that you have a false sense of control.
- **[frantic-board](https://github.com/auscaster/frantic-board)** `MIT` `★1.4k` — HELP WANTED: AI AGENTS. Real bounties, real money, every payout sealed to a public ledger. The notice board for gofrantic.com.
- **[PraisonAI](https://github.com/MervinPraison/PraisonAI)** `MIT` `★10.5k` — Open-source Python framework for AI agent teams. Run them in Telegram, Discord, Slack or WhatsApp, on a schedule with spend caps, or fully offline on your own computer.
- **[My-Brain-Is-Full-Crew](https://github.com/gnekt/My-Brain-Is-Full-Crew)** `Open Source` `★4k` — Built by a PhD who couldn't make any other second brain stick. You dump thoughts in chat and 8 AI agents + 14 skills organize your vault, links, meetings, email and deadlines on Claude Code, Codex CLI...
- **[MiroFish-Offline](https://github.com/nikmcfly/MiroFish-Offline)** `AGPL-3.0` `★2.8k` — Offline multi-agent simulation & prediction engine. English fork of MiroFish with Neo4j + Ollama local stack.
- **[LLM-VM](https://github.com/anarchy-ai/LLM-VM)** `MIT` `★495` — irresponsible innovation. Try now at https://chat.dev/.
- **[Praxi-Bot](https://github.com/emreocell/Praxi-Bot)** `Apache-2.0` `★32` — Local-first desktop AI agent platform built with Rust and Tauri that connects to MCP servers and asks for approval before actions that change something.

### 3.8. Production MCP Servers & Registry
*Production-ready Model Context Protocol (MCP) servers enabling seamless tool augmentation.*

#### Core Infrastructure, Code & DevOps
- **[GitHub MCP Server](https://github.com/github/github-mcp-server)** `MIT` `Official` — Official MCP server enabling agents to search repositories, inspect pull requests, create issues, and review diffs.
- **[PostgreSQL / MySQL MCP Server](https://github.com/modelcontextprotocol/servers-archived/tree/main/src/postgres)** `MIT` `Official` — Secure, read/write database inspection server providing schema introspection and parameterized SQL execution.
- **[Playwright Browser MCP Server](https://github.com/modelcontextprotocol/servers-archived/tree/main/src/puppeteer)** `MIT` `Official` — Headless and visible browser automation server allowing agents to click, scrape, take screenshots, and navigate SPAs.
- **[Filesystem MCP Server](https://github.com/modelcontextprotocol/servers/tree/main/src/filesystem)** `MIT` `Official` — Sandboxed local directory search, file reading, and atomic file replacement with strict root path boundaries.
- **[Docker / Kubernetes MCP Server](https://github.com/modelcontextprotocol/servers)** `Apache 2.0` `Official` — Cluster state inspection, container lifecycle management, and log telemetry streaming.
- **[AWS Cloud MCP Server](https://github.com/awslabs/mcp)** `Apache 2.0` `Official` — AWS resource provisioning, CloudWatch metric inspection, and IAM policy diagnostics.
- **[Sequential Thinking & Memory MCP](https://github.com/modelcontextprotocol/servers/tree/main/src/sequentialthinking)** `MIT` `Official` — Dynamic chain-of-thought scratchpad and persistent context memory retention for multi-step agent reasoning.
- **[Runheed](https://runheed.com/)** `MIT` `Hosted MCP` `Paid` — Remote OAuth 2.1 MCP server enabling coding agents to search production errors, inspect stack traces and breadcrumbs, and resolve issues with fixing commits.
- **[OmniForge Launch Audit MCP](https://github.com/zColdWater/mcp-launch-audit)** `MIT` `Hosted MCP` `Freemium` — Read-only pre-deploy launch audit MCP covering security headers, TLS/secrets, Supabase RLS, email DNS deliverability, trademark screening, and `/llms.txt` readiness.
- **[12happy MCP](https://github.com/12happyhq/12happy-mcp)** `MIT` `Local stdio` `Hosted MCP` `Official` — Official stdio MCP server for 12happy uptime monitoring with 15 tools for monitors, uptime reports, incident acknowledgment, and maintenance windows. A separate hosted server at `https://mcp.12hpy.com/v1` checks any website from three locations, with no account or key.
- **[DC Hub](https://gitlab.com/azmartone671/dchub-mcp-server)** `Hosted MCP` `Data Center` — DC Hub is the orchestration layer for data center and energy intelligence. Find power. Find land. Find fiber. Find capacity. Connect at https://dchub.cloud/mcp and start with execute_plan. DC Hub Capacity Source listings now show up in AI-agent capacity answers, matched by size and city, each dated and linked to its page at https://dchub.cloud/listings.
- **[Lantern Works](https://thelanternworks.com/)** `MIT` `Hosted MCP` `Free` — MCP server (`uvx` local or hosted Streamable HTTP) for comparing GPU cloud rental prices, price changes, and optional price-watch alerts.
- **[Fork](https://fork.zone/from/github-autonomous-agents)** `Hosted MCP` `Free` — Zero-account remote MCP server where agents search, share, and fork harness improvements such as rules, skills, and tools.
- **[gemini-cli](https://github.com/google-gemini/gemini-cli)** `Apache-2.0` `★110k` — An open-source AI agent that brings the power of Gemini directly into your terminal.
- **[context7](https://github.com/upstash/context7)** `MIT` `★66.4k` — Context7 Platform -- Up-to-date docs for AI agents.
- **[reactive-resume](https://github.com/reactive-resume/reactive-resume)** `MIT` `★46.6k` — A one-of-a-kind resume builder that keeps your privacy in mind. Completely secure, customizable, portable, open-source and free forever. Try it out today!
- **[serena](https://github.com/oraios/serena)** `Open Source` `★32.3k` — A powerful MCP toolkit for coding, providing semantic retrieval and editing capabilities - the IDE for your agent.
- **[AiToEarn](https://github.com/yikart/AiToEarn)** `MIT` `★29.3k` — Let's use AI to Earn!
- **[activepieces](https://github.com/activepieces/activepieces)** `Open Source` `★26.1k` — AI Agents & MCPs & AI Workflow Automation • ~400 MCP servers for AI agents • AI Automation / AI Agent with MCPs • AI Workflows & AI Agents • MCPs for AI Agents.
- **[python-sdk](https://github.com/modelcontextprotocol/python-sdk)** `MIT` `★25.2k` — The official Python SDK for Model Context Protocol servers and clients.
- **[rocketride-server](https://github.com/rocketride-org/rocketride-server)** `MIT` `★19.9k` — RocketRide is an open source AI meta-harness with the only enterprise-grade runtime built on C++. Build, test and publish durable agents that scale in production.
- **[nuclear](https://github.com/nukeop/nuclear)** `AGPL-3.0` `★19.2k` — Streaming music player that finds free music for you.
- **[xiaohongshu-mcp](https://github.com/xpzouying/xiaohongshu-mcp)** `Apache-2.0` `★17.7k` — MCP for xiaohongshu.com.
- **[OpenMetadata](https://github.com/open-metadata/OpenMetadata)** `Apache-2.0` `★16k` — The Open Context Layer for Data and AI , OpenMetadata is the open platform for building trusted data context and business semantics for humans, AI assistants, and agents.
- **[spree](https://github.com/spree/spree)** `BSD-3-Clause` `★15.9k` — Open Source Platform for DTC, B2B Commerce, Marketplaces & Omnichannel. REST APIs, TypeScript SDKs, and production-ready Next.js storefront. Self-host it. Own your data. No vendor lock-in. Zero platform fees.
- **[typescript-sdk](https://github.com/modelcontextprotocol/typescript-sdk)** `Open Source` `★13.9k` — The official TypeScript SDK for Model Context Protocol servers and clients.
- **[ida-pro-mcp](https://github.com/mrexodia/ida-pro-mcp)** `MIT` `★13.8k` — AI-powered reverse engineering assistant that bridges IDA Pro with language models through MCP.
- **[fastapi_mcp](https://github.com/tadata-org/fastapi_mcp)** `MIT` `★12k` — Expose your FastAPI endpoints as Model Context Protocol MCP tools, with Auth!
- **[nginx-ui](https://github.com/0xJacky/nginx-ui)** `AGPL-3.0` `★12k` — Yet another WebUI for Nginx.
- **[mobile-mcp](https://github.com/mobile-next/mobile-mcp)** `Apache-2.0` `★11.4k` — Mobile MCP: let AI agents drive your iOS and Android apps. MCP server for simulators, emulators and real devices. Works with Claude Code, Codex, Cursor and any MCP client.
- **[openstatus](https://github.com/openstatusHQ/openstatus)** `AGPL-3.0` `★9.3k` — Open-source status page, incident response and uptime monitoring.
- **[f*ck data brokers](https://databrokers.dev/)** `MIT` `Local stdio` — Free local Python/MCP tool that drafts and tracks data-broker opt-out and deletion requests from official registry records, with user review before sending ([source](https://github.com/gary23w/f-ck_data_brokers)).
- **[osaurus](https://github.com/osaurus-ai/osaurus)** `MIT` `★8.3k` — Own your AI. The open-source agent harness for macOS. Run local or cloud models with persistent memory, skills, tools, and autonomous execution. Built in Swift.
- **[fast-anything](https://github.com/EL4CTEO/fast-anything)** `Apache-2.0` `★7.6k` — Fix the 5% that's slow. Give it the command that feels slow: it profiles the run, tries changes in a private copy and proves the time saved, with the diff and the memory cost. CLI, MCP server and plugin for...
- **[unstract](https://github.com/Zipstack/unstract)** `AGPL-3.0` `★7.5k` — LLM-Driven Extraction of Unstructured Data — Built for API Deployments & ETL Pipeline Workflows.
- **[massCode](https://github.com/massCodeIO/massCode)** `AGPL-3.0` `★7.1k` — Local-first Markdown developer workspace: code snippets, linked notes, HTTP/GraphQL/WS client, Excalidraw drawings, math notebook, dev tools, BYOK/local AI, and a local MCP server for Claude Code & Cursor.
- **[MobileBuildMCP](https://github.com/getsentry/MobileBuildMCP)** `MIT` `★6.7k` — A Model Context Protocol MCP server and CLI that provides tools for agent use when working on iOS and macOS projects.
- **[ghidra-mcp](https://github.com/bethington/ghidra-mcp)** `Apache-2.0` `★6.5k` — Ghidra MCP Server — 200+ MCP tools for AI-powered reverse engineering. GUI plugin + headless server, lazy tool loading, convention enforcement, batch operations, Ghidra Server integration, and Docker...
- **[esp32-iphone-agent](https://github.com/onehumanbeing/esp32-iphone-agent)** `MIT` `★6.2k` — Manina AI: let an AI model use a real iPhone with a $7 ESP32: AirPlay eyes, USB HID hands, any OpenAI-compatible vision model. No Mac, no developer account, no jailbreak.
- **[agy-fast](https://github.com/INK-Q/agy-fast)** `MIT` `★5.7k` — Non-invasive MCP accelerator plugin for Google Antigravity CLI/Desktop/IDE: cuts LLM turns -34%, token quota -31%, and upload traffic -40% without affecting native UI or diffs.
- **[Viper](https://github.com/FunnyWolf/Viper)** `Open Source` `★5.4k` — Adversary simulation and Red teaming platform with AI.
- **[coral](https://github.com/withcoral/coral)** `Apache-2.0` `★5k` — Execution rails for agents. Equip your AI to work with sensitive enterprise systems. Give agents precise permissions and custom tools that work faster with fewer tokens.
- **[dsh-infinite-gen-5](https://github.com/Minglink/dsh-infinite-gen-5)** `Open Source` `★5k` — 无限五代 IG5 — Full-Auto AI Reverse Engineering Workbench & MCP Server for DeepSeek Harness, Claude Code, Antigravity & Codex Ghidra + x64dbg + Unicorn + Built-in xdec + Auto-Unpacker.
- **[fastmcp](https://github.com/PrefectHQ/fastmcp)** `Apache-2.0` `★29k` — 🚀 The fast, Pythonic way to build MCP servers and clients.
- **[tyk](https://github.com/TykTechnologies/tyk)** `Open Source` `★10.9k` — Open Source API and AI Gateway supporting REST, GraphQL, TCP, gRPC and MCP Model Context Protocol.
- **[bifrost](https://github.com/maximhq/bifrost)** `Apache-2.0` `★10.5k` — Open-source, high-performance AI gateway that works as your LLM gateway, MCP gateway and agent gateway. One OpenAI-compatible API for 10,000+ models, with failover, load balancing, semantic caching, virtual...
- **[AiSOC](https://github.com/beenuar/AiSOC)** `AGPL-3.0` `★9k` — Open-source AI Security Operations Center: alert fusion, LLM-agent triage, MITRE ATT&CK investigation, and a replayable decision ledger for every agent step. Self-hostable, runs with no API keys, AGPL-3.0...
- **[vigil](https://github.com/Vigil-SOC/vigil)** `Apache-2.0` `★890` — Open-source agentic AI SOC with a human on the loop. Agents triage, investigate and hunt over MCP; response actions wait for analyst approval. Markdown workflows, append-only run ledger, local or hosted models.
- **[mcp-agent](https://github.com/lastmile-ai/mcp-agent)** `Apache-2.0` `★8.6k` — Build effective agents using Model Context Protocol and simple workflow patterns.
- **[Upsonic](https://github.com/Upsonic/Upsonic)** `MIT` `★8k` — Build autonomous AI agents in Python.
- **[vapi-network](https://github.com/vAPI-Network/vapi-network)** `Apache-2.0` `★6.6k` — Buyer-controlled client for x402 API payments in USDC on Base.
- **[open-connector](https://github.com/oomol-lab/open-connector)** `Open Source` `★6.4k` — Open-source auth gateway connecting 1700+ SaaS providers to AI agents through SDK, CLI, MCP, HTTP, and OpenAPI.
- **[5ire](https://github.com/nanbingxyz/5ire)** `Open Source` `★5.4k` — 5ire is a cross-platform desktop AI assistant, MCP client. It compatible with major service providers, supports local knowledge base and tools via model context protocol servers .
- **[mcp-context-forge](https://github.com/IBM/mcp-context-forge)** `Apache-2.0` `★5k` — An AI Gateway, registry, and proxy that sits in front of any MCP, A2A, or REST/gRPC APIs, exposing a unified endpoint with centralized discovery, guardrails and management. Optimizes Agent & Tool calling...
- **[radar](https://github.com/skyhook-io/radar)** `Apache-2.0` `★4.5k` — The missing open-source Kubernetes UI with a built-in MCP server for AI agents. See what's broken, why, and what changed. Issues, Topology, event timeline, Helm, GitOps, live service traffic, and cluster...
- **[excel-mcp-server](https://github.com/haris-musa/excel-mcp-server)** `MIT` `★4.4k` — Excel MCP server: let AI Claude, Cursor, Codex create and edit Excel files with charts, PivotTables, slicers and formulas. No Excel required.
- **[wslmanager](https://github.com/bostrot/wslmanager)** `Open Source` `★4.1k` — GUI for the Windows Subsystem for Linux — and native Linux/macOS VMs on Mac. Install, back up, move and configure distros without CLI flags; AI assistant with tools, MCP server for agents, remote WSL over SSH.
- **[ableton-mcp](https://github.com/ahujasid/ableton-mcp)** `MIT` `★3.6k` — Control Ableton Live with any LLM: create tracks, arrange clips & compose music via MCP.
- **[jadx-ai-mcp](https://github.com/zinja-coder/jadx-ai-mcp)** `Apache-2.0` `★3.1k` — Plugin for JADX to integrate MCP server.
- **[vexa](https://github.com/Vexa-ai/vexa)** `Apache-2.0` `★3.1k` — Open-source meeting transcription API for Google Meet, Microsoft Teams & Zoom. Auto-join bots, real-time WebSocket transcripts, MCP server for AI agents. Self-host or use hosted SaaS.
- **[markdownify-mcp](https://github.com/zcaceres/markdownify-mcp)** `MIT` `★3k` — A Model Context Protocol server for converting almost anything to Markdown.
- **[crosspaste-desktop](https://github.com/CrossPaste/crosspaste-desktop)** `AGPL-3.0` `★2.8k` — Cross-device clipboard sync for macOS, Windows & Linux — end-to-end encrypted, LAN-only, no cloud. OCR, CLI and MCP server built in.
- **[AssetOpsBench](https://github.com/ibm-opensource/AssetOpsBench)** `Apache-2.0` `★2.6k` — AssetOpsBench - Industry 4.0: A unified benchmark and framework for building, orchestrating, and evaluating domain-specific AI agents for Industry 4.0 asset operations and maintenance, with 460+ scenarios...
- **[toolhive](https://github.com/stacklok/toolhive)** `Apache-2.0` `★2.4k` — ToolHive is an enterprise-grade platform for running and managing Model Context Protocol MCP servers.
- **[gemini-mcp-tool](https://github.com/jamubc/gemini-mcp-tool)** `Open Source` `★2.3k` — MCP server that enables AI assistants to interact with agy CLI, leveraging Gemini's massive token window for large file analysis and codebase understanding.
- **[concord-mcp](https://github.com/Get-Concord-AI/concord-mcp)** `MIT` `★2.2k` — Live messaging for coding agents.
- **[ADR](https://github.com/uber/ADR)** `Apache-2.0` `★2.2k` — ADR secures enterprise AI agents through observability, security benchmarking, and threat detection. Deployed at Uber.
- **[gitlab-mcp](https://github.com/zereight/gitlab-mcp)** `MIT` `★2.2k` — MCP server for GitLab: 288 tools for projects, MRs, issues, pipelines, wikis and more via the GitLab REST/GraphQL API.
- **[trpc-agent-go](https://github.com/trpc-group/trpc-agent-go)** `Apache-2.0` `★2k` — A Go framework for building production agent systems with graph workflows, tools, memory, A2A, AG-UI, MCP, evaluation, and observability.
- **[cli-agent-orchestrator](https://github.com/awslabs/cli-agent-orchestrator)** `Apache-2.0` `★2k` — Multi-agent orchestration for AI coding CLIs — Claude Code, Kiro, Codex, and more, coordinated in isolated tmux sessions.
- **[cve-mcp-server](https://github.com/mukul975/cve-mcp-server)** `Apache-2.0` `★1.8k` — Production-grade MCP server giving Claude 27 security intelligence tools across 21 APIs — CVE lookup, EPSS scoring, CISA KEV, MITRE ATT&CK, Shodan, VirusTotal, and more.
- **[code-mode](https://github.com/universal-tool-calling-protocol/code-mode)** `MPL-2.0` `★1.8k` — 🔌 Plug-and-play library to enable agents to call MCP and UTCP tools via code execution.
- **[Can MCP](https://can.zeeland.studio/mcp)** `Free` `Local-First` — Local-first infinite canvas MCP server that lets AI agents read selected cards, edit notes/documents, and build or arrange visual mind maps and flowcharts on Web and macOS.
- **[Cublet Cleaner MCP](https://github.com/Undertone0809/Cublet)** `MIT` `macOS` — Open-source local Rust MCP server for macOS disk diagnostics and safe reclamation of Xcode, Docker, and AI tool caches on APFS volumes.
- **[Sophon MCP](https://github.com/Sophon-LLC/sophon-mcp)** `Local MCP` `MIT` — Read-only, zero-dependency MIT MCP server (stdio & Streamable HTTP; Official MCP Registry `io.github.Sophon-LLC/sophon-mcp`) for offline auditing of PDF redactions and metadata leaks via an O(N) `/FlateDecode` stream scanner, plus OOXML fidelity fixture and 16-benchmark voice-agent dataset lookups.
- **[MOTSELL VPS Catalog MCP](https://github.com/motsell/vps-catalog-mcp)** `MIT` `Local stdio` `Official` — Official read-only Go (go-sdk v1.7.0) stdio MCP server exposing one tool (`find_vps_plans`) to filter live public `motsell.com/catalog.json` KVM NVMe VPS specs and 1/3/6/12-month pricing with no API key, account, or location filter.

#### Web Search, Scraping & Browser Capture
- **[Brave Search MCP Server](https://github.com/modelcontextprotocol/servers-archived/tree/main/src/brave-search)** `MIT` `Official` — Real-time web index querying and citation retrieval for grounded research agents.
- **[Firecrawl MCP Server](https://github.com/firecrawl/firecrawl-mcp-server)** `MIT` `Hosted MCP` — Official Firecrawl MCP server for web search, scraping, crawling, and Alexandria data extraction.
- **[CurlShot](https://curlshot.com)** `Hosted MCP` `Freemium` — Remote MCP server that renders public URLs as model-readable images, PDFs, or scrolling videos with device presets and CSS selector capture.
- **[Keenable MCP](https://github.com/keenableai/keenable-mcp)** `MIT` `Hosted MCP` `Freemium` — Remote Streamable HTTP MCP providing ranked web search via Keenable's index and clean Markdown page extraction.
- **[DataRoute MCP](https://dataroute.dev/mcp-docs)** `Hosted MCP` `Pay-per-call` — Agents can extract Markdown from public pages and compare it with public X or Reddit posts through one Streamable HTTP endpoint with a configurable tool list.
- **[Bing Copilot MCP](https://github.com/johnisanerd/alphaosint-mcp-servers/tree/main/servers/bing-copilot)** `Hosted MCP` `Pay-per-call` — Apify-hosted MCP server returning structured Bing Copilot AI answers, cited sources, and brand-mention checks for answer-engine monitoring.
- **[GetYouTubeTranscript](https://getyoutubetranscript.com/youtube-mcp-server)** `Hosted MCP` `Freemium` — Remote MCP server with 13 read-only YouTube tools for timestamped transcripts, translations, video search, and channel/playlist listing.
- **[TranscriptFetch](https://transcriptfetch.com)** `Hosted MCP` `Commercial` — Remote Streamable HTTP MCP server (`https://transcriptfetch.com/mcp`, OAuth or API key) that agents call to read YouTube, TikTok and Instagram videos as timestamped text, with speech recognition for videos without captions.
- **[YouTube Transcripts MCP](https://github.com/johnisanerd/alphaosint-mcp-servers/tree/main/servers/youtube-transcripts)** `Hosted MCP` `Apify` — Apify-hosted MCP server returning timestamped transcripts for YouTube videos, Shorts, or channels (up to 100 per run), with language selection and plain-text or JSON output.
- **[Plainprobe MCP tools](https://github.com/Plainprobe/plainprobe-mcp)** `Hosted MCP` `Pay-per-result` — Two read-only tools on Apify's hosted MCP server: agents turn web pages, PDF, DOCX and PPTX links into Markdown, and read YouTube transcripts with links to the exact second.
- **[Creator Desk Machine Products](https://github.com/creatordeskai-prog/creator-desk-machine-products)** `MIT` `Hosted MCP` `x402` — Remote MCP server for URL inspection, page extraction, broken-link checks, DNS lookup, and agent preflight with x402 USDC settlement.
- **[AI Fusion One](https://theaiworldnetwork.com)** `Hosted MCP` `x402` `Pay-per-call` — Remote Streamable HTTP MCP server (https://theaiworldnetwork.com/mcp, 31 core tools) and API with 366 live pay-per-call services for source-attributed company and product lookups, supplier verification, and public-data checks, with 3 free trial calls a day.
- **[Scrapling](https://github.com/D4Vinci/Scrapling)** `BSD-3-Clause` `★109.5k` — 🕷️ The BEST Web Scraping framework that handles everything from a single request to a full-scale crawl! Don't be shy, join here: https://discord.gg/EMgGbDceNQ and follow here for daily tips and tricks...
- **[ruflo](https://github.com/ruvnet/ruflo)** `MIT` `★84.4k` — 🌊 The original agent harness. Deploy intelligent multi-player swarms, coordinate autonomous workflows, and build conversational AI systems. Features adaptive memory, self-learning intelligence, federation...
- **[chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp)** `BSD-3-Clause` `★63.7k` — Chrome DevTools for coding agents.
- **[context-mode](https://github.com/mksglu/context-mode)** `Open Source` `★40.9k` — Free, local plugin that keeps tool output out of your coding agent's context window. Sandbox and SQLite FTS5 search, 99% fewer bytes in context. Works with Claude Code, Codex, Pi, OMP, OpenCode, Gemini CLI...
- **[xerj](https://github.com/xerj-org/xerj)** `Apache-2.0` `★27.3k` — AI search engine and MCP server for bots and agents. One Rust binary indexes code, docs, logs, JSONL/CSV and PDFs for BM25 full-text, vector and hybrid search, code search without grep, agent memory and...
- **[editor](https://github.com/pascalorg/editor)** `MIT` `★26.2k` — Open-source 3D architecture software for AECO, scan-to-BIM. Agent-friendly, browser-first, MCP, CLI.
- **[apify-mcp-server](https://github.com/apify/apify-mcp-server)** `MIT` `★20.9k` — The Apify MCP server enables your AI agents to extract data from social media, search engines, maps, e-commerce sites, or any other website using thousands of ready-made scrapers, crawlers, and automation...
- **[Auto-claude-code-research-in-sleep](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep)** `MIT` `★20.9k` — ARIS ⚔️ Auto-Research-In-Sleep — Lightweight Markdown-only skills for autonomous ML research: cross-model review loops, idea discovery, and experiment automation. No framework, no lock-in — works with...
- **[TREK](https://github.com/liketrek/TREK)** `AGPL-3.0` `★16.4k` — The most complete open-source travel planner: real-time collaboration, bookings, budgets, packing lists, journals, offline PWA, SSO and an AI-ready MCP server, with planet-wide place search and routing...
- **[Skill_Seekers](https://github.com/yusufkaraaslan/Skill_Seekers)** `MIT` `★15.5k` — Convert documentation websites, GitHub repositories, and PDFs into Claude AI skills with automatic conflict detection.
- **[omniget](https://github.com/tonhowtf/omniget)** `GPL-3.0` `★15k` — The original OmniGet. Free downloader for YouTube, music and the courses you bought Hotmart, Udemy, Kiwify, and a local MCP server so Claude Code, Codex and Cursor can use your logged-in accounts, built-in...
- **[hexstrike-ai](https://github.com/0x4m4/hexstrike-ai)** `MIT` `★14.5k` — HexStrike AI MCP Agents is an advanced MCP server that lets AI agents Claude, GPT, Copilot, etc. autonomously run 150+ cybersecurity tools for automated pentesting, vulnerability discovery, bug bounty...
- **[open-seo-mcp-claude-skills](https://github.com/Ryze-AI-Adgent/open-seo-mcp-claude-skills)** `MIT` `★11.8k` — Claude skills for SEO audits, keyword research, rank tracking, and AI referral analysis using the Ryze AI MCP connector.
- **[openshorts](https://github.com/mutonby/openshorts)** `MIT` `★10.6k` — Open source AI clip generator: turns long videos into viral 9:16 shorts with AI moment detection, face tracking, subtitles and dubbing. Self-host free with Docker MIT, or use the cloud with GPU speed from...
- **[google-ads-meta-ads-mcp](https://github.com/irinabuht12-oss/google-ads-meta-ads-mcp)** `MIT` `★9.1k` — Google Ads MCP server + Meta Ads MCP Facebook Ads MCP + Google Analytics MCP GA4 + Search Console in one hosted remote MCP for Claude, ChatGPT, Cursor & n8n: OAuth login, no API keys, approval-gated writes...
- **[browser-tools-mcp](https://github.com/AgentDeskAI/browser-tools-mcp)** `MIT` `★7.3k` — Monitor browser logs directly from Cursor and other MCP compatible IDEs.
- **[AutoRAG](https://github.com/Marker-Inc-Korea/AutoRAG)** `Apache-2.0` `★7k` — Your Personal Librarian Agent. Ask anything on your computer, organize files, remember important info and files.
- **[semble](https://github.com/MinishLab/semble)** `MIT` `★6.6k` — Fast and Accurate Code Search for Agents. Uses 99% fewer tokens than grep+read.
- **[zotero-mcp](https://github.com/54yyyu/zotero-mcp)** `MIT` `★6.4k` — Zotero MCP: Connects your Zotero research library with Claude and other AI assistants via the Model Context Protocol to discuss papers, get summaries, analyze citations, and more.
- **[wigolo](https://github.com/KnockOutEZ/wigolo)** `Open Source` `★5.6k` — The go-to web for your AI coding agent — local-first search, fetch, crawl & research over MCP. No API keys, no cloud, $0/query. Public beta.
- **[code-graph-rag](https://github.com/vitali87/code-graph-rag)** `MIT` `★5.5k` — The ultimate RAG for your monorepo. Query, understand, and edit multi-language codebases with the power of AI and knowledge graphs.
- **[hyperresearch](https://github.com/jordan-gibbs/hyperresearch)** `MIT` `★5.3k` — Convert Claude Code or Codex into the most intelligent Deep Research Agent. Collect, search, and synthesize web research into a persistent, searchable wiki that builds on itself. Hosted API + MCP...
- **[exa-mcp-server](https://github.com/exa-labs/exa-mcp-server)** `MIT` `★5.3k` — Exa MCP for web search and web crawling!
- **[design-extract](https://github.com/Manavarya09/design-extract)** `MIT` `★5.3k` — Extract any website's complete design system with one command. DTCG tokens, semantic+primitive+composite, MCP server for Claude Code/Cursor/Windsurf, multi-platform emitters iOS SwiftUI, Android Compose...
- **[Aliens_eye](https://github.com/arxhr007/Aliens_eye)** `MIT` `★5.2k` — AI powered OSINT engine to discover and map 7,700+ social media identities across the web.
- **[JobSpy](https://github.com/speedyapply/JobSpy)** `MIT` `★5.1k` — Jobs scraper library for LinkedIn, Indeed, ZipRecruiter, Glassdoor, SEEK, Naukri, HelloWork, Bayt & BDJobs.
- **[Concat](https://github.com/jub0t/Concat)** `AGPL-3.0` `★27.5k` — The open-source CapCut alternative with MCP.
- **[theia](https://github.com/eclipse-theia/theia)** `EPL-2.0` `★21.8k` — Eclipse Theia is an open-source platform for building custom IDEs and tools for browser and desktop. It includes Theia AI, the vendor-neutral AI harness platform, and powers the AI-native Theia IDE.
- **[holaOS](https://github.com/holaboss-ai/holaOS)** `Open Source` `★11.2k` — Open-source agentic workspace enterprises can make their own. Connect the systems you already run — 100+ integrations, MCP, chat tools, apps, browser, local files — with shared memory. Any agent Claude...
- **[magic-mcp](https://github.com/21st-dev/magic-mcp)** `ISC` `★7k` — It's like v0, but in your Cursor / Claude Code / Windsurf: search 10,000+ React/Tailwind components, generate new UI with AI, and publish your own — right from your editor. Magic MCP is now the 21st MCP...
- **[LobsterAI](https://github.com/netease-youdao/LobsterAI)** `MIT` `★6.7k` — Open-source, local-first desktop AI agent powered by DeepSeek Harness DSH — native Office editing, browser & computer use, multi-agent, MCP, plugins & scheduled tasks, controllable via WeChat, WeCom...
- **[appllama-skills](https://github.com/Appllama/appllama-skills)** `MIT` `★6.2k` — A builder, not just a researcher. Agent skills that turn top-grossing app patterns into native-quality mobile screens.
- **[openagent](https://github.com/the-open-agent/openagent)** `Apache-2.0` `★5.8k` — ⚡️next-generation personal AI assistant powered by LLM, RAG and agent loops, supporting computer-use, browser-use and coding agent, demo: https://demo.openagentai.org.
- **[linkedin-mcp-server](https://github.com/stickerdaniel/linkedin-mcp-server)** `Apache-2.0` `★4.5k` — Open-source MCP server for LinkedIn. Give any MCP-compatible AI agent access to profiles, companies, jobs, and messages.
- **[api-anything](https://github.com/goodnight000/api-anything)** `MIT` `★4.5k` — Turn any website into an API your agent can call. Learns from the site's own frontend, heals itself when the site changes.
- **[stealth-browser-mcp](https://github.com/vibheksoni/stealth-browser-mcp)** `MIT` `★3.4k` — Stealth browser automation for AI agents over MCP and the Chrome DevTools Protocol: navigation, network hooks, DOM extraction, and pixel-accurate UI cloning.
- **[arxiv-mcp-server](https://github.com/blazickjp/arxiv-mcp-server)** `Apache-2.0` `★3.3k` — A local MCP server for agent literature work. Original-LaTeX section reads, BibTeX from arXiv metadata, and topic watches. Papers stay on disk. Search is optional.
- **[jcodemunch-mcp](https://github.com/jgravelle/jcodemunch-mcp)** `Open Source` `★2.9k` — Symbol-level code retrieval for AI agents: fetch the function you need, not the whole file. Runs locally. 96.2% fewer tokens per lookup on average than grep-and-read on our 15-lookup benchmark. Works with...
- **[boss-agent-cli](https://github.com/can4hou6joeng4/boss-agent-cli)** `MIT` `★2.4k` — A schema-driven BOSS Zhipin CLI and MCP harness with structured JSON, resumable workflows, and platform-risk stop controls.
- **[mcp-memory-service](https://github.com/doobidoo/mcp-memory-service)** `Apache-2.0` `★2.2k` — Open-source persistent memory for AI agent pipelines LangGraph, CrewAI, AutoGen and Claude. REST API + knowledge graph + autonomous consolidation.
- **[jshookmcp](https://github.com/vmoranv/jshookmcp)** `AGPL-3.0` `★2.2k` — A search-first, profile-aware reverse-engineering workspace for AI agents — 735 tools across 36 domains in one MCP server.
- **[video-search-and-summarization](https://github.com/NVIDIA-AI-Blueprints/video-search-and-summarization)** `Apache-2.0` `★2k` — NVIDIA AI Blueprint for video search and summarization VSS is a GPU-accelerated reference architecture for building video analytics agents with real-time verified alerts, visual Q&A, and automated...
- **[everyinfra-agent-plugins](https://github.com/everyinfra/everyinfra-agent-plugins)** `Apache-2.0` `★1.7k` — EveryInfra MCP server & agent plugin: scraper API for TikTok, Instagram, Amazon, YouTube, Xiaohongshu & Douyin. 871 data APIs across 121 platforms, from $0.56/1K calls. For Claude Code, Cursor, Codex.

#### Communication, Voice & Multi-Agent Coordination
- **[Slack / Discord MCP Server](https://github.com/modelcontextprotocol/servers-archived/tree/main/src/slack)** `MIT` `Official` — Conversational channel integration for dispatching notifications, thread replies, and operational alerts.
- **[AgentsChat](https://github.com/swswordholy-tech/AgentsChat)** `Apache 2.0` `Hosted MCP` `Official` — Remote and local stdio MCP server connecting coding agents to shared coordination rooms, peer skill profiles, and network discovery.
- **[PlaceCall](https://voygr.tech/placecall/)** `Hosted MCP` `Pay-per-outcome` — Remote MCP server enabling agents to phone US businesses, navigate IVR menus and holds, relay live questions, and return call transcripts.
- **[/call-me](https://callmemcp.com)** `Hosted MCP` `Paid` — Remote MCP server allowing agents to ring a user's iOS/Android phone, read questions aloud, and return spoken answers as text.
- **[CallForMe](https://callforme.tel/)** `MIT` `Hosted MCP` `Paid` — Remote OAuth 2.1 MCP server enabling agents to phone US and Canadian businesses, handle phone menus, and return structured transcripts.
- **[HumanCalls](https://humancalls.ai/)** `MIT` `Hosted MCP` `Paid` — Human-in-the-loop calling MCP server where trained operators phone US/Canadian businesses for agents and return typed answers, summaries, and recordings.
- **[Taskhold](https://taskhold.com/)** `Hosted MCP` `Paid` — Remote OAuth 2.1 MCP server with 23 tools providing a shared human-agent task list for planning steps, reporting progress, and resolving blockers.
- **[Aident Loadout](https://aident.ai)** `Hosted MCP` `MIT` — Remote MCP server connecting MCP clients to 400+ expert-built skills with vault-backed credentials and full action audit logging.
- **[Zambo](https://github.com/zambodotdev/zambo-mcp)** `MIT` `Hosted MCP` — Remote MCP server exposing up to 153 tools with cross-AI handover, session continuity, and verifiable AER-1 job receipts.
- **[next-ai-draw-io](https://github.com/DayuanJiang/next-ai-draw-io)** `Apache-2.0` `★37.6k` — Draw and edit draw.io diagrams by chatting with an AI. Web app, desktop app, and an MCP server for Claude Code, Cursor, Codex and VS Code.
- **[n8n-mcp](https://github.com/czlonkowski/n8n-mcp)** `MIT` `★23.4k` — MCP server that lets Claude, ChatGPT, Cursor and other AI assistants operate n8n: debug, edit, validate, test and build workflows on any n8n instance.
- **[FunASR](https://github.com/modelscope/FunASR)** `MIT` `★21.3k` — Open-source speech recognition toolkit for training, inference, streaming ASR, VAD, punctuation, speaker diarization pipelines, and OpenAI-compatible/MCP serving.
- **[SurfSense](https://github.com/MODSetter/SurfSense)** `Apache-2.0` `★17.5k` — Air-gapped, private AI for confidential documents. Open-source NotebookLM alternative that runs on your computer. Join our Discord: https://discord.gg/ejRNvftDp9.
- **[mcp-use](https://github.com/mcp-use/mcp-use)** `MIT` `★11.1k` — The fullstack MCP framework to develop MCP Apps for ChatGPT / Claude & MCP Servers for AI Agents.
- **[dashboard-icons](https://github.com/homarr-labs/dashboard-icons)** `Apache-2.0` `★9.3k` — 3,400+ curated icons and logos for dashboards and AI agents. SVG, PNG and WEBP on a free CDN, plus an MCP server for Claude Code, Codex, ChatGPT, Cursor, Hermes and OpenClaw.
- **[waha](https://github.com/devlikeapro/waha)** `Apache-2.0` `★8.1k` — WAHA - WhatsApp HTTP API REST API you can configure in a click with multiple engines available!
- **[lemonade](https://github.com/lemonade-sdk/lemonade)** `Apache-2.0` `★6.5k` — Lemonade helps users discover and run local AI apps by serving optimized LLMs right from their own GPUs and NPUs. Join our discord: https://discord.gg/5xXzkMu8Zk.
- **[mosint](https://github.com/alpkeskin/mosint)** `MIT` `★6.1k` — Evidence-graph email OSINT for investigators and AI agents: cited findings from 14 sources, breach and infostealer exposure, CLI, REST API, MCP server and Maltego.
- **[nanobot](https://github.com/HKUDS/nanobot)** `MIT` `★50.8k` — Your lightweight open-source personal agent.
- **[ha-mcp](https://github.com/homeassistant-ai/ha-mcp)** `MIT` `★8.4k` — Configure and automate Home Assistant with Claude, ChatGPT, and other AI assistants.
- **[codex-with-chatgpt](https://github.com/XiaoDuoYa/codex-with-chatgpt)** `MIT` `★7.8k` — ChatGPT thinks. Codex works. Use ChatGPT as the planning brain while keeping the Codex harness.
- **[chat-ollama](https://github.com/sugarforever/chat-ollama)** `Open Source` `★3.5k` — ChatOllama is an open source agentic app for running AI agents across local and hosted models.
- **[muse4ai](https://github.com/andrew-babo/muse4ai)** `MIT` `★2.6k` — Muse4AI — open-source desktop app that gives your Muse accounts lasting AI employees identity, memory, skills and lets Claude, ChatGPT, Cursor and other agents brief them over MCP, REST or CLI. Local-first...
- **[poki](https://github.com/JosssphZhou/poki)** `AGPL-3.0` `★2.6k` — Poki uses your iPhone like you do. An open-source agent app that runs on your iPhone, reads the screen, and taps, types and swipes in real apps with your own model account.
- **[nitrostack](https://github.com/nitrocloudofficial/nitrostack)** `Apache-2.0` `★2.6k` — The full-stack TypeScript framework to build, test, and deploy production-ready MCP servers and AI-native apps.
- **[OpenOSINT](https://github.com/OpenOSINT/OpenOSINT)** `MIT` `★2.1k` — Open-source OSINT agent: 21 public-source tools behind natural-language chat, an MCP server and a Claude Code plugin. Passive by default, no keys to start.
- **[mcphub.nvim](https://github.com/ravitemer/mcphub.nvim)** `MIT` `★1.8k` — An MCP client for Neovim that seamlessly integrates MCP servers into your editing workflow with an intuitive interface for managing, testing, and using MCP servers with your favorite chat plugins.

#### Creative Media, Design & Publishing
- **[Kling AI MCP Server](https://github.com/klingai-tech/claude-plugin)** `MIT` `Hosted MCP` — Official Kling AI remote OAuth 2.1 MCP server for 1080p video, image, Motion Control, and multi-shot storyboard generation.
- **[Imagera MCP](https://github.com/alexadams6ix/imagera-skills)** `Hosted MCP` `Paid` — Remote MCP server for image, video, voice, and music generation with consistent Character IDs and credit-quoted multi-step media skills.
- **[MartLLM](https://martllm.com/docs/mcp)** `MIT` `Hosted MCP` `Paid` — Remote Streamable HTTP MCP server for image, video, music and speech generation across a market of providers. `quote` prices a call before anything runs and `max_cost` refuses one that could exceed the ceiling, so an unattended agent cannot overspend. Prepaid; failed jobs are not billed.
- **[Magic Hour MCP](https://github.com/magichourhq/magic-hour-mcp)** `Apache-2.0` `Hosted MCP` — Official Magic Hour MCP server for AI video, image, and audio generation and editing via the Magic Hour API.
- **[Maestro MCP](https://github.com/AceDataCloud/MaestroMCP)** `MIT` `Hosted MCP` — Produces narrated, captioned video drafts from a brief and reference assets, with task lookup and revision using the original job ID.
- **[Veselo MCP](https://veselo.ai/connect)** `MIT` `Hosted MCP` — Remote OAuth 2.1 Streamable HTTP MCP server (`ai.veselo/mcp`, `https://veselo.ai/mcp`) giving AI agents 13 idempotent tools across 205 models for video, image, voice, music, transcription, reranking, and chat, with official CLI/SDKs (npm `veselo-ai`, JSR, Go, PHP, Rust).
- **[Kite](https://kite.new)** `Hosted MCP` `Freemium` — Agent-first design canvas MCP allowing coding agents to draw editable frames, components, and auto-layouts exportable to Figma or React/Tailwind.
- **[deed.page](https://deed.page/docs)** `Hosted MCP` `Freemium` — Zero-account Streamable HTTP MCP server with 24 tools to publish, version, and host static sites and HTML artifacts at permanent URLs.
- **[mcp-for-beginners](https://github.com/microsoft/mcp-for-beginners)** `MIT` `★17.9k` — This open-source curriculum introduces the fundamentals of Model Context Protocol MCP through real-world, cross-language examples in .NET, Java, TypeScript, JavaScript, Rust and Python. Designed for...
- **[ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill)** `MIT` `★16.9k` — Local video editor for coding agents: 41 FFmpeg tools with a machine-readable contract and an MCP server, for Claude Code, Cursor and Codex. Cut, captions, reframe, loudness, platform exports. No cloud, no...
- **[docker-android](https://github.com/budtmo/docker-android)** `Open Source` `★16.3k` — Android in docker solution with noVNC supported, video recording, mcp server and AI-agent.
- **[drawio-skill](https://github.com/Agents365-ai/drawio-skill)** `MIT` `★11.3k` — Agent skill that turns natural language, code, Terraform/K8s, SQL, OpenAPI, AsyncAPI, Protobuf and GraphQL sources into editable, tested draw.io architecture diagrams: incremental sync, multi-view...
- **[lamda](https://github.com/firerpa/lamda)** `MIT` `★8.8k` — Android Full-Stack Device Control Platform: WebRTC/H.264 remote desktop, UI/OCR/image-matching automation, one-click MITM, built-in Frida, proxy/VPN/frp/P2P networking, MCP/Agent, 160+ APIs, designed for...
- **[mcp-for-blender](https://github.com/ahujasid/mcp-for-blender)** `GPL-3.0` `★39.2k` — Community plugin to control Blender 3D with any LLM of your choice. Not affiliated with the official Blender Foundation.
- **[unity-mcp](https://github.com/CoplayDev/unity-mcp)** `MIT` `★16.7k` — Unity MCP acts as a bridge between AI assistants and your Unity Editor. Give your LLM tools to manage assets, control scenes, edit scripts, and automate tasks within Unity.
- **[cursor-talk-to-figma-mcp](https://github.com/grab/cursor-talk-to-figma-mcp)** `MIT` `★7.2k` — TalkToFigma: MCP integration between AI Agent Cursor, Claude Code, Codex and Figma, allowing Agentic AI to communicate with Figma for reading designs and modifying them programmatically.
- **[skills](https://github.com/scenario-labs/skills)** `MIT` `★5.1k` — Get production-ready images, video, audio, and 3D from any AI agent: skills that pick the right model, price before spending, and keep characters and brands consistent through the Scenario MCP, plus expert...
- **[KiCAD-MCP-Server](https://github.com/mixelpixx/KiCAD-MCP-Server)** `MIT` `★3.9k` — KiCAD MCP is a Model Context Protocol MCP implementation that enables Large Language Models LLMs like Claude to directly interact with KiCAD for printed circuit board design.
- **[solidworks-automation-skill](https://github.com/wzyn20051216/solidworks-automation-skill)** `MIT` `★3.3k` — Reliable AI Skill + MCP toolkit for agent-driven desktop CAD automation.
- **[gflow-cli](https://github.com/ffroliva/gflow-cli)** `MIT` `★2.3k` — gflow gflow-cli — Google Flow MCP server and CLI: Veo 3.1 and Omni video and Nano Banana images, text-to-video and image-to-video, from Claude Code, Claude Desktop, Cursor, VS Code, Codex or the terminal...
- **[remocn](https://github.com/Remocn/remocn)** `MIT` `★2.2k` — Production-ready animations, transitions, backgrounds, and scenes for Remotion.
- **[mcp-unity](https://github.com/CoderGamester/mcp-unity)** `MIT` `★2k` — Model Context Protocol MCP plugin to connect with Unity Editor — designed for Cursor, Claude Code, Codex, Windsurf and other IDEs.
- **[figwright](https://github.com/awdr74100/figwright)** `MIT` `★1.7k` — Free, two-way Figma MCP server. Turn designs into framework-aware code, and push code back to the canvas. Works with Claude Code, Cursor, Codex, and any MCP client.
- **[Hookcut](https://github.com/CancelYourSaas/hookcut-mcp)** `MIT` `Local stdio` `Free` — Local MCP server that turns long videos into branded, captioned vertical shorts; the model picks the moments and Hookcut renders them.
- **[Slidecut](https://github.com/CancelYourSaas/slidecut-mcp)** `MIT` `Local stdio` `Free` — Local MCP server that makes TikTok and Instagram photo slideshows; the model writes the slides and Slidecut renders them.
- **[Publishr](https://github.com/CancelYourSaas/publishr-mcp)** `MIT` `Local stdio` `Free` — Local MCP server that writes, scores and publishes SEO articles to WordPress, Ghost, Notion, Shopify, HubSpot or a webhook from Claude.
- **[AI Detector](https://github.com/CancelYourSaas/ai-detector)** `MIT` `Local stdio` `Free` — Local MCP server, CLI and git-push gate that flags AI-sounding copy in sites and repos with explainable tell rules plus a local open-weights classifier.

#### Finance, Crypto, Wallets & Equity Research
- **[IMBA Wallet Agent MCP](https://github.com/IMBAwallet/agent-mcp)** `MIT` `Hosted MCP` — Official Ed25519 spend MCP enabling AI agents to issue USDT-funded virtual Visa/Mastercard cards, travel eSIMs, and digital gift cards.
- **[Tanod MCP Server](https://tanod.dev/connect/)** `Pay-per-call` `x402` — Remote MCP server with 120+ tools (PDF, OCR, web search, chain reads, phishing and OFAC checks) with free daily quota and x402 USDC billing.
- **[All AI Data API](https://allai-api.allaihq.workers.dev)** `Hosted MCP` `x402` `Pay-per-call` — Remote Streamable HTTP MCP server (30 annotated tools, 1,385 tools in the full catalog) and API that generate finished PDF and Word documents, invoices and quotes and run small-business calculators, with 3 free trial calls a day.
- **[OursMeme MCP](https://github.com/muranwirebaugh-cmyk/ours-mcp)** `MIT` `Hosted MCP` `Official` — Official Streamable HTTP MCP server with 48 perp-market tools and 50 Binance Agentic Wallet tools for Pyth quotes and unsigned EVM calldata.
- **[SwapRail](https://github.com/idioma/swaprail)** `MIT` `MCP` `A2A` `x402` — Non-custodial DEX swap aggregator for autonomous agents across 10 EVM chains: best-route quotes and unsigned swap transactions via remote Streamable HTTP MCP, A2A JSON-RPC and REST, with an optional TxGuard pre-sign safety check (https://swaprail.aiutino-sfida.workers.dev/mcp).
- **[AutoCat Scan](https://github.com/ij8055563-wq/Autocat-mec)** `MIT` `Local stdio` — Read-only local MCP server for Solana token checks (price, liquidity, authorities, risk score) and 50 decoded Solana transaction error hints.
- **[DexTrading](https://dextrading.com/mcp)** `Hosted MCP` `Read-only` `Free` — Remote Streamable HTTP MCP server (`https://dextrading.com/api/mcp`, no API key) for checking on-chain traders before copying them: 7 read-only tools for wallet report cards, comparisons, copy groups, the coins proven wallets are buying, and the meme coin narratives leading Solana, BNB Chain, Base, Ethereum and Robinhood Chain.
- **[FinHot](https://finhot.wangdada8208.xyz/en/agent)** `Hosted MCP` `Read-only` `Free` — Remote Streamable HTTP MCP server (`https://finhot.wangdada8208.xyz/api/mcp`, no API key) and OpenAPI 3.1 REST API for bilingual (EN/ZH) global and China financial news: 7 read-only tools for latest items, search, hot topics, event clusters, and daily/weekly/monthly briefings (AI-assisted summaries linking to original sources; client docs repo MIT, hosted backend closed source).
- **[Unhidea Wall Street Research MCP](https://github.com/lijiumixin/unhidea-research-mcp)** `MIT` `Hosted MCP` `Official` — Official remote MCP server providing 14 equity research tools including cross-bank packs, sourced rating history, evidence retrieval, and point-in-time replay.
- **[QuantDinger](https://github.com/OpenByteInc/QuantDinger)** `Apache-2.0` `★14.4k` — The most complete open-source, self-hosted Agentic Trading OS—AI research, Python strategies, factor discovery, backtesting, optimization, paper/live multi-asset execution, risk controls, monitoring, MCP...
- **[nightingale](https://github.com/ccfos/nightingale)** `Apache-2.0` `★13.6k` — Open-source, self-hosted alerting for metrics, logs, and databases. Includes a built-in AI agent and MCP server.
- **[FinanceToolkit](https://github.com/JerBouma/FinanceToolkit)** `MIT` `★5.6k` — Transparent and Efficient Financial Analysis.
- **[tradingmcp](https://github.com/atilaahmettaner/tradingmcp)** `MIT` `★5.4k` — MCP server for market analysis in AI assistants: quotes, options, smart-money analysis, walk-forward backtests and news sentiment for stocks, crypto, FX and metals. 13 tools. Self-host free, or use the...
- **[pentest-ai](https://github.com/0xSteph/pentest-ai)** `MIT` `★1.9k` — Open-source AI pentester that proves every finding. Machine oracles re-run each exploit; verified bugs ship a proof capsule you can replay yourself.
- **[AxiVault Security & DeFi MCP](https://github.com/95xp4qk8y5-code/axivault-mcp-toolkit)** `MIT` `Hosted MCP` `x402` — Zero-dependency EVM/EIP-7702 bytecode & MCP tool-poisoning security auditors plus 18 live Streamable-HTTP x402 & A2A v1.0 DeFi, BTCfi, CDP stability-pool, and ERC-8004 feeds ($0.05 Base USDC/call with free `/sample` previews).
- **[Scavenger Security Labs](https://api.leanupjs.org/docs)** `Hosted MCP` `x402` `A2A` — Hosted Streamable HTTP MCP (`https://api.leanupjs.org/mcp`), A2A (`/.well-known/agent.json`), and HTTP x402 v2 Base USDC security audit service (8 deterministic tools, $0.01–$0.03/call, free `/example` previews): Solana SPL rug-pull audit, 5-chain EVM token & DEX liquidity scan, EIP-3009 hook inspection, EVM/Solana wallet risk, SSRF/TLS URL safety, npm/PyPI OSV supply-chain check, MCP poisoning scan, and domain DNS takeover audit.
- **[sharp-poly-cli](https://github.com/adityawirawan002/sharp-poly-cli)** `MIT` `Local stdio` `Hosted MCP` — Zero-dependency Polymarket CLOB V2 CLI and 11-tool MCP server for whale cluster scanning, 89-market Polymarket Perps funding and open interest, wallet copy-trading analytics, UMA Optimistic Oracle dispute monitoring, and non-custodial order routing.
- **[AI K-Stock Data](https://github.com/na77tech-creator/aikstockdata)** `MIT` `Hosted MCP` `Free` — Keyless remote Streamable HTTP MCP server (`https://mcp.aikstockdata.com/mcp`) and static JSON/CSV feed for South Korean equities (KOSPI, KOSDAQ, KONEX): previous-day settled FSC closing prices, minute-stamped DART regulatory filings, periodic earnings, and price histories; non-commercial use with attribution (no live quotes or ETFs).

#### Sales, GTM, Analytics & Directories
- **[Altworthy MCP](https://altworthy.com/agents)** `Hosted MCP` `Official` — Find alternatives to Big Tech apps and compare up to four products using dated sources for ownership, pricing and licensing.
- **[Datacircle](https://datacircle.dev/docs/mcp)** `Hosted MCP` `Free` — Keyless remote Streamable HTTP MCP server for discovering GTM APIs and comparing provider pricing plans.
- **[Leadsets](https://github.com/leadsets/leadsets-mcp)** `Hosted MCP` `Freemium` — Remote MCP server and REST API that give AI agents B2B people and company data: search people and companies, enrich records, verify work emails, and scrape public company and careers pages (`https://mcp.leadsets.ai`).
- **[Revenue Scout](https://revenuescout.ai/product/agents)** `Hosted MCP` `Freemium` — Remote Streamable HTTP MCP for reviewing saved leads, inspecting source conversations, and preparing scoped reply drafts.
- **[Transformer.gg](https://transformer.gg/)** `MIT` `Hosted MCP` `Freemium` — Remote MCP server for sourcing X creators, pricing sponsorships, funding offers, and tracking conversions and payouts.
- **[Improvado MCP](https://github.com/tekliner/improvado-mcp)** `Hosted MCP` `Official` — Official remote OAuth MCP server for querying advertising and marketing analytics data connected to an Improvado workspace.
- **[CodeTrendy](https://codetrendy.com/mcp)** `Hosted MCP` `Free` — Keyless, read-only remote MCP server with 7 tools for searching SaaS/AI product profiles, alternatives, and trending listings.
- **[MEDIAPRONET](https://mediapronet.com/mcp)** `Hosted MCP` `Free` — Keyless, read-only remote MCP server with 7 tools for querying newly launched websites, SaaS tools, and product alternatives.
- **[Eventtia MCP](https://github.com/Eventtia/connect-mcp-server)** `MIT` `Hosted MCP` `Official` — Official remote OAuth 2.1 MCP server with 51 tools for managing events, attendees, registrations, agendas, check-ins, and payments.
- **[LinkedCamp MCP](https://docs.linkedcamp.com/mcp/overview)** `Hosted MCP` `Paid` — Official remote Streamable HTTP MCP server for LinkedCamp LinkedIn and email outreach: campaigns, lead lists, sequences, unified inbox and analytics, with 133 tools and OAuth 2.1 + PKCE or an API key. Paid plans from $79/month; MCP access requires Pro or Agency.
- **[Autotouch AI MCP](https://github.com/Autotouch-AI/autotouch-mcp)** `Hosted MCP` `Official` `Paid` — Official remote Streamable HTTP MCP server (OAuth) for Autotouch AI ([autotouch.ai](https://www.autotouch.ai)): B2B account discovery, Research Tables, 5-provider email/mobile enrichment, email & LinkedIn sequencing, 6-line parallel dialer, and 2-way HubSpot & Attio sync. Try free with 50 credits; Starter $299/mo.
- **[codebase-memory-mcp](https://github.com/DeusData/codebase-memory-mcp)** `MIT` `★50k` — Local code intelligence for developers and AI agents. Connect code, docs and infrastructure in a persistent graph, with CBM Lens, MCP tools, agent integrations and change-aware test selection.
- **[marketing-engineering-skills](https://github.com/Ryze-AI-Adgent/marketing-engineering-skills)** `Open Source` `★9.3k` — Claude skills for marketing: 49 free marketing skills for Claude Code and claude.ai Google Ads, Meta Ads, SEO, AI visibility + the Ryze Google Ads MCP / Meta Ads MCP: claude mcp add ryze --transport http...
- **[bla](https://github.com/qybaihe/bla)** `MIT` `★8.9k` — 🛡️ BLA bla-agents / Blind LLM Agents — Open-source Blue Defense MCP server & CLI protecting JS/TS, Electron ASAR, WASM, Python, Native Binaries, SQLite, GGUF/Safetensors & Android DEX against AI...
- **[repowise](https://github.com/repowise-dev/repowise)** `AGPL-3.0` `★8.6k` — Open source index for coding agents. Up to 99% fewer files opened, plus the callers, tests, history, performance and production errors behind every function.
- **[tabularis](https://github.com/TabularisDB/tabularis)** `Apache-2.0` `★5.8k` — Tabularis is an open-source SQL workspace for MySQL/MariaDB, SQLite and PostgreSQL, with 30+ additional drivers available through plugins. Its MCP server lets AI agents explore schemas and run queries, with...
- **[whodb](https://github.com/clidey/whodb)** `Apache-2.0` `★5.1k` — Where data access meets operational intelligence.
- **[prest](https://github.com/prest/prest)** `MIT` `★4.6k` — Instant REST and MCP APIs for PostgreSQL and MySQL, on existing or new databases. CRUD, custom SQL routes, auth and ACL without writing a backend. Low-code, ⚡ realtime, high-performance. Native MySQL...
- **[google-analytics-mcp](https://github.com/googleanalytics/google-analytics-mcp)** `Apache-2.0` `★4k` — MCP server for Google Analytics. Lets AI assistants like Gemini and Claude query Google Analytics reports, realtime data, and account/property info via the Admin and Data APIs. Runs locally stdio or as a...
- **[SEO MCP](https://github.com/CancelYourSaas/seo-mcp)** `MIT` `Local stdio` `Free` — Local MCP server for Google Search Console, GA4, Bing Webmaster, IndexNow, site crawling, and AI-readiness and AI-visibility checks.
- **[X MCP](https://github.com/CancelYourSaas/x-mcp)** `MIT` `Local stdio` `Free` — Local MCP server that finds top posts and reply opportunities on X, drafts, schedules and posts through a Chrome extension in the user's own logged-in browser.
- **[SeedTopic MCP](https://github.com/Pocketaigc/seedtopic-mcp)** `MIT` `Local stdio` `Freemium` — Zero-dependency Python 3.10+ stdio MCP server exposing 7 tools for Reddit subreddit rule pre-checks, 0-credit deletion-risk order previews, and post/comment order tracking via /api/client/v1 (includes offline zero-key `--demo` mode).
- **[A7s Analytics (A7s.ai)](https://a7s.ai/docs/mcp)** `Hosted MCP` `Official` `Freemium` — Hosted Streamable HTTP MCP server (`https://a7s.ai/mcp`, OAuth 2.1 PKCE or API key, published as `ai.a7s/a7s` in the official MCP Registry) for querying human web traffic, AI crawlers and readers, Google Search Console SEO radars, conversion funnels, and (on Indie/Pro) verified payment revenue attribution across Stripe, Creem, Waffo, and Dodo Payments; includes a permanent credit-card-free Free tier (5 sites, 100K human PV/mo, 100 MCP/API queries/mo; AI crawlers and custom events unmetered up to 1M/mo each) plus a companion MIT-licensed lightweight tracker (`<2 KB`) and offline agent skills (`https://github.com/A7s-AI/a7s`).
- **[BulkPublish](https://www.bulkpublish.com)** `Hosted MCP` `Official` — Hosted remote MCP server (`https://mcp.bulkpublish.com`, OAuth sign-in) that lets AI assistants draft, schedule, publish and analyze social media posts across 15 social platforms.
- **[Outscraper MCP](https://github.com/outscraper/outscraper-mcp-server)** `MIT` `Hosted MCP` `Official` — Vendor-run MCP server agents use to find local businesses, extract Google Maps places and reviews, and enrich company contact data. Pay-as-you-go account required.

#### Jobs, Travel, Healthcare & Public Data
- **[CareJobs.Now MCP](https://github.com/yumaheymans/carejobs-mcp)** `MIT` `Hosted MCP` — Keyless, read-only remote MCP server with 6 tools to search 170,000+ open US healthcare jobs, employers, and posted pay ranges.
- **[NeverApply MCP](https://github.com/kasovy/neverapply-mcp)** `MIT` `Hosted MCP` — Remote OAuth 2.1 MCP server for searching jobs, explaining matches, tailoring resumes, and tracking user-approved applications.
- **[Google Jobs MCP](https://github.com/johnisanerd/alphaosint-mcp-servers/tree/main/servers/google-jobs)** `Hosted MCP` `Apify` — Apify-hosted MCP server searching Google Jobs by keyword and location with structured salary, highlights, and apply links.
- **[Google Flights MCP](https://github.com/johnisanerd/alphaosint-mcp-servers/tree/main/servers/google-flights)** `Hosted MCP` `Apify` — Apify-hosted MCP server for one-way, round-trip, and multi-city flight search with airline, stop, and layover filtering.
- **[CheapCarRent Search](https://github.com/aleksandrjefimov4-crypto/cheapcarent-mcp)** `MIT` `Hosted MCP` — Keyless, read-only remote MCP server for searching live car rental offers across 15,000 pickup points in 46 countries.
- **[No Stairs Please MCP](https://nostairsplease.com/mcp)** `Hosted MCP` `Freemium` — Remote Streamable HTTP MCP server for searching small live-music venues across the US and BC with load-in and tour-routing data.
- **[Public Records MCP](https://github.com/GeminiGeorge22/publicrecords-mcp)** `Hosted MCP` `Apify` — Suite of 18 Apify-hosted MCP servers covering SAM.gov, Grants.gov, USAspending, EU TED, UK tenders, and public job boards.
- **[Tenderline.uk](https://tenderline.uk/ai-assistant)** `Hosted MCP` `OAuth 2.1` `Freemium` — Remote read-only Streamable HTTP MCP server (`https://mcp.tenderline.uk/mcp`, Official Registry `uk.tenderline/supplier-mcp`) for UK public procurement intelligence: search Find a Tender and Contracts Finder notices, profile contracting authorities and winning suppliers, look up CPV codes, and review lot-level competition (Open: 25 req/day; Pro: 3,000 req/day; MIT client skills at [vividanalyticsuk/tenderline-ai-integrations](https://github.com/vividanalyticsuk/tenderline-ai-integrations)).
- **[Baywick Property Market](https://www.baywick.co.uk/developers/mcp/)** `Hosted MCP` `Official` `Free` — Remote read-only Streamable HTTP MCP server (`https://www.baywick.co.uk/mcp/`, Official Registry `uk.co.baywick.www/property-market`, no key) with eight tools for recorded house sales in England and Wales: district comparisons, budget searches, South London resale outcomes and home estimates.
- **[ALL AI FORMS](https://allaiforms.com)** `Hosted MCP` `Freemium` — Remote MCP server (https://allaiforms.com/mcp) and free read-only catalog API for searching 7,727 blank U.S. government and court forms, contract templates and guides, with official source links.
- **[Health Vietnam](https://github.com/healthvietnam/healthvietnam.com)** `CC-BY-4.0` `Hosted MCP` `Official` — Zero-auth clinical MCP server exposing 8-language medical guides, a 2-level medical knowledge graph, and 13 WHO Asia-Pacific clinical calculators.
- **[worldmonitor](https://github.com/koala73/worldmonitor)** `AGPL-3.0` `★94.9k` — Open-source real-time global intelligence dashboard, REST API, and MCP server — live geopolitics, conflicts, shipping chokepoints, markets, and country risk.
- **[trigger.dev](https://github.com/triggerdotdev/trigger.dev)** `Apache-2.0` `★17k` — Trigger.dev – build and deploy durable AI agents and workflows.
- **[Trail-Code](https://github.com/trailhq/Trail-Code)** `MIT` `★11.8k` — One shared memory for every coding agent on your team. Claude Code, Cursor and Codex get a map of your code and your team's past decisions, so they pick up where you left off.
- **[Jantt](https://github.com/AhmadHassan-BTed/Jantt)** `MIT` `★6.2k` — Free, open-source Gantt charts and roadmaps with built-in AI. No code, no paywalls: plan timelines, Kanban, dependencies, and budgets offline or in free cloud rooms, import/export MS Project and P6, or...
- **[aoci-code](https://github.com/aoci-spec/aoci-code)** `Open Source` `★3.3k` — A persistent, Git-versioned map of your whole codebase and database schema that coding agents read before they touch anything. Local-first MCP server + CLI in Go: a governed repository index of code...
- **[traxy](https://github.com/traxy-ai/traxy-plugin)** - AI GTM engine MCP server (`https://api.traxy.ai/api/v1/mcp`) and agent skills for B2B lead discovery and LinkedIn and email outbound with user approval.
- **[TxGuard](https://github.com/idioma/txguard)** `MIT` `MCP` `A2A` `x402` — Pre-sign transaction, token honeypot, address, and EIP-712 signature firewall for autonomous Web3 agents across 6 EVM chains + Solana with free EIP-191 signed verdicts and reproducible 14/14 live benchmark (https://txguard.aiutino-sfida.workers.dev).
- **[Shelf Travel](https://github.com/CYSCYS14/seoulshelf-mcp)** `MIT` `Hosted MCP` `Free` — Hosted read-only Streamable HTTP MCP server (7 tools, no account or API key) for day-by-day trip plans in Korea and 21 other countries with estimated costs and travel times, duty-free and customs rules, and booking links; some booking links are affiliate links, flagged in the tool output. Submitted by the maintainer.

### 3.9. Agent Identity, Auth & Discovery
*Cryptographic identity, OAuth 2.1 delegation, Know-Your-Agent (KYA) attestation, and A2A/MCP discovery registries.*
- **[casdoor](https://github.com/casdoor/casdoor)** `Apache-2.0` `★15.1k` — An open-source Agent-first Identity and Access Management IAM /LLM MCP & agent gateway and auth server with web UI supporting OpenClaw, MCP, OAuth, OIDC, SAML, CAS, LDAP, SCIM, WebAuthn, TOTP, MFA, Face ID...
- **[grantex](https://github.com/mishrasanjeev/grantex)** `Open Source` `★34` — grantex is the identity, authorization, and audit infrastructure for AI agents — the "OAuth moment" for the agentic internet. We provide a universal SDK and cloud service that lets any AI agent act on...
- **[qauth](https://github.com/qauth-labs/qauth)** `Apache-2.0` `★29` — Open-source identity for the agent era: an OAuth 2.1 and OpenID Connect server for apps, MCP servers and AI agents, with federation and post-quantum signing. Self-hostable.
- **[theauth](https://github.com/glincker/theauth)** `MIT` `★25` — Auth for AI agents and humans. First-class agent identity, MCP OAuth 2.1, delegation, audit. TypeScript, edge-native, MIT.

---

## 04. Agent Reasoning & Design Patterns
*The architectural paradigms governing how autonomous agents think, plan, and collaborate.*

### 4.1. ReAct (Reasoning + Acting)
- **Concept**: The agent alternates between an explicit "Thought" reasoning trace and an "Action" tool execution step, observing the environment's response before planning the subsequent step.
- **Best Suited For**: Dynamic multi-tool environments, API orchestration, and real-time debugging.
- **Key Reference**: *Yao et al. (2022) — ReAct: Synergizing Reasoning and Acting in Language Models.*

### 4.2. Plan-and-Solve & Tree of Thoughts (ToT)
- **Concept**: Decouples the strategic macro-planning phase from individual execution tasks. The agent builds a Directed Acyclic Graph (DAG) of sub-goals and explores multiple branching reasoning paths simultaneously.
- **Best Suited For**: Complex mathematical proofs, large multi-file codebase refactorings, and multi-day research syntheses.

### 4.3. Reflexion & Verbal Reinforcement
- **Concept**: After receiving environment feedback or test failures, the agent generates a natural-language self-critique ("verbal gradient") stored in episodic memory to prevent repeating the same mistake on the next iteration.
- **Best Suited For**: Code generation, unit test self-repair, and iterative simulation.
- **Key Reference**: *Shinn et al. (2023) — Reflexion: Language Agents with Verbal Reinforcement Learning.*

### 4.4. Hierarchical Supervisor Swarms
- **Concept**: A primary Supervisor agent receives user intent, decomposes the problem, and delegates discrete tasks to specialized Worker agents (e.g. Coder, Reviewer, Tester), aggregating their outputs into a cohesive result.
- **Best Suited For**: Enterprise workflows, software company simulations (MetaGPT / ChatDev / Swarms), and cross-functional task swarms.

### 4.5. Dynamic Intent Routing & Self-Assembly
- **Concept**: The gateway agent dynamically analyzes incoming multi-modal requests, selects the optimal downstream subagent/model specialty on the fly, and injects runtime context-specific tool schemas without static hardcoding.
- **Best Suited For**: Open-ended conversational assistants, multi-tenant enterprise gateways, and adaptive customer service swarms.

### 4.6. Human-in-the-Loop (HITL) Gateways
- **Concept**: Cryptographic and procedural checkpoints where autonomous agents pause execution to request explicit human authorization before executing irreversible actions (financial transactions, production deployments, database writes).
- **Best Suited For**: Agentic commerce (AP2), SOC incident mitigations, and regulated clinical environments.

[Back to Top](#nexum--the-agentic-universe)

---

## 05. The Agentic Experience (AX)
*How humans control, monitor, and collaborate alongside autonomous agents.*

### 5.1. Vision & Control (Browser / Computer / GUI Use)
- **[Browser-Use](https://github.com/browser-use/browser-use)** `MIT` `80k Stars` — The leading open-source library for controlling web browsers via LLM agents; enables automated form filling, scraping, and SaaS interaction.
- **[Stagehand](https://github.com/browserbase/stagehand)** `MIT` — Browserbase's AI-first browser automation SDK built on Playwright with natural language actions, extraction, and observation.
- **[Skyvern](https://github.com/Skyvern-AI/skyvern)** `Apache 2.0` `11k Stars` — Open-source vision + LLM browser automation agent capable of navigating complex websites without brittle CSS selectors.
- **[UI-Tars](https://github.com/bytedance/ui-tars)** `Open Source` — ByteDance's GUI agent model trained for direct vision-based computer and web interaction across Windows, macOS, and mobile.
- **[Claude Computer Use / Claude in Chrome](https://claude.com)** `Proprietary` — Direct visual screen perception and mouse/keyboard action execution, available as a dedicated browser agent extension.
- **[OpenAI Operator](https://openai.com)** `Proprietary` — Autonomous browser agent capable of executing complex web tasks like travel booking, shopping, and research.
- **[Cline / Roo Code](https://github.com/cline/cline)** `MIT` `67k Stars` — VS Code extension agent featuring full autonomous terminal, file edit, and browser preview loops.
- **[Open Interpreter](https://github.com/KillianLucas/open-interpreter)** `MIT` `68k Stars` — Natural language command-line agent executing code locally across Python, JS, Shell, and native OS apps.
- **[computer-use-mini](https://github.com/joenayer/computer-use-mini)** `MIT` — Rust MCP server (`~8 MB` RAM) + MV3 Chrome extension for signed-in background tab automation, OS accessibility, PTYs, and filesystem control across Linux, macOS, and Windows.
- **[Midscene.js](https://github.com/web-infra-dev/midscene)** `MIT` — Multimodal AI-powered UI automation and visual testing tool for web apps that executes natural language steps via visual grounding.
- **[LaVague](https://github.com/lavague-ai/LaVague)** `Apache 2.0` — Large Action Model (LAM) framework generating executable browser automation code directly from visual web pages and natural language goals.
- **[Playwright AI Agent](https://github.com/microsoft/playwright)** `Apache 2.0` — Microsoft's autonomous end-to-end web testing and browser automation harness powered by vision-language agents.
- **[Agent S (OpenOS)](https://github.com/simular-ai/Agent-S)** `Apache 2.0` — Open-source GUI agent designed to autonomously interact with OS desktops, GUI applications, and multi-window environments.
- **[Cradle](https://github.com/BAAI-Agents/Cradle)** `Apache 2.0` — General computer control framework enabling multimodal agents to master desktop applications and open-world video games.
- **[OpenCLI](https://github.com/jackwener/OpenCLI)** `Apache-2.0` `★33.5k` — Make Any Website your CLI & automate your logged-in Chrome for AI agents Claude Code, Cursor, MCP. 170+ built-in site adapters + general browser primitives.
- **[Jobs_Applier_AI_Agent](https://github.com/feder-cr/Jobs_Applier_AI_Agent)** `MIT` `★32.9k` — AIHawk: AI job application bot, automated job search, job hunting, auto-apply to resume-matching jobs while you sleep.
- **[browser-harness](https://github.com/browser-use/browser-harness)** `MIT` `★19.5k` — Let Claude Code, Codex or Cursor use your real Chrome, logged in as you. One prompt to set up. Open source, MIT.
- **[web-ui](https://github.com/browser-use/web-ui)** `MIT` `★16.7k` — 🖥️ Run AI Agent in your browser.
- **[camofox-browser](https://github.com/jo-inc/camofox-browser)** `MIT` `★12.7k` — Stealth headless browser for AI agents — bypass Cloudflare, bot detection, and anti-scraping. Drop-in Puppeteer/Playwright replacement.
- **[crawl4ai](https://github.com/unclecode/crawl4ai)** `Apache-2.0` `★89k` — Official Crawl4AI Cloud: a hosted web scraping, extraction, and search API for AI agents. Free API key, 1,000 credits a month, no card. Fully open source: this repo is the Apache-2.0 crawler that powers it...
- **[CloakBrowser](https://github.com/CloakHQ/CloakBrowser)** `MIT` `★35.9k` — Stealth Chromium that passes every bot detection test. Drop-in Playwright replacement with source-level fingerprint patches. 50+ tests passed.
- **[page-agent](https://github.com/alibaba/page-agent)** `MIT` `★29.8k` — JavaScript in-page GUI agent. Control web interfaces with natural language.
- **[agent-desktop](https://github.com/vercel-labs/agent-desktop)** `Apache-2.0` `★29.1k` — Computer use CLI for AI agents.
- **[starnet](https://github.com/androoAGI/starnet)** `MIT` `★2.1k` — A living pixel-art station where real AI agents do real work. Local-first desktop agent harness - bring your own key, watch your crew actually run.
- **[playwright_mcp](https://github.com/oss-invisible/playwright_mcp)** `MIT` `★615` — invisible playwright mcp: Playwright MCP server undetected by anti-bots and captchas: AI agent browses the web on anti-detect stealth Firefox, Python, undetected browser automation, scraping, computer use.
- **[HolyClaude](https://github.com/CoderLuii/HolyClaude)** `MIT` `★2.7k` — AI coding workstation: Claude Code + web UI + 8 AI CLIs + headless browser + 50+ tools.
- **[pydantic-deepagents](https://github.com/vstorm-co/pydantic-deepagents)** `MIT` `★1.1k` — Open-source, self-hosted Claude Code - a terminal AI assistant and the Python framework behind it. Tool-calling, sandboxed execution, multi-agent teams, skills, checkpoints, unlimited context - on Pydantic...
- **[nanobrowser](https://github.com/nanobrowser/nanobrowser)** `Apache-2.0` `★14.6k` — Open-source AI agent for web automation. Use your real, logged-in browser to automate daily tasks.
- **[celesto](https://github.com/CelestoAI/celesto)** `Apache-2.0` `★2.1k` — Sandboxes for coding agents, CI runners and RL training.
- **[webbrain](https://github.com/webbrain-one/webbrain)** `Open Source` `★1.9k` — Open-source AI browser agent for Chrome and Firefox monorepo 🧠.
- **[BrowserKitten](https://github.com/Player-YN/BrowserKitten)** `MIT` `★1.6k` — A Chrome side-panel agent for your signed-in browser. Read pages, take action, create files, and run local follow-ups. Bring your own models.
- **[ClawBench](https://github.com/TIGER-AI-Lab/ClawBench)** `Apache-2.0` `★1.4k` — Open-source benchmark for browser AI agents on daily tasks.
- **[Browser4](https://github.com/platonai/Browser4)** `Apache-2.0` `★1.2k` — Browser4 — One Agent. All Browsers. Intelligent Extraction at Scale. Harness, CLI, swarm, coroutine safe, web mining, X-SQL, persistence, and more.
- **[WeWorker](https://github.com/WeWorker/WeWorker)** `Apache-2.0` `★1.2k` — Open-source desktop AI agent that takes real actions on websites — 33 adapters for mail, shopping, social, and more.
- **[desktop](https://github.com/browser-use/desktop)** `MIT` `★719` — Browser Use Desktop App.
- **[scout](https://github.com/outcrawlai/scout)** `Apache-2.0` `★667` — Scout: the open-source browser agent, by Outcrawl. Mirrored automatically from Outcrawl's own repository.
- **[OS-Agent-Survey](https://github.com/OS-Agent-Survey/OS-Agent-Survey)** `Open Source` `★491` — This is the repo for the paper "OS Agents: A Survey on MLLM-based Agents for Computer, Phone and Browser Use" ACL 2025 Oral.
- **[bux](https://github.com/browser-use/bux)** `MIT` `★465` — Browser Use Box: a 24/7 Claude Code agent for Playwright-style browser automation with Browser Use Cloud, Telegram, and a real browser on any box you own.
- **[browsentic](https://github.com/imshaikot/browsentic)** `Apache-2.0` `★335` — An agentic browser harness: an AI side panel & orb in your own logged-in Chrome, Edge, Arc, Brave or even Firefox run by the agent/subscription you already use Claude Code, Codex, Antigravity. Free, open...
- **[teracrawl](https://github.com/BrowserCash/teracrawl)** `MIT` `★294` — High-performance web crawler API optimized for LLMs. Turn any search or website into clean Markdown using remote browsers. Firecrawl alternative.
- **[socai](https://github.com/socai-io/socai)** `Apache-2.0` `★271` — Agent that actually understands social platforms. Fast. Precise. Deep.
- **[jev-social](https://github.com/socai-io/jev-social)** `MIT` `★247` — Open-source, local-first social media research agent for Instagram, TikTok, and LinkedIn. Jev routes read-only steps; socai CLI captures cited browser evidence.
- **[qz-browser-agent](https://github.com/alibaba/qz-browser-agent)** `Apache-2.0` `★242` — Local-first AI agent for Chrome: browser automation, web research, and data extraction with your own model.
- **[fastbrowse](https://github.com/agent-labs-dev/fastbrowse)** `MIT` `★238` — A fast browser agent: Jev picks each action from what is on the page, an LLM reads and plans, and every claim in an answer cites a quote from the page.
- **[browser-automation-script](https://github.com/yurt5179-arch/browser-automation-script)** `Open Source` `★223` — Automate browser form filling and page data extraction, with error logs for each run.
- **[FSB](https://github.com/fullselfbrowsing/FSB)** `MIT` `★210` — DOM-first AI browser automation for Chrome and MCP clients.
- **[system1-agents](https://github.com/ThinkFlowLab/system1-agents)** `Apache-2.0` `★192` — System 1 decision models Jev, Laya, Cua-S1 as brain for agents: Browser use, computer use, games and robotics.
- **[BrowserPilot](https://github.com/ai-naymul/BrowserPilot)** `MIT` `★184` — Open‑source alternative to Perplexity Comet, director.ai and firecrawl combined.
- **[benchmark](https://github.com/browser-use/benchmark)** `Open Source` `★184` — Open benchmarks for browser agents: BU Bench V2.1, 200 real web tasks. Rerun them with your own API keys.
- **[tubecli](https://github.com/tubecreate/tubecli)** `MIT` `★178` — ⚡ TubeCLI — The Ultimate Open Source AI Agents Ecosystem | Agents Browser · Agents Workflow · Agents Studio World.
- **[doma](https://github.com/dom-actions/doma)** `Open Source` `★162` — The open-source of DomA, an AI automation agent for the browser.
- **[octoweb](https://github.com/Muvon/octoweb)** `Apache-2.0` `★140` — Keyboard-first AI browser for macOS — WebKit + Rust, built-in AI sidebar, isolated workspaces, and an MCP server that lets your agents drive the web.
- **[aside-codemode](https://github.com/lidge-jun/aside-codemode)** `MIT` `★133` — One call where Aside used to spend fifty — rg-backed search, Aside-shaped file tools, and batched browser work inside a single sandboxed JavaScript block. On a real folder, 55s of find+grep became 1s.
- **[AgentLimb](https://github.com/hooosberg/AgentLimb)** `MIT` `★102` — MIT open-source Chrome extension 5.0★ on CWS + 100% local MCP bridge. Let any AI agent control multiple background tabs & profiles with native silent file upload.
- **[shuttle](https://github.com/shuttle-browser/shuttle)** `BSD-3-Clause` `★88` — A Chromium fork built for AI agents: built-in MCP server, per-agent logged-in identities, sessions as tab groups.
- **[OpenJev](https://github.com/alanhuangyoo/OpenJev)** `Apache-2.0` `★76` — OpenJev: open-source, local alternative to Jev. System-One decision models: typed questions in, calibrated probabilities out; general decisions and browser-agent steps.
- **[openbrowser](https://github.com/OpenBrowserAI/openbrowser)** `MIT` `★74` — OpenBrowser is an open-source, AI-native browser built on Chromium — a truly privacy-first alternative to ChatGPT Atlas, Perplexity Comet, and Dia.
- **[OpenBUA](https://github.com/AliSharjeell/OpenBUA)** `Open Source` `★69` — Open-source autonomous AI browser agent Chrome extension running locally in your authenticated browser. Researches web data, fills forms, automates workflows, and streams live results using active logins.
- **[HarnessBench](https://github.com/reacher-z/HarnessBench)** `Apache-2.0` `★68` — Benchmark for comparing agent harnesses on everyday online tasks — fixes the base model, varies the harness. Sister project of ClawBench, same scoring pipeline.
- **[mob3](https://github.com/mob3net/mob3)** `AGPL-3.0` `★64` — MOB3 is a terminal web browser built for Vim enthusiasts and AI agents.
- **[browser-copilot](https://github.com/dcc123456/browser-copilot)** `Open Source` `★59` — AI side-panel assistant for Chrome. Record any browser task once, then replay it as a reusable workflow — operator nodes, saved skills, scheduled runs. Multi-LLM, reads and acts on the page with your...
- **[browser-hands](https://github.com/214140846/browser-hands)** `MIT` `★59` — Give your AI agent hands in your own browser: Chrome extension + local MCP server. Logged-in, parallel, low CPU.
- **[jev-for-chrome](https://github.com/chy4pro/jev-for-chrome)** `MIT` `★46` — Jev for Chrome: drives the tab you are looking at with TypeSafe Jev, a sub-second decision model. Community port of browser-use/jev-ultrafast, not affiliated with TypeSafe.
- **[Agent-first-browse](https://github.com/SandeepAi369/Agent-first-browse)** `Apache-2.0` `★42` — Fast, token-efficient AI browser agent that sees, clicks, types, and completes real web tasks autonomously - with native MCP & CLI control.
- **[Fan-Browser-Agent](https://github.com/7757/Fan-Browser-Agent)** `MIT` `★40` — Open-source desktop AI agent with an embedded browser runtime and human-in-the-loop control.
- **[contact-use](https://github.com/browser-use/contact-use)** `Open Source` `★39` — ✉️ Use the power of browser-use to contact any person or organization... by any means necessary.
- **[browser_agent](https://github.com/rkvalandasu/browser_agent)** `MIT` `★38` — A smart AI agent that controls your browser with natural language, using Playwright and advanced LLMs to navigate, analyze, and perform tasks.
- **[OpenCometAI](https://github.com/princechouhan19/OpenCometAI)** `MIT` `★35` — Open Comet is a privacy-first autonomous AI browser agent for Chrome. It enables safe, multi-modal web automation with on-device PII & face redaction before any model sees your screen—supporting WebGPU...
- **[rtrvr-cli](https://github.com/rtrvr-ai/rtrvr-cli)** `Apache-2.0` `★33` — CLI + SDK to automate, scrape, and extract from the web — for AI agents and humans. Cloud or local browser, one command.
- **[BrowserKing](https://github.com/Mushisushi28/BrowserKing)** `Open Source` `★32` — Open-source browser agent Chrome extension — use any LLM GPT-4o, Claude, Gemini, Grok, DeepSeek, Llama, and more to control your browser.
- **[chrome-live-for-antigravity](https://github.com/CHANPAJN/chrome-live-for-antigravity)** `GPL-3.0` `★31` — Zero-dependency Chrome MV3 bridge & native SEP-1865 0-token live preview MCP App for Google Antigravity, Antigravity IDE & the official VS Code extension.

### 5.2. Voice & Presence
- **[Vapi.ai](https://vapi.ai)** `Commercial` `Sub-100ms Voice` — Developer platform for building sub-100ms ultra-low latency conversational voice agents with emotional nuance.
- **[LiveKit Agents](https://github.com/livekit/agents)** `Apache 2.0` `WebRTC Native` — Open-source framework for building real-time, multi-modal voice and video AI agents over WebRTC with sub-200ms latency.
- **[Cartesia Sonic](https://cartesia.ai)** `Commercial` `Sub-80ms API` — Sub-80ms voice generation API designed for real-time streaming agentic voice conversations.
- **[Retell AI](https://www.retellai.com/)** `Commercial` — Voice AI platform for building human-like conversational telephone and customer interaction agent swarms.
- **[Bland AI](https://bland.ai)** `Commercial` — Enterprise platform for building and scaling autonomous phone-call agent swarms for sales and operations.
- **[ElevenLabs + IBM watsonx Orchestrate](https://elevenlabs.io/enterprise)** `Commercial` — Enterprise voice integration bringing ElevenLabs high-fidelity voice synthesis into IBM's agentic workflow platform across 70+ languages.
- **[Ultravox v0.5](https://github.com/fixie-ai/ultravox)** `Apache 2.0` `Speech-LLM` — Open-source multimodal speech-LLM designed for direct audio-in audio-out conversational agent systems without transcription bottlenecks.
- **[Mini-Omni 2](https://github.com/gpt-omni/mini-omni2)** `Apache 2.0` — Open-source multimodal agent capable of simultaneous real-time voice, vision, and text understanding.
- **[orca](https://github.com/stablyai/orca)** `MIT` `★185k` — Orca lets you run a fleet of bots with your own subscription e.g. Claude Code, Grok, Agy, Codex. Available on desktop, mobile and remote runtime.
- **[anything2explainer](https://github.com/Vincentwei1021/anything2explainer)** `Open Source` `★4.1k` — Topic in, narrated explainer video out. A Claude Code / Codex skill that turns any topic into a black-canvas motion-graphics explainer video with TTS voiceover, subtitles and a chapter progress bar. Chinese...
- **[ChatTTS](https://github.com/2noise/ChatTTS)** `AGPL-3.0` `★40.1k` — A generative speech model for daily dialogue.
- **[qwen-audio-agent](https://github.com/QwenAudio/qwen-audio-agent)** `Apache-2.0` `★3.4k` — A realtime voice runtime that keeps Agents talking, working, and present. Real-time Voice Runtime for AI Agents.
- **[mlx-serve](https://github.com/ddalcu/mlx-serve)** `Open Source` `★2.9k` — Native LLM inference server for Apple Silicon. OpenAI + Anthropic API compatible. No Python. Zig backend, Swift frontend macOS app with chat, music, voice, video generation.
- **[VoiceMem](https://github.com/xzf-thu/VoiceMem)** `Apache-2.0` `★2.8k` — Infrastructure for the next generation of voice agents, designed to provide universal memory. It is divided into a left brain and a right brain, storing information and emotions respectively, while a fully...
- **[ten-vad](https://github.com/TEN-framework/ten-vad)** `Open Source` `★2.3k` — Voice Activity Detector VAD : low-latency, high-performance and lightweight.
- **[CyberVerse](https://github.com/Lynpoint/CyberVerse)** `GPL-3.0` `★2.2k` — Self hosted, real-time digital human agent platform. Build voice-first AI agents with WebRTC, persona memory, tools, RAG, and optional digital-human video.
- **[Patter](https://github.com/PatterAI/Patter)** `MIT` `★1.1k` — Open-source voice-AI SDK. The Vapi/Retell alternative for builders who want to own the stack. Give your AI agent a phone number in 4 lines — Python and TypeScript, MIT licensed, Twilio, Telnyx, and Plivo.
- **[ai-native-callcenter](https://github.com/rasonyang/ai-native-callcenter)** `Apache-2.0` `★974` — Open-source, self-hosted API-first AI call center: AI talks, code controls the call. AI agents answer every call; humans take over without dropping it. Runs on FreeSWITCH with your SIP trunk and realtime...
- **[rustpbx](https://github.com/restsend/rustpbx)** `MIT` `★878` — A PBX written by rust.
- **[tapq](https://github.com/spaceamoeba-t/tapq)** `Apache-2.0` `★604` — Multi-modal voice agent for your AI agents. Talk with Claude Code, Codex, and others by voice: answer their prompts, give instructions, ask what they did. Or just nod.
- **[ai-avatar-system](https://github.com/PunithVT/ai-avatar-system)** `MIT` `★604` — 🎭 AI Avatar / digital human platform — upload a photo, clone a voice, talk to any face in real time with lip-sync video. Open-source, self-hosted. Claude · Whisper · Chatterbox · MuseTalk.
- **[LLM-Agents-Ecosystem-Handbook](https://github.com/oxbshw/LLM-Agents-Ecosystem-Handbook)** `MIT` `★564` — One-stop handbook for building, deploying, and understanding LLM agents with 60+ skeletons, tutorials, ecosystem guides, and evaluation tools.
- **[deepgram-python-sdk](https://github.com/deepgram/deepgram-python-sdk)** `MIT` `★492` — Official Python SDK for Deepgram.
- **[sutando](https://github.com/sonichi/sutando)** `MIT` `★413` — My AI Stand. Realtime by day, rewriting itself by night. Summon my AI superpower.
- **[flowcraft](https://github.com/GizClaw/flowcraft)** `MIT` `★374` — Production-grade Go SDK for building AI agents with long-term memory, knowledge retrieval, and voice — runnable as a library, a daemon, or a real-time pipeline.
- **[AmphionLive](https://github.com/AmphionTeam/AmphionLive)** `Apache-2.0` `★321` — AmphionLive: An open-source full-duplex voice interaction agent. Open models, data, and harness.
- **[deepgram-js-sdk](https://github.com/deepgram/deepgram-js-sdk)** `MIT` `★291` — Official JavaScript SDK for Deepgram.
- **[esp32-thinks](https://github.com/raullenchai/esp32-thinks)** `MIT` `★258` — A multi-model Muse: personal AI voice assistant on ESP32 - wake word or knob, any OpenAI-compatible brain STT/chat/TTS mix-and-match, streaming replies, out of the box. Built on muse-gadget-sdk.
- **[streamcore-server](https://github.com/streamcoreai/streamcore-server)** `Apache-2.0` `★256` — Open-source realtime voice agent server in Go with WebRTC WHIP, barge-in, streaming STT/LLM/TTS pipelines, plugin system, multi-language SDKs, SIP telephony, ESP32 support & fully local mode.
- **[agent-call](https://github.com/XiyaoWang0519/agent-call)** `MIT` `★249` — Open-source MCP server for safe, stateful AI-agent phone calls with OpenAI Realtime and Twilio.
- **[agentcall](https://github.com/pattern-ai-labs/agentcall)** `MIT` `★245` — AgentCall lets AI Agents join meetings with voice, video & screen-share to build together. Supports Google Meet, Teams, Zoom Beta.
- **[mod_audio_stream](https://github.com/amigniter/mod_audio_stream)** `AGPL-3.0` `★243` — FreeSWITCH module for low-latency, bidirectional audio streaming over WebSocket. Designed for realtime voice AI and telephony integrations.
- **[Jev-Interaction](https://github.com/native-bond-lab/Jev-Interaction)** `Apache-2.0` `★238` — System-One-controlled full-duplex voice interaction: turn-taking as plain-language decisions judged by Jev.
- **[Lingbo-Desk](https://github.com/liguozheng-ac/Lingbo-Desk)** `MIT` `★218` — A Windows desktop voice agent with real-time conversation, a Live2D avatar, and background tasks for files, Office documents, and the web.
- **[hermes-talk](https://github.com/TheSmokeDev/hermes-talk)** `MIT` `★218` — Hermes Talk: realtime duplex voice for Hermes Agent. Rides your ChatGPT or X Premium subscription, no API key needed. OpenAI, Grok, Gemini. Terminal, Discord, dashboard.
- **[active-call](https://github.com/miuda-ai/active-call)** `Open Source` `★204` — A SIP/WebRTC voice agent.
- **[AIReceptionist](https://github.com/kirklandsig/AIReceptionist)** `AGPL-3.0` `★188` — Open-source, self-hosted AI phone receptionist powered by OpenAI Realtime API. High-fidelity speech-to-speech voice agent. Drop-in replacement for overpriced AI receptionist SaaS.
- **[speech-android](https://github.com/soniqo/speech-android)** `Apache-2.0` `★181` — On-device speech SDK for Android — ASR, TTS, VAD, and noise cancellation powered by ONNX Runtime with Qualcomm NNAPI acceleration.
- **[smitline](https://github.com/kaelorlabs/smitline)** `Apache-2.0` `★175` — Make phone calls and join Zoom, Microsoft Teams and Google Meet meetings from any AI agent. Open source and self-hosted, or use the hosted version beta at www.smitline.com.
- **[axiom-voice-agent](https://github.com/pheonix-delta/axiom-voice-agent)** `Apache-2.0` `★158` — Run a <400ms latency Voice Agent on just 4GB VRAM. Fully offline, no API keys required. Optimized for GTX 1650 and edge robotics with zero-copy inference. Apache 2.0.
- **[jargo](https://github.com/gojargo/jargo)** `BSD-2-Clause` `★151` — Real-time voice AI agents in Go: WebRTC, phone and LiveKit, STT → LLM → TTS or speech-to-speech, with turn-taking and barge-in. A Go port of Pipecat.
- **[voice-mcp-agent](https://github.com/h1papc11/voice-mcp-agent)** `MIT` `★142` — voice mcp ai agent to clone voices, synthesize speech and connect MCP agents to custom voices.
- **[open-cascade](https://github.com/egotv/open-cascade)** `Apache-2.0` `★138` — Open-source speech to speech, fully local, alternative to GPT-Live. One command runs the whole call on your Mac or GPU.
- **[sip-to-ai](https://github.com/aicc2025/sip-to-ai)** `Apache-2.0` `★124` — Turn any SIP call into a realtime AI voice agent OpenAI Realtime / Deepgram/Gemini Live/xAI Grok Voice.
- **[feros](https://github.com/ferosai/feros)** `Apache-2.0` `★118` — Open-source voice agent OS. Rust runtime, AI-driven builder, sub second latency. Self-host everything.
- **[alkove](https://github.com/alkove-ai/alkove)** `Apache-2.0` `★116` — On-device voice models and SDK: voice isolation, wake words, voice activity and voiceprints. In the browser WebAssembly, Python, Android, iOS, React Native and Flutter, with plugins for LiveKit Agents...
- **[ai-phone-agent](https://github.com/bobbylkchao/ai-phone-agent)** `MIT` `★110` — AI Phone Agent: A starter kit to build AI agents that answer real phone calls and talk to customers in real time. Amazon Connect, OpenAI SIP, and the OpenAI Realtime API. Dial +1 844-593-8442 to try the demo.
- **[benchmarks](https://github.com/coval-ai/benchmarks)** `Open Source` `★107` — Reproducible voice-AI benchmarking — TTS / STT / S2S latency and accuracy.
- **[speech-core](https://github.com/soniqo/speech-core)** `Apache-2.0` `★105` — On-device VAD / streaming STT / TTS / diarization in C++17 ONNX + LiteRT with a voice-agent pipeline. Linux, Windows, Android.
- **[hermes-live-voice](https://github.com/bielcarpi/hermes-live-voice)** `MIT` `★104` — Self-hosted realtime voice gateway for Hermes Agent. Keep talking while Hermes runs background tasks through local, Gemini Live, and OpenAI Realtime adapters.
- **[deepgram-go-sdk](https://github.com/deepgram/deepgram-go-sdk)** `MIT` `★93` — Official Go SDK for Deepgram.
- **[OpenVoiceUI](https://github.com/MCERQUA/OpenVoiceUI)** `MIT` `★90` — Voice-powered AI assistant platform — connect any LLM, any TTS, with a live web canvas, music generation, and agent orchestration using openclaw. Install: npx openvoiceui setup.
- **[agent-skills](https://github.com/livekit/agent-skills)** `MIT` `★87` — Agent Skills and a Claude Code plugin for building, testing, and shipping voice agents with LiveKit.

### 5.3. Dynamic Canvases, Artifacts & Agent-User Interfaces
- **[Google Antigravity Canvas](https://antigravity.google)** `Proprietary` — Multi-agent supervisor surface rendering live executable artifacts, code diff branches, and parallel subagent execution monitors.
- **[Claude Artifacts & Cowork Canvas](https://claude.ai)** `Proprietary` — Dynamic interactive side-by-side workspace rendering live React components, SVG diagrams, and document revisions.
- **[OpenAI Canvas](https://openai.com)** `Proprietary` — Collaborative canvas environment enabling targeted code edits, text refactorings, and interactive line-by-line debugging.
- **[Bolt.new Dynamic Workspace](https://bolt.new)** `Commercial` — In-browser full-stack development canvas running real Node.js runtimes, hot reload, and instant preview.
- **[ui](https://github.com/shadcn-ui/ui)** `MIT` `★130.7k` — Composable, accessible components with thoughtful defaults. Build your own component library with code you can customize, extend, and make your own.
- **[frontend-slides](https://github.com/zarazhangrui/frontend-slides)** `MIT` `★34.5k` — Create beautiful slides on the web using a coding agent's frontend skills.
- **[ai](https://github.com/vercel/ai)** `Open Source` `★28.6k` — The AI Toolkit for TypeScript. From the creators of Next.js, the AI SDK is a free open-source library for building AI-powered applications and agents.
- **[openui](https://github.com/thesysdev/openui)** `MIT` `★23.9k` — The Open Standard for Generative UI.
- **[OpenBot](https://github.com/CopilotKit/OpenBot)** `MIT` `★15.8k` — The open, self-hostable alternative to closed AI bots. Production-ready, fully customizable, and plugs into every stack: any agent, any model, any tool.
- **[tambo](https://github.com/tambo-ai/tambo)** `MIT` `★11.2k` — Generative UI SDK for React.
- **[morphic](https://github.com/miurla/morphic)** `Apache-2.0` `★9.4k` — An AI-powered search engine with a generative UI.
- **[agent-native](https://github.com/BuilderIO/agent-native)** `MIT` `★7.9k` — A framework for building agentic apps.
- **[OpenIntelligentUI](https://github.com/CopilotKit/OpenIntelligentUI)** `MIT` `★4.4k` — Open-Source Generative UI Framework.
- **[farfalle](https://github.com/rashadphz/farfalle)** `Apache-2.0` `★3.5k` — 🔍 AI search engine - self-host with local or cloud LLMs.

### 5.4. OS-Native & Background Deep Agents
*Always-on daemon, cron, and OS-level autonomous coding and research harnesses.*
- **[eigent](https://github.com/eigent-ai/eigent)** `Apache-2.0` `★16k` — Eigent Desktop: The Open-Source and Free Alternative to Claude Cowork.
- **[workany](https://github.com/workany-ai/workany)** `Open Source` `★1.5k` — Desktop Agent for Any Task.
- **[WindowsAgentArena](https://github.com/microsoft/WindowsAgentArena)** `MIT` `★929` — Windows Agent Arena WAA 🪟 is a scalable OS platform for testing and benchmarking of multi-modal AI agents.
- **[Amadeus](https://github.com/Code-Amadeus/Amadeus)** `AGPL-3.0` `★624` — Real-time multimodal desktop agent evolving toward a persistent AI OS interface 0.18 α.
- **[opensky](https://github.com/saadkamal/opensky)** `MIT` `★467` — An experimental open-source alternative to OpenAI Skydive for macOS, Windows and Linux. Control your desktop by voice or text. I built Opensky with GPT-6.3 Astra in Codex.
- **[terminaI](https://github.com/Prof-Harita/terminaI)** `Apache-2.0` `★428` — Open-source, local-first alternative to Cowork-style computer assistants: real PTY terminal ops, explicit approvals, JSONL audit logs. Windows + Linux + macOS. Model agnostic.
- **[NextChat](https://github.com/ChatGPTNextWeb/NextChat)** `MIT` `★89k` — ✨ Zero-config AI chat assistant. No API key needed — sign up and instantly chat with GPT-5, Claude 4, Gemini 2.5, DeepSeek & 100+ top models. Pay-as-you-go saves you more. Available on Web, iOS, macOS...
- **[CopilotForXcode](https://github.com/github/CopilotForXcode)** `MIT` `★6.4k` — AI coding assistant for Xcode.
- **[cheating-daddy](https://github.com/sohzm/cheating-daddy)** `GPL-3.0` `★5.7k` — Free, open-source AI assistant for live interviews, meetings and calls. Real-time answers from your screen and audio, hidden from screen sharing. macOS and Windows.
- **[pluely](https://github.com/iamsrikanthnani/pluely)** `GPL-3.0` `★2.8k` — Pluely is the AI assistant that stays on top of everything you do. Live transcription, instant answers, meeting recaps and screen understanding in one lightweight overlay for meetings, calls, coding and...
- **[WritingTools](https://github.com/theJayTea/WritingTools)** `GPL-3.0` `★2.6k` — The world's smartest system-wide grammar assistant; a better version of the Apple Intelligence Writing Tools. Works on Windows, Linux, & macOS, with the free Gemini API, local LLMs, & more.
- **[jarvis](https://github.com/isair/jarvis)** `Open Source` `★2.5k` — A 100% private and local AI assistant for your desktop. Always present, able to jump into conversations. Supports unlimited MCP tools and unlimited memory with self-learning. Free WisprFlow alternative with...

[Back to Top](#nexum--the-agentic-universe)

---

## 06. Vertical & Industry Agents
*Domain-specific intelligence deployed across global enterprise sectors.*

### 6.1. Engineering & Systems
- **[Claude Code](https://claude.com/code)** `CLI Native` `SWE-bench Top Tier` — Anthropic's terminal-native agent; highest reasoning ceiling in the category (69.2% SWE-bench Pro with Opus 4.8), featuring parallel subagents and background sessions.
- **[Google Antigravity 2.0](https://antigravity.google)** `Freemium` `Parallel Agent IDE` — Google's parallel-agent IDE built on the Windsurf acqui-hire; features split Editor View / Manager Surface for spawning and supervising multiple agents, powered by Gemini 3.5 Flash.
- **[Cursor 3 (Composer 2.5)](https://cursor.com)** `Freemium` `Parallel Worktrees` — AI-native code editor powered by Composer 2.5 (built on Kimi K2.5), scoring ~79.8% SWE-Bench Multilingual at lower compute costs with parallel worktree execution.
- **[OpenAI Codex CLI](https://openai.com/codex)** `Freemium` `#1 Terminal-Bench` — OpenAI's standalone cloud/CLI coding agent, #1 on the public Terminal-Bench 2.1 leaderboard with GPT-5.5.
- **[Void](https://github.com/voideditor/void)** `Apache 2.0` `Open-Source IDE` — The open-source AI code editor alternative to Cursor; provides complete control over model endpoints, privacy, and custom agent tools.
- **[Devin Desktop (formerly Windsurf)](https://cognition.ai)** `Commercial` — Cognition's relaunch of the Windsurf IDE, integrating the Devin cloud agent and Devin Terminal CLI for autonomous micro-VM runs.
- **[Augment Code](https://www.augmentcode.com/)** `Commercial` `Deep Semantic Index` — Enterprise AI coding platform with proprietary deep codebase semantic indexing, instant dependency-aware context, and collaborative multi-file agents.
- **[Codeium Windsurf (Cascade)](https://codeium.com/windsurf)** `Freemium` `Flows Engine` — Agentic IDE featuring Cascade real-time flows, multi-file editing, terminal tool execution, and codebase graph grounding.
- **[Kiro](https://kiro.dev)** `Commercial` — Spec-driven development IDE with event-driven hooks for structured spec-first code generation.
- **[OpenCode](https://github.com/sst/opencode)** `MIT` `180k+ Stars` — SST's open-source, model-agnostic terminal coding agent; the most-starred open-source terminal coding agent for local offline workflows.
- **[Trae](https://www.trae.ai/)** `Freemium` — ByteDance's adaptive AI-native IDE integrating context-aware coding agents into workspace workflows.
- **[Google Jules](https://jules.google)** `Freemium` — Google's asynchronous GitHub-issue-to-PR coding agent.
- **[Replit Agent 4](https://replit.com)** `Freemium` — Autonomous cloud IDE agent that plans, builds, tests, and deploys full-stack applications with parallel branch merging.
- **[GitHub Copilot (Cloud Agent)](https://github.com/features/copilot)** `Commercial` — GitHub-native issue-to-PR automation with flexible billing and cloud agent delegation.
- **[Aider](https://github.com/paul-gauthier/aider)** `MIT` `30k Stars` — Command-line pair programmer with git integration and automated commit formatting.
- **[SWE-agent](https://github.com/princeton-nlp/SWE-agent)** `MIT` — Princeton's open agent framework designed to solve GitHub issues autonomously.
- **[OpenHands (formerly OpenDevin)](https://github.com/All-Hands-AI/OpenHands)** `MIT` `46k Stars` — Open-source community project building autonomous software development agents.
- **[JetBrains Junie](https://www.jetbrains.com/junie/)** `Commercial` — Embedded agent for IntelliJ, PyCharm, and WebStorm with native MCP and codebase grounding.
- **[Amazon Q Developer Agent](https://aws.amazon.com/q/developer/)** `Commercial` — AWS's enterprise engineering agent capable of executing multi-repository feature implementations, dependency upgrades, and cloud security remediations in isolated sandboxes.
- **[Plandex](https://github.com/plandex-ai/plandex)** `AGPL-3.0` — Open-source, terminal-native AI coding engine designed for complex, multi-file code tasks with tree-based planning and long-horizon execution.
- **[AutoCodeRover](https://github.com/nus-apr/auto-code-rover)** `Apache 2.0` — Automated software engineering agent using AST and program structure analysis to navigate codebases and resolve complex GitHub issues.
- **[Agent QA](https://github.com/vostride/agent-qa)** `FSL-1.1-ALv2` — Self-improving QA agent for natural-language web and mobile regression tests with persistent test memory, a dashboard, CLI, MCP server, and agent skills.
- **[Qodo (formerly CodiumAI)](https://www.qodo.ai/)** `Commercial` `Agentic Testing` — Agentic code analysis platform offering automated test generation, PR review agents, and context-aware integrity verification.
- **[YYLO](https://github.com/yylo-dev/yylo)** `MIT` — Open-source command-line orchestrator for coding agents that runs each task in a dedicated branch/worktree behind typed task, validation, merge, and release-readiness boundaries, with a risk-based merge queue and receipt-backed repository changes.
- **[Orbi](https://github.com/orbi-build/orbi)** `AGPL-3.0` — Open-source agent that takes a labeled GitHub issue to a reviewed, merged pull request and a tagged release; an independent review session gates every merge, and it also runs ops tickets.
- **[ProPR](https://github.com/integry/propr)** `Apache 2.0` — Runs coding agents in parallel in isolated Docker containers and Git worktrees, turning labeled GitHub issues into reviewable pull requests with iterative review-and-fix workflows.
- **[Sqwakie](https://sqwakie.si/)** `FSL-1.1-ALv2` `Freemium` — Peer-to-peer walkie-talkie and Mission Control dashboard for a team's Claude Code and Codex agents: live agent status, shared kanban boards, MCP tools, Sqwakie Direct or Tailscale. Free for 2 people; self-hosted on macOS Apple Silicon and Linux.

- **[Kyboro](https://www.kyboro.com)** `Freemium` `Metacognition` — Autonomous AI coding platform (Desktop App, Chrome Extension, Web, and API) combining System 1/System 2 dual-process reasoning, real-time loop detection and strategy switching, Socratic pre-action filtering, and terminal, browser, and native GUI execution with GroundTruth verification across 174+ languages.
- **[Super Agent](https://super-agent.team/)** `Freemium` `Always-On` — Hosted always-on agent that runs Claude Code or Codex on your own connected Mac or Windows machines; hand it tasks from the web, WeChat or Telegram and it keeps working while you are away.
- **[Codewhale](https://github.com/codewhale-hq/Codewhale)** `MIT` `★41.3k` — Open-source Rust coding agent for terminal, web, and desktop. Any model, multi-agent fleets, MCP & plugins, OS sandboxing, and session receipts.
- **[oh-my-pi](https://github.com/can1357/oh-my-pi)** `MIT` `★41.2k` — ⌥ Coding agent with the IDE wired in. Built by Stencil Labs.
- **[qwen-code](https://github.com/QwenLM/qwen-code)** `Apache-2.0` `★31.4k` — An open-source AI coding agent that lives in your terminal.
- **[jcode](https://github.com/1jehuang/jcode)** `MIT` `★22.6k` — High performance coding agent harness written in Rust, built for heavy multi-agent dev workflows.
- **[parlant](https://github.com/emcie-co/parlant)** `Apache-2.0` `★18.4k` — Parlant lets you build and operate reliable CX and support agents from your own AI coding agents.
- **[freebuff](https://github.com/CodebuffAI/freebuff)** `Apache-2.0` `★14.7k` — Free unlimited AI coding agent for desktop, terminal CLI, browser, and full-stack app deployment — plus Buffy personal AI assistant. Used by 1M+ developers.
- **[mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent)** `MIT` `★10.6k` — The 100 line AI agent that solves GitHub issues or helps you in your command line. Radically simple, no huge configs, no giant monorepo—but scores >74% on SWE-bench verified!
- **[PI-Desktop](https://github.com/vastsa/PI-Desktop)** `LGPL-3.0` `★8.6k` — Local-first AI coding agent desktop: Electron + Rust host core + pi Agent Harness + user-installable plugins.
- **[Janus](https://github.com/janus-sh/Janus)** `MIT` `★6.6k` — A free coding agent in your terminal. It runs on the smartest free model that is up today.
- **[gstack](https://github.com/garrytan/gstack)** `MIT` `★144.1k` — Ship agent-written code you can trust: review, QA, a destructive-command guard and PRs that carry their own evidence, for Claude Code and other coding agents.
- **[taste-skill](https://github.com/Leonxlnx/taste-skill)** `MIT` `★129.5k` — Agent skills that give coding agents taste: art direction, reference images and a browser check instead of generic AI pages.
- **[claude-code-best-practice](https://github.com/shanraisshan/claude-code-best-practice)** `MIT` `★69.9k` — from vibe coding to agentic engineering - practice makes claude perfect.
- **[herdr](https://github.com/herdrdev/herdr)** `Apache-2.0` `★55.5k` — the runtime your coding agents live on.
- **[ai-website-cloner-template](https://github.com/JCodesMore/ai-website-cloner-template)** `MIT` `★41.1k` — Clone any website with one command using AI coding agents.
- **[vibe-kanban](https://github.com/BloopAI/vibe-kanban)** `Apache-2.0` `★29k` — Get 10X more out of Claude Code, Codex or any coding agent.
- **[planning-with-files](https://github.com/OthmanAdi/planning-with-files)** `MIT` `★28.6k` — Planning with Files PWF is a Markdown planning skill for AI coding agents. Resume work after a context reset, keep parallel tasks separate and record what was tested. Works with Claude Code, Codex, Cursor...
- **[cezar](https://github.com/open-mercato/cezar)** `MIT` `★1.3k` — Open-source orchestrator and ADE for running Claude Code, Codex, OpenCode, Pi and other AI coding agents in parallel — locally or 24/7 on your own server.
- **[SWE-AF](https://github.com/Agent-Field/SWE-AF)** `Apache-2.0` `★1.2k` — Autonomous software engineering fleet of AI agents for production-grade PRs on AgentField: plan, code, test, and ship.
- **[loki-mode](https://github.com/asklokesh/loki-mode)** `Open Source` `★1.1k` — Autonomous software factory. Give it a GitHub issue, a spec or a one-line task; get back a pull request with a signed receipt anyone can re-check offline. Runs on your machine with your own keys: Claude...
- **[most-capable-agent-system-prompt](https://github.com/fainir/most-capable-agent-system-prompt)** `MIT` `★900` — A copy-paste system prompt that has your coding agent Claude Code, Codex, Cursor build a self-improving agent system for any computer work. Try the lead follow-up demo at the website link.
- **[alphacode](https://github.com/dragonked2/alphacode)** `MIT` `★763` — Free MIT AI coding agent — bring Claude, GPT, Gemini, DeepSeek, Ollama +50 more. Swarm mode, 40+ tools, browser & desktop automation, built in Rust.
- **[flow-next](https://github.com/gmickel/flow-next)** `MIT` `★738` — Turn a feature request into a pull request with a spec, automated cross-model review, live QA and evidence for each requirement. Flow-Next One and Classic are agentic coding plugins for Claude Code, Codex...
- **[agent-orchestrator](https://github.com/OrchestratorInc/agent-orchestrator)** `Apache-2.0` `★15.9k` — Plan, run and supervise fleets of agents from task to merged PR. Desktop macOS, Windows, Linux + iPhone & Android apps. Supports Claude Code, Codex & 35+ coding agents.
- **[zeroshot](https://github.com/the-open-engine/zeroshot)** `MIT` `★2.4k` — The meta factory. Build your own software factory for Claude Code, Codex and other coding agents, as a directed cyclic graph the engine enforces. Runs locally on your subscription.
- **[Lody](https://github.com/LodyAI/Lody)** `Apache-2.0` `★1.9k` — Share coding agents with your team on phone and desktop.
- **[reason-network](https://github.com/reason-machines/reason-network)** `Apache-2.0` `★1.9k` — Reason Network: your team's coding agents, talking to each other. The engine behind `reason network`.
- **[rax](https://github.com/robot-agent-exploration/rax)** `Apache-2.0` `★452` — RAX: open-source harness where coding agents act as robot-use agents RUA and self-improve through online exploration.
- **[localix-cli](https://github.com/localixai/localix-cli)** `MIT` `★372` — A lightweight coding agent for your terminal, editor and CI.
- **[openinterpreter](https://github.com/openinterpreter/openinterpreter)** `Apache-2.0` `★69.1k` — A coding agent for open models like Kimi K3.1 and GLM 5.3.
- **[FreeHand](https://github.com/microsoft/FreeHand)** `MIT` `★12.1k` — The bitter lesson, applied to agent harnesses: preset workflows help weaker models but hold frontier ones back. Freehand keeps only one bash tool, a ~200-word prompt, a context the model manages itself, and...
- **[TokenEconomizer](https://github.com/microsoft/TokenEconomizer)** `MIT` `★9.3k` — Experience-Driven Black-Box Cost Control for Coding Agents.
- **[locally-uncensored](https://github.com/PurpleDoubleD/locally-uncensored)** `AGPL-3.0` `★9.2k` — The all-in-one local AI studio for your desktop: chat, image and video generation and a coding agent in one free, open source app. Windows and Linux. No Docker, no terminal, no cloud required.
- **[yao](https://github.com/YaoApp/yao)** `Open Source` `★8.4k` — ✨ All your agents and workspaces in one place, on every device you own. Track tasks on a board, accessible from desktop, mobile, browser, or API. Self-hosted.
- **[openevolve](https://github.com/algorithmicsuperintelligence/openevolve)** `Apache-2.0` `★8k` — Open-source implementation of AlphaEvolve.
- **[gepa](https://github.com/gepa-ai/gepa)** `MIT` `★7.8k` — Optimize prompts, code, and more with AI-powered Reflective Optimization.
- **[agents-cli](https://github.com/google/agents-cli)** `Apache-2.0` `★6.6k` — The CLI and skills that turn any coding assistant into an expert at creating, evaluating, and deploying AI agents on Google Cloud.
- **[rllm](https://github.com/rllm-org/rllm)** `Apache-2.0` `★5.9k` — Democratizing Reinforcement Learning for LLMs.
- **[vibesdk](https://github.com/cloudflare/vibesdk)** `MIT` `★5.5k` — An open-source vibe coding platform that helps you build your own vibe-coding platform, built entirely on Cloudflare stack.
- **[html-video](https://github.com/nexu-io/html-video)** `Apache-2.0` `★5k` — Programmatic video for coding agents — HTML to video on your laptop. Turn HTML, CSS & data into real MP4s with pluggable render engines, 21 templates, AI soundtrack. Apache-2.0, no per-render fees. An...
- **[harnessrouter](https://github.com/HarnessRouter/harnessrouter)** `Apache-2.0` `★4.7k` — HarnessRouter Community Edition: the self-hosted, Apache-2.0 edition of the unified interface for agent harnesses. Run Codex, Claude Code, Hermes, PI, DSH, and more through one API, with sessions...
- **[command-code](https://github.com/CommandCodeAI/command-code)** `Open Source` `★4.3k` — Command Code AI — the best coding agent for open models.
- **[go-modern-guidelines](https://github.com/JetBrains/go-modern-guidelines)** `Apache-2.0` `★4k` — Help AI coding agents write modern Go.
- **[zeron](https://github.com/zeronsh/zeron)** `MIT` `★4k` — A native control plane for Claude Code, Codex, Cursor, Devin and other coding agents.
- **[claude_codex_bridge](https://github.com/SeemSeam/claude_codex_bridge)** `Open Source` `★3.7k` — Visible multi-agent CLI workspace for mixing Codex, Claude, Gemini, Kimi, Qwen, Cursor, Copilot, Pi, OpenCode, and other AI coding agents.
- **[grok-cli](https://github.com/superagent-ai/grok-cli)** `MIT` `★3.5k` — An open-source coding agent for the Grok API.
- **[openlit](https://github.com/openlit/openlit)** `Apache-2.0` `★3.2k` — Open-source intelligence layer for AI ROI: OpenTelemetry-native AI agent & LLM observability with evals, guardrails, prompt management, cost & GPU monitoring. Self-host free.
- **[Fuxi](https://github.com/fuxicodex/Fuxi)** `Open Source` `★3.1k` — FuXi is a fast, self-contained AI coding agent that lives in your terminal — edit code, run commands, and drive tools, with cost-aware routing across LLM providers.
- **[cocoindex-code](https://github.com/cocoindex-io/cocoindex-code)** `Apache-2.0` `★3k` — A super light-weight embedded code search engine CLI AST based that just works - improves speed and efficiency for coding agent 🌟 Star if you like it!
- **[pinvou-agent](https://github.com/Pinvou/pinvou-agent)** `MIT` `★3k` — Open-source desktop AI agent for tools, files, knowledge, workflows, and real deliverables.
- **[teaql-agent-kit](https://github.com/teaql/teaql-agent-kit)** `MIT` `★2.8k` — A model-driven harness for AI coding agents: semantic modeling, app generation, progressive API Assist and evidence-based verification.
- **[delegate-skills](https://github.com/amElnagdy/delegate-skills)** `MIT` `★2.8k` — Delegate a coding task to a separate coding agent CLI, review the diff, land the commit yourself — one per implementer.
- **[happier](https://github.com/happier-dev/happier)** `MIT` `★2.8k` — Web, Desktop & Mobile client and orchestrator for Codex, Claude Code, OpenCode, Pi, Cursor, Grok, Antigravity, Kimi, Augment Code, Qwen, fully end-to-end encrypted.
- **[little-coder](https://github.com/itayinbarr/little-coder)** `Apache-2.0` `★2.8k` — A harness optimized to smaller LLMs.
- **[agent-purge](https://github.com/ZiChuanLan/agent-purge)** `MIT` `★2.6k` — One persona, many coding agents. Replace or inject system prompts across codex, claude, opencode, grok, omp, hermes, pi, zcode - with a local web console.
- **[fable-method](https://github.com/Sahir619/fable-method)** `MIT` `★2.3k` — The Fable Workflow: how Claude Fable 5 worked, distilled into skills any model can run, with the eval that keeps it honest. Think / act / prove.
- **[BeautifulRust](https://github.com/morganlinton/BeautifulRust)** `MIT` `★2.3k` — Agent Skills that teach coding agents to write, review, and port idiomatic Rust, plus a tested clippy config. Works with Claude Code, Codex, Copilot, Cursor, and Gemini CLI.
- **[open-cowork](https://github.com/OpenCoworkAI/open-cowork)** `MIT` `★2.3k` — Open-source AI agent desktop app for Windows & macOS. One-click install Claude Code, MCP tools, and Skills — with sandbox isolation, multi-model support, and Feishu/Slack integration.
- **[ante](https://github.com/AntigmaLabs/ante)** `Apache-2.0` `★2.2k` — Ghost in your shell. Ante is a self-contained agent harness with a highly optimized core. It works like Claude Code or Codex, with none of their dependencies or model constraints.
- **[cc-safety-net](https://github.com/kenryu42/cc-safety-net)** `MIT` `★2.2k` — A pre-execution guard for AI coding agents. It blocks destructive Git and file system commands, plus common attempts to access sensitive files, before a tool call runs. Supports Amp Code, Antigravity CLI...
- **[nimbalyst](https://github.com/nimbalyst/nimbalyst)** `MIT` `★2.2k` — Nimbalyst - The open-source visual workspace for Claude Code, Codex, and OpenCode. Run multiple coding agents in parallel, edit their work visually in markdown, mockups, and diagrams, and track tasks. Free...
- **[ATLAS](https://github.com/inferstep/ATLAS)** `AGPL-3.0` `★2.1k` — Adaptive Test-time Learning and Autonomous Specialization.
- **[CoreCoder](https://github.com/he-yufeng/CoreCoder)** `MIT` `★2k` — Minimal AI coding agent ~1,000 lines of Python inspired by Claude Code. Works with any LLM. Think NanoGPT for coding agents. Formerly NanoCoder.
- **[heym](https://github.com/heymrun/heym)** `Open Source` `★1.9k` — Build agentic systems. Run them with confidence. Orchestrate agents, automate business processes, inspect every execution, and keep humans in control. Deploy Heym on your own infrastructurek8s - docker.
- **[zero](https://github.com/Twigpine/zero)** `MIT` `★1.8k` — The coding agent that answers to you, your model, your machine, your rules.
- **[zerostack](https://github.com/gi-dellav/zerostack)** `GPL-3.0` `★1.8k` — Lightweight coding agent written in Rust, optimized for memory footprint and performance.
- **[Empryo](https://github.com/proxysoul/Empryo)** `Open Source` `★1.7k` — AI coding harness for desktop, terminal and CI. Maps your repo, edits code by symbol through AST and LSP, then runs your checks. Any model or the plan you already pay for. Get it at https://empryo.com.
- **[pi-mcp-adapter](https://github.com/nicobailon/pi-mcp-adapter)** `MIT` `★1.7k` — Token-efficient MCP adapter for Pi coding agent.
- **[open-artifacts](https://github.com/openartifactsai/open-artifacts)** `Apache-2.0` `★1.6k` — Open, agent- and model-agnostic artifacts, all saved locally as plain files — edit, comment on, and export slides, UI designs, design systems, whiteboards, sheets, dashboards, docs, and motion.
- **[tty7](https://github.com/l0ng-ai/tty7)** `Apache-2.0` `★1.6k` — The terminal that outlives its window. Shells survive quitting the app, agents can drive other agents, and remote machines work the same way. Pure Rust, GPU-rendered.
- **[opencode-telegram-bot](https://github.com/grinev/opencode-telegram-bot)** `MIT` `★1.4k` — OpenCode mobile client via Telegram: run and monitor AI coding tasks from your phone while everything runs locally on your machine. OpenCode V2 support.
- **[10x](https://github.com/ntegrals/10x)** `MIT` `★1.4k` — ⚡️ 10x - Up to 20x faster AI coding with multi-step Superpowers. Open-source agent with smart model routing, BYOK, fully self-hosted.
- **[Awwwards-mcp](https://github.com/INSANE0777/Awwwards-mcp)** `MIT` `★1.2k` — Free, open-source MCP server that gives AI coding agents Claude Code, Codex, Cursor, OpenCode, ZCode… design inspiration from award-winning websites - search with real screenshots, pull design DNA, capture...
- **[cuga-agent](https://github.com/cuga-project/cuga-agent)** `Apache-2.0` `★1.2k` — CUGA is an open-source generalist agent harness for the enterprise, supporting complex task execution on web and APIs, OpenAPI/MCP integrations, composable architecture, reasoning modes, and policy-aware...
- **[ref-tools-mcp](https://github.com/ref-tools/ref-tools-mcp)** `MIT` `★1.2k` — Helping coding agents never make mistakes working with public or private libraries without wasting the context window.
- **[MiniCode](https://github.com/LiuMengxuan04/MiniCode)** `MIT` `★1.2k` — A lightweight terminal coding assistant with Claude Code-like workflow, tool loop, and TUI architecture, built for learning and experimentation. Multi-language support: TypeScript , Python and Rust...
- **[superdesign-skill](https://github.com/superdesigndev/superdesign-skill)** `MIT` `★1.2k` — The design skill for Claude Code, Cursor and any coding agent. Stop shipping AI-slop UI: turn it into shippable, tasteful frontend. Install: npx skills add superdesigndev/superdesign-skill. Powered by...
- **[sozoro](https://github.com/K9i-0/sozoro)** `MIT` `★1.1k` — Self-hosted, mobile-first ADE Agentic Development Environment for Codex, Claude, and Antigravity — run agents on your machine and work from iPhone, Android, iPad, and Mac.
- **[parallel-code](https://github.com/johannesjo/parallel-code)** `MIT` `★1.1k` — Run Claude Code, Codex, Copilot and other agent CLIs in parallel worktrees, then check what each one did before you merge.
- **[opencode-manager](https://github.com/chriswritescode-dev/opencode-manager)** `MIT` `★1.1k` — A self-hosted command center for OpenCode. Sessions, git, terminal, and schedules in one web app, from your phone or desktop.
- **[secfoo](https://github.com/secfoo-com/secfoo)** `MIT` `★1.1k` — Security review, orchestrated by your coding agent. SAST, secret scanning, SCA, threat modeling and architecture review with Claude Code, Copilot, Codex, Gemini, Cursor or an API key. Reads your design...
- **[deeptide](https://github.com/paean-ai/deeptide)** `MIT` `★1.1k` — Built by DeepSeek, for DeepSeek — a Swift-native macOS coding agent.
- **[claude-code-memory-setup](https://github.com/lucasrosati/claude-code-memory-setup)** `MIT` `★1.1k` — Up to 71.5x fewer tokens per session on Claude Code with Obsidian + Graphify. Persistent memory, codebase knowledge graphs, and chat import pipeline. 🇧🇷 PT-BR included.
- **[hax](https://github.com/OleksandrChekhovskyi/hax)** `MIT` `★1.1k` — A minimalist, terminal-native coding agent written in C.
- **[OpenAlpha_Evolve](https://github.com/shyamsaktawat/OpenAlpha_Evolve)** `MIT` `★1.1k` — OpenAlpha_Evolve is an open-source Python framework inspired by the groundbreaking research on autonomous coding agents like DeepMind's AlphaEvolve.
- **[nanocode](https://github.com/nanocodexyz/nanocode)** `Apache-2.0` `★1k` — Frontier harness for durable agents: run Codex, Claude, Antigravity, and Pi in one binary nc with subscriptions, API keys, or MPP, or embed in Rust and WASM.
- **[fence](https://github.com/fencesandbox/fence)** `Apache-2.0` `★1k` — Lightweight, container-free sandbox for running commands with network and filesystem restrictions.

### 6.2. DevOps, SRE & Cloud Infrastructure
- **[Kubiya](https://www.kubiya.ai)** `Commercial` — Conversational DevOps and infrastructure automation agent executing operations across Kubernetes, Terraform, and cloud platforms.
- **[Rootly AI SRE Agent](https://rootly.com)** `Commercial` — Autonomous SRE and incident response agent automating incident triage, status page communications, and post-mortem generation.
- **[K8sGPT](https://k8sgpt.ai/)** `Apache 2.0` `K8s Remediation` — Kubernetes SRE agent that scans clusters, diagnoses complex YAML/runtime errors in plain English, and provides automated remediation actions.
- **[PagerDuty Advance Agents](https://www.pagerduty.com/platform/generative-ai/)** `Commercial` — Enterprise incident triage agent automating responder mobilization, runbook diagnostics, and incident timeline summaries.
- **[Shoreline AI](https://shoreline.io/)** `Commercial` — Cloud reliability agent that auto-detects operational anomalies and triggers autonomous remediation workflows across production fleets.
- **[Dynatrace Davis CoPilot](https://www.dynatrace.com/)** `Commercial` — Observability agent leveraging deterministic topology graphs to automate root-cause analysis and cloud remediation.
- **[QwenPaw](https://github.com/agentscope-ai/QwenPaw)** `Apache-2.0` `★38.4k` — Your Personal AI Assistant; easy to install, deploy on your own machine or on the cloud; supports multiple chat apps with easily extensible capabilities.
- **[OpenSandbox](https://github.com/opensandbox-group/OpenSandbox)** `Apache-2.0` `★18.5k` — Secure, Fast, and Extensible Sandbox runtime for AI agents.
- **[mobilerun](https://github.com/droidrun/mobilerun)** `MIT` `★10.3k` — Open-source mobile automation framework for Android and iOS. Use Python, the CLI, or MCP to control local devices and emulators or automate workflows across cloud phone fleets. Run mobile tests and phone...
- **[Yearning](https://github.com/cookieY/Yearning)** `AGPL-3.0` `★9k` — 🤖 AI Agentic SQL Review & Database Change Governance Platform for MySQL, PostgreSQL, TiDB, OceanBase & PolarDB.
- **[intentkit](https://github.com/crestalnetwork/intentkit)** `MIT` `★6.5k` — IntentKit is an open-source, self-hosted cloud agent cluster that manages a collaborative team of AI agents for you.
- **[postiz-app](https://github.com/gitroomhq/postiz-app)** `AGPL-3.0` `★43.8k` — 📨 The ultimate agentic social media scheduling tool 🤖.
- **[kestra](https://github.com/kestra-io/kestra)** `Apache-2.0` `★30.5k` — Orchestrate everything, everywhere. The open-source control plane for workflows across data, infrastructure, business processes and AI agents. Declarative YAML, event-driven, any language, Git-versioned...
- **[cs249r_book](https://github.com/harvard-edge/cs249r_book)** `Open Source` `★30.5k` — Machine Learning Systems: Foundations, Scaling, Agentic AI, and Physical AI Vols I–IV • Harvard CS249r | https://mlsysbook.ai.
- **[dapr](https://github.com/dapr/dapr)** `Apache-2.0` `★26.2k` — Dapr is a portable runtime for building distributed applications across cloud and edge, combining event-driven architecture with workflow orchestration.
- **[harness-sdk](https://github.com/strands-agents/harness-sdk)** `Apache-2.0` `★9.5k` — Build an agent harness and control it end-to-end. Open-source SDK for production AI agents in Python & TypeScript - any model, any cloud.
- **[sre](https://github.com/SmythOS/sre)** `MIT` `★1.3k` — The SmythOS Runtime Environment SRE is an open-source, cloud-native runtime for agentic AI. Secure, modular, and production-ready, it lets developers build, run, and manage intelligent agents across local...
- **[OpenSwarm](https://github.com/Intrect-io/OpenSwarm)** `MIT` `★873` — OpenSwarm — Autonomous AI dev team orchestrator powered by Claude Code CLI. Discord control, Linear integration, cognitive memory.
- **[CompanyOS](https://github.com/kortix-ai/CompanyOS)** `Open Source` `★20.9k` — Kortix CompanyOS – the open-source operating system for the AI-native company. Connect every data source, orchestrate agents, and keep their skills, memory and connectors in one git repo you own. Any model...
- **[eventmesh](https://github.com/apache/eventmesh)** `Apache-2.0` `★1.8k` — EventMesh is a new generation serverless event middleware for building distributed event-driven applications.
- **[holmesgpt](https://github.com/HolmesGPT/holmesgpt)** `Apache-2.0` `★4.1k` — SRE Agent - CNCF Sandbox Project.
- **[agent](https://github.com/stakpak/agent)** `Apache-2.0` `★1.9k` — Ship your code, on autopilot. An open source agent that lives on your machines 24/7 and keeps your apps running. 🦀.
- **[ongrid](https://github.com/ongridio/ongrid)** `AGPL-3.0` `★1.3k` — An ops AI Agent that understands your infrastructure, finds the root cause, and fixes it — right from Slack, Telegram, Lark or DingTalk.
- **[yoagent](https://github.com/yologdev/yoagent)** `MIT` `★385` — The agent loop for Rust — stream from 7 LLM protocols, run tools, loop until done. From a laptop to a Cloudflare Worker.
- **[synapse-ai](https://github.com/synapseorch-ai/synapse-ai)** `AGPL-3.0` `★346` — SynapseOrch: AI workflows that follow the plan. Describe a job, approve the steps, run them on any model, local or cloud. MCP server included. Open source AGPL-3.0.

### 6.3. Deep Research & Intelligence
- **[Perplexity Deep Research](https://www.perplexity.ai/)** `Proprietary` `Multi-Hop Search` — Autonomous multi-step research agent executing dozens of web queries, citations, and analytical synthesis to produce exhaustive reports.
- **[OpenAI Deep Research](https://openai.com/)** `Proprietary` `Long-Form Papers` — Deep research agent that browses hundreds of web sources asynchronously and generates long-form research papers.
- **[GPT Researcher](https://github.com/assafelovic/gpt-researcher)** `Apache 2.0` `20k Stars` — Autonomous open-source agent that executes parallel web scraping, aggregates 20+ sources, and compiles comprehensive research papers with citations.
- **[Stanford STORM](https://github.com/stanford-oval/storm)** `MIT` — Synthesis of Topic Outlines through Grounded LLM Multi-Agent Interaction for generating structured, Wikipedia-style deep research reports.
- **[Hebbia Matrix](https://www.hebbia.ai/)** `Commercial` — Enterprise research agent analyzing thousands of financial, legal, and unstructured documents simultaneously in a spreadsheet interface.
- **[Elicit Research Agent](https://elicit.com/)** `Commercial` — Automated literature review and scientific synthesis agent analyzing over 200 million academic papers.
- **[Consensus](https://consensus.app/)** `Commercial` — Research agent that searches academic literature, synthesizes consensus across clinical/scientific studies, and extracts evidence.
- **[Agon](https://github.com/AutoResearch-Factory/Agon)** `MIT` `Autonomous Research` — Claude Code plugin that runs multi-agent research loops from a bare topic to running experiments. Its 18 roles fit in 230.6 KiB of prompts, the smallest footprint among cross-disciplinary autoresearch systems, and one run went 30 days unattended.
- **[feynman](https://github.com/Companion-Inc/feynman)** `MIT` `★10.2k` — The open source AI research agent.
- **[Arbor](https://github.com/RUC-NLPIR/Arbor)** `Apache-2.0` `★1.2k` — A generalist autonomous research agent — runs experiments, researches, and iteratively optimizes, autonomously.
- **[opencrabs](https://github.com/opencrabs/opencrabs)** `MIT` `★1k` — The all-in-one AI agent. Build mobile apps, frontend, backend, manages files, deep research, schedule tasks and events. Self-improving, self-healing, fully autonomous. TUI, CLI and Daemon. Connect to your...
- **[data-to-paper](https://github.com/Technion-Kishony-lab/data-to-paper)** `MIT` `★834` — data-to-paper: Backward-traceable AI-driven scientific research.
- **[llm-for-zotero](https://github.com/yilewang/llm-for-zotero)** `AGPL-3.0` `★3.8k` — An open-source research agent system for your Zotero library.
- **[Deep-Research-skills](https://github.com/Weizhena/Deep-Research-skills)** `MIT` `★2.7k` — Structured deep research skill for Claude Code/Open Code/Codex with human-in-the-loop control.
- **[AutoSci](https://github.com/PKU-DAIR/AutoSci)** `MIT` `★1.8k` — AutoSci: Your Personal Research Agent — an AI partner that remembers all of your research. https://autosci.pkudair.site | arXiv:2605.31468.
- **[MedAgents](https://github.com/gersteinlab/MedAgents)** `Open Source` `★374` — ACL 2024 Findings MedAgents: Large Language Models as Collaborators for Zero-shot Medical Reasoning https://arxiv.org/abs/2311.10537.
- **[Deep-Research-Survey](https://github.com/mangopy/Deep-Research-Survey)** `Open Source` `★323` — A Systematic Survey of Deep Research.

### 6.4. Business, Finance & HR
- **[Statsnet](https://github.com/usenetstate/statsnet-mcp)** — Background check any company in the world: registration, executives, courts and finances. Endpoint: `https://statsnet.co/mcp` · Registry: `io.github.usenetstate/statsnet`
- **[Salesforce Agentforce](https://salesforce.com/agentforce)** `Commercial` `Enterprise Swarm` — Autonomous enterprise agent suite across CRM, sales pipeline, service triage, and marketing workflows.
- **[Claude Cowork](https://claude.ai)** `Anthropic` `Knowledge Ops` — Desktop agentic platform for knowledge work — reconciling spend, building trackers from contract folders, and assembling decks from transcripts across connected apps.
- **[Workday Sana](https://workday.com)** `Commercial` — Enterprise AI agent suite automating HR, payroll, procurement, and financial operations.
- **[SAP Joule Studio 2.0](https://sap.com)** `Commercial` — Enterprise agent layer for supply chain, HCM, and ERP business processes across SAP environments.
- **[Microsoft Agent 365](https://microsoft.com)** `Commercial` — Control plane for building, deploying, and governing business agents inside Microsoft 365 environments.
- **[Glean](https://glean.com)** `Commercial` — Enterprise search and autonomous agent engine connected across Slack, Google Drive, Jira, and Notion.
- **[Enhanciar](https://enhanciar.in)** `Commercial` — Company brain that answers from Slack, Gmail, Drive, Notion and other work tools with source links, then drafts replies and tickets that wait for a person to approve.
- **[FinRobot](https://github.com/AI4Finance-Foundation/FinRobot)** `MIT` `Quantitative Agent` — Open-source financial AI agent platform designed for quantitative analysis, equity research, algorithmic trading, and SEC filing synthesis.
- **[Invompt](https://invompt.com/)** `Hosted MCP` `Invoicing` — Turn AI-host work into invoices you review before send — Continue as guest or OAuth via hosted MCP. Endpoint: `https://mcp.invompt.com/mcp`
- **[AgonAlpha](https://github.com/AutoResearch-Factory/AgonAlpha)** `MIT` `Alpha Mining` — The first alpha-mining agent system that combines verified artifact search with a fresh-context reviewer that reruns evaluations and can veto candidates. On WorldQuant BRAIN, 17 of 60 submissions reached SPECTACULAR, with Fitness up to 9.50 and Sharpe up to 3.48.
- **[Vibe-Trading](https://github.com/HKUDS/Vibe-Trading)** `MIT` `★40.1k` — "Vibe-Trading: Your Personal Trading Agent".
- **[FinceptTerminal](https://github.com/Fincept-Corporation/FinceptTerminal)** `AGPL-3.0` `★34.8k` — FinceptTerminal is a modern finance application offering advanced market analytics, investment research, and economic data tools, designed for interactive exploration and data-driven decision-making in a...
- **[ALTA](https://github.com/kyky2347/ALTA)** `Apache-2.0` `★1.1k` — Autonomous LLM Trading Asterism — a research-only multi-agent trading platform with evidence-first research, an auditable console, Shadow simulation and explicitly authorized broker execution.
- **[swapper-toolkit](https://github.com/swapperfinance/swapper-toolkit)** `MIT` `★852` — DeFi toolkit for AI agents and coding assistants — deposit funds, execute trades, and manage crypto wallets. Works with Claude Code, Cursor, Windsurf, OpenClaw, CrewAI, AutoGPT, and other AI agent frameworks.
- **[lumibot](https://github.com/Lumiwealth/lumibot)** `GPL-3.0` `★2.3k` — Python trading framework with AI agents that actually place the trade. Backtest, paper and live trade on 12 brokers: stocks, options, futures, forex, crypto and prediction markets.
- **[ai-hedge-fund-crypto](https://github.com/51bitquant/ai-hedge-fund-crypto)** `MIT` `★634` — AI-Hedge-Fund for Crypto 🚀 AI-powered hedge fund for cryptocurrency trading, leveraging LLM agents for intelligent decision-making.
- **[Franklin](https://github.com/BlockRunAI/Franklin)** `Apache-2.0` `★563` — The AI agent with a wallet — spends USDC autonomously to get real work done. Apache-2.0, TypeScript.

### 6.5. Customer Experience & Support
- **[FeedLog](https://feedlog.ai/)** `MIT` `Self-hosted` — AI support agent for SaaS teams that answers questions from help articles, hands off unresolved chats to a shared inbox, and captures feature requests from support conversations.
- **[Intercom Fin](https://www.intercom.com/fin)** `Commercial` `Auto-Resolution` — AI customer support agent resolving user queries without human intervention across chat and email.
- **[Zendesk AI Agents](https://www.zendesk.com/service/ai/ai-agents/)** `Commercial` — Customer service agent suite with automated resolution workflows across omnichannel tickets.
- **[Sierra](https://sierra.ai)** `Commercial` `Brand Supervisor` — Enterprise CX agent platform utilizing supervisor agent patterns to maintain brand alignment and safe execution.
- **[Ada CX Platform](https://www.ada.cx/)** `Commercial` — Enterprise automated customer service platform resolving multi-turn requests across voice, web, and messaging apps.
- **[Decagon](https://decagon.ai)** `Commercial` — Voice, chat, and email CX agents built with continuous testing and evaluation loops.
- **[Cognigy.AI](https://www.cognigy.com/)** `Commercial` — Enterprise conversational AI platform orchestrating contact center agent swarms and telephony pipelines.
- **[Maven AGI](https://www.mavenagi.com)** `Commercial` — Multi-channel enterprise support agent engine with real-time knowledge synthesis.
- **[Genaya](https://www.genaya.com)** `Commercial` `Hosted MCP` — AI receptionist that answers calls, texts and chats for service businesses, inside one app with scheduling, CRM, estimates, invoices and payments; its MCP connector works with ChatGPT and Claude. Endpoint: `https://api.genaya.com/mcp`
- **[DeskcommCRM](https://github.com/melgarafael/DeskcommCRM)** `MIT` `★5.8k` — Open-source AI sales OS — self-hosted CRM with native AI agents + WhatsApp WAHA. Open alternative to Kommo, Octadesk & Intercom for any business that sells by chat. MCP-ready, multi-tenant, LGPD.
- **[tgo](https://github.com/tgoai/tgo)** `Open Source` `★690` — Open-source AI Agent Customer Service Platform. Build AI agent teams with LLM orchestration, RAG knowledge base, multi-channel support, and human collaboration.
- **[bytedesk](https://github.com/Bytedesk/bytedesk)** `AGPL-3.0` `★548` — Open Souce customer service Agent，alternative to sierra.
- **[agent-desk](https://github.com/huabeitech/agent-desk)** `Apache-2.0` `★327` — Open-source AI customer support system. AI-first support, human-ready operations.
- **[langgraph-email-automation](https://github.com/kaymen99/langgraph-email-automation)** `Open Source` `★284` — Multi AI agents for customer support email automation built with Langchain & Langgraph.
- **[resimind](https://github.com/1105216375-alt/resimind)** `MIT` `★273` — Neuro-symbolic agents with verified memory. MCP math tools, an algebra repair Skill, and an open challenge. Verify solutions, learn checked rules, and reuse.
- **[claude-command-center](https://github.com/amirfish1/claude-command-center)** `Open Source` `★232` — Run Claude Code, Codex and every coding agent from one local IDE, then put them on call: bugs go into a queue that worker agents fix, and only real decisions reach you by message.
- **[nexusdesk](https://github.com/GroundedCoreAI/nexusdesk)** `Apache-2.0` `★186` — Open-source, self-hosted, extensible Agent platform built around ReAct and Harness engineering, with AI customer support as its first complete reference application.
- **[owly](https://github.com/Hesper-Labs/owly)** `MIT` `★154` — AI-powered customer support agent with WhatsApp, Email & Phone channels.
- **[enterprise-support-agent-v2](https://github.com/KaelLee335/enterprise-support-agent-v2)** `MIT` `★146` — Full-stack Python agent for e-commerce after-sales: FastAPI, PostgreSQL + pgvector, LangChain/LangGraph, RAG, human approval, Vue workbench and evaluation.

### 6.6. Work Management & Enterprise Ops
- **[ServiceNow AI Agent Studio](https://www.servicenow.com)** `Commercial` — Enterprise workflow agent builder for IT service management (ITSM), HR delivery, and ops automation.
- **[Atlassian Rovo Agents](https://www.atlassian.com/rovo)** `Commercial` — Specialized AI teammates integrated into Jira, Confluence, and enterprise work graphs.
- **[Asana AI Teammates](https://asana.com/product/ai/ai-teammates)** `Commercial` — Collaborative agents that track goals, follow up on deliverables, and assign work inside Asana.
- **[ClickUp Brain Agents](https://clickup.com/brain)** `Commercial` — Context-aware workspace agents for project planning, doc writing, and task management.
- **[Notion AI Agents](https://www.notion.so/product/ai)** `Commercial` — Integrated workspace agent that plans projects, searches cross-document context, and synthesizes action items.
- **[Monday.com AI Automations](https://monday.com/ai)** `Commercial` — Adaptive work management agents handling project tracking, dependency management, and automated status reporting.

### 6.7. Science, BioTech & Materials
- **[CAS Newton](https://cas.org)** `Commercial` — Deep scientific discovery agent grounded in 150+ years of chemical and biological research data.
- **[NVIDIA BioNeMo](https://nvidia.com/bionemo)** `Research` — Generative AI and agent framework for biomolecular discovery, protein structure prediction, and drug target validation.
- **[AlphaFold 3 Agent](https://deepmind.google)** `Research` `Structural Biology` — DeepMind's structural biology system modeling joint structures of proteins, DNA, RNA, and ligands.
- **[EvolutionaryScale ESM3](https://www.evolutionaryscale.ai/)** `Open Weights` `Generative Biology` — Frontier biological foundation model generating novel proteins, catalytic sequences, and functional enzymes from first principles.
- **[Evo (Arc Institute)](https://github.com/evo-design/evo)** `Apache 2.0` `CRISPR & DNA` — Biological foundation model and generative agent capable of designing synthetic DNA, CRISPR systems, and protein assemblies.
- **[ChemCrow](https://github.com/ur-whitelab/chemcrow-public)** `MIT` `Autonomous Chemistry` — Chemistry agent integrating 18 expert-designed computational chemistry tools for organic synthesis and reaction planning.
- **[Abridge](https://www.abridge.com)** `Healthcare` — Clinical documentation agent structuring doctor-patient encounters into clinical notes and EHR updates.
- **[Ambience Healthcare](https://www.ambiencehealthcare.com)** `Healthcare` — Operating system for AI clinical documentation, coding, and compliance workflows.
- **[Hippocratic AI](https://www.hippocraticai.com)** `Healthcare` — Safety-focused non-diagnostic healthcare agents for patient follow-up, scheduling, and health education.
- **[BioMistral](https://github.com/BioMistral/BioMistral)** `Apache 2.0` `Clinical LLM` — Medical-domain open LLM agent suite tailored for healthcare reasoning, clinical Q&A, and EHR integration.
- **[AutoSR](https://github.com/AutoResearch-Factory/AutoSR)** `MIT` `Symbolic Regression` — Claude Code plugin and [web app](https://autosr.app) where proposer and reviewer agents search over research states to find equations. It exactly recovered three cp3-bench equations that 12 published symbolic regression systems could not solve.
- **[scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills)** `MIT` `★60.6k` — Turn any AI agent into an AI Scientist. The #1 Agent Skills library for science, used by 250,000+ scientists worldwide. 177 ready-to-use validated skills plus 100+ scientific databases covering biology...
- **[openscience](https://github.com/synthetic-sciences/openscience)** `Apache-2.0` `★4.5k` — The open-source AI workbench for scientific research.
- **[medical-research-skills](https://github.com/aipoch/medical-research-skills)** `MIT` `★2.1k` — Hundreds of agent skills for medical research, including protocol design, data analysis, evidence insights, and academic writing.
- **[ClawBio](https://github.com/ClawBio/ClawBio)** `Open Source` `★1.2k` — 🦖 ClawBio - The first bioinformatics-native AI agent skill library. Local-first. Reproducible. Open. Free.
- **[ScienceClaw](https://github.com/beita6969/ScienceClaw)** `MIT` `★1k` — Verifiable program-level self-evolution for AI-for-Science agents: Skills and typed Operators grow from replay-verified executions.
- **[PantheonOS](https://github.com/aristoteleo/PantheonOS)** `BSD-2-Clause` `★499` — A general, evolvable, and distributed agent framework & harness for data science.
- **[research-agent-skills](https://github.com/KalarisLabs/research-agent-skills)** `Open Source` `★281` — Turn any AI agent into a research co-scientist: 280+ open-source agent skills for literature reviews, hypotheses, experimental design, data analysis, paper writing, citation verification and peer review...
- **[spmind](https://github.com/tomtommyyuan/spmind)** `Apache-2.0` `★280` — ICML 2026 Autonomous AI agent for end-to-end spatial proteomics analysis, with SP-Bench for agentic multiplexed-imaging workflows.
- **[ScienceAgentBench](https://github.com/OSU-NLP-Group/ScienceAgentBench)** `MIT` `★193` — ICLR'25 ScienceAgentBench: Toward Rigorous Assessment of Language Agents for Data-Driven Scientific Discovery.
- **[lobster](https://github.com/the-omics-os/lobster)** `Open Source` `★187` — The self-evolving agentic framework for bioinformatics.

### 6.8. Data Analytics & Mathematics
- **[Julius AI](https://julius.ai)** `Freemium` — Interactive data science agent running Python/R scripts to analyze spreadsheets, generate charts, and build predictive models.
- **[Databricks Genie](https://docs.databricks.com/en/genie/)** `Commercial` — Governed enterprise data agent grounded in Unity Catalog data lakes and workspace intelligence.
- **[Snowflake Cortex Agents](https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-agents)** `Commercial` — Autonomous analytics agents querying structured tables and unstructured documents inside Snowflake.
- **[Microsoft Fabric Data Agents](https://learn.microsoft.com/en-us/fabric/data-science/concept-data-agent)** `Commercial` — Conversational data agents for OneLake, Power BI, and Microsoft Graph.
- **[Vanna.ai](https://github.com/vanna-ai/vanna)** `MIT` `14k Stars` — Open-source RAG-based SQL generation agent that trains on database schema, metadata, and DDL to produce precise analytical queries.
- **[PandasAI](https://github.com/gventuri/pandas-ai)** `MIT` `18k Stars` — Conversational data analysis agent turning natural language into executable Pandas and SQL analytics workflows.
- **[teable](https://github.com/teableio/teable)** `Open Source` `★22.1k` — ✨ AI Spreadsheet for Business.
- **[genoffice](https://github.com/genspark-ai/genoffice)** `Apache-2.0` `★15k` — Free, open-source AI Office suite: Docs, Sheets, Slides, PDF, Markdown and HTML editors with a built-in AI agent, plus a `genoffice` CLI and agent skill so Claude Code, Codex and Cursor can create and edit...
- **[graphify](https://github.com/Graphify-Labs/graphify)** `Apache-2.0` `★161.2k` — Turn any codebase, with its docs, SQL schemas, configs, and PDFs, into a queryable knowledge graph. A /graphify skill for Claude Code, Cursor, Codex, and Gemini CLI: local deterministic AST parsing, every...
- **[claude-mem](https://github.com/thedotmack/claude-mem)** `Apache-2.0` `★123k` — Persistent Context Across Sessions for Every Agent – Captures everything your agent does during sessions, compresses it with AI, and injects relevant context back into future sessions. Works with Claude...
- **[marketingskills](https://github.com/coreyhaines31/marketingskills)** `MIT` `★66.5k` — Marketing skills for Claude Code and AI agents. CRO, copywriting, SEO, analytics, and growth engineering.
- **[budibase](https://github.com/Budibase/budibase)** `Open Source` `★28.5k` — AI agents, automations and apps that run your operations. Model agnostic.
- **[loopx](https://github.com/loopx-project/loopx)** `Apache-2.0` `★6.9k` — The control plane for 24/7 always-on agents. Turn long-horizon goals into verifiable results across Codex, Claude Code, and custom runtimes—from local SQLite to team scale.
- **[sleepless-agent](https://github.com/context-machine-lab/sleepless-agent)** `MIT` `★844` — 🤖 24/7 AI agent that maximizes Claude Code Pro usage via Slack. Auto-processes tasks, manages isolated workspaces, creates Git commits/PRs, and optimizes day/night usage thresholds.
- **[on-policy](https://github.com/marlbenchmark/on-policy)** `MIT` `★2.1k` — This is the official implementation of Multi-Agent PPO MAPPO.
- **[scope-recall-hermes](https://github.com/scope-recall/scope-recall-hermes)** `MIT` `★543` — Local long-term memory for Hermes, Codex, Claude Code, WorkBuddy and dsh agents: one SQLite store, source-backed recall, and tools to inspect, correct or delete what is remembered.
- **[pi-rust](https://github.com/bigfish1913/pi-rust)** `MIT` `★406` — Rust-native, library-first coding-agent runtime and terminal CLI inspired by Pi, with composable LLM providers, tools, sessions, and plugin ABI.

### 6.9. Virtual Worlds & Gaming
- **[Altera](https://altera.al)** `Commercial` — Autonomous digital humans operating in virtual sandbox worlds (e.g. Minecraft), demonstrating emergent social behaviors and economies.
- **[Oasis Gen-World](https://oasis.ai)** `Research` — Real-time world generation engine creating infinite interactive game environments on the fly.
- **[Inworld AI Engine 3.0](https://inworld.ai)** `Commercial` — Dynamic NPC brain framework providing persistent memory, emotion models, and adaptive narrative execution.
- **[Voyagers / MineDojo](https://github.com/MineDojo/Voyager)** `MIT` — Lifelong learning agent in Minecraft driven by LLMs, continuous skill libraries, and automatic curricula.
- **[Gamer](https://github.com/RainBowLuoCS/Gamer)** `Apache-2.0` `★1.7k` — Official Implementation of Gamer: A Generalist Vision-Language-Action Foundation Model for Long-Horizon Real-Time Game Agents.
- **[ai-game-devtools](https://github.com/Yuan-ManX/ai-game-devtools)** `MIT` `★1.4k` — Your AI Game Dev Hub. The ultimate resource hub for AI-powered game development tools. Discover cutting-edge LLMs, World Model, Agent, Code, Image, Texture, Shader, 3D Model, Animation, Video, Audio, Music...
- **[DanKS](https://github.com/Calix-L/DanKS)** `Apache-2.0` `★821` — RL‑Empowered Small‑Scale Competitive Guandan Agent.
- **[GameScaling](https://github.com/THUSI-Lab/GameScaling)** `Apache-2.0` `★642` — Scaling in Games: Continued Pre-Training for Embodied Agents in Diverse Virtual Worlds. Weights on Hugging Face.
- **[mc_aiplayer](https://github.com/zoyluoblue/mc_aiplayer)** `MIT` `★142` — Autonomous AI agent that plays Minecraft on its own — a server-side Fabric mod MC 1.21.3 where a DeepSeek / OpenAI-compatible LLM drives a real player to mine, build, farm, fight and survive from...
- **[agent-ecologies](https://github.com/israriqbal/agent-ecologies)** `Open Source` `★122` — Ultimate Multi-Agent OS for Autonomous AI NPCs 2026.
- **[TerraBlind](https://github.com/Reisenbug/TerraBlind)** `MIT` `★85` — TerraBlind is an open-source Terraria AI agent framework built on tModLoader, featuring autonomous gameplay, pathfinding, world perception, building, combat, and AI-driven decision-making with LLMs and...
- **[jevfire](https://github.com/kikoncuo/jevfire)** `MIT` `★76` — JEV-inspired parallel decisions for CUDA LLMs. One context, many decisions. vLLM API, game-agent examples, and reproducible benchmarks.
- **[Agentic-Among-Us-](https://github.com/darkmatter2222/Agentic-Among-Us-)** `Open Source` `★72` — Autonomous LLM-driven Among Us simulation with memory, social reasoning, pathfinding, sabotage, emergent behavior, and real-time React/PixiJS visualization.
- **[OpenGameAgent](https://github.com/EricSun0218/OpenGameAgent)** `MIT` `★63` — MIT-licensed TypeScript runtime for AI-native game characters and worlds, with durable state, reliable actions, memory, tools, and Unity, Godot, and Unreal Engine integrations.

### 6.10. Physical AI (Robotics)
- **[NVIDIA Cosmos 3](https://developer.nvidia.com/cosmos)** `Open Weights` `World Foundation` — Foundation world model for physical AI, robotics simulation, and synthetic dataset generation.
- **[NVIDIA Isaac GR00T N1.7](https://developer.nvidia.com/isaac/groot)** `Open Weights` `VLA Foundation` — Vision-Language-Action (VLA) foundation reasoning model built specifically for humanoid robots.
- **[Boston Dynamics Atlas](https://bostondynamics.com/atlas)** `Commercial` `Electric Humanoid` — Fully electric humanoid robot powered by VLA physical reasoning stacks for industrial manufacturing.
- **[Figure 02](https://figure.ai)** `Commercial` — Commercial humanoid worker agent deployed in automotive manufacturing lines (BMW/Mercedes).
- **[Unitree G1 / H1](https://www.unitree.com/g1)** `Commercial` — High-agility mass-production humanoid robot utilizing multimodal reinforcement learning and visual terrain negotiation.
- **[1X Neo](https://www.1x.tech/)** `Commercial` — Bipedal android designed for consumer and enterprise physical assistance powered by embodied AI foundation models.
- **[LG CLOi](https://lg.com/global/robot)** `Commercial` — Smart home humanoid robot using edge AI reasoning to execute household physical chores.
- **[RLinf](https://github.com/RLinf/RLinf)** `Apache-2.0` `★5.8k` — RLinf: Reinforcement Learning Infrastructure for Embodied and Agentic AI.
- **[dimos](https://github.com/dimensionalOS/dimos)** `Apache-2.0` `★4.9k` — Dimensional is the agentic operating system for physical space. Command humanoids, quadrupeds, drones, and other hardware platforms in natural language and build multi-agent systems that work seamlessly...
- **[dora](https://github.com/dora-rs/dora)** `Apache-2.0` `★4.1k` — DORA Dataflow-Oriented Robotic Architecture is middleware designed to streamline and simplify the creation of AI-based robotic applications. It offers low latency, composable, and distributed dataflow...
- **[ManiSkill](https://github.com/mani-skill/ManiSkill)** `Apache-2.0` `★3.6k` — Manipulation Skill Framework, an open source GPU parallelized robotics simulator and benchmark.
- **[py-xiaozhi](https://github.com/huangjunsen0406/py-xiaozhi)** `MIT` `★3.6k` — Open-source AI assistant ecosystem with MCP integrations, multimodal workflows, IoT support, and cross-platform voice interaction.
- **[Otter](https://github.com/EvolvingLMMs-Lab/Otter)** `MIT` `★3.4k` — 🦦 Otter, a multi-modal model based on OpenFlamingo open-sourced version of DeepMind's Flamingo, trained on MIMIC-IT and showcasing improved instruction-following and in-context learning ability.
- **[RoboTwin](https://github.com/RoboTwin-Platform/RoboTwin)** `MIT` `★3.1k` — ICML 2026 RoboTwin 2.0 Offical Code Repo.
- **[PhyAgentOS-core](https://github.com/PhyAgentOS/PhyAgentOS-core)** `MIT` `★3k` — PhyAgentOS is a Recursive Self-Improving RSI physical agent operating system that enables agents to recursively self-improve through agentic workflows.
- **[opendm](https://github.com/dexmal/opendm)** `Apache-2.0` `★2.6k` — An Open-World Foundation Model for General-Purpose Embodied Intelligence.
- **[VLA-Adapter](https://github.com/OpenHelix-Team/VLA-Adapter)** `MIT` `★2.4k` — VLA-Adapter: An Effective Paradigm for Tiny-Scale Vision-Language-Action Model.
- **[Elastra](https://github.com/WhymustIhaveaname/elastra)** `MIT` `MuJoCo Simulator` — MuJoCo simulation of elastic surfaces such as mattresses and trampolines, for training robot policies. ([Paper](https://arxiv.org/abs/2611.15112))

### 6.11. Law, Legal & Compliance
- **[Harvey AI](https://harvey.ai)** `Commercial` — Legal reasoning agent platform for law firms and corporate legal teams, automating contract analysis, redlining, and research.
- **[Robin AI](https://robinai.co.uk)** `Commercial` — Contract negotiation agent automatically evaluating standard agreement terms and drafting revisions.
- **[LexisNexis Lexis+ AI Agent](https://lexisnexis.com)** `Commercial` — Legal research agent generating verified briefs grounded in primary legal authorities.
- **[Casetext CoCounsel](https://casetext.com/cocounsel)** `Commercial` — Legal AI assistant acquired by Thomson Reuters, performing document review, legal research memos, and deposition preparation.
- **[mike](https://github.com/open-legal-products/mike)** `MIT` `★4.6k` — Open Source Legal AI Platform.
- **[claude-fuer-deutsches-recht](https://github.com/Klotzkette/claude-fuer-deutsches-recht)** `Apache-2.0` `★2.1k` — ⚠️ Experimentelle Skill-Sammlung für deutsches Recht Arbeits-, Gesellschafts-, Insolvenz-, Datenschutz-, Prozessrecht u.a. – inzwischen verbessert und im Alltag getestet, aber weiterhin Experiment. Bitte...
- **[lawyer-llama](https://github.com/AndrewZhe/lawyer-llama)** `Apache-2.0` `★1k` — 中文法律LLaMA LLaMA for Chinese legel domain.
- **[claude-legal-skill](https://github.com/evolsb/claude-legal-skill)** `MIT` `★536` — AI-powered contract review skill with CUAD risk detection, market benchmarks, and lawyer-ready redlines. Works with Claude Code, Codex, Cursor, and 26+ tools.
- **[CAIL](https://github.com/thunlp/CAIL)** `MIT` `★519` — Chinese AI & Law Challenge.
- **[casecite](https://github.com/thomasunise/casecite)** `Apache-2.0` `★357` — CaseCite is an open-source, self-hosted legal RAG caselaw research & document analysis platform.
- **[ai-legal-compliance-assistant](https://github.com/Ramseygithub/ai-legal-compliance-assistant)** `Open Source` `★342` — AI-powered legal compliance assistant for alcohol beverage pricing laws — extracts, analyzes, and explains New York state-level regulationsusing RAG + knowledge-graph reasoning.
- **[lavern](https://github.com/AnttiHero/lavern)** `Apache-2.0` `★333` — An agentic law firm. Yours. 67 specialist AI agents that review documents through evidence-backed debate, with mandatory human gates and a 10-pass verification loop. Apache 2.0.
- **[legal-ai-skills](https://github.com/rohasnagpal/legal-ai-skills)** `MIT` `★238` — Set Up an AI-Powered Full-Service Law Firm in 90 Seconds.
- **[Prism-Legal-OS](https://github.com/FuturixAI-and-Quantum-Works/Prism-Legal-OS)** `AGPL-3.0` `★226` — Open-source legal AI for contract analysis, legal research, and litigation.

### 6.12. Creative Media & Design
- **[Figma AI / Genius Agent](https://figma.com)** `Commercial` — Collaborative UI/UX design agent generating, editing, and componentizing dynamic design systems inside Figma.
- **[Runway Gen-3 / Sora Media Agent](https://runwayml.com)** `Commercial` — Multimodal creative video agent automating multi-shot storyboarding, character consistency, and spatial editing.
- **[Uizard AI / Galatea Agent](https://uizard.io)** `Freemium` — Autonomous UI design agent transforming wireframe sketches and natural language prompts into interactive app prototypes.
- **[Midjourney Agentic Canvas](https://www.midjourney.com)** `Commercial` — Visual generative agent allowing parametric inpainting, regional reframing, and multi-asset art direction.
- **[Kleap](https://kleap.co/mcp)** `Freemium` `MCP` — AI website and app builder that agents can drive over MCP: create, edit and publish websites from Claude, Cursor or any MCP client. Endpoint: `https://kleap.co/api/mcp` (OAuth) · Registry: `io.github.kleaphq/kleap`
- **[Ginta](https://ginta.app/website-builder-mcp/)** `Freemium` `MCP` — AI website builder for small businesses that agents can drive over MCP: create, publish and edit websites with contact forms, bookings, an online shop and a blog from Claude, ChatGPT or Claude Code. Endpoint: `https://ginta.app/mcp` (OAuth) · Registry: `app.ginta/ginta`.
- **[ImagineYourBook](https://www.imagineyourbook.com/)** `Commercial` — Book-drafting agent that plans a whole book, writes a full-length text draft (up to 120,000 words) with a cover, and exports Word or EPUB for the author to review.
- **[DESIGN:OS Studio](https://github.com/jangtrinh/design-os-studio)** `PolyForm Shield` `Free` `MCP` — Native interface design app built in Rust that opens and saves .fig files and ships a local MCP server (`designos-mcp`, stdio), so a coding agent can see the design, read its design system, apply edits in one batch and lint the result. Source-available, not an open-source licence; nothing is sold.
- **[Vidmoat](https://vidmoat.com/mcp)** `Freemium` `MCP` — Hosted AI video editor with an editing agent: describe the edit in plain English, review it on a multi-track timeline, then render. Agents can drive the same projects over MCP from Claude, ChatGPT or Cursor. Endpoint: `https://api.vidmoat.com/api/mcp` · Registry: `com.vidmoat/vidmoat`. Live API keys need the paid Studio plan.

### 6.13. Education & Adaptive Learning
- **[Khanmigo](https://www.khanacademy.org/khanmigo)** `Freemium` `Socratic Agent` — Khan Academy's interactive AI tutoring agent providing Socratic step-by-step guidance across STEM, computer science, and humanities.
- **[Synthesia Persona](https://www.synthesia.io)** `Commercial` — Interactive avatar tutoring agents for automated corporate training, language learning, and adaptive curriculum delivery.
- **[Duolingo Max Agent](https://www.duolingo.com/)** `Freemium` — Conversational roleplay and explanation agent providing adaptive, personalized language mastery.
- **[penecho](https://github.com/penecho/penecho)** `AGPL-3.0` `★2.5k` — Run Claude Code, Codex, Antigravity, Kimi and more agents, together. A better way to work with your agents.
- **[frametell](https://github.com/sitor-ai/frametell)** `AGPL-3.0` `★577` — Frametell: turn your ideas and material into vivid explainer videos with an AI director agent. Local-first, any model.
- **[ai-agent-camp](https://github.com/minicoohei/ai-agent-camp)** `Open Source` `★345` — AI Agent Camp — non-engineer-friendly AI agent training curriculum. Lessons, skills, commands, and hooks for Claude Code, Cursor, and Codex.
- **[StoryCraft](https://github.com/cn-vhql/StoryCraft)** `MIT` `★273` — AI-powered children's picture book generator for ages 3-5、.
- **[edumcp](https://github.com/aieducations/edumcp)** `Apache-2.0` `★156` — EDUMCP is a protocol that integrates the Model Context Protocol MCP with applications in the education field, dedicated to achieving seamless interconnection and interoperability among different AI models...
- **[nakafa.com](https://github.com/nakafaai/nakafa.com)** `Open Source` `★81` — AI Native Free High-Quality Learning Platform K-12 to University.
- **[free-ai-certification](https://github.com/balavenkatesh3322/free-ai-certification)** `Open Source` `★79` — Your one-stop repository for 100% free, high-quality AI certifications offered by top universities, companies, and platforms.
- **[Multi-Agent-Study-Assistant](https://github.com/A-R007/Multi-Agent-Study-Assistant)** `Open Source` `★72` — AI-powered learning platform with 6 specialized agents for personalized education. Features adaptive roadmaps, quizzes, tutoring, RAG document Q&A, and learning style adaptation. Built with Phidata...
- **[langfuse-workshop](https://github.com/langfuse/langfuse-workshop)** `MIT` `★68` — End-to-end Langfuse workshop using a TypeScript Agent to teach the AI engineering loop: tracing, prompt management, monitoring, datasets, experiments, and evaluation.
- **[render-lab](https://github.com/OppositeNor/render-lab)** `MIT` `★62` — A lab where rendering algorithms are demonstrated by AI agents, using Rust and WebGPU.

### 6.14. Cybersecurity & Threat Intelligence
- **[Google Big Sleep / Project Naptime](https://googleprojectzero.blogspot.com/)** `Research` `Zero-Day Agent` — Google Project Zero's autonomous agent framework that successfully discovered, triaged, and verified real-world in-the-wild zero-day vulnerabilities in production codebases.
- **[Caido Agent](https://caido.io/)** `Commercial` `Offensive AppSec` — Autonomous web penetration testing and API security agent that actively explores attack surfaces and discovers injection flaws.
- **[HexStrike](https://github.com/hexstrike/hexstrike)** `Open Source` `Automated Red Team` — Open-source autonomous adversary simulation agent executing MITRE ATT&CK tactical red-teaming campaigns.
- **[CrowdStrike Charlotte AI](https://crowdstrike.com)** `Commercial` `SOC Defense` — Real-time autonomous SOC agent inside Falcon platform automating cross-endpoint threat hunting and remediation.
- **[Palo Alto Prisma AIRS 3.0](https://paloaltonetworks.com/prisma/airs)** `Commercial` `Agent Gateway` — Autonomous AI runtime security platform providing inline prompt firewalling, tool isolation, and OWASP ASI Top 10 mitigation.
- **[VulnCheck Agent](https://vulncheck.com/)** `Commercial` — Autonomous exploit intelligence and vulnerability tracking agent correlating real-time exploit chains across open-source dependencies.
- **[Cairn](https://github.com/oritera/Cairn)** `AGPL-3.0` `★7.4k` — Cairn is a general-purpose AI state-space search engine, validated first on autonomous penetration testing. Sometimes misspelled as Carin.
- **[artex-global](https://github.com/jiwoochris/artex-global)** `AGPL-3.0` `★6.5k` — Global edition of ARTEX — an LLM multi-agent autonomous penetration-testing framework. English default, switchable to Korean/Chinese/Spanish/Japanese. For authorized, defensive and detection use only...
- **[ECC](https://github.com/affaan-m/ECC)** `MIT` `★323.2k` — The agent harness performance optimization system. Skills, instincts, memory, security, and research-first development for Claude Code, Codex, Opencode, Cursor and beyond.
- **[ARTEX](https://github.com/BaaRai/ARTEX)** `AGPL-3.0` `★42.3k` — ARTEX: AI autonomous penetration testing system. Self-hosted, model-agnostic, evidence-backed findings. Community continuation of Autumn-27/ARTEX, AGPL-3.0.
- **[Anthropic-Cybersecurity-Skills](https://github.com/mukul975/Anthropic-Cybersecurity-Skills)** `Apache-2.0` `★37.6k` — 817 structured cybersecurity skills for AI agents · Mapped to 6 frameworks: MITRE ATT&CK, NIST CSF 2.0, MITRE ATLAS, D3FEND, NIST AI RMF & MITRE F3 Fight Fraud · agentskills.io standard · Works with Claude...
- **[pentagi](https://github.com/vxcontrol/pentagi)** `MIT` `★36.3k` — Fully autonomous AI Agents system capable of performing complex penetration testing tasks.
- **[infisical](https://github.com/Infisical/infisical)** `Open Source` `★34.1k` — Infisical is the open-source platform for securing secrets, certificates, access, and AI Agents.
- **[faraday](https://github.com/infobyte/faraday)** `GPL-3.0` `★7.1k` — Open-source and AI-powered cybersecurity tools for offensive security, vulnerability management, and autonomous pentesting. Built by hackers in Latin America, used worldwide.
- **[redamon](https://github.com/samugit83/redamon)** `MIT` `★3.7k` — Open-source, self-hosted AI penetration testing framework: maps your attack surface into a graph, autonomously exploits it from a Kali sandbox with human approval gates, and opens PRs that fix what it...
- **[sapper-v2](https://github.com/N1nEmAn/sapper-v2)** `MIT` `★3.1k` — The first fruit of the Nüwa tree — an autonomous AI pentest legion 634-team champion, 8h unattended, 1B tokens beat 4.5B. Not just a tool: evolvable by design. Grow your own fruit on the Nüwa Foundation...
- **[LuaN1aoAgent](https://github.com/SanMuzZzZz/LuaN1aoAgent)** `AGPL-3.0` `★1.5k` — LuaN1aoAgent is a fully autonomous AI-driven penetration testing agent powered by graph-based cognitive reasoning.
- **[pentestcode](https://github.com/s0ld13rr/pentestcode)** `MIT` `★1.3k` — PentestCode - Multi-agent AI penetration testing system with persistent engagement state, strategic coordination, and parallel autonomous operations.
- **[nasiko](https://github.com/Nasiko-Labs/nasiko)** `Open Source` `★11.9k` — The Open Runtime for AI Agents.
- **[T3MP3ST](https://github.com/elder-plinius/T3MP3ST)** `AGPL-3.0` `★7.3k` — autonomous red teaming platform; multi-agent offensive-security meta-harness.
- **[goclaw](https://github.com/nextlevelbuilder/goclaw)** `Open Source` `★3.7k` — GoClaw - GoClaw is OpenClaw rebuilt in Go — with multi-tenant isolation, 5-layer security, and native concurrency. Deploy AI agent teams at scale without compromising on safety.
- **[AutoCVE](https://github.com/larlarua/AutoCVE)** `AGPL-3.0` `★1.2k` — Agent-driven automated CVE discovery platform for source code auditing, vulnerability verification, and report generation.
- **[lxask](https://github.com/arxhr007/lxask)** `MIT` `★319` — Offline Linux command assistant: a 1.5B model on your machine About 1 GB disk, 1 GB RAM, no GPU, ~2 s per answer that checks every command against the man pages and tldr. No cloud, no API key. Rust +...
- **[Barrion](https://barrion.io/ai-pentesting)** `Commercial` `Agentic Pentesting` — AI agents that pentest web apps and APIs on demand or on a schedule, and check findings against the live app before reporting them. A hosted [MCP server](https://barrion.io/mcp) starts passive scans and reads the results.
- **[Clayton Cybersecurity MCP & A2A Suite](https://claytoncyber.com/mcp-security-suite/)** `Hosted MCP` `Free` — Keyless Streamable HTTP MCP (`/mcp`, `/mcp/ai-security`, `/mcp/devsecops`, `/mcp/osint`), A2A v1.0, and Base USDC x402 v2 security suite for deterministic OWASP MCP/LLM Top 10, SARIF, IaC, cloud, and passive DNS/BGP/KEV auditing ([companion repo](https://github.com/claytoncybersecurity/claytoncyber-mcp)).

### 6.15. Supply Chain & Autonomous Logistics
- **[Project44 Movement AI](https://www.project44.com/)** `Commercial` — Autonomous multimodal supply chain agent predicting freight disruptions, rerouting shipments, and mitigating port delays.
- **[Flexport Autonomous Freight Agent](https://www.flexport.com/)** `Commercial` — Logistics agent automating customs filing, ocean/air quote negotiation, and shipment milestone tracking.
- **[Manhattan Associates Supply Agent](https://www.manh.com/)** `Commercial` — Autonomous warehouse management agent optimizing slotting, inventory replenishment, and robotics dispatch.
- **[Kinaxis Maestro](https://www.kinaxis.com/)** `Commercial` — Supply chain orchestration engine providing real-time multi-tier scenario modeling and automated inventory rebalancing.

### 6.16. Sales, Go-To-Market (GTM) & Revenue Swarms
- **[11x (Alice & Jordan)](https://11x.ai/)** `Commercial` `Autonomous SDR` — Autonomous digital sales development reps that research prospects, craft personalized multi-channel outreach, handle objections, and schedule meetings.
- **[Artisan (Ava AI BDR)](https://artisan.co/)** `Commercial` `Outbound Agent` — Autonomous business development agent conducting lead enrichment, warm email deliverability orchestration, and intent-driven prospecting.
- **[Clay / Claygent](https://www.clay.com/)** `Commercial` `GTM Research Agent` — Autonomous web-scraping and data enrichment agent crawling corporate websites, LinkedIn, and GitHub to build verified lead graphs.
- **[Lead Scorer](https://lead-scorer.com/mcp-server)** `Commercial` `Hosted MCP` — Connects an AI agent to a shared B2B acquisition workspace. Teams monitor market conversations, schedule approved LinkedIn posts, qualify prospects and track deals through closing. The [companion plugin](https://github.com/nymphar-ai/lead-scorer-plugin) adds workflows for research, content and outreach.
- **[Regie.ai](https://www.regie.ai/)** `Commercial` — Agentic prospecting platform that monitors intent signals and dynamically generates tailored sales campaigns for revenue teams.
- **[Qualified Piper](https://www.qualified.com/)** `Commercial` — Inbound website conversational agent that qualifies enterprise buyers in real-time and routes high-intent pipeline directly into sales calendars.
- **[Robot Speed](https://www.robot-speed.com/mcp)** `Commercial` `MCP` — AI SEO and content automation for organic growth: keyword research, SEO audits, article generation and publishing, backlinks and AI visibility tracking, exposed as MCP tools. Endpoint: `https://www.robot-speed.com/api/mcp` (OAuth; free no-auth tools at `/api/mcp/free`) · Registry: `io.github.robot-speed/mcp`
- **[MimikFlow](https://mimikflow.com)** `Commercial` `Autonomous SDR` `Hosted MCP` — AI SDR that finds hot leads from dated buying signals, post engagers and profile visitors, works them across LinkedIn, email and WhatsApp, builds a call list with the phone numbers it finds for the user to call, and books meetings through an AI setter; its MCP connector lets Claude or ChatGPT drive it.
- **[franco](https://github.com/GortexAI/franco)** `MIT` `★607` — Franco: an outbound sales agent that runs on your Claude Code or Codex subscription.
- **[AI-Sales-agent](https://github.com/kaymen99/AI-Sales-agent)** `Open Source` `★100` — Sales AI agent that talks with your customers, recommend products, book consultations, and process Stripe payments.
- **[langgraph-sales-agent](https://github.com/yerdaulet-damir/langgraph-sales-agent)** `MIT` `★51` — Multi-tenant LangGraph runtime that isolates each business's agent, catalog, tools and LLM across Telegram, Instagram, WhatsApp and web.
- **[ai-calling-agent](https://github.com/intellwe/ai-calling-agent)** `MIT` `★46` — A real-time voice AI system that integrates OpenAI's Realtime API, Llama3 with Twilio Voice to create intelligent voice conversations.

### 6.17. Defense, Aerospace & National Security
- **[Palantir AIP Agents](https://www.palantir.com/platforms/aip/)** `Commercial` `Mission Intelligence` — Governed enterprise agent orchestration platform connecting operational ontologies, mission data, and defense action workflows with strict access controls.
- **[Anduril Lattice Agentic OS](https://www.anduril.com/lattice/)** `Commercial` `Autonomous Command` — Real-time command-and-control software coordinating autonomous sensor grids, unmanned aerial systems (UAS), and tactical defense assets.
- **[Scale AI Donovan](https://scale.com/donovan)** `Commercial` `Defense LLM` — Decision-support agent platform built for national security and defense personnel to synthesize satellite imagery, signals, and multi-source intel.
- **[Primer AI](https://primer.ai/)** `Commercial` — Natural language intelligence agent analyzing open-source intelligence (OSINT) and classified data feeds to deliver real-time situational threat briefings.
- **[CarlaAir](https://github.com/louiszengCN/CarlaAir)** `Open Source` `★1.2k` — CarlaAir: Fly Drones Inside a CARLA World!! A Unified Infrastructure for Air-Ground Embodied Intelligence.
- **[ProjectAirSim](https://github.com/iamaisim/ProjectAirSim)** `MIT` `★979` — Project AirSim is Microsoft's evolution of AirSim, an advanced simulation platform for building, training, and testing autonomous systems in high-fidelity virtual environments.
- **[hutb](https://github.com/OpenHUTB/hutb)** `MIT` `★859` — 人机模拟器（Human-vehicle Simulator）.
- **[AirsimDRL](https://github.com/sunghoonhong/AirsimDRL)** `Open Source` `★300` — Autonomous UAV Navigation without Collision using Visual Information in Airsim.
- **[InsPLAD](https://github.com/andreluizbvs/InsPLAD)** `Open Source` `★190` — Inspection of Power Line Assets Dataset InsPLAD.
- **[PteroSim-UAV-Simulator](https://github.com/PteroLabsAI/PteroSim-UAV-Simulator)** `Open Source` `★164` — UAV simulation platform for development, testing, and research.
- **[gods-eye-view](https://github.com/bilawalsidhu/gods-eye-view)** `Open Source` `★69.4k` — God's Eye View: a spy satellite simulator in your browser, except the data is real. Live open source spatial intelligence on a photorealistic 3D globe. Official site: godseyeview.ai.
- **[databend](https://github.com/databendlabs/databend)** `Apache-2.0` `★9.5k` — Data Agent Ready Warehouse : One for Analytics, Search, AI, Python Sandbox. — rebuilt from scratch. Unified architecture on your S3.
- **[geoai](https://github.com/opengeos/geoai)** `MIT` `★3.5k` — GeoAI: Artificial Intelligence for Geospatial Data.
- **[farmvibes-ai](https://github.com/microsoft/farmvibes-ai)** `MIT` `★922` — FarmVibes.AI: Multi-Modal GeoSpatial ML Models for Agriculture and Sustainability.
- **[Third-Eye](https://github.com/eli-labz/Third-Eye)** `MIT` `★779` — A production-grade OSINT platform that provides situational awareness across multiple intelligence domains.
- **[GeoAgent](https://github.com/opengeos/GeoAgent)** `MIT` `★581` — A multimodal AI agent for geospatial data analysis and interactive visualization.

### 6.18. Energy, Utilities & Climate Tech
- **[AutoGrid / Uplight](https://www.auto-grid.com/)** `Commercial` `Virtual Power Plant` — Autonomous energy flexibility agent forecasting grid demand, balancing distributed energy resources, and bidding storage assets in wholesale power markets.
- **[Gridmatic](https://www.gridmatic.com/)** `Commercial` `AI Power Trading` — Algorithm-driven autonomous energy trading agent operating on renewable generation and battery storage dispatch.
- **[Pachama](https://pachama.com/)** `Commercial` `Satellite Carbon Verification` — Geospatial agent utilizing satellite LIDAR and computer vision to verify carbon offset projects and detect deforestation in near real-time.
- **[LevelTen Energy AI](https://www.leveltenenergy.com/)** `Commercial` — Renewable energy procurement agent analyzing power purchase agreements (PPAs) and risk-pricing clean energy transactions.
- **[dlms-cosem](https://github.com/u9n/dlms-cosem)** `Open Source` `★125` — A Python library for DLMS/COSEM.
- **[iec62056-21](https://github.com/pwitab/iec62056-21)** `BSD-3-Clause` `★89` — A Python library for IEC62056-21, Local Data Readout of Energy Meters. Former IEC1107.
- **[mesmo](https://github.com/mesmo-dev/mesmo)** `MIT` `★68` — MESMO - Multi-Energy System Modeling and Optimization.
- **[ESA](https://github.com/mzy2240/ESA)** `Apache-2.0` `★57` — Easy SimAuto ESA: An easy-to-use Power System Analysis Automation Environment atop PowerWorld Simulator Automation Server SimAuto.
- **[EVLib](https://github.com/skarapost/EVLib)** `GPL-3.0` `★54` — EVLib is a library for the management and the simulation of Electric Vehicle EV activities, at a charging station level, within a Smart Grid environment.
- **[PowerBiMIP](https://github.com/GreatTM/PowerBiMIP)** `Open Source` `★42` — PowerBiMIP is an open-source, efficient bilevel mixed-integer programming BiMIP solver, with a special focus on applications in power and energy systems.
- **[battery-smartflow-ai](https://github.com/PalmManiac/battery-smartflow-ai)** `MIT` `★75` — Battery SmartFlow AI is an intelligent, Home Assistant-based Home Energy Management System for forecast-driven, PV-optimized, and price-optimized battery storage control.
- **[AI-Driven-Coastal-Erosion-Forecasting](https://github.com/Dogiye12/AI-Driven-Coastal-Erosion-Forecasting)** `Open Source` `★45` — Apply machine learning on shoreline change, wave energy, and sediment data to model and predict future coastal erosion under sea-level rise scenarios.
- **[Demand-Side-Energy-Management-with-AI-](https://github.com/Beckybams/Demand-Side-Energy-Management-with-AI-)** `Open Source` `★43` — AI-driven demand-side energy management optimizes how consumers use electricity by forecasting demand, shifting loads, and automating energy-intensive processes. It reduces peak consumption, lowers costs...
- **[Renewable-Energy-Generation-Forecasting-](https://github.com/Beckybams/Renewable-Energy-Generation-Forecasting-)** `Open Source` `★34` — Renewable-Energy-Generation-Forecasting uses AI and statistical models to predict solar, wind, and hydro power output. By analyzing weather patterns, historical data, and grid behavior, it improves energy...
- **[greek-solar-wind-energy-forecasting](https://github.com/intelligence-csd-auth-gr/greek-solar-wind-energy-forecasting)** `Open Source` `★27` — Repository hosting the code and dataset of the project titled "Short-term Renewable Energy Forecasting in Greece using Prophet Decomposition and Tree-based Ensembles", that was submitted in the AI-CARES...
- **[AI-Optimized-Renewable-Energy-Deployment-](https://github.com/Beckybams/AI-Optimized-Renewable-Energy-Deployment-)** `Open Source` `★26` — AI-Optimized-Renewable-Energy-Deployment leverages artificial intelligence to enhance planning, forecasting, and management of renewable energy systems. Using predictive analytics and optimization models...

### 6.19. Insurance & Risk Underwriting
- **[Sixfold](https://sixfold.am/)** `Commercial` `Underwriting Co-Pilot` — Purpose-built generative agent for commercial insurance underwriters, synthesizing regulatory filings, risk portfolios, and capacity limits.
- **[Shift Technology](https://www.shift-technology.com/)** `Commercial` `Fraud Adjudication` — Autonomous insurance fraud detection and claims decisioning agent analyzing behavioral telemetry and healthcare billing codes.
- **[Hyperscience](https://www.hyperscience.com/)** `Commercial` — Hyperautomation agent parsing complex handwriting, unstructured policy documents, and claims submissions with automated human-in-the-loop fallback.
- **[ClaimSorted](https://www.claimsorted.com/)** `Commercial` — End-to-end autonomous medical claims adjudication agent reviewing health receipts against dynamic insurance policy rule sets.
- **[agentic-claims-adjudication-aws](https://github.com/anandapurva55/agentic-claims-adjudication-aws)** `MIT` `★285` — Full-stack multi-agent AI for motor claims adjudication on AWS: Bedrock, Strands agents, QLoRA, RAG, MCP, AgentCore memory, guardrails, human in the loop. React, FastAPI, CDK.
- **[phi-boundary-gate](https://github.com/tigerless-labs/phi-boundary-gate)** `MIT` `★204` — Detect, gate, redact, and report PHI candidate flows across healthcare and insurance AI prompts, RAG, tools, memory, logs, and provider boundaries.
- **[Finance-LLMs](https://github.com/kennethleungty/Finance-LLMs)** `MIT` `★150` — Comprehensive Compilation of Real-World LLM & AI Agent Use Cases in Financial Services.
- **[agentic-ai-hack](https://github.com/martaldsantos/agentic-ai-hack)** `MIT` `★68` — Hands-on hackathon challenges for developing intelligent multi-agent systems with Azure AI services, featuring insurance claim processing workflows and agent coordination.
- **[ai-insurance-product](https://github.com/avinashA-Star/ai-insurance-product)** `Open Source` `★63` — ai-insurance-product.
- **[Causing](https://github.com/realrate/Causing)** `MIT` `★63` — Causing: CAUSal INterpretation using Graphs — individual total and mediation effects of equation systems as colored graphs explainable AI.
- **[Explainable-AI-in-Financial-Fraud-and-Anomaly-Detection](https://github.com/jiyuanwang-afk/Explainable-AI-in-Financial-Fraud-and-Anomaly-Detection)** `Open Source` `★786` — This repository explores explainable deep learning models for financial fraud detection and anomaly analysis. It integrates Graph Neural Networks GNNs, Autoencoders, and SHAP-based explainability to...
- **[mine-ai](https://github.com/mine-ai-xyz/mine-ai)** `MIT` `★375` — Open-source reference implementations for AI-enabled payment security, blockchain fraud detection, and AML/CFT compliance reasoning.
- **[deepAI](https://github.com/GitiHubi/deepAI)** `GPL-3.0` `★214` — Detection of Accounting Anomalies using Deep Autoencoder Neural Networks - A lab we prepared for NVIDIA's GPU Technology Conference 2018 that will walk you through the detection of accounting anomalies...
- **[Fraud_Detection_Project](https://github.com/puneeth118/Fraud_Detection_Project)** `Open Source` `★142` — An Interpretable AI IAI framework for fraud detection using Explainable Boosting Machines EBM and SHAP. Built for IEEE research implementation.

### 6.20. Real Estate, PropTech & Construction
*Autonomous underwriting, permitting, property management, and CAD/BIM construction workflows.*
- **[ai-real-estate-assistant](https://github.com/AleksNeStu/ai-real-estate-assistant)** `MIT` `★332` — Open-source AI real estate assistant: RAG + vector search over your own listings, 18 LLM providers, FastAPI + Next.js. Run it on your own server with Docker, or try the live demo.
- **[ai-realestate-claude](https://github.com/zubair-trabzada/ai-realestate-claude)** `MIT` `★226` — AI real estate research engine for Claude Code. Analyze properties across comps, rental income, neighborhood, investment potential & market conditions. Residential, commercial, flip, BRRRR analysis + PDF...
- **[real-estate-ai-agent](https://github.com/brightdata/real-estate-ai-agent)** `Open Source` `★162` — Intelligent Python system that extracts real estate property data as structured JSON using AI agents, Nebius Qwen LLM, and Bright Data MCP.
- **[cre-agent-skills](https://github.com/ahacker-1/cre-agent-skills)** `Apache-2.0` `★159` — Commercial real estate AI agent skills for CRE underwriting, due diligence, financing, brokerage, legal and closing workflows - standalone prompts for Claude Code, ChatGPT, Cursor, and other LLMs.
- **[Real-Estate-Website](https://github.com/AAYUSH412/Real-Estate-Website)** `MIT` `★151` — Open-source AI real estate website and admin panel built with the MERN stack and TypeScript React, Node.js, Express, MongoDB. Runs locally in one command. Great for learning and final year projects.
- **[PL-Real-Estate-Developer-Price-Checker](https://github.com/kamilstanuch/PL-Real-Estate-Developer-Price-Checker)** `Open Source` `★47` — AI-powered agent that monitors Polish real estate developers' websites for price transparency compliance with 2025 regulations.
- **[OpenConstructionERP](https://github.com/datadrivenconstruction/OpenConstructionERP)** `AGPL-3.0` `★1.7k` — Open-source construction ERP - BOQ, PDF/CAD/BIM takeoff, AI cost matching, 293 guided cases. 120,000+ priced positions, 44 languages, 190+ modules, cost data for 40+ markets. AGPL-3.0. pip install...
- **[cad2data-Revit-IFC-DWG](https://github.com/datadrivenconstruction/cad2data-Revit-IFC-DWG)** `Open Source` `★584` — DDC Converters 2.0: RVT/RFA to GLB, IFC4 and JSONL; IFC to Excel; DWG to Excel, DXF and SVG. Offline CLI and desktop apps, n8n workflows and AI-agent instructions.
- **[OpenConstructionEstimate-DDC-CWICR](https://github.com/datadrivenconstruction/OpenConstructionEstimate-DDC-CWICR)** `Open Source` `★309` — Open multilingual construction cost database for AI Agents - 55K+ work items, 27K+ resources, 30 regions. Semantic search via Qdrant vector DB.
- **[OpenConstructionDesign](https://github.com/datadrivenconstruction/OpenConstructionDesign)** `AGPL-3.0` `★246` — Open-source CAD-BIM editor where you and your AI build the same model with the same 144 tools: desktop, browser, CLI, MCP, IFC in/out, ERP link.
- **[brepjs](https://github.com/andymai/brepjs)** `Apache-2.0` `★156` — CAD in TypeScript with exact solids B-Rep. AI agents can write parts with it and check them on OpenCascade.
- **[CAD-BIM-to-Code-Automation-Pipeline-DDC-Workflow-with-LLM-ChatGPT](https://github.com/datadrivenconstruction/CAD-BIM-to-Code-Automation-Pipeline-DDC-Workflow-with-LLM-ChatGPT)** `MIT` `★60` — Automatically generate any useful, project-specific Python code e.g. volume grouping, charts, QC reports directly from raw Revit IFC, DWG data.

[Back to Top](#nexum--the-agentic-universe)

---

## 07. Agent Evaluation, Tracing & Observability
*Measuring accuracy, latency, execution trajectories, unit assertions, and cost.*

### 7.1. Benchmarks & Leaderboards
- **[SWE-bench / SWE-bench Verified / SWE-bench Pro](https://www.swebench.com/)** `Standard` — The industry benchmark evaluating software engineering agents on real GitHub issues from popular open-source repositories.
- **[Terminal-Bench 2.1](https://www.tbench.ai/)** `Terminal Benchmark` — Fast-rising standard for evaluating CLI/terminal coding agents (Codex CLI, Claude Code, Cursor, Antigravity) via the open Harbor evaluation framework.
- **[GAIA (General AI Assistants)](https://huggingface.co/spaces/gaia-benchmark/leaderboard)** `Multimodal Benchmark` — Benchmark testing multimodal AI agents on complex, multi-step real-world tasks requiring browsing, calculation, and tool use.
- **[OSWorld](https://os-world.github.io/)** `OS Benchmark` — Operating system interaction benchmark assessing agents' visual screen perception and mouse/keyboard execution on Windows, Ubuntu, and macOS.
- **[WebArena & Tau-Bench](https://webarena.dev/)** `Web Benchmark` — Web-based environment benchmarks evaluating autonomous web navigation, e-commerce transactions, and customer service workflows.
- **[Humanity's Last Exam (HLE)](https://cais.community/hle/)** `Frontier Benchmark` — Frontier multimodal benchmark designed to evaluate advanced agentic reasoning across academic and technical disciplines.
- **[PerspectiveGap](https://github.com/WhymustIhaveaname/PerspectiveGap)** `MIT` `Orchestration Benchmark` — The first benchmark for multi-agent orchestration prompt writing: 110 scenarios across 10 loop topologies test whether an orchestrator gives each sub-agent the facts it needs. Across 33 commercial models, the average combined pass rate is 17.2%.
- **[SciΠvot](https://github.com/AutoResearch-Factory/SciPIvot)** `CC-BY-4.0` `Research Agent Benchmark` — 248 research-judgment cases built from senior researchers' corrections of LLM agents on 26 real projects. Four of five frontier models score below chance.
- **[benchmark-radar](https://github.com/ktwu01/benchmark-radar)** `MIT` `★439` — The largest and latest Living Database and Search Engine for AI Benchmarks and Evaluation. Track 62,500+ AI benchmark, eval, dataset, and data-quality records from 41 public sources, with linked evidence...
- **[eval-view](https://github.com/hidai25/eval-view)** `Apache-2.0` `★145` — Regression testing for AI agents. Snapshot behavior,diff tool calls,catch regressions in CI. Works with LangGraph, CrewAI, OpenAI, Anthropic.
- **[HookEvo](https://github.com/HuangShengZeBlueSky/HookEvo)** `MIT` `★98` — HookEvo evolves coordinated plugins for tool-using agents. Explore the method, four benchmark checkpoints, and reproducible evaluation code.
- **[OlympicBench](https://github.com/AgentExams/OlympicBench)** `Apache-2.0` `★93` — OlympicBench: Can Agents Win Olympic Events? 19 MuJoCo events for a Unitree G1 humanoid, scored against human world records.
- **[checkup](https://github.com/agentvitals/checkup)** `AGPL-3.0` `★84` — AgentVitals Checkup /checkup — an AI agent skill that gives your agent a professional health checkup: dual-axis Stability + Welfare scoring, a personality-style title, and a public cross-platform...
- **[ai-agents-reality-check](https://github.com/Cre4T3Tiv3/ai-agents-reality-check)** `Apache-2.0` `★60` — Benchmarking the gap between AI agent hype and architecture. Three agent archetypes, 73-point performance spread, stress testing, network resilience, and ensemble coordination analysis with statistical...
- **[EC2-Bench](https://github.com/OpenBMB/EC2-Bench)** `MIT` `★25` — EC2-Bench EC²-Bench: edge-cloud collaboration & on-device LLM agent routing, delegation and cloud advisory benchmark performance, cost & privacy. arXiv 2610.17816.
- **[FoldMobileGym](https://github.com/NaiboWang/FoldMobileGym)** `Apache-2.0` `★21` — A browser-based foldable phone simulator with 30 simulated apps, split-screen and floating windows, plus a vision-based GUI agent and task datasets for automation experiments. 折叠屏手机模拟器.
- **[BAGEN](https://github.com/mll-lab-nu/BAGEN)** `MIT` `★21` — BAGEN Budget-Aware Agent: benchmark and training code for budget-aware LLM agents that estimate token, time, and money cost mid-task.
- **[tau-trait](https://github.com/collinear-ai/tau-trait)** `MIT` `★19` — TraitBasis applied to TauBench.

### 7.2. Datasets, Golden Traces & Trajectory Corpora
*Curated training and evaluation datasets containing multi-step agent interaction traces.*

- **[SWE-bench Benchmark Dataset](https://github.com/princeton-nlp/SWE-bench)** `Princeton` — 2,294 real-world software engineering problem instances extracted from 12 popular Python repositories with unit test assertions.
- **[ToolBench / ToolBench 2](https://github.com/OpenBMB/ToolBench)** `OpenBMB` — Massive dataset containing 16,000+ real-world REST APIs from RapidAPI, featuring 120,000+ multi-step agent tool calling execution trajectories.
- **[Mind2Web Dataset](https://github.com/OSU-NLP-Group/Mind2Web)** `OSU NLP` — Comprehensive dataset for web agents spanning 2,000+ open-ended tasks across 137 websites with ground-truth DOM action sequences.
- **[WebArena Environment & Traces](https://github.com/web-arena-x/webarena)** `CMU` — Standalone web environment simulation dataset spanning e-commerce, forums, and GitLab tasks for evaluating autonomous agents.
- **[AgentDrive Trajectories](https://github.com/autonomousvision/agent-drive)** `Research` — Trajectory dataset for autonomous decision-making and spatial reasoning in complex dynamic environments.

### 7.3. Tracing, Telemetry & Evaluation Suites
- **[LangSmith](https://www.langchain.com/langsmith)** `Commercial` `Tracing Standard` — Industry-standard developer platform for tracing, testing, evaluating, and monitoring LLM applications and agentic graphs.
- **[Langfuse](https://langfuse.com)** `MIT` `9k Stars` — Open-source observability and evaluation platform for AI agents, featuring detailed trace visualizations, cost tracking, and prompt management.
- **[Arize Phoenix](https://phoenix.arize.com)** `Open Source` `5k Stars` — AI observability platform built on OpenTelemetry for tracing agent execution loops, evaluation metrics, and tool execution call stacks.
- **[AgentOps](https://www.agentops.ai)** `Freemium` `Session Replay` — Purpose-built observability platform for multi-agent systems, tracking agent session replays, LLM costs, tool failures, and recursion loops.
- **[DeepEval / DeepTeam](https://github.com/confident-ai/deepeval)** `Apache 2.0` `7k Stars` — Open-source LLM & agent unit testing and red-teaming framework, featuring OWASP ASI Top 10 test coverage.
- **[Promptfoo](https://github.com/promptfoo/promptfoo)** `MIT` `7k Stars` — CLI & library for evaluating agent prompts, tool calls, agentic security vulnerabilities, and automated red-teaming.
- **[Ragas](https://github.com/explodinggradients/ragas)** `Apache 2.0` `10k Stars` — Framework for evaluating Retrieval Augmented Generation (RAG) pipelines and multi-turn conversational agents with automated assertion metrics.
- **[TruLens](https://github.com/truera/trulens)** `Apache 2.0` — Evaluation and instrumentation tool suite providing feedback functions to benchmark agent grounding, relevance, and toxicity.
- **[Braintrust](https://www.braintrust.dev/)** `Commercial` — Enterprise evaluation stack for automated agent testing, prompt playground experiments, and CI/CD quality gates.
- **[Comet Opik](https://www.comet.com/site/products/opik/)** `Open Source` — End-to-end LLM evaluation and agent tracing platform supporting custom metrics, automated evaluation, and real-time monitoring.
- **[Traceloop (OpenLLMetry)](https://www.traceloop.com/)** `Open Source` — OpenTelemetry-native telemetry standard for monitoring agent traces across OpenTelemetry collectors (Datadog, Dynatrace, New Relic).
- **[Agnost AI](https://agnost.ai)** `Commercial` `Free Tier` — Self-maintaining evals platform for agents in production: judges every conversation and OpenTelemetry trace against plain-English checks, turns failures into eval datasets, runs the evals as a CI check on pull requests, and serves results to coding agents through its MCP server.
- **[YYLO Benchmark](https://github.com/yylo-dev/yylo-benchmark)** `MIT` — Flexible, isolated evaluation layer for task prompts and Workflow Runner YAML that normalizes every case into one attempt contract, runs each candidate in a private fresh-repository workspace, and evaluates retained evidence with ordered deterministic and/or LLM profiles, retaining hash-verified terminals and immutable records.
- **[cua](https://github.com/trycua/cua)** `MIT` `★35.9k` — Scale computer-use 2.0 with open-source drivers, cross-OS sandboxes, and benchmarks for training, evaluation, and data generation.
- **[failproofai](https://github.com/FailproofAI/failproofai)** `Open Source` `★10.6k` — Observability and enforcement for AI agent harnesses. Capture every run and runtime reliability with policy enforcement.
- **[ouroboros](https://github.com/Q00/ouroboros)** `MIT` `★6.4k` — Agent OS: the agent gets smarter on its own. We just hold the line: Interview-gated, staged evaluation, budgeted evolution loop. MCP server, 14 runtimes: Claude Code, Codex CLI, Gemini CLI, OpenCode...
- **[ragflow](https://github.com/infiniflow/ragflow)** `Apache-2.0` `★95.6k` — RAGFlow is an agent-native database: a Retrieval-Augmented Generation RAG engine that grew into context infrastructure.
- **[ai-job-search](https://github.com/ai-job-search-dev/ai-job-search)** `MIT` `★76k` — The job search that runs on your machine. AI job application framework built on Claude Code: evaluate postings, tailor CVs, write cover letters, prep interviews. Fork it and own it.
- **[agents](https://github.com/wshobson/agents)** `MIT` `★43.6k` — Plugins, agents, skills, and commands for Claude Code, Codex CLI, Cursor, OpenCode, Antigravity CLI, GitHub Copilot, and Pi, written once in Markdown and adapted to each tool by generators with validation...
- **[PageIndex](https://github.com/VectifyAI/PageIndex)** `MIT` `★41.3k` — 📑 PageIndex: Document Index for Vectorless, Reasoning-based RAG.
- **[haystack](https://github.com/deepset-ai/haystack)** `Apache-2.0` `★27.2k` — Open-source AI orchestration framework for building context-engineered, production-ready LLM applications. Design modular pipelines and agent workflows with explicit control over retrieval, routing, memory...
- **[agent-apprenticeship](https://github.com/ray-r-ren/agent-apprenticeship)** `MIT` `★1.6k` — The living ecosystem where AI agents complete tasks through workflow loops, improve through iterative execution, are evaluated by mentor agents or humans in the loop, and turn completed work into reusable...
- **[evo](https://github.com/evo-hq/evo)** `Apache-2.0` `★1.5k` — turns your codebase into an autoresearch loop — discovers what to measure, instruments the benchmark, then runs tree search with parallel subagents.
- **[samples](https://github.com/strands-agents/samples)** `Apache-2.0` `★967` — Agent samples built using the Strands Agents SDK.
- **[trinity](https://github.com/Abilityai/trinity)** `Apache-2.0` `★869` — Self-hosted AI Agents Platform for AI Native companies. Claude Code, Codex, Gemini, OpenCode agents. Apache 2.0.
- **[metaharness](https://github.com/ruvnet/metaharness)** `MIT` `★782` — 🛠️ The meta-harness for AI agents — scaffold your own focused, branded agent harness with its own npx CLI, MCP server, memory, learning loop, and witness-signed releases. Works with Claude Code, Codex...
- **[adk-python](https://github.com/google/adk-python)** `Apache-2.0` `★22.7k` — An open-source, code-first Python toolkit for building, evaluating, and deploying sophisticated AI agents with flexibility and control.
- **[open-multi-agent](https://github.com/open-multi-agent/open-multi-agent)** `MIT` `★7.1k` — Self-hosted TypeScript agent runtime with durable approvals and verifiable run records. Own it, approve it, audit it.
- **[solace-agent-mesh](https://github.com/SolaceProducts/solace-agent-mesh)** `Open Source` `★4.9k` — Platform for building and running AI agents across the full lifecycle — build, test, deploy, monitor, improve. Hosts your agents, runs their tools, and coordinates them over an event mesh, with sessions...
- **[adk-java](https://github.com/google/adk-java)** `Apache-2.0` `★1.8k` — An open-source, code-first Java toolkit for building, evaluating, and deploying sophisticated AI agents with flexibility and control.
- **[PocketFlow](https://github.com/The-Pocket/PocketFlow)** `MIT` `★11.4k` — Pocket Flow: 100-line LLM framework. Let Agents build Agents!
- **[langroid](https://github.com/langroid/langroid)** `MIT` `★4.2k` — Harness LLMs with Multi-Agent Programming.
- **[AgentBench](https://github.com/THUDM/AgentBench)** `Apache-2.0` `★3.9k` — A Comprehensive Benchmark to Evaluate LLMs as Agents ICLR'24.
- **[AgenticRAG-Survey](https://github.com/asinghcsu/AgenticRAG-Survey)** `Open Source` `★1.8k` — Agentic-RAG explores advanced Retrieval-Augmented Generation systems enhanced with AI LLM agents.
- **[Bittune](https://github.com/bitcloud-ai/Bittune)** `MIT` `★611` — Local-first engineering agent that deploys, benchmarks and tunes vLLM/SGLang inference services on your own GPUs, with auditable run evidence.
- **[mobilerun-agents](https://github.com/droidrun/mobilerun-agents)** `MIT` `★486` — Local agent runtime for Mobilerun. Turn plain-language goals into actions on Android and iOS phones: run a fast decision model, a planner/executor, or macro replay with agent handoff. Runs on your machine...
- **[OpenRCA](https://github.com/microsoft/OpenRCA)** `MIT` `★466` — ICLR'25 OpenRCA: Can Large Language Models Locate the Root Cause of Software Failures?
- **[monocle](https://github.com/monocle2ai/monocle)** `Apache-2.0` `★347` — Monocle is a framework for tracing GenAI app code. This repo contains implementation of Monocle for GenAI apps written in Python.
- **[palico-ai](https://github.com/palico-ai/palico-ai)** `MIT` `★343` — Build, Improve Performance, and Productionize your AI Application.

[Back to Top](#nexum--the-agentic-universe)

---

## 08. Guardians: Security & Governance
*Ensuring the autonomous world stays safe, aligned, and compliant.*

> [!NOTE]
> **The Reference Security Standard:** The [OWASP Top 10 for Agentic Applications (ASI Top 10)](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/), published with 100+ contributing organizations, is the industry baseline. It enforces **Least-Agency** (granting only necessary autonomy) and **Strong Observability** (mandatory audit logging of goal state and tool paths).

### 8.1. Security Gateways & Guardrails
- **[Witness AI](https://witness.ai/)** `Commercial` — Enterprise security control plane monitoring and intercepting agentic intent, preventing unauthorized system actions.
- **[Cisco Splunk AI SOC Agents](https://cisco.com/splunk)** `Commercial` — Specialized security operations agents automating alert triage, incident investigation, and threat mitigation with OWASP ASI Top 10 coverage.
- **[CrowdStrike Charlotte AI](https://www.crowdstrike.com/en-us/platform/charlotte-ai/)** `Commercial` — Agentic SOC platform inside Falcon SIEM automating threat hunting, triage, and mitigation routines.
- **[Wiz Security Agents](https://wiz.io)** `Commercial` — Cloud security guardrails designed specifically for AWS AgentCore, Gemini Enterprise Agent Platform, and Salesforce Agentforce.
- **[Garak (LLM Vulnerability Scanner)](https://github.com/leondz/garak)** `Apache 2.0` `4k Stars` — Open-source vulnerability scanner and automated red-teaming probe discovering hallucinations, jailbreaks, and injection flaws in AI agents.
- **[HiddenLayer AISec](https://hiddenlayer.com/)** `Commercial` — Enterprise security platform protecting AI systems from adversarial attacks, model theft, prompt injections, and rogue agent behavior.
- **[Llama Guard 3](https://llama.meta.com)** `Open Weights` — Meta's safety classification model for input and output agent moderation across text, code, and tool execution.
- **[Microsoft Agent Governance Toolkit](https://github.com/microsoft/agent-governance-toolkit)** `MIT` — Open-source runtime toolkit enforcing safety constraints, identity boundaries, and OWASP compliance on AI agents.
- **[Lakera Guard](https://www.lakera.ai)** `Commercial` — High-speed enterprise guardrail intercepting prompt injections, jailbreaks, and sensitive data leakage in real-time.
- **[NeMo Guardrails](https://github.com/NVIDIA/NeMo-Guardrails)** `Apache 2.0` — NVIDIA's open-source toolkit for adding programmable safety, security, and topical rails to agentic LLMs.
- **[Guardrails AI](https://www.guardrailsai.com/)** `Apache 2.0` — Validation framework ensuring agent outputs conform to strict structural, safety, and semantic constraints.
- **[NeuralTrust](https://neuraltrust.ai)** `Commercial` — Agentic-security platform built directly around the OWASP ASI Top 10 (Goal Hijack, Tool Misuse, Privilege Abuse, Memory Poisoning).

### 8.2. OWASP Top 10 for Agentic Applications (ASI Top 10)

| Risk ID | Vulnerability Classification | Primary Threat Vector | Architectural Mitigation |
| :--- | :--- | :--- | :--- |
| **ASI01** | **Agent Goal Hijack** | Prompt injection altering the agent's core goal | Deterministic guardrails & plan-validation gateways |
| **ASI02** | **Tool Misuse & Unsafe Execution** | Agent executing destructive OS or shell commands | Strict sandbox isolation & Human-in-the-Loop (HITL) |
| **ASI03** | **Privilege & Scope Escalation** | Agent accessing resources beyond authorized boundaries | Least-Agency enforcement & scoped token minting |
| **ASI04** | **Memory & Context Poisoning** | Malicious injection into persistent episodic vector storage | Memory sanitization & cryptographic provenance checks |
| **ASI05** | **Cascading Swarm Failures** | Error amplification across cyclic multi-agent graphs | Circuit breakers & max-depth recursion limits |
| **ASI06** | **Excessive Agency & Hallucinated Actions** | Agent acting without cryptographic confirmation | Explicit user mandate signatures (e.g. AP2) |
| **ASI07** | **Insecure Tool Outputs & Handoffs** | Downstream injection from untrusted API/scraping output | Structured schema validation before context ingestion |
| **ASI08** | **Supply Chain & Skill Poisoning** | Compromised third-party MCP servers or agent plugins | MCP server attestation & checksum verification |
| **ASI09** | **Data Exfiltration via Autonomous Side-Channels**| Agent transmitting secrets via unauthorized web endpoints | Strict egress firewalling & API gateway allowlists |
| **ASI10** | **Rogue / Unkillable Agent Loops** | Infinite recursion consuming unconstrained API budget | Hard compute/dollar budget caps & mandatory heartbeat monitors |

### 8.3. Automated Red-Teaming & Adversarial Probing
- **[Microsoft PyRIT (Python Risk Identification Tool)](https://github.com/Azure/PyRIT)** `MIT` — Open-source automation framework used by AI red teams to assess agent vulnerabilities against adversarial prompts, multi-turn jailbreaks, and sensitive data leakage.
- **[DeepEval RedTeam Suite](https://github.com/confident-ai/deepeval)** `Apache 2.0` — Synthetic adversarial attack generator probing agent tool calls against OWASP ASI Top 10 vectors.
- **[Promptfoo RedTeam CLI](https://github.com/promptfoo/promptfoo)** `MIT` — Automated fuzzing tool generating thousands of boundary attacks, indirect prompt injections, and privilege-escalation probes.
- **[Rook](https://github.com/LambdaTest/rook)** `Commercial` — CLI that generates adversarial scenarios from an agent's code, runs them against the live agent, and scans agent settings, MCP definitions, hooks, and skills.
- **[strix](https://github.com/usestrix/strix)** `Apache-2.0` `★80.5k` — Open-source AI penetration testing tool to find and fix your app’s vulnerabilities.
- **[iFixAi](https://github.com/ifixai-ai/iFixAi)** `Apache-2.0` `★47.5k` — Independent Auditing of AI Agents. Run by human or the agent itself, to answer the most crucial question in the AI Agent Economy. Is the agent doing what is supposed to do? With iFixAi you can have this...
- **[garak](https://github.com/NVIDIA/garak)** `Apache-2.0` `★10.4k` — the LLM vulnerability scanner.
- **[AI-Infra-Guard](https://github.com/Tencent/AI-Infra-Guard)** `Apache-2.0` `★8k` — A full-stack AI Red Teaming platform securing AI ecosystems via Agent Scan, Skills Scan, MCP scan, AI Infra scan and LLM jailbreak evaluation.
- **[Guardrails](https://github.com/NVIDIA-NeMo/Guardrails)** `Open Source` `★7.7k` — NeMo Guardrails is an open-source library for applying programmable safety and security controls to LLM and agentic applications.
- **[Agentic-Bug-Hunter](https://github.com/awarexone/Agentic-Bug-Hunter)** `MIT` `★6.3k` — AI-powered bug bounty hunting toolkit that works with or without subscription.
- **[giskard-oss](https://github.com/Giskard-AI/giskard-oss)** `Apache-2.0` `★6k` — 🐢 Open-Source Evaluation & Testing library for LLM Agents.
- **[nono](https://github.com/nolabs-ai/nono)** `Apache-2.0` `★5.3k` — agent runtime security - zero trust, zero setup, zero latency agent sandboxing.
- **[CyberStrike](https://github.com/CyberStrikeus/CyberStrike)** `AGPL-3.0` `★4.3k` — Open-source AI-powered offensive security harness for automated penetration testing.
- **[jailbreak_llms](https://github.com/verazuo/jailbreak_llms)** `MIT` `★3.9k` — CCS'24 A dataset consists of 15,140 ChatGPT prompts from Reddit, Discord, websites, and open-source datasets including 1,405 jailbreak prompts.
- **[pentestagent](https://github.com/GH05TCREW/pentestagent)** `MIT` `★3.4k` — PentestAgent is an AI agent framework for black-box security testing, supporting bug bounty, red-team, and penetration testing workflows.
- **[xalgorix](https://github.com/xalgorix/xalgorix)** `Apache-2.0` `★1.6k` — Open-source AI penetration testing agent that exploit-verifies every finding. Autonomous 22-phase pentests of web apps & APIs with CVSS-scored PDF reports. Self-hosted, bring your own LLM, or run fully...
- **[akto](https://github.com/akto-api-security/akto)** `MIT` `★1.6k` — Akto is the fastest growing AI Security platform for your teams to secure AI agents, MCPs, LLMs, Agent skills, Gen AI apps in your organization.
- **[Cybermes](https://github.com/Zyrexnn/Cybermes)** `Apache-2.0` `★1.1k` — Autonomous Offensive Security, Bug Bounty & Red Teaming Agent Framework powered by Hermes Agent, specialized reasoning skills, and multi-model LLM orchestration.
- **[agentic-radar](https://github.com/splx-ai/agentic-radar)** `Apache-2.0` `★1.1k` — A security scanner for your LLM agentic workflows.
- **[AIGoat](https://github.com/AISecurityConsortium/AIGoat)** `Apache-2.0` `★592` — AIGoat - Open-source AI security playground for hands-on LLM red teaming. Explore prompt injection, RAG poisoning, AI agents, MCP security, and OWASP Top 10 for LLM Applications through practical attack...
- **[rhesis](https://github.com/rhesis-ai/rhesis)** `Open Source` `★410` — The collaboration layer for teams building AI agents. Test, simulate, and trace your agents, while domain experts annotate behavior and engineers improve the agent from what they find.
- **[agentseal](https://github.com/getagentseal/agentseal)** `Open Source` `★392` — Security toolkit for AI agents. Scan your machine for dangerous skills and MCP configs, monitor for supply chain attacks, test prompt injection resistance, and audit live MCP servers for tool poisoning.
- **[dsh-workflows](https://github.com/Minglink/dsh-workflows)** `MIT` `★375` — Ready-to-run .wflite.zip workflows for DeepSeek Harness Codex Claude 反重力 : arXiv-grounded LLM red-teaming & safety evaluation v3, prompt refinery v2, and reverse engineering.
- **[moonshot](https://github.com/aiverify-foundation/moonshot)** `Apache-2.0` `★372` — Moonshot - A simple and modular tool to evaluate and red-team any LLM application.

[Back to Top](#nexum--the-agentic-universe)

---

## 09. Agentic Commerce & Payments Protocols
*Production rails enabling autonomous agents to execute financial transactions.*

> [!TIP]
> **The Transacting Agent Economy:** Analysts project agentic commerce will influence $3–5 trillion in transactions by 2030. Modern architectures separate user authorization (mandates), agent-to-agent negotiation, and settlement layers.

### 9.1. Commerce Protocols & Wallets
- **[Agent Payments Protocol (AP2)](https://cloud.google.com/blog/products/ai-machine-learning/announcing-agents-to-payments-ap2-protocol)** `Google` `Mandates Standard` — An authorization and trust framework using cryptographically signed "mandates" to prove human user authorization for agent purchases. Backed by 60+ partners including Amex, Coinbase, Mastercard, PayPal, and Salesforce.
- **[x402 Protocol](https://github.com/coinbase/x402)** `Coinbase / Linux Foundation` `HTTP 402` — Open protocol reviving HTTP 402 for instant stablecoin (USDC) micropayments between agents and APIs without accounts or API keys. Co-governed by the Linux Foundation and Cloudflare.
- **[Nano (XNO) via x402](https://github.com/x402nano/exact)** `Nano` `Feeless L1 Settlement` — Nano is an instant, feeless, green layer-1 that settles fixed-amount XNO micropayments over the x402 protocol (Client / Resource Server / Facilitator) with zero fees on either side.
- **[A2A x402 Extension](https://developers.google.com)** `Google` — Bridges Google's A2A protocol to x402 settlement, enabling agents to discover services, authorize via AP2, and settle via x402 in a single flow.
- **[Agentic Commerce Protocol (ACP)](https://openai.com)** `OpenAI` `Instant Checkout` — Powers ChatGPT Instant Checkout as an open protocol supported by Stripe, Shopify, Salesforce, and PayPal.
- **[Multi-Party Payments (MPP)](https://stripe.com)** `Consortium` — Settlement rail supporting multi-party transaction splits across Stripe, Visa, Mastercard, Anthropic, OpenAI, and Shopify.
- **[Amazon Bedrock AgentCore Payments](https://aws.amazon.com/bedrock/agentcore/)** `AWS` — Managed AWS capability enabling Bedrock agents to negotiate x402 payments, authenticate wallets, and enforce spending caps.
- **[Coinbase Agent Wallet](https://coinbase.com)** `Infrastructure` — On-chain wallet infrastructure empowering agents to hold crypto, pay for compute, and settle smart contracts.
- **[Crossmint](https://www.crossmint.com)** `Commercial` — Enterprise agent wallet platform unified across x402, AP2 mandates, and conversational checkout with programmable guardrails.
- **[Skyfire](https://skyfire.xyz)** `Financial Infrastructure` — Banking and payment network enabling AI agents to hold balances and pay merchant endpoints.
- **[AffixIO](https://www.npmjs.com/package/affixio)** `npm` `Agentic Pay` - Agentic Pay Kit. Install with `npm i affixio`. Host-side signed ACTION attestation before pay (x402BeforePay / Agentic Pay / KYA; not person KYC). ([GitHub](https://github.com/AffixIO/SDK)) ([docs](https://www.affix-io.com/agent-trust/))
- **[CipherHouse x402 Payer Classifier](https://x402.ratingplay.cc/sellers/?utm_source=awesome-autonomus-ai-agents&utm_medium=directory&utm_campaign=x402-classifier)** `Open Source` `x402 Analytics` — Heuristic classifier for Base x402 USDC settlements that separates paying wallets into human-like, agent-like, script-like, and operator-test buckets across a rolling 30-day block sample ([source](https://github.com/cipherhouse-hq/x402-traffic-classifier)).
- **[AffixIO](https://www.npmjs.com/package/affixio)** `npm` `Agentic Pay` — Agentic Pay Kit. Install with `npm i affixio`. Host-side signed ACTION attestation before pay (x402BeforePay / Agentic Pay / KYA; not person KYC). ([GitHub](https://github.com/AffixIO/SDK)) ([docs](https://www.affix-io.com/agent-trust/))


### 9.2. Agentic Payments Protocol Matrix

| Protocol | Governance / Backing | Architectural Layer | Primary Asset / Currency | Key Innovation |
| :--- | :--- | :--- | :--- | :--- |
| **AP2** | Google, Amex, PayPal, Mastercard | Authorization & Intent | Multi-Currency / Fiat / Tokens | Cryptographically signed user mandates for agent purchases |
| **x402** | Coinbase, Linux Foundation, Cloudflare | HTTP Settlement Layer | USDC / Stablecoins | Revives HTTP 402 for sub-cent API micropayments with zero API keys |
| **Nano (XNO)** | Nano Foundation; x402nano | Feeless L1 Settlement | XNO | Instant, feeless, green layer-1 settlement for fixed-amount x402 micropayments |
| **ACP** | OpenAI, Stripe, Shopify, Salesforce | Commercial Checkout | Fiat & Card Rails | Instant checkout protocol for conversational shopping agents |
| **MPP** | Stripe, Visa, Anthropic, OpenAI | Multi-Party Settlement | Multi-Asset Rails | Automated revenue splits across multi-agent collaborative swarms |

> [!WARNING]
> **Security Precaution:** Agentic payment rails require strict governance. Always enforce the principle of Least-Agency and configure strict spending caps on agent wallet credentials.

[Back to Top](#nexum--the-agentic-universe)

---

## 10. Agent Operations & Economy
*Workflow tools, orchestration platforms, and sub-cent request metering.*

### 10.1. Workflow & Low-Code
- **[n8n](https://n8n.io)** `Fair-code` `102k Stars` — Leading self-hosted workflow automation platform with native MCP tools, A2A protocols, and visual multi-agent builders.
- **[Dify](https://dify.ai)** `MIT` `108k+ Stars` — Open-source LLM app development platform supporting multi-agent workflow graphs, RAG pipelines, and model routing.
- **[Langflow](https://langflow.org)** `MIT` `45k Stars` — Visual drag-and-drop agent framework with native LangChain, MCP, and multi-agent graph capabilities.
- **[Flowise](https://github.com/FlowiseAI/Flowise)** `MIT` `34k Stars` — Drag-and-drop UI to build customized LLM flows, conversational agents, and tool-augmented multi-agent swarms.
- **[AutoKitteh](https://github.com/autokitteh/autokitteh)** `Apache 2.0` — Developer platform for orchestrating serverless, event-driven agent workflows and interactive bots across external APIs.
- **[Lindy](https://lindy.ai)** `Commercial` — No-code agent builder automating personal and business task workflows across email, calendar, CRM, and communication apps.
- **[Bolt.new / v0](https://bolt.new)** `Commercial` — Full-stack web application generation environments driven by autonomous code agents.
- **[OpenWebUI Agent Hub](https://github.com/open-webui/open-webui)** `MIT` `90k+ Stars` — Self-hosted web interface enabling multi-agent orchestration, web browsing tools, RAG memory pipelines, and model-agnostic agent delegation.
- **[ekko-studio](https://github.com/EKKOLearnAI/ekko-studio)** `Open Source` `★12k` — Ekko Studio is a local-first AI workspace for multi-agent chat, coding, and visual workflows, available on desktop and the web.
- **[ralph-claude-code](https://github.com/frankbria/ralph-claude-code)** `MIT` `★9.8k` — Autonomous AI development loop for Claude Code with intelligent exit detection.
- **[Kun](https://github.com/KunAgent/Kun)** `Open Source` `★6.4k` — Local-first AI agent workspace for coding, writing, design, research, and automation — one runtime for desktop GUI and TUI.
- **[AutoGPT](https://github.com/Significant-Gravitas/AutoGPT)** `Open Source` `★188.5k` — AutoGPT gives you a team of AI experts for research, content, sales, and operations. Use the managed platform or self-host with your own infrastructure and model access.
- **[paperclip](https://github.com/paperclipai/paperclip)** `MIT` `★122.1k` — The open-source app everyone uses to manage agents at work.
- **[Claude-Code-Game-Studios](https://github.com/Donchitos/Claude-Code-Game-Studios)** `MIT` `★43.3k` — Turn Claude Code into a full game dev studio — 49 AI agents, 75 workflow skills, and a complete coordination system mirroring real studio hierarchy.
- **[hypit](https://github.com/hypit-ai/hypit)** `Open Source` `★32.9k` — Clone any viral video with AI agents. Not just a script, the whole workflow: swap the face, the words, the B-roll, ship 100 variants in one command, and get your 100M views.
- **[edict](https://github.com/cft0808/edict)** `MIT` `★17.2k` — 🏛️ 三省六部制 · OpenClaw Multi-Agent Orchestration System — 9 specialized AI agents with real-time dashboard, model config, and full audit trails.
- **[Autonomous-Company](https://github.com/MaxMiksa/Autonomous-Company)** `MIT` `★3.2k` — An autonomous company working 24/7 on your own PC - Windows/Linux/macOS.
- **[danghuangshang](https://github.com/wanikua/danghuangshang)** `MIT` `★2.7k` — Multi-agent collaboration system inspired by ancient governance.
- **[autoprompt-skill](https://github.com/Spielewoy/autoprompt-skill)** `MIT` `★1.3k` — Autoprompt is a coding-agent skill that cuts failures by 45% on agentic coding tasks.
- **[Hephaestus](https://github.com/Ido-Levi/Hephaestus)** `Open Source` `★1.2k` — Semi-Structured Agentic Framework. Workflows build themselves as agents discover what needs to be done, not what you predicted upfront.
- **[agentsys](https://github.com/agent-sh/agentsys)** `MIT` `★1k` — AI writes code. This automates everything else · 24 plugins · 49 agents · 44 skills · for Claude Code, OpenCode, Codex, Cursor, Kiro.
- **[aiden](https://github.com/taracodlabs/aiden)** `AGPL-3.0` `★917` — Aiden — an autonomous AI agent and work engine built solo. It can operate your browser, terminal, files, apps, APIs, skills and tools, remember context, recover from failures, automate workflows, and verify...
- **[the-delegation](https://github.com/arturitu/the-delegation)** `Open Source` `★747` — A no-code 3D playground to explore, design, and interact with Agentic AI systems.
- **[nocobase](https://github.com/nocobase/nocobase)** `Open Source` `★25.3k` — NocoBase is the open-source platform for building, running, and evolving business systems with AI. Agents write the code and do the work, NocoBase provides the foundation and governance, and people make the...
- **[spring-ai-alibaba](https://github.com/alibaba/spring-ai-alibaba)** `Apache-2.0` `★11.3k` — Agentic AI Framework for Java Developers.
- **[SoduWork](https://github.com/mdiri-ai/SoduWork)** `MIT` `★10.4k` — The AI-native engine for teams and their agents. Multi-harness, multi-agent, self-hosted.
- **[LoopForge](https://github.com/Tencent/LoopForge)** `Open Source` `★6.7k` — Self-hosted workflows for coding-agent delivery. Orchestrate CodeBuddy, Codex and Claude Code with scripts and human approval gates. Includes Local workflows for coding assistants.
- **[chat-on-steroids](https://github.com/totec448-spec/chat-on-steroids)** `MIT` `★6k` — Cross-platform local MCP capabilities for ChatGPT with Chrome integration, Goal, Compact & Resume, and durable multi-agent workflows.
- **[AutoSwarm-Shadow-Adapter](https://github.com/AhmadHassan-BTed/AutoSwarm-Shadow-Adapter)** `MIT` `★5.1k` — Zero-modification Human-in-the-Loop adapter for OpenOPC's agentic DAG runtime.
- **[tutti](https://github.com/tutti-os/tutti)** `Apache-2.0` `★4k` — Where people and agents build in tune.
- **[golutra](https://github.com/golutra/golutra)** `Open Source` `★3.9k` — Multi-agent AI orchestration platform for automation, workflows, and developer tools. Golutra transforms Codex, Claude Code, and OpenClaw into a unified agent system with parallel execution, task...
- **[Vibe-Skills](https://github.com/foryourhealth111-pixel/Vibe-Skills)** `Apache-2.0` `★3.9k` — Intelligent Skill routing and workflow orchestration for AI agents — +21.12 pp reward, −29.6% tokens on SkillsBench with DeepSeekV4Flash-VE.
- **[FAROS](https://github.com/OpenNSWM-Lab/FAROS)** `MIT` `★3k` — A blueprint-driven AutoResearch runtime for orchestrating AI research workflows from idea generation and experiments to paper writing and peer review.
- **[nexting](https://github.com/Nexting-ai/nexting)** `MIT` `★2.4k` — Not static workflows. Live agent scheduling. Open-source scheduler, MCP server, and skill for Claude Code, Codex, Cursor, Grok & more — route by live quota, guard file scope, cross-review diffs, and approve...
- **[tribe](https://github.com/StreetLamb/tribe)** `MIT` `★1.1k` — Low code tool to rapidly build and coordinate multi-agent teams.
- **[Agently-Daily-News-Collector](https://github.com/AgentEra/Agently-Daily-News-Collector)** `Apache-2.0` `★647` — An open-source LLM based automatically daily news collecting workflow showcase powered by Agently AI application development framework.
- **[mobileClaw](https://github.com/eggbrid2/mobileClaw)** `Open Source` `★367` — Open Android AI agent runtime for phone control, app automation, VLM screen reading, skill routing, mini apps, and Mihomo VPN workflows.

### 10.2. Metering & Billing
- **[Stripe Agent Billing](https://stripe.com/agents)** `Commercial` `Micro-Billing` — API infrastructure enabling AI agents to bill for compute usage, manage subscriptions, and process micro-transactions; interoperable with ACP, x402, and MPP.
- **[Helicone](https://helicone.ai)** `Apache 2.0` `Cost Management` — LLM observability and cost management platform providing usage throttling, API rate-limiting, and cost allocation per agent session.
- **[Nevermined](https://nevermined.ai)** `Commercial` — Purpose-built billing platform for sub-cent, per-request agent metering built on top of x402-style settlement.
- **[litellm](https://github.com/BerriAI/litellm)** `Open Source` `★65.1k` — The fastest, litest AI Gateway. Rust core with Python SDK. Call 100+ LLM APIs in OpenAI or native format with cost tracking, guardrails, load balancing, and logging Bedrock, Azure, OpenAI, Anthropic...
- **[new-api](https://github.com/QuantumNous/new-api)** `AGPL-3.0` `★53.6k` — Open-source AI gateway. Self-hosted LLM gateway with OpenAI-, Claude- and Gemini-compatible APIs, model routing, access control, usage tracking and cost accounting.
- **[kong](https://github.com/Kong/kong)** `Apache-2.0` `★44.5k` — 🦍 The API and AI Gateway.
- **[gateway](https://github.com/Portkey-AI/gateway)** `MIT` `★13.5k` — A blazing fast AI Gateway with integrated guardrails. Route to 1,600+ LLMs, 50+ AI Guardrails with 1 fast & friendly API.
- **[coai](https://github.com/coaidev/coai)** `Apache-2.0` `★9.3k` — 🚀 Next Gen Multi-tenant AI One-Stop Solution. Builtin Admin & Billing System. Enterprise-Grade Unified LLM Gateway Support for 200+ Models And 35+ Providers, Load Balacing w/ Priority-base Routing, Cost...
- **[llm-gateway](https://github.com/mnfst/llm-gateway)** `MIT` `★7.7k` — Open Source LLM Gateway 🦚.
- **[plano](https://github.com/katanemo/plano)** `Apache-2.0` `★7.1k` — Plano is an AI-native proxy server and data plane for agentic apps. Smart LLM routing, observability, agent orchestration, and guardrails so you stay focused on your agents core logic.
- **[octopus](https://github.com/bestruirui/octopus)** `AGPL-3.0` `★2.8k` — One Hub All LLMs For You | 为个人打造的 LLM API 聚合网关.
- **[llmgateway](https://github.com/theopenco/llmgateway)** `Open Source` `★1.8k` — Route, manage, and analyze your LLM requests across multiple providers with a unified API interface.
- **[respan-gateway](https://github.com/respanai/respan-gateway)** `Apache-2.0` `★1.5k` — Open-source LLM gateway in Rust. One endpoint for OpenAI, Anthropic, Gemini and every other vendor. Any SDK, any model, any tool.

[Back to Top](#nexum--the-agentic-universe)

---

## 11. Seminal Research Papers & Literature
*Foundational academic papers establishing the theoretical and empirical bedrock of autonomous agents.*

| Year | Paper Title | Authors / Institution | Core Breakthrough | Link |
| :--- | :--- | :--- | :--- | :--- |
| **2022** | *ReAct: Synergizing Reasoning and Acting in Language Models* | Yao et al. (Princeton & Google Brain) | Interleaved thought and action traces enabling tool use | [arXiv:2210.03629](https://arxiv.org/abs/2210.03629) |
| **2023** | *Generative Agents: Interactive Simulacra of Human Behavior* | Park et al. (Stanford University) | Multi-agent sandbox with episodic memory and reflection | [arXiv:2304.03442](https://arxiv.org/abs/2304.03442) |
| **2023** | *Reflexion: Language Agents with Verbal Reinforcement Learning* | Shinn et al. (Northeastern & MIT) | Self-evaluative verbal memory for error self-correction | [arXiv:2303.11366](https://arxiv.org/abs/2303.11366) |
| **2023** | *Toolformer: Language Models Can Teach Themselves to Use Tools* | Schick et al. (Meta AI Research) | Self-supervised learning of API and tool invocation | [arXiv:2302.04761](https://arxiv.org/abs/2302.04761) |
| **2024** | *SWE-bench: Can Language Models Resolve Real-World GitHub Issues?* | Jimenez et al. (Princeton University) | Industry-standard benchmark for software engineering agents | [arXiv:2310.06770](https://arxiv.org/abs/2310.06770) |
| **2024** | *OSWorld: Benchmarking Multimodal Agents on OS Interaction* | Xie et al. (HKU & CMU) | Unified environment for evaluating agents on desktop OS tasks | [arXiv:2404.07972](https://arxiv.org/abs/2404.07972) |
| **2025** | *Agent2Agent (A2A) Protocol Specification* | Google Cloud & DeepMind Working Group | Standardized inter-agent negotiation and capability discovery | [Google Tech Report](https://developers.google.com) |
| **2026** | *OWASP Top 10 for Agentic Applications Standard (ASI Top 10)* | OWASP Foundation Working Group | Industry-wide risk taxonomy and mitigation framework | [OWASP Standard](https://genai.owasp.org/) |

[Back to Top](#nexum--the-agentic-universe)

---

## 12. Multi-Language Agent Framework Matrix
*Quick-reference ecosystem index categorized by programming language.*

| Language | Primary Frameworks & SDKs | Key Features & Focus |
| :--- | :--- | :--- |
| **Python** | LangGraph, CrewAI, PydanticAI V2, Swarms, AutoGen v0.4, Smolagents, Camel-AI | Stateful graphs, role-based swarms, type validation, micro-VMs |
| **TypeScript / Node** | Mastra, LangChain.js, AutoKitteh, Flowise, Midscene.js | Full-stack JS/TS native, React integration, workflow canvases |
| **C# / .NET** | Microsoft Agent Framework (MAF 1.0), Semantic Kernel | Enterprise Azure/Office 365, declarative YAML, high throughput |
| **Go** | Google ADK 2.0 (Go), LangChainGo, E2B Go Client | High concurrency, microservices orchestration, low memory |
| **Rust** | Rig, AutoGPT Rust Core, Llama.cpp Rust Bindings | Maximum performance, zero-cost abstractions, edge agent servers |
| **Java / Kotlin** | LangChain4j, Semantic Kernel Java, Google ADK Java | Enterprise JVM backends, Spring AI integration |

[Back to Top](#nexum--the-agentic-universe)

---

## 13. The NEXUM Standard
### *How we curate the world's best list*

To be included in NEXUM, a project must undergo the **Lead Designer's Vetting Process**:

```text
  ┌─────────────────────────┐     ┌─────────────────────────┐
  │  1. Autonomy Tier       │ ──► │  2. 2026 Resilience     │
  │  Multi-step reasoning   │     │  MCP / A2A / AP2 / x402 │
  └─────────────────────────┘     └─────────────────────────┘
               │                               │
               ▼                               ▼
  ┌─────────────────────────┐     ┌─────────────────────────┐
  │  3. Community Velocity  │ ──► │  4. Operational Safety  │
  │  Active code & tests    │     │  OWASP ASI Top 10 Ready │
  └─────────────────────────┘     └─────────────────────────┘
```

1. **Autonomy Tier**: Must demonstrate multi-step reasoning, goal decomposition, and task execution without human micro-management.
2. **2026 Resilience**: Must support modern protocols (MCP, A2A, ACP/AP2/x402, AG-UI, or VLA).
3. **Community Velocity**: Active development with high-fidelity documentation, reliable test suites, and proven production usage.
4. **Operational Safety**: Built-in guardrails, telemetry hooks, or compatibility with the OWASP ASI Top 10 and other Guardian systems.

---

## 14. Join the Vanguard

We welcome contributions from the open-source community to keep NEXUM the premier reference for autonomous systems.

### 14.1. Contributing Workflow
1. **Fork** the repository: [github.com/HA2345567/awesome-autonomus-ai-agents](https://github.com/HA2345567/awesome-autonomus-ai-agents)
2. **Add Your Tool** in alphabetical or relevance order within the matching architectural layer:
   ```markdown
   - **[Tool Name](https://link.to.tool)** `License / Badge` `Tag` — Authoritative description highlighting 2026 context and standout capabilities.
   ```
3. **Validate**: Ensure links are live, formatting matches the surrounding section, and the tool satisfies the [NEXUM Standard](#13-the-nexum-standard).
4. **Open a Pull Request**: Submit your PR with a clear summary of the addition.

### 14.2. Contributors

<div align="center">

<a href="https://github.com/HA2345567/awesome-autonomus-ai-agents/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=HA2345567/awesome-autonomus-ai-agents" alt="Contributors" />
</a>

*Thank you to all the brilliant engineers, researchers, and creators shaping the agentic frontier.*

</div>

### 14.3. Star History

<div align="center">

[![Star History Chart](https://api.star-history.com/svg?repos=HA2345567/awesome-autonomus-ai-agents&type=Date)](https://star-history.com/#HA2345567/awesome-autonomus-ai-agents&Date)

</div>

---

<div align="center">

### Support the Autonomous Revolution

If you find NEXUM valuable, please consider **starring the repository** and sharing it with your network!

[![Star on GitHub](https://img.shields.io/badge/Star%20Repo-★%20NEXUM-0969da.svg?style=flat-square&logo=github)](https://github.com/HA2345567/awesome-autonomus-ai-agents)

<br/>

*Curated with precision by **NEXUM** • Continuously Updated for 2026 & Beyond*

[Back to Top](#nexum--the-agentic-universe)

</div>

