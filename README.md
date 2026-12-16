<div align="center">

<img src="assets/opuas-logo.png" width="72" alt="OpuAs">

# OpuAs — Real-Time Football Data API

**Live scores · win probability · shot-level xG with coordinates · pass networks · lineups & injuries**

18 competitions · 39 endpoints · updates every minute · free sample, no key needed

[![Website](https://img.shields.io/badge/website-opuas.kaimoweb.cloud-00c389?style=flat-square)](https://opuas.kaimoweb.cloud?utm_source=github)
[![Free Sample](https://img.shields.io/badge/free_sample-no_key_needed-d9b96c?style=flat-square)](https://opuas.kaimoweb.cloud/sample?utm_source=github)
[![RapidAPI](https://img.shields.io/badge/RapidAPI-try_it_now-0055da?style=flat-square)](https://rapidapi.com/keithwyong/api/opuas)
[![Kaggle](https://img.shields.io/badge/Kaggle-free_dataset-20beff?style=flat-square)](https://www.kaggle.com/datasets/keithwy/epl-3d-shots-xg-and-pass-matrix-opuas-sample)
[![Stars](https://img.shields.io/github/stars/KEithwy1030/opuas-football-data?style=flat-square&color=d9b96c)](https://github.com/KEithwy1030/opuas-football-data/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/KEithwy1030/opuas-football-data?style=flat-square&color=00c389)](https://github.com/KEithwy1030/opuas-football-data/commits/main)

[English](#english) · [中文](#中文)

<img src="assets/shot-map.png" width="860" alt="Shot map and cumulative xG — Barcelona 2-1 Man City, UCL">

*Every shot, with x/y coordinates and xG. This chart is built from one API response.*

</div>

---

## English

### See the data before you sign up

One complete Champions League match as JSON — shots, events, pass network, lineups. No key, no signup:

**→ [opuas.kaimoweb.cloud/sample](https://opuas.kaimoweb.cloud/sample?utm_source=github)**

### Quick start

```bash
# 1. Get a free key (7 days, 1,000 requests/day): https://opuas.kaimoweb.cloud/sample?utm_source=github
# 2. Call the API
curl https://opuas.kaimoweb.cloud/api/v1/matches/live-feed \
  -H "X-API-Key: YOUR_API_KEY"
```

Returns every current match with live score, status, win probability and xG. Python example: [`examples/quickstart.py`](examples/quickstart.py).

<details>
<summary><b>What one match looks like (real response, trimmed)</b></summary>

```json
{
  "league": "UEFA Europa League",
  "teams": { "home": { "name": "Bayer 04 Leverkusen", "score": 4 },
             "away": { "name": "Beşiktaş", "score": 0 } },
  "score": { "home": 4, "away": 0 },
  "expected_goals": { "home": 3.899, "away": 0.867, "home_shots": 26, "away_shots": 16 },
  "win_probability": { "home": 0.6528, "draw": 0.1782, "away": 0.1691 }
}
```

The full match object also carries shot-level xG with coordinates, the event timeline, pass network and lineups — see the [free sample](https://opuas.kaimoweb.cloud/sample?utm_source=github).

</details>

**SDKs & tools**

| Tool | What it does |
|---|---|
| [opuas-python](https://github.com/KEithwy1030/opuas-python) | Zero-dependency Python SDK |
| [opuas-mcp](https://github.com/KEithwy1030/opuas-mcp) | MCP server — query live data from Claude / Cursor |
| [Postman collection](https://www.postman.com/opuasapi/opuas/collection/5fhpjxv/opuas-football-data-api) | 14 ready-to-run requests |
| [Kaggle dataset + notebook](https://www.kaggle.com/datasets/keithwy/epl-3d-shots-xg-and-pass-matrix-opuas-sample) | Free EPL sample: 3D shots, xG, pass matrix |

### Coverage

**18 competitions** — Premier League · La Liga · Serie A · Bundesliga · Ligue 1 · Champions League · Europa League · Conference League (full/live), plus K League 1 & 2, Eliteserien, Danish Superliga, J1 League, MLS, Brasileirao and more (extended)

- Live scores & match status, minute-level updates
- Live win probability (home / draw / away), rolling with the match
- Shot-level xG with pitch coordinates and 3D goal-mouth data
- Full event stream: goals, cards, substitutions
- Pass networks: who passes to whom, weighted
- Pre-match intelligence: lineups, injuries, suspensions
- Model predictions: team & player level, before kickoff

39 endpoints across pre-match, in-play and post-match.

### K League 1 & 2 event data

The closing segment of both Korean divisions is in: **K League 1 — 28 matches (2026-11-01 to 2026-12-06), K League 2 — 31 matches (2026-11-01 to 2026-12-05)**, with full standings, shot-level xG, event timelines and pass networks. One real example: Daejeon vs Ulsan (2026-12-06) returns 36 shots with xG, 1,692 events and 241 pass-network edges. Honest limits: closing segment only, not a full season; predicted lineups / injuries for K League are not populated yet.

Runnable example (works keyless for the sample payload): [`examples/kleague_xg_pass_network.py`](examples/kleague_xg_pass_network.py) · Free trial key: [opuas.kaimoweb.cloud/go/github](https://opuas.kaimoweb.cloud/go/github)

Which league's event data do you keep failing to find? Tell us — [hannah@kaimoweb.cloud](mailto:hannah@kaimoweb.cloud) — the most-requested league gets prioritised.

<div align="center">
<img src="assets/pass-network.png" width="760" alt="Man City pass network — 731 passes">

*Pass network from the free Kaggle sample — node position = average location, edge width = pass count.*

</div>

### See it running in production

[**ogk88.space**](https://ogk88.space) — a live football site whose match data,
scores and analysis are powered by the OpuAs API. If you want to see what building
on this data looks like before writing code, start there.

### Pricing

| Plan | Price | Quota |
|---|---|---|
| Trial | Free, 7 days | 1,000 req/day |
| Starter | $29/mo | 50,000 req/day |
| Pro | $49/mo | 200,000 req/day |
| Scale | $99/mo | 1,000,000 req/day |

Self-serve upgrade on the website — same key, no re-integration. Custom leagues, history packs, private deployment: [enterprise page](https://opuas.kaimoweb.cloud/enterprise?utm_source=github) (from $199/mo).

---

## 中文

### 注册之前，先看数据长什么样

一整场欧冠的完整 JSON——逐脚射门、事件流、传球网络、首发阵容。免 Key、免注册：

**→ [opuas.kaimoweb.cloud/sample](https://opuas.kaimoweb.cloud/sample?utm_source=github)**

### 快速开始

```bash
# 1. 免费领 Key（7 天，每天 1,000 次）：https://opuas.kaimoweb.cloud/sample?utm_source=github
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

**18 大赛事**——英超 · 西甲 · 意甲 · 德甲 · 法甲 · 欧冠 · 欧联 · 欧协联（全量/实时），以及韩K1/K2、挪超、丹超、J1、MLS、巴甲等拓展赛事

- 实时比分与比赛状态，分钟级更新
- 实时胜率（主胜 / 平 / 客胜），随比赛进程滚动
- 射门级 xG，带球场坐标与 3D 球门数据
- 完整事件流：进球、红黄牌、换人
- 传球网络：谁传给谁，带权重
- 赛前情报：首发阵容、伤停、停赛
- 模型预测：球队与球员层面的赛前预测

共 39 个接口，覆盖赛前、赛中、赛后。

### 韩K1/K2 事件数据

韩K两个级别的收官段已上线：**韩K1 共 28 场（2026-11-01 到 12-06）、韩K2 共 31 场（11-01 到 12-05）**，带完整积分榜、逐脚射门 xG、事件流与传球网络。真实例子：大田 vs 蔚山（12-06）单场 36 脚带 xG 射门、1,692 个事件、241 条传球边。局限说清：只有收官段、不是全季；韩K赛前预计首发与伤停还没数据。

可跑示例（免 Key 先看样本结构）：[`examples/kleague_xg_pass_network.py`](examples/kleague_xg_pass_network.py) · 免费试用 Key：[opuas.kaimoweb.cloud/go/github](https://opuas.kaimoweb.cloud/go/github)

你最缺哪个联赛的事件数据？回邮件告诉我们 [hannah@kaimoweb.cloud](mailto:hannah@kaimoweb.cloud)，呼声最高的优先排。

### 看它在真实产品里跑

[**ogk88.space**](https://ogk88.space)——一个正在运营的足球网站，站内的比赛数据、
比分与分析由 OpuAs API 驱动。写代码之前想先看这套数据能做成什么样，从这里看。

### 定价

| 套餐 | 价格 | 额度 |
|---|---|---|
| 试用 Trial | 免费 7 天 | 1,000 次/天 |
| Starter | $29/月 | 50,000 次/天 |
| Pro | $49/月 | 200,000 次/天 |
| Scale | $99/月 | 1,000,000 次/天 |

自助订阅在官网完成，升级不换 Key。定制联赛、历史数据包、私有化部署见[企业页](https://opuas.kaimoweb.cloud/enterprise?utm_source=github)（$199/月起）。

---

### Notes / 说明

- This repo is OpuAs' public storefront; the production system lives in a private repo. 本仓库是 OpuAs 的公开门面，核心生产系统为私有仓库。
- Data is collected and processed by our own pipeline; it is not officially licensed data. If you need official licensing documents, contact the rights holder directly. 数据为自研采集与加工的数据服务，不是官方授权数据；需要官方联赛授权文件的采购请直接联系联赛官方。

### Contact / 联系

- Email: [hannah@kaimoweb.cloud](mailto:hannah@kaimoweb.cloud)
- Telegram 交流群: [t.me/oldkclub](https://t.me/oldkclub)
