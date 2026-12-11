<div align="center">

<img src="assets/opuas-logo.png" width="72" alt="OpuAs">

# OpuAs — Real-Time Football Data API

**Live scores · win probability · shot-level xG with coordinates · pass networks · lineups & injuries**

10 competitions · 39 endpoints · updates every minute · free sample, no key needed

[![Website](https://img.shields.io/badge/website-opuas.kaimoweb.cloud-00c389?style=flat-square)](https://opuas.kaimoweb.cloud)
[![Free Sample](https://img.shields.io/badge/free_sample-no_key_needed-d9b96c?style=flat-square)](https://opuas.kaimoweb.cloud/sample)
[![RapidAPI](https://img.shields.io/badge/RapidAPI-try_it_now-0055da?style=flat-square)](https://rapidapi.com/keithwyong/api/opuas)
[![Kaggle](https://img.shields.io/badge/Kaggle-free_dataset-20beff?style=flat-square)](https://www.kaggle.com/datasets/keithwy/epl-3d-shots-xg-and-pass-matrix-opuas-sample)

[English](#english) · [中文](#中文)

<img src="assets/shot-map.png" width="860" alt="Shot map and cumulative xG — Barcelona 2-1 Man City, UCL">

*Every shot, with x/y coordinates and xG. This chart is built from one API response.*

</div>

---

## English

### See the data before you sign up

One complete Champions League match as JSON — shots, events, pass network, lineups. No key, no signup:

**→ [opuas.kaimoweb.cloud/sample](https://opuas.kaimoweb.cloud/sample)**

### Quick start

```bash
# 1. Get a free key (7 days, 1,000 requests/day): https://opuas.kaimoweb.cloud/sample
# 2. Call the API
curl https://opuas.kaimoweb.cloud/api/v1/matches/live-feed \
  -H "X-API-Key: YOUR_API_KEY"
```

Returns every current match with live score, status, win probability and xG. Python example: [`examples/quickstart.py`](examples/quickstart.py).

**SDKs & tools**

| Tool | What it does |
|---|---|
| [opuas-python](https://github.com/KEithwy1030/opuas-python) | Zero-dependency Python SDK |
| [opuas-mcp](https://github.com/KEithwy1030/opuas-mcp) | MCP server — query live data from Claude / Cursor |
| [Postman collection](https://www.postman.com/opuasapi/opuas/collection/5fhpjxv/opuas-football-data-api) | 14 ready-to-run requests |
| [Kaggle dataset + notebook](https://www.kaggle.com/datasets/keithwy/epl-3d-shots-xg-and-pass-matrix-opuas-sample) | Free EPL sample: 3D shots, xG, pass matrix |

### Coverage

**10 competitions** — Premier League · La Liga · Serie A · Bundesliga · Ligue 1 · Champions League · Europa League · Conference League · Eliteserien · Superliga *(K League coming soon)*

- Live scores & match status, minute-level updates
- Live win probability (home / draw / away), rolling with the match
- Shot-level xG with pitch coordinates and 3D goal-mouth data
- Full event stream: goals, cards, substitutions
- Pass networks: who passes to whom, weighted
- Pre-match intelligence: lineups, injuries, suspensions
- Model predictions: team & player level, before kickoff

39 endpoints across pre-match, in-play and post-match.

<div align="center">
<img src="assets/pass-network.png" width="760" alt="Man City pass network — 731 passes">
</div>

### Pricing

| Plan | Price | Quota |
|---|---|---|
| Trial | Free, 7 days | 1,000 req/day |
| Starter | $29/mo | 50,000 req/day |
| Pro | $49/mo | 200,000 req/day |
| Scale | $99/mo | 1,000,000 req/day |
| Custom | from $199/mo | Custom leagues / history packs / dedicated limits |
| Enterprise | from $500/mo | Private deployment / SLA / 1-on-1 |

Self-serve upgrade on the website — same key, no re-integration. Custom & enterprise: [opuas.kaimoweb.cloud/enterprise](https://opuas.kaimoweb.cloud/enterprise)

---

## 中文

### 注册之前，先看数据长什么样

一整场欧冠的完整 JSON——逐脚射门、事件流、传球网络、首发阵容。免 Key、免注册：

**→ [opuas.kaimoweb.cloud/sample](https://opuas.kaimoweb.cloud/sample)**

### 快速开始

```bash
# 1. 免费领 Key（7 天，每天 1,000 次）：https://opuas.kaimoweb.cloud/sample
# 2. 调接口
curl https://opuas.kaimoweb.cloud/api/v1/matches/live-feed \
  -H "X-API-Key: YOUR_API_KEY"
```

返回当前全部比赛的比分、状态、胜率与 xG。Python 示例见 [`examples/quickstart.py`](examples/quickstart.py)。

**SDK 与工具**

| 工具 | 用途 |
|---|---|
| [opuas-python](https://github.com/KEithwy1030/opuas-python) | 零依赖 Python SDK |
| [opuas-mcp](https://github.com/KEithwy1030/opuas-mcp) | MCP server——在 Claude / Cursor 里直接查数据 |
| [Postman 集合](https://www.postman.com/opuasapi/opuas/collection/5fhpjxv/opuas-football-data-api) | 14 个开箱即跑的请求 |
| [Kaggle 数据集 + Notebook](https://www.kaggle.com/datasets/keithwy/epl-3d-shots-xg-and-pass-matrix-opuas-sample) | 免费英超样本：3D 射门、xG、传球矩阵 |

### 数据覆盖

**10 大赛事**——英超 · 西甲 · 意甲 · 德甲 · 法甲 · 欧冠 · 欧联 · 欧协联 · 挪超 · 丹超 *（韩K 即将上线）*

- 实时比分与比赛状态，分钟级更新
- 实时胜率（主胜 / 平 / 客胜），随比赛进程滚动
- 射门级 xG，带球场坐标与 3D 球门数据
- 完整事件流：进球、红黄牌、换人
- 传球网络：谁传给谁，带权重
- 赛前情报：首发阵容、伤停、停赛
- 模型预测：球队与球员层面的赛前预测

共 39 个接口，覆盖赛前、赛中、赛后。

### 定价

| 套餐 | 价格 | 额度 |
|---|---|---|
| 试用 Trial | 免费 7 天 | 1,000 次/天 |
| Starter | $29/月 | 50,000 次/天 |
| Pro | $49/月 | 200,000 次/天 |
| Scale | $99/月 | 1,000,000 次/天 |
| 定制 Custom | $199/月起 | 定制联赛 / 历史数据包 / 专属限额 |
| 企业 Enterprise | $500/月起 | 私有化部署 / SLA / 1 对 1 |

自助订阅在官网完成，升级不换 Key。企业与定制：[opuas.kaimoweb.cloud/enterprise](https://opuas.kaimoweb.cloud/enterprise)

---

### Notes / 说明

- This repo is OpuAs' public storefront; the production system lives in a private repo. 本仓库是 OpuAs 的公开门面，核心生产系统为私有仓库。
- Data is collected and processed by our own pipeline; it is not officially licensed data. If you need official licensing documents, contact the rights holder directly. 数据为自研采集与加工的数据服务，不是官方授权数据；需要官方联赛授权文件的采购请直接联系联赛官方。

### Contact / 联系

- Email: [hannah@kaimoweb.cloud](mailto:hannah@kaimoweb.cloud)
- Telegram 交流群: [t.me/oldkclub](https://t.me/oldkclub)
