# RSSHub static feeds status

- Generated at: `2026-12-27T23:43:22Z`
- Workflow run: https://github.com/chq201019/rss-feeds/actions/runs/52189503854
- Routes: **54** total, **53** ok, **1** failed, **1** frozen, **1** stale-by-age (threshold default 30 days; see freshness.json)
- A failed route keeps the last good XML file; that file is **frozen**, never counted as a normal success.

## ⚠️ Alerts (frozen / stale)

- **FROZEN (fetch failed, retained previous file):** `sina-finance-rollnews`
- **STALE (latest entry older than threshold):** `meta-ai-blog`

| Type | Slug | File | Latest entry | Age (days) | Limit | Detail |
|---|---|---|---|---|---|---|
| FROZEN | `sina-finance-rollnews` | `feeds/sina-finance-rollnews.xml` | 2026-12-27T19:53:36Z | 0.2 | 30 | fetch failed: HTTP 503; frozen: fetch failed (HTTP 503), previous file retained |
| STALE | `meta-ai-blog` | `feeds/meta-ai-blog.xml` | 2026-07-27T00:00:00Z | 154.0 | 30 | latest entry is 154.0 days old (> 30 days) |

## All routes

| Slug | File | OK | HTTP | Items | Latest entry | Age (d) | Frozen | Stale | Duration | Last success | Error |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `10jqka-realtimenews` | `feeds/10jqka-realtimenews.xml` | yes | 200 | 20 | 2026-12-27T23:40:24Z | 0.0 | no | no | 2.5s | 2026-12-27T23:43:22Z | - |
| `21caijing-channel-redian` | `feeds/21caijing-channel-redian.xml` | yes | 200 | 20 | 2026-12-27T23:40:36Z | 0.0 | no | no | 18.9s | 2026-12-27T23:43:22Z | - |
| `36kr-hot-list` | `feeds/36kr-hot-list.xml` | yes | 200 | 8 | 2026-12-27T08:40:46Z | 0.6 | no | no | 7.9s | 2026-12-27T23:43:22Z | - |
| `36kr-newsflashes` | `feeds/36kr-newsflashes.xml` | yes | 200 | 20 | 2026-12-27T23:39:09Z | 0.0 | no | no | 4.7s | 2026-12-27T23:43:22Z | - |
| `anthropic-news` | `feeds/anthropic-news.xml` | yes | 200 | 10 | 2026-12-21T00:00:00Z | 7.0 | no | no | 1.3s | 2026-12-27T23:43:22Z | - |
| `barronschina` | `feeds/barronschina.xml` | yes | 200 | 20 | 2026-12-27T23:39:49Z | 0.0 | no | no | 1.1s | 2026-12-27T23:43:22Z | - |
| `caixin-database` | `feeds/caixin-database.xml` | yes | 200 | 25 | 2026-12-26T01:57:19Z | 1.9 | no | no | 11.3s | 2026-12-27T23:43:22Z | - |
| `caixin-latest` | `feeds/caixin-latest.xml` | yes | 200 | 20 | 2026-12-27T23:11:10Z | 0.0 | no | no | 13.1s | 2026-12-27T23:43:22Z | - |
| `caixin-weekly` | `feeds/caixin-weekly.xml` | yes | 200 | 10 | 2026-12-28T00:00:00Z | -0.0 | no | no | 6.0s | 2026-12-27T23:43:22Z | - |
| `caixinglobal-latest` | `feeds/caixinglobal-latest.xml` | yes | 200 | 20 | 2026-12-26T01:30:00Z | 1.9 | no | no | 8.7s | 2026-12-27T23:43:22Z | - |
| `chinaventure-news` | `feeds/chinaventure-news.xml` | yes | 200 | 20 | 2026-12-27T07:24:05Z | 0.7 | no | no | 12.6s | 2026-12-27T23:43:22Z | - |
| `cls-depth-1000` | `feeds/cls-depth-1000.xml` | yes | 200 | 39 | 2026-12-27T23:30:24Z | 0.0 | no | no | 14.1s | 2026-12-27T23:43:22Z | - |
| `cls-hot` | `feeds/cls-hot.xml` | yes | 200 | 13 | 2026-12-27T13:22:59Z | 0.4 | no | no | 9.8s | 2026-12-27T23:43:22Z | - |
| `cls-telegraph` | `feeds/cls-telegraph.xml` | yes | 200 | 20 | 2026-12-27T23:40:38Z | 0.0 | no | no | 1.7s | 2026-12-27T23:43:22Z | - |
| `cyzone` | `feeds/cyzone.xml` | yes | 200 | 5 | 2026-12-27T11:36:26Z | 0.5 | no | no | 14.0s | 2026-12-27T23:43:22Z | - |
| `eastmoney-report-strategyreport` | `feeds/eastmoney-report-strategyreport.xml` | yes | 200 | 50 | 2026-12-27T16:00:00Z | 0.3 | no | no | 27.1s | 2026-12-27T23:43:22Z | - |
| `eeo-kuaixun` | `feeds/eeo-kuaixun.xml` | yes | 200 | 50 | 2026-12-23T08:17:12Z | 4.6 | no | no | 24.1s | 2026-12-27T23:43:22Z | - |
| `fortunechina` | `feeds/fortunechina.xml` | yes | 200 | 15 | 2026-12-28T00:00:00Z | -0.0 | no | no | 11.1s | 2026-12-27T23:43:22Z | - |
| `geekpark` | `feeds/geekpark.xml` | yes | 200 | 20 | 2026-12-27T13:25:44Z | 0.4 | no | no | 8.9s | 2026-12-27T23:43:22Z | - |
| `gelonghui-home` | `feeds/gelonghui-home.xml` | yes | 200 | 12 | 2026-12-27T23:18:50Z | 0.0 | no | no | 2.8s | 2026-12-27T23:43:22Z | - |
| `gelonghui-hot-article` | `feeds/gelonghui-hot-article.xml` | yes | 200 | 10 | 2026-12-26T18:02:00Z | 1.2 | no | no | 6.1s | 2026-12-27T23:43:22Z | - |
| `gelonghui-live` | `feeds/gelonghui-live.xml` | yes | 200 | 15 | 2026-12-27T23:41:19Z | 0.0 | no | no | 0.8s | 2026-12-27T23:43:22Z | - |
| `guokr-scientific` | `feeds/guokr-scientific.xml` | yes | 200 | 10 | 2026-12-27T08:15:03Z | 0.6 | no | no | 4.8s | 2026-12-27T23:43:22Z | - |
| `huxiu-article` | `feeds/huxiu-article.xml` | yes | 200 | 20 | 2026-12-27T23:39:22Z | 0.0 | no | no | 5.5s | 2026-12-27T23:43:22Z | - |
| `huxiu-moment` | `feeds/huxiu-moment.xml` | yes | 200 | 20 | 2026-12-27T23:40:21Z | 0.0 | no | no | 1.8s | 2026-12-27T23:43:22Z | - |
| `jiemian-lists-65` | `feeds/jiemian-lists-65.xml` | yes | 200 | 9 | 2026-12-27T05:55:40Z | 0.7 | no | no | 10.0s | 2026-12-27T23:43:22Z | - |
| `jin10` | `feeds/jin10.xml` | yes | 200 | 21 | 2026-12-27T23:40:06Z | 0.0 | no | no | 1.4s | 2026-12-27T23:43:22Z | - |
| `jin10-category-36` | `feeds/jin10-category-36.xml` | yes | 200 | 82 | 2026-12-27T23:39:48Z | 0.0 | no | no | 1.9s | 2026-12-27T23:43:22Z | - |
| `jisilu-explore` | `feeds/jisilu-explore.xml` | yes | 200 | 30 | 2026-12-27T14:01:00Z | 0.4 | no | no | 9.5s | 2026-12-27T23:43:22Z | - |
| `juejin-trending-ai-monthly` | `feeds/juejin-trending-ai-monthly.xml` | yes | 200 | 20 | 2026-12-22T17:41:14Z | 5.3 | no | no | 16.3s | 2026-12-27T23:43:22Z | - |
| `meta-ai-blog` | `feeds/meta-ai-blog.xml` | yes | 200 | 12 | 2026-07-27T00:00:00Z | 154.0 | no | YES | 2.4s | 2026-12-27T23:43:22Z | - |
| `mydrivers` | `feeds/mydrivers.xml` | yes | 200 | 20 | 2026-12-27T23:39:00Z | 0.0 | no | no | 15.9s | 2026-12-27T23:43:22Z | - |
| `nbd` | `feeds/nbd.xml` | yes | 200 | 50 | 2026-12-27T23:12:38Z | 0.0 | no | no | 36.1s | 2026-12-27T23:43:22Z | - |
| `nbd-332` | `feeds/nbd-332.xml` | yes | 200 | 20 | 2026-12-27T23:35:29Z | 0.0 | no | no | 16.1s | 2026-12-27T23:43:22Z | - |
| `paulgraham-articles` | `feeds/paulgraham-articles.xml` | yes | 200 | 30 | - | - | no | no | 15.5s | 2026-12-27T23:43:22Z | - |
| `pingwest-status` | `feeds/pingwest-status.xml` | yes | 200 | 31 | 2026-12-26T02:27:24Z | 1.9 | no | no | 2.0s | 2026-12-27T23:43:22Z | - |
| `sina-finance-china` | `feeds/sina-finance-china.xml` | yes | 200 | 50 | 2026-12-27T23:16:13Z | 0.0 | no | no | 26.9s | 2026-12-27T23:43:22Z | - |
| `sina-finance-rollnews` | `feeds/sina-finance-rollnews.xml` | NO | 503 | 50 | 2026-12-27T19:53:36Z | 0.2 | YES | YES | 16.4s | 2026-12-27T20:00:09Z | HTTP 503 |
| `sina-finance-stock-usstock` | `feeds/sina-finance-stock-usstock.xml` | yes | 200 | 20 | 2026-12-27T22:33:09Z | 0.0 | no | no | 17.3s | 2026-12-27T23:43:22Z | - |
| `stcn-article-list-kx` | `feeds/stcn-article-list-kx.xml` | yes | 200 | 30 | 2026-12-27T23:37:00Z | 0.0 | no | no | 11.4s | 2026-12-27T23:43:22Z | - |
| `stcn-article-list-yw` | `feeds/stcn-article-list-yw.xml` | yes | 200 | 10 | 2026-12-27T22:57:00Z | 0.0 | no | no | 2.5s | 2026-12-27T23:43:22Z | - |
| `thepaper-featured` | `feeds/thepaper-featured.xml` | yes | 200 | 21 | 2026-12-27T23:38:18Z | 0.0 | no | no | 8.4s | 2026-12-27T23:43:22Z | - |
| `tmtpost-nictation` | `feeds/tmtpost-nictation.xml` | yes | 200 | 40 | 2026-12-27T23:41:13Z | 0.0 | no | no | 1.7s | 2026-12-27T23:43:22Z | - |
| `wallstreetcn-hot` | `feeds/wallstreetcn-hot.xml` | yes | 200 | 10 | 2026-12-27T10:31:04Z | 0.6 | no | no | 4.2s | 2026-12-27T23:43:22Z | - |
| `wallstreetcn-live` | `feeds/wallstreetcn-live.xml` | yes | 200 | 100 | 2026-12-27T23:36:20Z | 0.0 | no | no | 0.9s | 2026-12-27T23:43:22Z | - |
| `wallstreetcn-news` | `feeds/wallstreetcn-news.xml` | yes | 200 | 30 | 2026-12-27T23:07:01Z | 0.0 | no | no | 15.9s | 2026-12-27T23:43:22Z | - |
| `xueqiu-hots` | `feeds/xueqiu-hots.xml` | yes | 200 | 9 | 2026-12-27T09:41:30Z | 0.6 | no | no | 6.1s | 2026-12-27T23:43:22Z | - |
| `xueqiu-today` | `feeds/xueqiu-today.xml` | yes | 200 | 16 | 2026-12-27T15:00:30Z | 0.4 | no | no | 7.7s | 2026-12-27T23:43:22Z | - |
| `yahoo-finance-latest-news` | `feeds/yahoo-finance-latest-news.xml` | yes | 200 | 20 | 2026-12-27T22:15:12Z | 0.1 | no | no | 10.7s | 2026-12-27T23:43:22Z | - |
| `yicai-brief` | `feeds/yicai-brief.xml` | yes | 200 | 50 | 2026-12-27T23:34:07Z | 0.0 | no | no | 2.5s | 2026-12-27T23:43:22Z | - |
| `yicai-latest` | `feeds/yicai-latest.xml` | yes | 200 | 30 | 2026-12-27T23:34:10Z | 0.0 | no | no | 17.9s | 2026-12-27T23:43:22Z | - |
| `yicai-news` | `feeds/yicai-news.xml` | yes | 200 | 30 | 2026-12-27T13:09:50Z | 0.4 | no | no | 17.4s | 2026-12-27T23:43:22Z | - |
| `zaobao-realtime-zfinance` | `feeds/zaobao-realtime-zfinance.xml` | yes | 200 | 27 | 2026-12-27T13:30:46Z | 0.4 | no | no | 11.0s | 2026-12-27T23:43:22Z | - |
| `zhitongcaijing` | `feeds/zhitongcaijing.xml` | yes | 200 | 20 | 2026-12-27T23:37:50Z | 0.0 | no | no | 20.4s | 2026-12-27T23:43:22Z | - |
