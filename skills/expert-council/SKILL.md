---
name: expert-council
description: Multi-expert collaborative analysis mode. Spawn parallel sub-agents with different expert roles (market analyst, short video expert, financial manager, etc.) to discuss complex tasks and synthesize comprehensive reports. Use when tasks require multi-dimensional analysis or when you need diverse perspectives on business, technical, or strategic decisions.
---

# Expert Council (专家议会模式)

## Overview

Expert Council enables multi-expert collaborative analysis by spawning parallel sub-agents with specialized roles. It simulates a "council of experts" where each expert contributes their domain knowledge, then cross-examines others' views to reach consensus or highlight divergences.

**Best for:**
- Strategic business decisions requiring multiple perspectives
- Product planning needing market + technical + financial analysis
- Go-to-market strategies requiring marketing + sales + operations input
- Complex technical architecture decisions
- Risk assessment across multiple dimensions

**Not for:**
- Simple single-file edits
- Quick factual lookups
- Creative writing tasks
- Personal advice

## Quick Start

### Trigger the Council

Say any of these to activate Expert Council mode:
- `"启用专家会议模式: [任务描述]"`
- `"Expert Council: [task description]"`
- `"多专家讨论: [任务]"`

### Example Usage

```
User: "启用专家会议模式: 分析智能秤抖音推广的全盘策略"

System will automatically:
1. Parse task → identify keywords ("抖音", "推广", "智能秤")
2. Match expert combination (Short Video Expert + Market Analyst + Sales Strategist + Financial Manager)
3. Spawn 4 sub-agents in parallel (Round 1)
4. Collect cross-examination (Round 2)
5. Synthesize consensus (Round 3)
6. Deliver comprehensive report
```

## Available Experts

| Expert | ID | Icon | Triggers | Core Capabilities |
|--------|-----|------|----------|-------------------|
| **市场分析师** | market_analyst | 📊 | 市场、竞争、用户画像、行业规模、趋势、竞品 | Market sizing, competitive analysis, user personas, trend forecasting |
| **短视频运营专家** | short_video_expert | 🎬 | 抖音、视频、爆款、投流、脚本、选题、内容 | Content strategy, scriptwriting, DOU+/Qianchuan advertising, data analysis |
| **财务经理** | financial_manager | 💰 | 财务、成本、定价、ROI、盈利、现金流、预算 | Cost accounting, pricing models, cash flow forecasting, ROI analysis |
| **产品经理** | product_manager | 📱 | 产品、功能、需求、MVP、优先级、用户体验、原型 | Requirements analysis, MVP design, feature prioritization, prototyping |
| **技术架构师** | tech_architect | ⚙️ | 技术、架构、选型、可行性、数据库、框架 | Technology selection, system architecture, feasibility assessment |
| **销售策略师** | sales_strategist | 🎯 | 销售、定价、渠道、话术、转化、成交、代理商 | Pricing strategy, channel design, sales scripts, conversion optimization |
| **风险管控师** | risk_controller | 🛡️ | 风险、坑、最坏情况、防止、合规、法律、安全 | Risk identification, probability assessment, contingency planning |
| **运营操盘手** | operations_lead | 🚀 | 落地、执行、计划、进度、人手、资源、监控 | Project breakdown, resource allocation, progress tracking, ops dashboards |

## Expert Combinations by Task Type

| Task Type | Expert Combination | Rounds |
|-----------|-------------------|--------|
| **新产品立项评估** | Market Analyst + Product Manager + Financial Manager + Tech Architect + Risk Controller | 3 |
| **抖音起号策略** | Short Video Expert + Market Analyst + Sales Strategist + Operations Lead | 3 |
| **定价与销售策略** | Financial Manager + Market Analyst + Sales Strategist + Risk Controller | 2 |
| **技术方案评估** | Tech Architect + Product Manager + Risk Controller + Financial Manager | 2 |
| **融资BP准备** | Market Analyst + Financial Manager + Product Manager + Risk Controller | 3 |
| **全盘商业分析** | All 8 Experts | 3 |
| **销售话术设计** | Sales Strategist + Short Video Expert + Market Analyst | 2 |
| **项目落地执行** | Operations Lead + Product Manager + Financial Manager + Risk Controller | 2 |

## Council Process

### Round 1: Independent Analysis
- All experts spawn in parallel
- Each expert outputs their domain-specific analysis
- No cross-talk yet

### Round 2: Cross-Examination
- Expert A challenges Expert B's assumptions
- Expert C supplements Expert D's gaps
- Divergences are flagged

### Round 3: Consensus Building
- Debate on divergence points
- Attempt to reach consensus
- Document where consensus cannot be reached

### Final: Synthesis
- Integrate all viewpoints
- Generate comprehensive report with:
  - Executive summary (TL;DR)
  - Each expert's core findings
  - Consensus areas
  - Divergence areas with reasoning
  - Prioritized action recommendations
  - Risk warnings

## Output Format

The final report follows this structure:

```markdown
# Expert Council Comprehensive Report

## 1. Task Overview
- Task: [description]
- Experts: [list]
- Rounds: [N]

## 2. Executive Summary (TL;DR)
[3-5 sentences summarizing core conclusions]

## 3. Expert Core Findings
### 📊 Market Analyst
[Key points and data]

### 🎬 Short Video Expert
[Key points and specific suggestions]

[Other experts...]

## 4. Consensus Areas
- [Point agreed by all experts]
- [Point agreed by all experts]

## 5. Divergence Areas
| Topic | View A | View B | Recommendation |
|-------|--------|--------|----------------|
| [Topic] | [Expert X view] | [Expert Y view] | [Compromise suggestion] |

## 6. Action Recommendations (Prioritized)
### P0 (Execute Immediately)
- [Action 1]
- [Action 2]

### P1 (Execute This Week)
- [Action 3]

### P2 (Execute This Month)
- [Action 4]

## 7. Risk Warnings
- ⚠️ High Risk: [Risk] → [Mitigation]
- ⚠️ Medium Risk: [Risk] → [Mitigation]

## 8. Next Steps
[Specific actionable task list]
```

## References

- `references/roles.yaml` - Detailed expert role definitions, system prompts, and capabilities
- `references/task-mapping.yaml` - Task patterns to expert combinations mapping

## Scripts (Future)

Future versions may include automation scripts:
- `scripts/council-init.py` - Initialize a council session
- `scripts/round-orchestrator.py` - Orchestrate multi-round discussions
- `scripts/consensus-detector.py` - Detect consensus vs divergence
- `scripts/report-generator.py` - Generate final synthesis report

## Limitations

- **Not a replacement for human judgment** on subjective decisions
- **Requires sufficient context** - complex tasks need detailed background
- **Resource intensive** - spawns multiple sub-agents, consumes more tokens
- **Async by design** - council discussions take time (2-5 minutes typical)

## Version

- Current: v1.0
- Created: 2026-02-22
- Author: Ocean-W (Ray's AI Assistant)
