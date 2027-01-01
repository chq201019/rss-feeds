# RSSHub static feeds status

- Generated at: `2027-01-01T17:15:13Z`
- Workflow run: https://github.com/chq201019/rss-feeds/actions/runs/53171256382
- Routes: **54** total, **52** ok, **2** failed, **2** frozen, **1** stale-by-age (threshold default 30 days; see freshness.json)
- A failed route keeps the last good XML file; that file is **frozen**, never counted as a normal success.

## ⚠️ Alerts (frozen / stale)

- **FROZEN (fetch failed, retained previous file):** `eeo-kuaixun`, `sina-finance-rollnews`
- **STALE (latest entry older than threshold):** `meta-ai-blog`

| Type | Slug | File | Latest entry | Age (days) | Limit | Detail |
|---|---|---|---|---|---|---|
| FROZEN | `eeo-kuaixun` | `feeds/eeo-kuaixun.xml` | 2026-12-29T10:47:07Z | 3.3 | 30 | fetch failed: HTTP 503; frozen: fetch failed (HTTP 503), previous file retained |
| FROZEN | `sina-finance-rollnews` | `feeds/sina-finance-rollnews.xml` | 2027-01-01T01:18:21Z | 0.7 | 30 | fetch failed: HTTP 503; frozen: fetch failed (HTTP 503), previous file retained |
| STALE | `meta-ai-blog` | `feeds/meta-ai-blog.xml` | 2026-07-27T00:00:00Z | 158.7 | 30 | latest entry is 158.7 days old (> 30 days) |

## All routes

