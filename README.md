# OpuAs — 实时足球数据 API

**AI 足球赛事分析数据接口 · Real-Time Football Data API for Developers & Analysts**

实时比分、胜率、xG、比赛事件、赛前情报——一个接口拿全，为 AI 模型、预测工具和足球产品准备。
Live scores, win probability, xG, match events and pre-match intelligence through one API.

🌐 官网 Website: https://opuas.kaimoweb.cloud
💬 交流群 Community: https://t.me/oldkclub
📧 商务联系: hannah@kaimoweb.cloud

## 快速开始 Quick Start

1. 在官网免费申请试用 Key（7 天，1,000 次/天）：https://opuas.kaimoweb.cloud/#contact
2. 调接口：

```bash
curl https://opuas.kaimoweb.cloud/api/v1/matches/live-feed \
  -H "X-API-Key: YOUR_API_KEY"
```

返回当前全部比赛的比分、状态、胜率与 xG。Python 示例见 [examples/quickstart.py](./examples/quickstart.py)。

- **Python SDK**：[opuas-python](https://github.com/KEithwy1030/opuas-python)（零依赖）
- **MCP Server**：[opuas-mcp](https://github.com/KEithwy1030/opuas-mcp)（给 Claude / Cursor 等 AI 客户端直接查数据）

完整文档见官网，或在 RapidAPI 上直接试：https://rapidapi.com/keithwyong/api/opuas

## 数据覆盖 Coverage

**10 大赛事**：英超、西甲、意甲、德甲、法甲、欧冠、欧联、欧协联、挪超、丹超（韩K 即将上线）

- 实时比分与比赛状态，分钟级更新
- 实时胜率（主胜 / 平 / 客胜），随比赛进程滚动
- xG：射门级数据与球队汇总
- 比赛事件流：进球、红黄牌、换人等
- 赛前情报：伤停与停赛动态
- 模型预测：球队与球员层面的赛前预测

共 39 个接口，覆盖赛前、赛中、赛后。

## 定价 Pricing

| 套餐 | 价格 | 额度 |
|---|---|---|
| 试用 Trial | 免费 7 天 | 1,000 次/天 |
| Starter | $29/月 | 50,000 次/天 |
| Pro | $49/月 | 200,000 次/天 |
| Scale | $99/月 | 1,000,000 次/天 |
| 定制 Custom | $199/月起 | 定制联赛 / 历史数据包 / 专属限额 |
| 企业 Enterprise | $500/月起 | 私有化部署 / SLA / 1 对 1 对接 |

自助订阅在官网完成，升级不换 Key。企业与定制：https://opuas.kaimoweb.cloud/enterprise

## 说明 Notes

- 本仓库是 OpuAs 的公开门面与数据同步组件；核心生产系统为私有仓库。
- 数据为自研采集与加工的数据服务，不是官方授权数据；需要官方联赛授权文件的采购请直接联系联赛官方。

## 联系 Contact

- 邮箱：hannah@kaimoweb.cloud
- Telegram 交流群：https://t.me/oldkclub
