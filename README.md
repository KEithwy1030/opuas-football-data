<div align="center">

<img src="assets/opuas-logo.png" width="72" alt="OpuAs">

# OpuAs — Real-Time Football Data API

**Live win probability curves · standings & scorers in one API · Chinese entity names & support · 2018–2026 history buyout**

Shot-level xG, pass networks and full event timelines included as standard on every plan.

10 live competitions + K League 1/2 closing-phase data · free account 1,000 req/day forever, no card · free sample, no key needed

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
# 1. Get a free account (1,000 requests/day forever, no card, last 30 days + live; optional 7-day evaluation trial at 5,000/day, last 90 days): https://opuas.kaimoweb.cloud/go/github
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

**10 live competitions** — Premier League · La Liga · Serie A · Bundesliga · Ligue 1 · Champions League · Europa League · Conference League · Eliteserien · Danish Superliga, plus K League 1 & 2 closing-phase data already live (extended schedule coverage: Championship, Brasileirao, MLS, J1, Eredivisie, Primeira Liga)

- **Live win probability curve** (home / draw / away), minute by minute, with full per-match history for backtesting
- **Standings, top scorers and fixtures in the same API** as events and probabilities
- **Chinese entity names** (EN/ZH entity map) and Chinese-language support
- **2018–2026 historical buyout**: own the archive once ($49/season, $249 full, $449 with 12 months of updates)
- Standard on every plan: shot-level xG with coordinates, pass networks (who passes to whom, weighted), full event stream, lineups & injuries
- No odds/betting data — match data only

39 endpoints across pre-match, in-play and post-match.

### K League 1 & 2 event data

The closing segment of both Korean divisions is in: **K League 1 — 28 matches (2026-11-01 to 2026-12-06), K League 2 — 31 matches (2026-11-01 to 2026-12-05)**, with full standings, shot-level xG, event timelines and pass networks. One real example: Daejeon vs Ulsan (2026-12-06) returns 36 shots with xG, 1,692 events and 241 pass-network edges. Honest limits: closing segment only, not a full season; predicted lineups / injuries for K League are not populated yet.

