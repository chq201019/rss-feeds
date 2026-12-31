# RSSHub static feeds status

- Generated at: `2026-12-31T03:52:09Z`
- Workflow run: https://github.com/chq201019/rss-feeds/actions/runs/52896588893
- Routes: **54** total, **53** ok, **1** failed, **1** frozen, **1** stale-by-age (threshold default 30 days; see freshness.json)
- A failed route keeps the last good XML file; that file is **frozen**, never counted as a normal success.

## ⚠️ Alerts (frozen / stale)

- **FROZEN (fetch failed, retained previous file):** `sina-finance-rollnews`
- **STALE (latest entry older than threshold):** `meta-ai-blog`

| Type | Slug | File | Latest entry | Age (days) | Limit | Detail |
|---|---|---|---|---|---|---|
| FROZEN | `sina-finance-rollnews` | `feeds/sina-finance-rollnews.xml` | 2026-12-30T23:25:39Z | 0.2 | 30 | fetch failed: HTTP 503; frozen: fetch failed (HTTP 503), previous file retained |
| STALE | `meta-ai-blog` | `feeds/meta-ai-blog.xml` | 2026-07-27T00:00:00Z | 157.2 | 30 | latest entry is 157.2 days old (> 30 days) |

## All routes

| Slug | File | OK | HTTP | Items | Latest entry | Age (d) | Frozen | Stale | Duration | Last success | Error |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `10jqka-realtimenews` | `feeds/10jqka-realtimenews.xml` | yes | 200 | 20 | 2026-12-31T03:46:32Z | 0.0 | no | no | 1.5s | 2026-12-31T03:52:09Z | - |
| `21caijing-channel-redian` | `feeds/21caijing-channel-redian.xml` | yes | 200 | 20 | 2026-12-31T03:40:00Z | 0.0 | no | no | 18.4s | 2026-12-31T03:52:09Z | - |
| `36kr-hot-list` | `feeds/36kr-hot-list.xml` | yes | 200 | 8 | 2026-12-31T00:13:27Z | 0.2 | no | no | 5.5s | 2026-12-31T03:52:09Z | - |
| `36kr-newsflashes` | `feeds/36kr-newsflashes.xml` | yes | 200 | 20 | 2026-12-31T03:48:52Z | 0.0 | no | no | 4.3s | 2026-12-31T03:52:09Z | - |
| `anthropic-news` | `feeds/anthropic-news.xml` | yes | 200 | 10 | 2026-12-21T00:00:00Z | 10.2 | no | no | 2.7s | 2026-12-31T03:52:09Z | - |
| `barronschina` | `feeds/barronschina.xml` | yes | 200 | 20 | 2026-12-31T03:39:32Z | 0.0 | no | no | 1.9s | 2026-12-31T03:52:09Z | - |
| `caixin-database` | `feeds/caixin-database.xml` | yes | 200 | 25 | 2026-12-31T02:56:18Z | 0.0 | no | no | 12.0s | 2026-12-31T03:52:09Z | - |
| `caixin-latest` | `feeds/caixin-latest.xml` | yes | 200 | 20 | 2026-12-31T03:37:22Z | 0.0 | no | no | 12.4s | 2026-12-31T03:52:09Z | - |
| `caixin-weekly` | `feeds/caixin-weekly.xml` | yes | 200 | 10 | 2026-12-28T00:00:00Z | 3.2 | no | no | 8.9s | 2026-12-31T03:52:09Z | - |
| `caixinglobal-latest` | `feeds/caixinglobal-latest.xml` | yes | 200 | 20 | 2026-12-31T02:00:00Z | 0.1 | no | no | 5.9s | 2026-12-31T03:52:09Z | - |
| `chinaventure-news` | `feeds/chinaventure-news.xml` | yes | 200 | 20 | 2026-12-31T03:47:56Z | 0.0 | no | no | 5.5s | 2026-12-31T03:52:09Z | - |
| `cls-depth-1000` | `feeds/cls-depth-1000.xml` | yes | 200 | 50 | 2026-12-31T02:56:13Z | 0.0 | no | no | 18.0s | 2026-12-31T03:52:09Z | - |
| `cls-hot` | `feeds/cls-hot.xml` | yes | 200 | 13 | 2026-12-31T02:41:49Z | 0.0 | no | no | 8.3s | 2026-12-31T03:52:09Z | - |
| `cls-telegraph` | `feeds/cls-telegraph.xml` | yes | 200 | 20 | 2026-12-31T03:46:30Z | 0.0 | no | no | 1.5s | 2026-12-31T03:52:09Z | - |
| `cyzone` | `feeds/cyzone.xml` | yes | 200 | 5 | 2026-12-31T03:41:40Z | 0.0 | no | no | 12.1s | 2026-12-31T03:52:09Z | - |
| `eastmoney-report-strategyreport` | `feeds/eastmoney-report-strategyreport.xml` | yes | 200 | 50 | 2026-12-29T16:00:00Z | 1.5 | no | no | 30.0s | 2026-12-31T03:52:09Z | - |
| `eeo-kuaixun` | `feeds/eeo-kuaixun.xml` | yes | 200 | 50 | 2026-12-28T00:33:55Z | 3.1 | no | no | 34.2s | 2026-12-31T03:52:09Z | - |
| `fortunechina` | `feeds/fortunechina.xml` | yes | 200 | 15 | 2026-12-31T00:00:00Z | 0.2 | no | no | 17.6s | 2026-12-31T03:52:09Z | - |
| `geekpark` | `feeds/geekpark.xml` | yes | 200 | 20 | 2026-12-31T00:49:46Z | 0.1 | no | no | 25.0s | 2026-12-31T03:52:09Z | - |
| `gelonghui-home` | `feeds/gelonghui-home.xml` | yes | 200 | 12 | 2026-12-31T03:44:17Z | 0.0 | no | no | 5.1s | 2026-12-31T03:52:09Z | - |
| `gelonghui-hot-article` | `feeds/gelonghui-hot-article.xml` | yes | 200 | 10 | 2026-12-30T19:10:00Z | 0.4 | no | no | 5.3s | 2026-12-31T03:52:09Z | - |
| `gelonghui-live` | `feeds/gelonghui-live.xml` | yes | 200 | 15 | 2026-12-31T03:48:53Z | 0.0 | no | no | 0.8s | 2026-12-31T03:52:09Z | - |
| `guokr-scientific` | `feeds/guokr-scientific.xml` | yes | 200 | 10 | 2026-12-30T14:15:07Z | 0.6 | no | no | 17.9s | 2026-12-31T03:52:09Z | - |
| `huxiu-article` | `feeds/huxiu-article.xml` | yes | 200 | 20 | 2026-12-31T03:38:40Z | 0.0 | no | no | 5.6s | 2026-12-31T03:52:09Z | - |
| `huxiu-moment` | `feeds/huxiu-moment.xml` | yes | 200 | 20 | 2026-12-31T03:40:42Z | 0.0 | no | no | 1.4s | 2026-12-31T03:52:09Z | - |
| `jiemian-lists-65` | `feeds/jiemian-lists-65.xml` | yes | 200 | 9 | 2026-12-31T03:43:01Z | 0.0 | no | no | 6.8s | 2026-12-31T03:52:09Z | - |
| `jin10` | `feeds/jin10.xml` | yes | 200 | 21 | 2026-12-31T03:49:21Z | 0.0 | no | no | 1.3s | 2026-12-31T03:52:09Z | - |
| `jin10-category-36` | `feeds/jin10-category-36.xml` | yes | 200 | 91 | 2026-12-31T03:38:39Z | 0.0 | no | no | 1.6s | 2026-12-31T03:52:09Z | - |
| `jisilu-explore` | `feeds/jisilu-explore.xml` | yes | 200 | 29 | 2026-12-31T03:33:00Z | 0.0 | no | no | 6.4s | 2026-12-31T03:52:09Z | - |
| `juejin-trending-ai-monthly` | `feeds/juejin-trending-ai-monthly.xml` | yes | 200 | 20 | 2026-12-22T17:41:14Z | 8.4 | no | no | 14.0s | 2026-12-31T03:52:09Z | - |
| `meta-ai-blog` | `feeds/meta-ai-blog.xml` | yes | 200 | 12 | 2026-07-27T00:00:00Z | 157.2 | no | YES | 2.4s | 2026-12-31T03:52:09Z | - |
| `mydrivers` | `feeds/mydrivers.xml` | yes | 200 | 20 | 2026-12-31T03:48:00Z | 0.0 | no | no | 13.5s | 2026-12-31T03:52:09Z | - |
| `nbd` | `feeds/nbd.xml` | yes | 200 | 50 | 2026-12-31T03:33:25Z | 0.0 | no | no | 35.5s | 2026-12-31T03:52:09Z | - |
| `nbd-332` | `feeds/nbd-332.xml` | yes | 200 | 20 | 2026-12-31T03:47:34Z | 0.0 | no | no | 16.2s | 2026-12-31T03:52:09Z | - |
| `paulgraham-articles` | `feeds/paulgraham-articles.xml` | yes | 200 | 30 | - | - | no | no | 16.3s | 2026-12-31T03:52:09Z | - |
| `pingwest-status` | `feeds/pingwest-status.xml` | yes | 200 | 31 | 2026-12-31T03:04:28Z | 0.0 | no | no | 3.3s | 2026-12-31T03:52:09Z | - |
| `sina-finance-china` | `feeds/sina-finance-china.xml` | yes | 200 | 50 | 2026-12-31T03:50:45Z | 0.0 | no | no | 26.0s | 2026-12-31T03:52:09Z | - |
| `sina-finance-rollnews` | `feeds/sina-finance-rollnews.xml` | NO | 503 | 50 | 2026-12-30T23:25:39Z | 0.2 | YES | YES | 21.0s | 2026-12-30T23:28:01Z | HTTP 503 |
| `sina-finance-stock-usstock` | `feeds/sina-finance-stock-usstock.xml` | yes | 200 | 20 | 2026-12-31T03:24:23Z | 0.0 | no | no | 16.9s | 2026-12-31T03:52:09Z | - |
| `stcn-article-list-kx` | `feeds/stcn-article-list-kx.xml` | yes | 200 | 30 | 2026-12-31T03:43:00Z | 0.0 | no | no | 11.3s | 2026-12-31T03:52:09Z | - |
| `stcn-article-list-yw` | `feeds/stcn-article-list-yw.xml` | yes | 200 | 10 | 2026-12-31T03:23:00Z | 0.0 | no | no | 3.8s | 2026-12-31T03:52:09Z | - |
| `thepaper-featured` | `feeds/thepaper-featured.xml` | yes | 200 | 21 | 2026-12-31T03:51:08Z | 0.0 | no | no | 10.2s | 2026-12-31T03:52:09Z | - |
| `tmtpost-nictation` | `feeds/tmtpost-nictation.xml` | yes | 200 | 40 | 2026-12-31T03:49:17Z | 0.0 | no | no | 1.5s | 2026-12-31T03:52:09Z | - |
| `wallstreetcn-hot` | `feeds/wallstreetcn-hot.xml` | yes | 200 | 10 | 2026-12-31T00:10:51Z | 0.2 | no | no | 4.9s | 2026-12-31T03:52:09Z | - |
| `wallstreetcn-live` | `feeds/wallstreetcn-live.xml` | yes | 200 | 100 | 2026-12-31T03:51:11Z | 0.0 | no | no | 1.2s | 2026-12-31T03:52:09Z | - |
| `wallstreetcn-news` | `feeds/wallstreetcn-news.xml` | yes | 200 | 30 | 2026-12-31T03:37:29Z | 0.0 | no | no | 16.8s | 2026-12-31T03:52:09Z | - |
| `xueqiu-hots` | `feeds/xueqiu-hots.xml` | yes | 200 | 9 | 2026-12-31T02:00:21Z | 0.1 | no | no | 6.5s | 2026-12-31T03:52:09Z | - |
| `xueqiu-today` | `feeds/xueqiu-today.xml` | yes | 200 | 16 | 2026-12-31T03:10:02Z | 0.0 | no | no | 8.9s | 2026-12-31T03:52:09Z | - |
| `yahoo-finance-latest-news` | `feeds/yahoo-finance-latest-news.xml` | yes | 200 | 20 | 2026-12-31T03:35:02Z | 0.0 | no | no | 8.0s | 2026-12-31T03:52:09Z | - |
| `yicai-brief` | `feeds/yicai-brief.xml` | yes | 200 | 50 | 2026-12-31T03:48:04Z | 0.0 | no | no | 3.1s | 2026-12-31T03:52:09Z | - |
| `yicai-latest` | `feeds/yicai-latest.xml` | yes | 200 | 30 | 2026-12-31T03:49:07Z | 0.0 | no | no | 14.5s | 2026-12-31T03:52:09Z | - |
| `yicai-news` | `feeds/yicai-news.xml` | yes | 200 | 30 | 2026-12-31T03:46:57Z | 0.0 | no | no | 14.8s | 2026-12-31T03:52:09Z | - |
| `zaobao-realtime-zfinance` | `feeds/zaobao-realtime-zfinance.xml` | yes | 200 | 27 | 2026-12-31T03:46:57Z | 0.0 | no | no | 7.3s | 2026-12-31T03:52:09Z | - |
| `zhitongcaijing` | `feeds/zhitongcaijing.xml` | yes | 200 | 20 | 2026-12-31T03:44:48Z | 0.0 | no | no | 17.1s | 2026-12-31T03:52:09Z | - |
