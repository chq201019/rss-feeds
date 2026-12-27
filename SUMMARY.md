# RSSHub static feeds status

- Generated at: `2026-12-27T16:08:36Z`
- Workflow run: https://github.com/chq201019/rss-feeds/actions/runs/52134756334
- Routes: **54** total, **53** ok, **1** failed, **1** frozen, **1** stale-by-age (threshold default 30 days; see freshness.json)
- A failed route keeps the last good XML file; that file is **frozen**, never counted as a normal success.

## ⚠️ Alerts (frozen / stale)

- **FROZEN (fetch failed, retained previous file):** `10jqka-realtimenews`
- **STALE (latest entry older than threshold):** `meta-ai-blog`

| Type | Slug | File | Latest entry | Age (days) | Limit | Detail |
|---|---|---|---|---|---|---|
| FROZEN | `10jqka-realtimenews` | `feeds/10jqka-realtimenews.xml` | 2026-12-27T14:44:01Z | 0.1 | 30 | fetch failed: HTTP 503; frozen: fetch failed (HTTP 503), previous file retained |
| STALE | `meta-ai-blog` | `feeds/meta-ai-blog.xml` | 2026-07-27T00:00:00Z | 153.7 | 30 | latest entry is 153.7 days old (> 30 days) |

## All routes