| Slug | File | OK | HTTP | Items | Latest entry | Age (d) | Frozen | Stale | Duration | Last success | Error |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `10jqka-realtimenews` | `feeds/10jqka-realtimenews.xml` | yes | 200 | 20 | 2027-01-01T14:58:43Z | 0.1 | no | no | 1.8s | 2027-01-01T17:15:13Z | - |
| `21caijing-channel-redian` | `feeds/21caijing-channel-redian.xml` | yes | 200 | 20 | 2027-01-01T16:12:25Z | 0.0 | no | no | 55.4s | 2027-01-01T17:15:13Z | - |
| `36kr-hot-list` | `feeds/36kr-hot-list.xml` | yes | 200 | 8 | 2027-01-01T06:46:54Z | 0.4 | no | no | 10.7s | 2027-01-01T17:15:13Z | - |
| `36kr-newsflashes` | `feeds/36kr-newsflashes.xml` | yes | 200 | 20 | 2027-01-01T07:51:28Z | 0.4 | no | no | 6.4s | 2027-01-01T17:15:13Z | - |
| `anthropic-news` | `feeds/anthropic-news.xml` | yes | 200 | 10 | 2026-12-21T00:00:00Z | 11.7 | no | no | 1.7s | 2027-01-01T17:15:13Z | - |
| `barronschina` | `feeds/barronschina.xml` | yes | 200 | 20 | 2027-01-01T14:31:40Z | 0.1 | no | no | 1.5s | 2027-01-01T17:15:13Z | - |
| `caixin-database` | `feeds/caixin-database.xml` | yes | 200 | 25 | 2026-12-31T10:02:32Z | 1.3 | no | no | 3.4s | 2027-01-01T17:15:13Z | - |
| `caixin-latest` | `feeds/caixin-latest.xml` | yes | 200 | 20 | 2027-01-01T12:47:32Z | 0.2 | no | no | 8.3s | 2027-01-01T17:15:13Z | - |
| `caixin-weekly` | `feeds/caixin-weekly.xml` | yes | 200 | 10 | 2026-12-28T00:00:00Z | 4.7 | no | no | 4.5s | 2027-01-01T17:15:13Z | - |
| `caixinglobal-latest` | `feeds/caixinglobal-latest.xml` | yes | 200 | 20 | 2027-01-01T02:30:00Z | 0.6 | no | no | 7.9s | 2027-01-01T17:15:13Z | - |
| `chinaventure-news` | `feeds/chinaventure-news.xml` | yes | 200 | 20 | 2027-01-01T04:03:34Z | 0.5 | no | no | 9.4s | 2027-01-01T17:15:13Z | - |
| `cls-depth-1000` | `feeds/cls-depth-1000.xml` | yes | 200 | 34 | 2027-01-01T16:32:52Z | 0.0 | no | no | 12.4s | 2027-01-01T17:15:13Z | - |
| `cls-hot` | `feeds/cls-hot.xml` | yes | 200 | 13 | 2027-01-01T10:40:31Z | 0.3 | no | no | 9.7s | 2027-01-01T17:15:13Z | - |
| `cls-telegraph` | `feeds/cls-telegraph.xml` | yes | 200 | 20 | 2027-01-01T17:06:55Z | 0.0 | no | no | 1.6s | 2027-01-01T17:15:13Z | - |
| `cyzone` | `feeds/cyzone.xml` | yes | 200 | 5 | 2027-01-01T10:11:23Z | 0.3 | no | no | 12.0s | 2027-01-01T17:15:13Z | - |
| `eastmoney-report-strategyreport` | `feeds/eastmoney-report-strategyreport.xml` | yes | 200 | 50 | 2026-12-31T16:00:00Z | 1.1 | no | no | 24.4s | 2027-01-01T17:15:13Z | - |
| `eeo-kuaixun` | `feeds/eeo-kuaixun.xml` | NO | 503 | 50 | 2026-12-29T10:47:07Z | 3.3 | YES | YES | 16.4s | 2027-01-01T01:20:05Z | HTTP 503 |
| `fortunechina` | `feeds/fortunechina.xml` | yes | 200 | 15 | 2027-01-01T00:00:00Z | 0.7 | no | no | 6.7s | 2027-01-01T17:15:13Z | - |
| `geekpark` | `feeds/geekpark.xml` | yes | 200 | 20 | 2027-01-01T00:44:12Z | 0.7 | no | no | 12.5s | 2027-01-01T17:15:13Z | - |
| `gelonghui-home` | `feeds/gelonghui-home.xml` | yes | 200 | 12 | 2027-01-01T10:55:43Z | 0.3 | no | no | 3.6s | 2027-01-01T17:15:13Z | - |
| `gelonghui-hot-article` | `feeds/gelonghui-hot-article.xml` | yes | 200 | 10 | 2026-12-31T16:54:00Z | 1.0 | no | no | 3.3s | 2027-01-01T17:15:13Z | - |
| `gelonghui-live` | `feeds/gelonghui-live.xml` | yes | 200 | 15 | 2027-01-01T17:13:09Z | 0.0 | no | no | 0.7s | 2027-01-01T17:15:13Z | - |
| `guokr-scientific` | `feeds/guokr-scientific.xml` | yes | 200 | 10 | 2026-12-31T10:15:08Z | 1.3 | no | no | 2.9s | 2027-01-01T17:15:13Z | - |
| `huxiu-article` | `feeds/huxiu-article.xml` | yes | 200 | 20 | 2027-01-01T16:29:04Z | 0.0 | no | no | 16.7s | 2027-01-01T17:15:13Z | - |
| `huxiu-moment` | `feeds/huxiu-moment.xml` | yes | 200 | 20 | 2027-01-01T16:02:52Z | 0.1 | no | no | 24.2s | 2027-01-01T17:15:13Z | - |
| `jiemian-lists-65` | `feeds/jiemian-lists-65.xml` | yes | 200 | 9 | 2027-01-01T04:02:10Z | 0.6 | no | no | 6.0s | 2027-01-01T17:15:13Z | - |
| `jin10` | `feeds/jin10.xml` | yes | 200 | 21 | 2027-01-01T17:11:41Z | 0.0 | no | no | 0.9s | 2027-01-01T17:15:13Z | - |
| `jin10-category-36` | `feeds/jin10-category-36.xml` | yes | 200 | 79 | 2027-01-01T14:48:23Z | 0.1 | no | no | 1.1s | 2027-01-01T17:15:13Z | - |
| `jisilu-explore` | `feeds/jisilu-explore.xml` | yes | 200 | 28 | 2027-01-01T15:20:00Z | 0.1 | no | no | 5.5s | 2027-01-01T17:15:13Z | - |
| `juejin-trending-ai-monthly` | `feeds/juejin-trending-ai-monthly.xml` | yes | 200 | 20 | 2026-12-22T17:41:14Z | 10.0 | no | no | 14.9s | 2027-01-01T17:15:13Z | - |
| `meta-ai-blog` | `feeds/meta-ai-blog.xml` | yes | 200 | 12 | 2026-07-27T00:00:00Z | 158.7 | no | YES | 3.0s | 2027-01-01T17:15:13Z | - |
| `mydrivers` | `feeds/mydrivers.xml` | yes | 200 | 20 | 2027-01-01T15:40:00Z | 0.1 | no | no | 17.4s | 2027-01-01T17:15:13Z | - |
| `nbd` | `feeds/nbd.xml` | yes | 200 | 50 | 2027-01-01T16:02:28Z | 0.1 | no | no | 33.5s | 2027-01-01T17:15:13Z | - |
| `nbd-332` | `feeds/nbd-332.xml` | yes | 200 | 20 | 2027-01-01T15:47:06Z | 0.1 | no | no | 16.2s | 2027-01-01T17:15:13Z | - |
| `paulgraham-articles` | `feeds/paulgraham-articles.xml` | yes | 200 | 30 | - | - | no | no | 16.9s | 2027-01-01T17:15:13Z | - |
| `pingwest-status` | `feeds/pingwest-status.xml` | yes | 200 | 31 | 2027-01-01T14:15:02Z | 0.1 | no | no | 2.9s | 2027-01-01T17:15:13Z | - |
| `sina-finance-china` | `feeds/sina-finance-china.xml` | yes | 200 | 50 | 2027-01-01T17:05:48Z | 0.0 | no | no | 20.4s | 2027-01-01T17:15:13Z | - |
| `sina-finance-rollnews` | `feeds/sina-finance-rollnews.xml` | NO | 503 | 50 | 2027-01-01T01:18:21Z | 0.7 | YES | YES | 15.3s | 2027-01-01T01:20:05Z | HTTP 503 |
| `sina-finance-stock-usstock` | `feeds/sina-finance-stock-usstock.xml` | yes | 200 | 20 | 2027-01-01T16:48:07Z | 0.0 | no | no | 11.3s | 2027-01-01T17:15:13Z | - |
| `stcn-article-list-kx` | `feeds/stcn-article-list-kx.xml` | yes | 200 | 30 | 2027-01-01T14:57:00Z | 0.1 | no | no | 12.5s | 2027-01-01T17:15:13Z | - |
| `stcn-article-list-yw` | `feeds/stcn-article-list-yw.xml` | yes | 200 | 10 | 2027-01-01T09:32:00Z | 0.3 | no | no | 3.0s | 2027-01-01T17:15:13Z | - |
| `thepaper-featured` | `feeds/thepaper-featured.xml` | yes | 200 | 21 | 2027-01-01T15:31:25Z | 0.1 | no | no | 12.8s | 2027-01-01T17:15:13Z | - |
| `tmtpost-nictation` | `feeds/tmtpost-nictation.xml` | yes | 200 | 40 | 2027-01-01T14:31:40Z | 0.1 | no | no | 1.8s | 2027-01-01T17:15:13Z | - |
| `wallstreetcn-hot` | `feeds/wallstreetcn-hot.xml` | yes | 200 | 10 | 2027-01-01T08:22:02Z | 0.4 | no | no | 2.3s | 2027-01-01T17:15:13Z | - |
| `wallstreetcn-live` | `feeds/wallstreetcn-live.xml` | yes | 200 | 100 | 2027-01-01T14:31:24Z | 0.1 | no | no | 1.2s | 2027-01-01T17:15:13Z | - |
| `wallstreetcn-news` | `feeds/wallstreetcn-news.xml` | yes | 200 | 30 | 2027-01-01T16:07:39Z | 0.0 | no | no | 17.2s | 2027-01-01T17:15:13Z | - |
| `xueqiu-hots` | `feeds/xueqiu-hots.xml` | yes | 200 | 10 | 2027-01-01T11:57:21Z | 0.2 | no | no | 5.5s | 2027-01-01T17:15:13Z | - |
| `xueqiu-today` | `feeds/xueqiu-today.xml` | yes | 200 | 16 | 2027-01-01T15:03:48Z | 0.1 | no | no | 8.7s | 2027-01-01T17:15:13Z | - |
| `yahoo-finance-latest-news` | `feeds/yahoo-finance-latest-news.xml` | yes | 200 | 20 | 2027-01-01T17:00:00Z | 0.0 | no | no | 11.2s | 2027-01-01T17:15:13Z | - |
| `yicai-brief` | `feeds/yicai-brief.xml` | yes | 200 | 50 | 2027-01-01T17:12:03Z | 0.0 | no | no | 3.9s | 2027-01-01T17:15:13Z | - |
| `yicai-latest` | `feeds/yicai-latest.xml` | yes | 200 | 30 | 2027-01-01T17:12:07Z | 0.0 | no | no | 16.5s | 2027-01-01T17:15:13Z | - |
| `yicai-news` | `feeds/yicai-news.xml` | yes | 200 | 30 | 2027-01-01T15:24:00Z | 0.1 | no | no | 16.2s | 2027-01-01T17:15:13Z | - |
| `zaobao-realtime-zfinance` | `feeds/zaobao-realtime-zfinance.xml` | yes | 200 | 27 | 2027-01-01T13:16:46Z | 0.2 | no | no | 10.4s | 2027-01-01T17:15:13Z | - |
| `zhitongcaijing` | `feeds/zhitongcaijing.xml` | yes | 200 | 20 | 2027-01-01T11:52:34Z | 0.2 | no | no | 20.2s | 2027-01-01T17:15:13Z | - |
