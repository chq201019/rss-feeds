# RSSHub static feeds status

- Generated at: `2026-12-31T19:49:28Z`
- Workflow run: https://github.com/chq201019/rss-feeds/actions/runs/53027767664
- Routes: **54** total, **53** ok, **1** failed, **1** frozen, **1** stale-by-age (threshold default 30 days; see freshness.json)
- A failed route keeps the last good XML file; that file is **frozen**, never counted as a normal success.

## ⚠️ Alerts (frozen / stale)

- **FROZEN (fetch failed, retained previous file):** `21caijing-channel-redian`
- **STALE (latest entry older than threshold):** `meta-ai-blog`

| Type | Slug | File | Latest entry | Age (days) | Limit | Detail |
|---|---|---|---|---|---|---|
| FROZEN | `21caijing-channel-redian` | `feeds/21caijing-channel-redian.xml` | 2026-12-31T11:40:00Z | 0.3 | 30 | fetch failed: HTTP 503; frozen: fetch failed (HTTP 503), previous file retained |
| STALE | `meta-ai-blog` | `feeds/meta-ai-blog.xml` | 2026-07-27T00:00:00Z | 157.8 | 30 | latest entry is 157.8 days old (> 30 days) |

## All routes

| Slug | File | OK | HTTP | Items | Latest entry | Age (d) | Frozen | Stale | Duration | Last success | Error |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `10jqka-realtimenews` | `feeds/10jqka-realtimenews.xml` | yes | 200 | 20 | 2026-12-31T19:36:16Z | 0.0 | no | no | 2.0s | 2026-12-31T19:49:28Z | - |
| `21caijing-channel-redian` | `feeds/21caijing-channel-redian.xml` | NO | 503 | 20 | 2026-12-31T11:40:00Z | 0.3 | YES | YES | 42.0s | 2026-12-31T12:03:30Z | HTTP 503 |
| `36kr-hot-list` | `feeds/36kr-hot-list.xml` | yes | 200 | 8 | 2026-12-31T07:55:29Z | 0.5 | no | no | 6.5s | 2026-12-31T19:49:28Z | - |
| `36kr-newsflashes` | `feeds/36kr-newsflashes.xml` | yes | 200 | 20 | 2026-12-31T12:54:46Z | 0.3 | no | no | 5.9s | 2026-12-31T19:49:28Z | - |
| `anthropic-news` | `feeds/anthropic-news.xml` | yes | 200 | 10 | 2026-12-21T00:00:00Z | 10.8 | no | no | 1.9s | 2026-12-31T19:49:28Z | - |
| `barronschina` | `feeds/barronschina.xml` | yes | 200 | 20 | 2026-12-31T15:07:09Z | 0.2 | no | no | 2.4s | 2026-12-31T19:49:28Z | - |
| `caixin-database` | `feeds/caixin-database.xml` | yes | 200 | 25 | 2026-12-31T10:02:32Z | 0.4 | no | no | 11.4s | 2026-12-31T19:49:28Z | - |
| `caixin-latest` | `feeds/caixin-latest.xml` | yes | 200 | 20 | 2026-12-31T14:21:43Z | 0.2 | no | no | 13.4s | 2026-12-31T19:49:28Z | - |
| `caixin-weekly` | `feeds/caixin-weekly.xml` | yes | 200 | 10 | 2026-12-28T00:00:00Z | 3.8 | no | no | 6.4s | 2026-12-31T19:49:28Z | - |
| `caixinglobal-latest` | `feeds/caixinglobal-latest.xml` | yes | 200 | 20 | 2026-12-31T17:22:53Z | 0.1 | no | no | 11.1s | 2026-12-31T19:49:28Z | - |
| `chinaventure-news` | `feeds/chinaventure-news.xml` | yes | 200 | 20 | 2026-12-31T08:36:43Z | 0.5 | no | no | 10.0s | 2026-12-31T19:49:28Z | - |
| `cls-depth-1000` | `feeds/cls-depth-1000.xml` | yes | 200 | 42 | 2026-12-31T18:27:05Z | 0.1 | no | no | 12.8s | 2026-12-31T19:49:28Z | - |
| `cls-hot` | `feeds/cls-hot.xml` | yes | 200 | 13 | 2026-12-31T13:27:23Z | 0.3 | no | no | 10.2s | 2026-12-31T19:49:28Z | - |
| `cls-telegraph` | `feeds/cls-telegraph.xml` | yes | 200 | 20 | 2026-12-31T19:35:29Z | 0.0 | no | no | 1.7s | 2026-12-31T19:49:28Z | - |
| `cyzone` | `feeds/cyzone.xml` | yes | 200 | 5 | 2026-12-31T12:12:21Z | 0.3 | no | no | 21.2s | 2026-12-31T19:49:28Z | - |
| `eastmoney-report-strategyreport` | `feeds/eastmoney-report-strategyreport.xml` | yes | 200 | 50 | 2026-12-30T16:00:00Z | 1.2 | no | no | 27.1s | 2026-12-31T19:49:28Z | - |
| `eeo-kuaixun` | `feeds/eeo-kuaixun.xml` | yes | 200 | 50 | 2026-12-29T10:47:07Z | 2.4 | no | no | 25.8s | 2026-12-31T19:49:28Z | - |
| `fortunechina` | `feeds/fortunechina.xml` | yes | 200 | 15 | 2026-12-31T00:00:00Z | 0.8 | no | no | 10.4s | 2026-12-31T19:49:28Z | - |
| `geekpark` | `feeds/geekpark.xml` | yes | 200 | 20 | 2026-12-31T11:57:09Z | 0.3 | no | no | 14.1s | 2026-12-31T19:49:28Z | - |
| `gelonghui-home` | `feeds/gelonghui-home.xml` | yes | 200 | 12 | 2026-12-31T16:08:14Z | 0.2 | no | no | 3.9s | 2026-12-31T19:49:28Z | - |
| `gelonghui-hot-article` | `feeds/gelonghui-hot-article.xml` | yes | 200 | 10 | 2026-12-31T11:33:00Z | 0.3 | no | no | 2.9s | 2026-12-31T19:49:28Z | - |
| `gelonghui-live` | `feeds/gelonghui-live.xml` | yes | 200 | 15 | 2026-12-31T19:46:07Z | 0.0 | no | no | 1.4s | 2026-12-31T19:49:28Z | - |
| `guokr-scientific` | `feeds/guokr-scientific.xml` | yes | 200 | 10 | 2026-12-31T10:15:08Z | 0.4 | no | no | 4.6s | 2026-12-31T19:49:28Z | - |
| `huxiu-article` | `feeds/huxiu-article.xml` | yes | 200 | 20 | 2026-12-31T17:18:25Z | 0.1 | no | no | 6.8s | 2026-12-31T19:49:28Z | - |
| `huxiu-moment` | `feeds/huxiu-moment.xml` | yes | 200 | 20 | 2026-12-31T19:36:24Z | 0.0 | no | no | 4.8s | 2026-12-31T19:49:28Z | - |
| `jiemian-lists-65` | `feeds/jiemian-lists-65.xml` | yes | 200 | 9 | 2026-12-31T12:14:45Z | 0.3 | no | no | 8.4s | 2026-12-31T19:49:28Z | - |
| `jin10` | `feeds/jin10.xml` | yes | 200 | 21 | 2026-12-31T19:44:47Z | 0.0 | no | no | 2.7s | 2026-12-31T19:49:28Z | - |
| `jin10-category-36` | `feeds/jin10-category-36.xml` | yes | 200 | 88 | 2026-12-31T19:43:57Z | 0.0 | no | no | 2.3s | 2026-12-31T19:49:28Z | - |
| `jisilu-explore` | `feeds/jisilu-explore.xml` | yes | 200 | 28 | 2026-12-31T17:31:00Z | 0.1 | no | no | 10.2s | 2026-12-31T19:49:28Z | - |
| `juejin-trending-ai-monthly` | `feeds/juejin-trending-ai-monthly.xml` | yes | 200 | 20 | 2026-12-22T17:41:14Z | 9.1 | no | no | 11.4s | 2026-12-31T19:49:28Z | - |
| `meta-ai-blog` | `feeds/meta-ai-blog.xml` | yes | 200 | 12 | 2026-07-27T00:00:00Z | 157.8 | no | YES | 3.0s | 2026-12-31T19:49:28Z | - |
| `mydrivers` | `feeds/mydrivers.xml` | yes | 200 | 20 | 2026-12-31T15:51:00Z | 0.2 | no | no | 12.1s | 2026-12-31T19:49:28Z | - |
| `nbd` | `feeds/nbd.xml` | yes | 200 | 50 | 2026-12-31T16:36:06Z | 0.1 | no | no | 38.5s | 2026-12-31T19:49:28Z | - |
| `nbd-332` | `feeds/nbd-332.xml` | yes | 200 | 20 | 2026-12-31T17:44:18Z | 0.1 | no | no | 17.4s | 2026-12-31T19:49:28Z | - |
| `paulgraham-articles` | `feeds/paulgraham-articles.xml` | yes | 200 | 30 | - | - | no | no | 16.2s | 2026-12-31T19:49:28Z | - |
| `pingwest-status` | `feeds/pingwest-status.xml` | yes | 200 | 31 | 2026-12-31T09:13:51Z | 0.4 | no | no | 2.5s | 2026-12-31T19:49:28Z | - |
| `sina-finance-china` | `feeds/sina-finance-china.xml` | yes | 200 | 50 | 2026-12-31T19:23:32Z | 0.0 | no | no | 31.3s | 2026-12-31T19:49:28Z | - |
| `sina-finance-rollnews` | `feeds/sina-finance-rollnews.xml` | yes | 200 | 50 | 2026-12-31T19:46:20Z | 0.0 | no | no | 29.8s | 2026-12-31T19:49:28Z | - |
| `sina-finance-stock-usstock` | `feeds/sina-finance-stock-usstock.xml` | yes | 200 | 20 | 2026-12-31T19:46:20Z | 0.0 | no | no | 13.7s | 2026-12-31T19:49:28Z | - |
| `stcn-article-list-kx` | `feeds/stcn-article-list-kx.xml` | yes | 200 | 30 | 2026-12-31T15:07:00Z | 0.2 | no | no | 18.1s | 2026-12-31T19:49:28Z | - |
| `stcn-article-list-yw` | `feeds/stcn-article-list-yw.xml` | yes | 200 | 10 | 2026-12-31T14:57:00Z | 0.2 | no | no | 2.5s | 2026-12-31T19:49:28Z | - |
| `thepaper-featured` | `feeds/thepaper-featured.xml` | yes | 200 | 20 | 2026-12-31T19:38:31Z | 0.0 | no | no | 10.6s | 2026-12-31T19:49:28Z | - |
| `tmtpost-nictation` | `feeds/tmtpost-nictation.xml` | yes | 200 | 40 | 2026-12-31T15:07:09Z | 0.2 | no | no | 2.0s | 2026-12-31T19:49:28Z | - |
| `wallstreetcn-hot` | `feeds/wallstreetcn-hot.xml` | yes | 200 | 10 | 2026-12-31T15:46:39Z | 0.2 | no | no | 3.2s | 2026-12-31T19:49:28Z | - |
| `wallstreetcn-live` | `feeds/wallstreetcn-live.xml` | yes | 200 | 100 | 2026-12-31T19:37:03Z | 0.0 | no | no | 0.6s | 2026-12-31T19:49:28Z | - |
| `wallstreetcn-news` | `feeds/wallstreetcn-news.xml` | yes | 200 | 25 | 2026-12-31T18:45:29Z | 0.0 | no | no | 20.7s | 2026-12-31T19:49:28Z | - |
| `xueqiu-hots` | `feeds/xueqiu-hots.xml` | yes | 200 | 10 | 2026-12-31T12:34:31Z | 0.3 | no | no | 5.1s | 2026-12-31T19:49:28Z | - |
| `xueqiu-today` | `feeds/xueqiu-today.xml` | yes | 200 | 14 | 2026-12-31T16:17:44Z | 0.1 | no | no | 6.9s | 2026-12-31T19:49:28Z | - |
| `yahoo-finance-latest-news` | `feeds/yahoo-finance-latest-news.xml` | yes | 200 | 20 | 2026-12-31T19:32:47Z | 0.0 | no | no | 10.5s | 2026-12-31T19:49:28Z | - |
| `yicai-brief` | `feeds/yicai-brief.xml` | yes | 200 | 50 | 2026-12-31T16:42:15Z | 0.1 | no | no | 1.7s | 2026-12-31T19:49:28Z | - |
| `yicai-latest` | `feeds/yicai-latest.xml` | yes | 200 | 30 | 2026-12-31T17:00:00Z | 0.1 | no | no | 15.5s | 2026-12-31T19:49:28Z | - |
| `yicai-news` | `feeds/yicai-news.xml` | yes | 200 | 30 | 2026-12-31T16:03:21Z | 0.2 | no | no | 16.9s | 2026-12-31T19:49:28Z | - |
| `zaobao-realtime-zfinance` | `feeds/zaobao-realtime-zfinance.xml` | yes | 200 | 27 | 2026-12-31T15:42:04Z | 0.2 | no | no | 9.3s | 2026-12-31T19:49:28Z | - |
| `zhitongcaijing` | `feeds/zhitongcaijing.xml` | yes | 200 | 20 | 2026-12-31T15:40:07Z | 0.2 | no | no | 19.1s | 2026-12-31T19:49:28Z | - |