| Slug | File | OK | HTTP | Items | Latest entry | Age (d) | Frozen | Stale | Duration | Last success | Error |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `10jqka-realtimenews` | `feeds/10jqka-realtimenews.xml` | NO | 503 | 20 | 2026-12-27T14:44:01Z | 0.1 | YES | YES | 1.2s | 2026-12-27T15:19:00Z | HTTP 503 |
| `21caijing-channel-redian` | `feeds/21caijing-channel-redian.xml` | yes | 200 | 20 | 2026-12-27T15:35:18Z | 0.0 | no | no | 33.7s | 2026-12-27T16:08:36Z | - |
| `36kr-hot-list` | `feeds/36kr-hot-list.xml` | yes | 200 | 8 | 2026-12-27T08:40:46Z | 0.3 | no | no | 17.8s | 2026-12-27T16:08:36Z | - |
| `36kr-newsflashes` | `feeds/36kr-newsflashes.xml` | yes | 200 | 20 | 2026-12-27T10:17:20Z | 0.2 | no | no | 4.8s | 2026-12-27T16:08:36Z | - |
| `anthropic-news` | `feeds/anthropic-news.xml` | yes | 200 | 10 | 2026-12-21T00:00:00Z | 6.7 | no | no | 1.3s | 2026-12-27T16:08:36Z | - |
| `barronschina` | `feeds/barronschina.xml` | yes | 200 | 20 | 2026-12-27T14:34:07Z | 0.1 | no | no | 1.1s | 2026-12-27T16:08:36Z | - |
| `caixin-database` | `feeds/caixin-database.xml` | yes | 200 | 25 | 2026-12-26T01:57:19Z | 1.6 | no | no | 5.8s | 2026-12-27T16:08:36Z | - |
| `caixin-latest` | `feeds/caixin-latest.xml` | yes | 200 | 20 | 2026-12-27T12:24:45Z | 0.2 | no | no | 12.8s | 2026-12-27T16:08:36Z | - |
| `caixin-weekly` | `feeds/caixin-weekly.xml` | yes | 200 | 10 | 2026-12-28T00:00:00Z | -0.3 | no | no | 9.3s | 2026-12-27T16:08:36Z | - |
| `caixinglobal-latest` | `feeds/caixinglobal-latest.xml` | yes | 200 | 20 | 2026-12-26T01:30:00Z | 1.6 | no | no | 5.6s | 2026-12-27T16:08:36Z | - |
| `chinaventure-news` | `feeds/chinaventure-news.xml` | yes | 200 | 20 | 2026-12-27T07:24:05Z | 0.4 | no | no | 11.9s | 2026-12-27T16:08:36Z | - |
| `cls-depth-1000` | `feeds/cls-depth-1000.xml` | yes | 200 | 36 | 2026-12-27T14:29:39Z | 0.1 | no | no | 12.2s | 2026-12-27T16:08:36Z | - |
| `cls-hot` | `feeds/cls-hot.xml` | yes | 200 | 13 | 2026-12-27T13:22:59Z | 0.1 | no | no | 8.4s | 2026-12-27T16:08:36Z | - |
| `cls-telegraph` | `feeds/cls-telegraph.xml` | yes | 200 | 20 | 2026-12-27T15:56:44Z | 0.0 | no | no | 1.7s | 2026-12-27T16:08:36Z | - |
| `cyzone` | `feeds/cyzone.xml` | yes | 200 | 5 | 2026-12-27T11:36:26Z | 0.2 | no | no | 11.7s | 2026-12-27T16:08:36Z | - |
| `eastmoney-report-strategyreport` | `feeds/eastmoney-report-strategyreport.xml` | yes | 200 | 50 | 2026-12-26T16:00:00Z | 1.0 | no | no | 48.6s | 2026-12-27T16:08:36Z | - |
| `eeo-kuaixun` | `feeds/eeo-kuaixun.xml` | yes | 200 | 50 | 2026-12-23T08:17:12Z | 4.3 | no | no | 25.1s | 2026-12-27T16:08:36Z | - |
| `fortunechina` | `feeds/fortunechina.xml` | yes | 200 | 15 | 2026-12-27T00:00:00Z | 0.7 | no | no | 6.9s | 2026-12-27T16:08:36Z | - |
| `geekpark` | `feeds/geekpark.xml` | yes | 200 | 20 | 2026-12-27T13:25:44Z | 0.1 | no | no | 18.4s | 2026-12-27T16:08:36Z | - |
| `gelonghui-home` | `feeds/gelonghui-home.xml` | yes | 200 | 12 | 2026-12-27T13:37:16Z | 0.1 | no | no | 3.2s | 2026-12-27T16:08:36Z | - |
| `gelonghui-hot-article` | `feeds/gelonghui-hot-article.xml` | yes | 200 | 10 | 2026-12-26T18:02:00Z | 0.9 | no | no | 4.8s | 2026-12-27T16:08:36Z | - |
| `gelonghui-live` | `feeds/gelonghui-live.xml` | yes | 200 | 15 | 2026-12-27T15:58:19Z | 0.0 | no | no | 1.6s | 2026-12-27T16:08:36Z | - |
| `guokr-scientific` | `feeds/guokr-scientific.xml` | yes | 200 | 10 | 2026-12-27T08:15:03Z | 0.3 | no | no | 3.1s | 2026-12-27T16:08:36Z | - |
| `huxiu-article` | `feeds/huxiu-article.xml` | yes | 200 | 20 | 2026-12-27T15:05:02Z | 0.0 | no | no | 6.4s | 2026-12-27T16:08:36Z | - |
| `huxiu-moment` | `feeds/huxiu-moment.xml` | yes | 200 | 20 | 2026-12-27T15:52:19Z | 0.0 | no | no | 3.3s | 2026-12-27T16:08:36Z | - |
| `jiemian-lists-65` | `feeds/jiemian-lists-65.xml` | yes | 200 | 9 | 2026-12-27T05:55:40Z | 0.4 | no | no | 8.9s | 2026-12-27T16:08:36Z | - |
| `jin10` | `feeds/jin10.xml` | yes | 200 | 21 | 2026-12-27T16:04:07Z | 0.0 | no | no | 2.2s | 2026-12-27T16:08:36Z | - |
| `jin10-category-36` | `feeds/jin10-category-36.xml` | yes | 200 | 80 | 2026-12-27T14:31:13Z | 0.1 | no | no | 2.4s | 2026-12-27T16:08:36Z | - |
| `jisilu-explore` | `feeds/jisilu-explore.xml` | yes | 200 | 29 | 2026-12-27T14:01:00Z | 0.1 | no | no | 8.8s | 2026-12-27T16:08:36Z | - |
| `juejin-trending-ai-monthly` | `feeds/juejin-trending-ai-monthly.xml` | yes | 200 | 20 | 2026-12-22T17:41:14Z | 4.9 | no | no | 16.0s | 2026-12-27T16:08:36Z | - |
| `meta-ai-blog` | `feeds/meta-ai-blog.xml` | yes | 200 | 12 | 2026-07-27T00:00:00Z | 153.7 | no | YES | 5.0s | 2026-12-27T16:08:36Z | - |
| `mydrivers` | `feeds/mydrivers.xml` | yes | 200 | 20 | 2026-12-27T15:59:00Z | 0.0 | no | no | 12.1s | 2026-12-27T16:08:36Z | - |
| `nbd` | `feeds/nbd.xml` | yes | 200 | 50 | 2026-12-27T15:00:37Z | 0.0 | no | no | 40.9s | 2026-12-27T16:08:36Z | - |
| `nbd-332` | `feeds/nbd-332.xml` | yes | 200 | 20 | 2026-12-27T16:06:27Z | 0.0 | no | no | 15.5s | 2026-12-27T16:08:36Z | - |
| `paulgraham-articles` | `feeds/paulgraham-articles.xml` | yes | 200 | 30 | - | - | no | no | 16.6s | 2026-12-27T16:08:36Z | - |
| `pingwest-status` | `feeds/pingwest-status.xml` | yes | 200 | 31 | 2026-12-26T02:27:24Z | 1.6 | no | no | 2.1s | 2026-12-27T16:08:36Z | - |
| `sina-finance-china` | `feeds/sina-finance-china.xml` | yes | 200 | 50 | 2026-12-27T16:06:56Z | 0.0 | no | no | 33.5s | 2026-12-27T16:08:36Z | - |
| `sina-finance-rollnews` | `feeds/sina-finance-rollnews.xml` | yes | 200 | 50 | 2026-12-27T15:54:12Z | 0.0 | no | no | 32.1s | 2026-12-27T16:08:36Z | - |
| `sina-finance-stock-usstock` | `feeds/sina-finance-stock-usstock.xml` | yes | 200 | 20 | 2026-12-27T15:25:53Z | 0.0 | no | no | 17.8s | 2026-12-27T16:08:36Z | - |
| `stcn-article-list-kx` | `feeds/stcn-article-list-kx.xml` | yes | 200 | 30 | 2026-12-27T15:08:00Z | 0.0 | no | no | 16.4s | 2026-12-27T16:08:36Z | - |
| `stcn-article-list-yw` | `feeds/stcn-article-list-yw.xml` | yes | 200 | 10 | 2026-12-27T09:07:00Z | 0.3 | no | no | 3.9s | 2026-12-27T16:08:36Z | - |
| `thepaper-featured` | `feeds/thepaper-featured.xml` | yes | 200 | 21 | 2026-12-27T15:45:10Z | 0.0 | no | no | 6.7s | 2026-12-27T16:08:36Z | - |
| `tmtpost-nictation` | `feeds/tmtpost-nictation.xml` | yes | 200 | 40 | 2026-12-27T14:34:07Z | 0.1 | no | no | 1.5s | 2026-12-27T16:08:36Z | - |
| `wallstreetcn-hot` | `feeds/wallstreetcn-hot.xml` | yes | 200 | 10 | 2026-12-27T10:31:04Z | 0.2 | no | no | 5.2s | 2026-12-27T16:08:36Z | - |
| `wallstreetcn-live` | `feeds/wallstreetcn-live.xml` | yes | 200 | 100 | 2026-12-27T14:51:30Z | 0.1 | no | no | 0.5s | 2026-12-27T16:08:36Z | - |
| `wallstreetcn-news` | `feeds/wallstreetcn-news.xml` | yes | 200 | 30 | 2026-12-27T11:40:34Z | 0.2 | no | no | 13.9s | 2026-12-27T16:08:36Z | - |
| `xueqiu-hots` | `feeds/xueqiu-hots.xml` | yes | 200 | 9 | 2026-12-27T09:41:30Z | 0.3 | no | no | 6.0s | 2026-12-27T16:08:36Z | - |
| `xueqiu-today` | `feeds/xueqiu-today.xml` | yes | 200 | 16 | 2026-12-27T14:53:38Z | 0.1 | no | no | 6.8s | 2026-12-27T16:08:36Z | - |
| `yahoo-finance-latest-news` | `feeds/yahoo-finance-latest-news.xml` | yes | 200 | 20 | 2026-12-27T16:00:00Z | 0.0 | no | no | 10.1s | 2026-12-27T16:08:36Z | - |
| `yicai-brief` | `feeds/yicai-brief.xml` | yes | 200 | 50 | 2026-12-27T15:56:47Z | 0.0 | no | no | 3.0s | 2026-12-27T16:08:36Z | - |
| `yicai-latest` | `feeds/yicai-latest.xml` | yes | 200 | 30 | 2026-12-27T15:56:50Z | 0.0 | no | no | 11.1s | 2026-12-27T16:08:36Z | - |
| `yicai-news` | `feeds/yicai-news.xml` | yes | 200 | 30 | 2026-12-27T13:09:50Z | 0.1 | no | no | 13.8s | 2026-12-27T16:08:36Z | - |
| `zaobao-realtime-zfinance` | `feeds/zaobao-realtime-zfinance.xml` | yes | 200 | 27 | 2026-12-27T13:30:46Z | 0.1 | no | no | 8.1s | 2026-12-27T16:08:36Z | - |
| `zhitongcaijing` | `feeds/zhitongcaijing.xml` | yes | 200 | 20 | 2026-12-27T14:04:48Z | 0.1 | no | no | 16.7s | 2026-12-27T16:08:36Z | - |