Runnable example (works keyless for the sample payload): [`examples/kleague_xg_pass_network.py`](examples/kleague_xg_pass_network.py) · Free API key (1,000 req/day, no card): [opuas.kaimoweb.cloud/go/github](https://opuas.kaimoweb.cloud/go/github)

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
| Free | $0 forever, no card | 1,000 req/day, every endpoint (last 30 days + live) |
| 7-day evaluation trial | Free, 7 days | 5,000 req/day (last 90 days) |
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
# 1. 免费开户（每天 1,000 次永久免费，免绑卡，近 30 天 + live；可选 7 天评估试用每天 5,000 次，近 90 天）：https://opuas.kaimoweb.cloud/go/github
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

**10 大实时赛事**——英超 · 西甲 · 意甲 · 德甲 · 法甲 · 欧冠 · 欧联 · 欧协联 · 挪超 · 丹超，韩K1/K2 收官数据已上线（拓展赛程覆盖：英冠、巴甲、MLS、J1、荷甲、葡超）

- **实时胜率曲线**（主胜 / 平 / 客胜），分钟级滚动，带全场历史可回测
- **积分榜、射手榜、赛程与事件、胜率同一个 API**
- **中英文实体映射**与中文支持
- **2018–2026 历史数据一次买断**（单赛季 $49、全量 $249、带 12 个月更新 $449）
- 每档标配：射门级 xG 带坐标、传球网络、完整事件流、首发与伤停
- 无赔率/盘口数据，只有比赛本身数据

共 39 个接口，覆盖赛前、赛中、赛后。

### 韩K1/K2 事件数据

韩K两个级别的收官段已上线：**韩K1 共 28 场（2026-11-01 到 12-06）、韩K2 共 31 场（11-01 到 12-05）**，带完整积分榜、逐脚射门 xG、事件流与传球网络。真实例子：大田 vs 蔚山（12-06）单场 36 脚带 xG 射门、1,692 个事件、241 条传球边。局限说清：只有收官段、不是全季；韩K赛前预计首发与伤停还没数据。

可跑示例（免 Key 先看样本结构）：[`examples/kleague_xg_pass_network.py`](examples/kleague_xg_pass_network.py) · 免费 API Key（每天 1,000 次，免绑卡）：[opuas.kaimoweb.cloud/go/github](https://opuas.kaimoweb.cloud/go/github)

你最缺哪个联赛的事件数据？回邮件告诉我们 [hannah@kaimoweb.cloud](mailto:hannah@kaimoweb.cloud)，呼声最高的优先排。

### 看它在真实产品里跑

[**ogk88.space**](https://ogk88.space)——一个正在运营的足球网站，站内的比赛数据、
比分与分析由 OpuAs API 驱动。写代码之前想先看这套数据能做成什么样，从这里看。

### 定价

| 套餐 | 价格 | 额度 |
|---|---|---|
| Free 免费账户 | $0，免绑卡 | 1,000 次/天，全接口（近 30 天 + live） |
| 7 天评估试用 | 免费 7 天 | 5,000 次/天（近 90 天） |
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

## Data guides & comparisons

- [Football Data API overview](https://opuas.kaimoweb.cloud/football-data-api?utm_source=github) — coverage, pricing (Free 1,000/day, no card), endpoints
- [Live Win Probability API](https://opuas.kaimoweb.cloud/live-win-probability-api?utm_source=github) — minute-by-minute home/draw/away curve, backtestable history
- [Free Live Win Probability API](https://opuas.kaimoweb.cloud/free-live-win-probability-api?utm_source=github_opuas-football-data) — free tier: 1,000 requests/day, no credit card, every endpoint; paid from $29/mo, no odds data
- [xG API](https://opuas.kaimoweb.cloud/xg-api?utm_source=github) — every shot with xG, xGOT and coordinates
- [Pass Network API](https://opuas.kaimoweb.cloud/pass-network-api?utm_source=github) — player nodes + weighted pass edges per match
- [Historical football data buyout](https://opuas.kaimoweb.cloud/historical-football-data?utm_source=github) — one-time 2018-2026 archive (SQLite/Parquet), no subscription
- [Football data API for AI agents](https://opuas.kaimoweb.cloud/guides/football-data-api-for-ai-agents?utm_source=github) — MCP + REST setup
- [Honest comparisons](https://opuas.kaimoweb.cloud/compare/?utm_source=github) — including where other APIs are broader or cheaper
- [Win Probability History](https://opuas.kaimoweb.cloud/win-probability-history?utm_source=seo_kw_win_probability_history_github) — historical win-probability curves for backtesting
- [Football API: Standings + xG](https://opuas.kaimoweb.cloud/football-api-standings-xg?utm_source=seo_kw_football_api_standings_xg_github) — league tables with expected-goals context
- [Plot a Pass Network in Python](https://opuas.kaimoweb.cloud/guides/plot-pass-network-python?utm_source=seo_kw_plot_pass_network_python_github) — step-by-step guide using pass-network data
- [Shot-Level xG Data API](https://opuas.kaimoweb.cloud/guides/shot-level-xg-data-api?utm_source=seo_kw_shot_level_xg_data_api_github) — per-shot xG data guide
- [Telegram Football Bot with Win Probability](https://opuas.kaimoweb.cloud/guides/telegram-football-bot-win-probability?utm_source=seo_kw_telegram_football_bot_win_probability_github) — build a bot that posts live win probability
- [实时胜率 API（中文）](https://opuas.kaimoweb.cloud/zh/live-win-probability-api?utm_source=seo_kw_zh_live_win_probability_api_github) — 逐分钟主胜 / 平 / 客胜曲线
- [K联赛数据 API（中文）](https://opuas.kaimoweb.cloud/zh/k-league-data-api?utm_source=seo_kw_zh_k_league_data_api_github) — K League 数据接入说明
- [免费足球数据 API（中文）](https://opuas.kaimoweb.cloud/zh/free-football-data-api?utm_source=seo_kw_zh_free_football_data_api_github) — 免费额度与接入说明
- [xG 数据 API（中文）](https://opuas.kaimoweb.cloud/zh/xg-data-api?utm_source=seo_kw_zh_xg_data_api_github) — 射门级 xG 与坐标数据

## Marketplaces & directories

- [OpuAs on RapidAPI](https://rapidapi.com/keithwyong/api/opuas) — subscribe via RapidAPI; free tier 1,000 requests/day, no card.
- [Live Win Probability API on RapidAPI](https://rapidapi.com/keithwyong/api/live-win-probability-api) — single-purpose live home/draw/away win probability endpoint.
- [OpuAs MCP Server on TensorBlock](https://tensorblock.co/mcp/servers/github-keithwy1030-opuas-mcp-83877f31) — MCP server profile (stdio, optional API key) for Claude Desktop, Cursor and other MCP clients.
