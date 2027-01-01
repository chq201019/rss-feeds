# RSSHub static feeds status

- Generated at: `2027-01-01T22:54:14Z`
- Workflow run: https://github.com/chq201019/rss-feeds/actions/runs/53212040472
- Routes: **54** total, **51** ok, **3** failed, **3** frozen, **1** stale-by-age (threshold default 30 days; see freshness.json)
- A failed route keeps the last good XML file; that file is **frozen**, never counted as a normal success.

## ⚠️ Alerts (frozen / stale)

- **FROZEN (fetch failed, retained previous file):** `21caijing-channel-redian`, `eeo-kuaixun`, `sina-finance-rollnews`
- **STALE (latest entry older than threshold):** `meta-ai-blog`

| Type | Slug | File | Latest entry | Age (days) | Limit | Detail |
|---|---|---|---|---|---|---|
| FROZEN | `21caijing-channel-redian` | `feeds/21caijing-channel-redian.xml` | 2027-01-01T16:12:25Z | 0.3 | 30 | fetch failed: HTTP 503; frozen: fetch failed (HTTP 503), previous file retained |
| FROZEN | `eeo-kuaixun` | `feeds/eeo-kuaixun.xml` | 2026-12-29T10:47:07Z | 3.5 | 30 | fetch failed: HTTP 503; frozen: fetch failed (HTTP 503), previous file retained |
| FROZEN | `sina-finance-rollnews` | `feeds/sina-finance-rollnews.xml` | 2027-01-01T01:18:21Z | 0.9 | 30 | fetch failed: HTTP 503; frozen: fetch failed (HTTP 503), previous file retained |
| STALE | `meta-ai-blog` | `feeds/meta-ai-blog.xml` | 2026-07-27T00:00:00Z | 159.0 | 30 | latest entry is 159.0 days old (> 30 days) |

## All routes

| Slug | File | OK | HTTP | Items | Latest entry | Age (d) | Frozen | Stale | Duration | Last success | Error |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `10jqka-realtimenews` | `feeds/10jqka-realtimenews.xml` | yes | 200 | 20 | 2027-01-01T14:58:43Z | 0.3 | no | no | 1.7s | 2027-01-01T22:54:14Z | - |
| `21caijing-channel-redian` | `feeds/21caijing-channel-redian.xml` | NO | 503 | 20 | 2027-01-01T16:12:25Z | 0.3 | YES | YES | 34.8s | 2027-01-01T17:15:13Z | HTTP 503 |
| `36kr-hot-list` | `feeds/36kr-hot-list.xml` | yes | 200 | 8 | 2027-01-01T09:38:59Z | 0.6 | no | no | 5.6s | 2027-01-01T22:54:14Z | - |
| `36kr-newsflashes` | `feeds/36kr-newsflashes.xml` | yes | 200 | 20 | 2027-01-01T07:51:28Z | 0.6 | no | no | 4.1s | 2027-01-01T22:54:14Z | - |
| `anthropic-news` | `feeds/anthropic-news.xml` | yes | 200 | 10 | 2026-12-21T00:00:00Z | 12.0 | no | no | 1.7s | 2027-01-01T22:54:14Z | - |
| `barronschina` | `feeds/barronschina.xml` | yes | 200 | 20 | 2027-01-01T14:31:40Z | 0.3 | no | no | 1.6s | 2027-01-01T22:54:14Z | - |
| `caixin-database` | `feeds/caixin-database.xml` | yes | 200 | 25 | 2026-12-31T10:02:32Z | 1.5 | no | no | 4.9s | 2027-01-01T22:54:14Z | - |
| `caixin-latest` | `feeds/caixin-latest.xml` | yes | 200 | 20 | 2027-01-01T12:47:32Z | 0.4 | no | no | 8.1s | 2027-01-01T22:54:14Z | - |
| `caixin-weekly` | `feeds/caixin-weekly.xml` | yes | 200 | 10 | 2026-12-28T00:00:00Z | 5.0 | no | no | 5.7s | 2027-01-01T22:54:14Z | - |
| `caixinglobal-latest` | `feeds/caixinglobal-latest.xml` | yes | 200 | 20 | 2027-01-01T02:30:00Z | 0.9 | no | no | 8.3s | 2027-01-01T22:54:14Z | - |
| `chinaventure-news` | `feeds/chinaventure-news.xml` | yes | 200 | 20 | 2027-01-01T04:03:34Z | 0.8 | no | no | 10.9s | 2027-01-01T22:54:14Z | - |
| `cls-depth-1000` | `feeds/cls-depth-1000.xml` | yes | 200 | 34 | 2027-01-01T20:45:27Z | 0.1 | no | no | 13.4s | 2027-01-01T22:54:14Z | - |
| `cls-hot` | `feeds/cls-hot.xml` | yes | 200 | 13 | 2027-01-01T10:40:31Z | 0.5 | no | no | 11.3s | 2027-01-01T22:54:14Z | - |
| `cls-telegraph` | `feeds/cls-telegraph.xml` | yes | 200 | 20 | 2027-01-01T22:51:53Z | 0.0 | no | no | 1.4s | 2027-01-01T22:54:14Z | - |
| `cyzone` | `feeds/cyzone.xml` | yes | 200 | 5 | 2027-01-01T10:11:23Z | 0.5 | no | no | 13.7s | 2027-01-01T22:54:14Z | - |
| `eastmoney-report-strategyreport` | `feeds/eastmoney-report-strategyreport.xml` | yes | 200 | 50 | 2026-12-31T16:00:00Z | 1.3 | no | no | 22.6s | 2027-01-01T22:54:14Z | - |
| `eeo-kuaixun` | `feeds/eeo-kuaixun.xml` | NO | 503 | 50 | 2026-12-29T10:47:07Z | 3.5 | YES | YES | 12.2s | 2027-01-01T01:20:05Z | HTTP 503 |
| `fortunechina` | `feeds/fortunechina.xml` | yes | 200 | 15 | 2027-01-01T00:00:00Z | 1.0 | no | no | 10.9s | 2027-01-01T22:54:14Z | - |
| `geekpark` | `feeds/geekpark.xml` | yes | 200 | 20 | 2027-01-01T00:44:12Z | 0.9 | no | no | 10.5s | 2027-01-01T22:54:14Z | - |
| `gelonghui-home` | `feeds/gelonghui-home.xml` | yes | 200 | 12 | 2027-01-01T10:55:43Z | 0.5 | no | no | 4.3s | 2027-01-01T22:54:14Z | - |
| `gelonghui-hot-article` | `feeds/gelonghui-hot-article.xml` | yes | 200 | 10 | 2026-12-31T16:54:00Z | 1.3 | no | no | 5.5s | 2027-01-01T22:54:14Z | - |
| `gelonghui-live` | `feeds/gelonghui-live.xml` | yes | 200 | 15 | 2027-01-01T22:51:07Z | 0.0 | no | no | 1.2s | 2027-01-01T22:54:14Z | - |
| `guokr-scientific` | `feeds/guokr-scientific.xml` | yes | 200 | 10 | 2026-12-31T10:15:08Z | 1.5 | no | no | 4.6s | 2027-01-01T22:54:14Z | - |
| `huxiu-article` | `feeds/huxiu-article.xml` | yes | 200 | 20 | 2027-01-01T17:51:58Z | 0.2 | no | no | 6.3s | 2027-01-01T22:54:14Z | - |
| `huxiu-moment` | `feeds/huxiu-moment.xml` | yes | 200 | 20 | 2027-01-01T22:40:21Z | 0.0 | no | no | 5.6s | 2027-01-01T22:54:14Z | - |
| `jiemian-lists-65` | `feeds/jiemian-lists-65.xml` | yes | 200 | 9 | 2027-01-01T04:02:10Z | 0.8 | no | no | 8.7s | 2027-01-01T22:54:14Z | - |
| `jin10` | `feeds/jin10.xml` | yes | 200 | 21 | 2027-01-01T22:05:14Z | 0.0 | no | no | 1.4s | 2027-01-01T22:54:14Z | - |
| `jin10-category-36` | `feeds/jin10-category-36.xml` | yes | 200 | 79 | 2027-01-01T14:48:23Z | 0.3 | no | no | 1.9s | 2027-01-01T22:54:14Z | - |
| `jisilu-explore` | `feeds/jisilu-explore.xml` | yes | 200 | 28 | 2027-01-01T15:20:00Z | 0.3 | no | no | 9.9s | 2027-01-01T22:54:14Z | - |
| `juejin-trending-ai-monthly` | `feeds/juejin-trending-ai-monthly.xml` | yes | 200 | 20 | 2026-12-22T17:41:14Z | 10.2 | no | no | 12.0s | 2027-01-01T22:54:14Z | - |
| `meta-ai-blog` | `feeds/meta-ai-blog.xml` | yes | 200 | 12 | 2026-07-27T00:00:00Z | 159.0 | no | YES | 2.3s | 2027-01-01T22:54:14Z | - |
| `mydrivers` | `feeds/mydrivers.xml` | yes | 200 | 20 | 2027-01-01T15:40:00Z | 0.3 | no | no | 11.7s | 2027-01-01T22:54:14Z | - |
| `nbd` | `feeds/nbd.xml` | yes | 200 | 50 | 2027-01-01T16:02:28Z | 0.3 | no | no | 33.7s | 2027-01-01T22:54:14Z | - |
| `nbd-332` | `feeds/nbd-332.xml` | yes | 200 | 20 | 2027-01-01T15:47:06Z | 0.3 | no | no | 17.8s | 2027-01-01T22:54:14Z | - |
| `paulgraham-articles` | `feeds/paulgraham-articles.xml` | yes | 200 | 30 | - | - | no | no | 14.3s | 2027-01-01T22:54:14Z | - |
| `pingwest-status` | `feeds/pingwest-status.xml` | yes | 200 | 31 | 2027-01-01T14:15:02Z | 0.4 | no | no | 6.0s | 2027-01-01T22:54:14Z | - |
| `sina-finance-china` | `feeds/sina-finance-china.xml` | yes | 200 | 50 | 2027-01-01T22:51:01Z | 0.0 | no | no | 23.9s | 2027-01-01T22:54:14Z | - |
| `sina-finance-rollnews` | `feeds/sina-finance-rollnews.xml` | NO | 503 | 50 | 2027-01-01T01:18:21Z | 0.9 | YES | YES | 18.6s | 2027-01-01T01:20:05Z | HTTP 503 |
| `sina-finance-stock-usstock` | `feeds/sina-finance-stock-usstock.xml` | yes | 200 | 20 | 2027-01-01T22:31:05Z | 0.0 | no | no | 10.2s | 2027-01-01T22:54:14Z | - |
| `stcn-article-list-kx` | `feeds/stcn-article-list-kx.xml` | yes | 200 | 30 | 2027-01-01T14:57:00Z | 0.3 | no | no | 15.7s | 2027-01-01T22:54:14Z | - |
| `stcn-article-list-yw` | `feeds/stcn-article-list-yw.xml` | yes | 200 | 10 | 2027-01-01T09:32:00Z | 0.6 | no | no | 3.1s | 2027-01-01T22:54:14Z | - |
| `thepaper-featured` | `feeds/thepaper-featured.xml` | yes | 200 | 21 | 2027-01-01T22:45:49Z | 0.0 | no | no | 7.8s | 2027-01-01T22:54:14Z | - |
| `tmtpost-nictation` | `feeds/tmtpost-nictation.xml` | yes | 200 | 40 | 2027-01-01T14:31:40Z | 0.3 | no | no | 1.9s | 2027-01-01T22:54:14Z | - |
| `wallstreetcn-hot` | `feeds/wallstreetcn-hot.xml` | yes | 200 | 10 | 2027-01-01T08:22:02Z | 0.6 | no | no | 5.8s | 2027-01-01T22:54:14Z | - |
| `wallstreetcn-live` | `feeds/wallstreetcn-live.xml` | yes | 200 | 100 | 2027-01-01T14:31:24Z | 0.3 | no | no | 0.9s | 2027-01-01T22:54:14Z | - |
| `wallstreetcn-news` | `feeds/wallstreetcn-news.xml` | yes | 200 | 29 | 2027-01-01T20:38:40Z | 0.1 | no | no | 16.0s | 2027-01-01T22:54:14Z | - |
| `xueqiu-hots` | `feeds/xueqiu-hots.xml` | yes | 200 | 10 | 2027-01-01T13:43:55Z | 0.4 | no | no | 6.2s | 2027-01-01T22:54:14Z | - |
| `xueqiu-today` | `feeds/xueqiu-today.xml` | yes | 200 | 15 | 2027-01-01T15:03:48Z | 0.3 | no | no | 5.8s | 2027-01-01T22:54:14Z | - |
| `yahoo-finance-latest-news` | `feeds/yahoo-finance-latest-news.xml` | yes | 200 | 20 | 2027-01-01T22:32:56Z | 0.0 | no | no | 9.9s | 2027-01-01T22:54:14Z | - |
| `yicai-brief` | `feeds/yicai-brief.xml` | yes | 200 | 50 | 2027-01-01T22:25:27Z | 0.0 | no | no | 2.3s | 2027-01-01T22:54:14Z | - |
| `yicai-latest` | `feeds/yicai-latest.xml` | yes | 200 | 30 | 2027-01-01T22:25:30Z | 0.0 | no | no | 16.2s | 2027-01-01T22:54:14Z | - |
| `yicai-news` | `feeds/yicai-news.xml` | yes | 200 | 30 | 2027-01-01T15:24:00Z | 0.3 | no | no | 16.5s | 2027-01-01T22:54:14Z | - |
| `zaobao-realtime-zfinance` | `feeds/zaobao-realtime-zfinance.xml` | yes | 200 | 27 | 2027-01-01T13:16:46Z | 0.4 | no | no | 9.9s | 2027-01-01T22:54:14Z | - |
| `zhitongcaijing` | `feeds/zhitongcaijing.xml` | yes | 200 | 20 | 2027-01-01T11:52:34Z | 0.5 | no | no | 22.0s | 2027-01-01T22:54:14Z | - |
