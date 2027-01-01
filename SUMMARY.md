# RSSHub static feeds status

- Generated at: `2027-01-01T01:20:05Z`
- Workflow run: https://github.com/chq201019/rss-feeds/actions/runs/53067913394
- Routes: **54** total, **53** ok, **1** failed, **1** frozen, **1** stale-by-age (threshold default 30 days; see freshness.json)
- A failed route keeps the last good XML file; that file is **frozen**, never counted as a normal success.

## ⚠️ Alerts (frozen / stale)

- **FROZEN (fetch failed, retained previous file):** `geekpark`
- **STALE (latest entry older than threshold):** `meta-ai-blog`

| Type | Slug | File | Latest entry | Age (days) | Limit | Detail |
|---|---|---|---|---|---|---|
| FROZEN | `geekpark` | `feeds/geekpark.xml` | 2026-12-31T11:57:09Z | 0.6 | 30 | fetch failed: HTTP 503; frozen: fetch failed (HTTP 503), previous file retained |
| STALE | `meta-ai-blog` | `feeds/meta-ai-blog.xml` | 2026-07-27T00:00:00Z | 158.1 | 30 | latest entry is 158.1 days old (> 30 days) |

## All routes

| Slug | File | OK | HTTP | Items | Latest entry | Age (d) | Frozen | Stale | Duration | Last success | Error |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `10jqka-realtimenews` | `feeds/10jqka-realtimenews.xml` | yes | 200 | 20 | 2027-01-01T01:13:55Z | 0.0 | no | no | 2.4s | 2027-01-01T01:20:05Z | - |
| `21caijing-channel-redian` | `feeds/21caijing-channel-redian.xml` | yes | 200 | 20 | 2027-01-01T01:00:00Z | 0.0 | no | no | 31.9s | 2027-01-01T01:20:05Z | - |
| `36kr-hot-list` | `feeds/36kr-hot-list.xml` | yes | 200 | 8 | 2026-12-31T12:38:00Z | 0.5 | no | no | 8.4s | 2027-01-01T01:20:05Z | - |
| `36kr-newsflashes` | `feeds/36kr-newsflashes.xml` | yes | 200 | 20 | 2027-01-01T01:10:24Z | 0.0 | no | no | 5.5s | 2027-01-01T01:20:05Z | - |
| `anthropic-news` | `feeds/anthropic-news.xml` | yes | 200 | 10 | 2026-12-21T00:00:00Z | 11.1 | no | no | 1.3s | 2027-01-01T01:20:05Z | - |
| `barronschina` | `feeds/barronschina.xml` | yes | 200 | 20 | 2027-01-01T01:15:42Z | 0.0 | no | no | 1.0s | 2027-01-01T01:20:05Z | - |
| `caixin-database` | `feeds/caixin-database.xml` | yes | 200 | 25 | 2026-12-31T10:02:32Z | 0.6 | no | no | 9.8s | 2027-01-01T01:20:05Z | - |
| `caixin-latest` | `feeds/caixin-latest.xml` | yes | 200 | 20 | 2027-01-01T00:37:55Z | 0.0 | no | no | 11.9s | 2027-01-01T01:20:05Z | - |
| `caixin-weekly` | `feeds/caixin-weekly.xml` | yes | 200 | 10 | 2026-12-28T00:00:00Z | 4.1 | no | no | 6.7s | 2027-01-01T01:20:05Z | - |
| `caixinglobal-latest` | `feeds/caixinglobal-latest.xml` | yes | 200 | 20 | 2026-12-31T17:22:53Z | 0.3 | no | no | 7.2s | 2027-01-01T01:20:05Z | - |
| `chinaventure-news` | `feeds/chinaventure-news.xml` | yes | 200 | 20 | 2026-12-31T08:36:43Z | 0.7 | no | no | 13.0s | 2027-01-01T01:20:05Z | - |
| `cls-depth-1000` | `feeds/cls-depth-1000.xml` | yes | 200 | 44 | 2027-01-01T01:15:54Z | 0.0 | no | no | 15.0s | 2027-01-01T01:20:05Z | - |
| `cls-hot` | `feeds/cls-hot.xml` | yes | 200 | 13 | 2027-01-01T00:26:29Z | 0.0 | no | no | 11.8s | 2027-01-01T01:20:05Z | - |
| `cls-telegraph` | `feeds/cls-telegraph.xml` | yes | 200 | 20 | 2027-01-01T01:00:15Z | 0.0 | no | no | 1.9s | 2027-01-01T01:20:05Z | - |
| `cyzone` | `feeds/cyzone.xml` | yes | 200 | 5 | 2026-12-31T12:12:21Z | 0.5 | no | no | 15.0s | 2027-01-01T01:20:05Z | - |
| `eastmoney-report-strategyreport` | `feeds/eastmoney-report-strategyreport.xml` | yes | 200 | 50 | 2026-12-30T16:00:00Z | 1.4 | no | no | 25.0s | 2027-01-01T01:20:05Z | - |
| `eeo-kuaixun` | `feeds/eeo-kuaixun.xml` | yes | 200 | 50 | 2026-12-29T10:47:07Z | 2.6 | no | no | 29.6s | 2027-01-01T01:20:05Z | - |
| `fortunechina` | `feeds/fortunechina.xml` | yes | 200 | 15 | 2026-12-31T00:00:00Z | 1.1 | no | no | 7.0s | 2027-01-01T01:20:05Z | - |
| `geekpark` | `feeds/geekpark.xml` | NO | 503 | 20 | 2026-12-31T11:57:09Z | 0.6 | YES | YES | 33.5s | 2026-12-31T19:49:28Z | HTTP 503 |
| `gelonghui-home` | `feeds/gelonghui-home.xml` | yes | 200 | 12 | 2027-01-01T00:26:53Z | 0.0 | no | no | 4.0s | 2027-01-01T01:20:05Z | - |
| `gelonghui-hot-article` | `feeds/gelonghui-hot-article.xml` | yes | 200 | 10 | 2026-12-31T11:33:00Z | 0.6 | no | no | 7.8s | 2027-01-01T01:20:05Z | - |
| `gelonghui-live` | `feeds/gelonghui-live.xml` | yes | 200 | 15 | 2027-01-01T01:00:55Z | 0.0 | no | no | 1.1s | 2027-01-01T01:20:05Z | - |
| `guokr-scientific` | `feeds/guokr-scientific.xml` | yes | 200 | 10 | 2026-12-31T10:15:08Z | 0.6 | no | no | 4.8s | 2027-01-01T01:20:05Z | - |
| `huxiu-article` | `feeds/huxiu-article.xml` | yes | 200 | 20 | 2027-01-01T01:08:51Z | 0.0 | no | no | 7.9s | 2027-01-01T01:20:05Z | - |
| `huxiu-moment` | `feeds/huxiu-moment.xml` | yes | 200 | 20 | 2027-01-01T00:58:17Z | 0.0 | no | no | 1.7s | 2027-01-01T01:20:05Z | - |
| `jiemian-lists-65` | `feeds/jiemian-lists-65.xml` | yes | 200 | 9 | 2026-12-31T12:14:45Z | 0.5 | no | no | 11.4s | 2027-01-01T01:20:05Z | - |
| `jin10` | `feeds/jin10.xml` | yes | 200 | 21 | 2027-01-01T01:15:59Z | 0.0 | no | no | 3.7s | 2027-01-01T01:20:05Z | - |
| `jin10-category-36` | `feeds/jin10-category-36.xml` | yes | 200 | 86 | 2027-01-01T00:02:31Z | 0.1 | no | no | 1.6s | 2027-01-01T01:20:05Z | - |
| `jisilu-explore` | `feeds/jisilu-explore.xml` | yes | 200 | 30 | 2026-12-31T23:49:00Z | 0.1 | no | no | 9.6s | 2027-01-01T01:20:05Z | - |
| `juejin-trending-ai-monthly` | `feeds/juejin-trending-ai-monthly.xml` | yes | 200 | 20 | 2026-12-22T17:41:14Z | 9.3 | no | no | 11.5s | 2027-01-01T01:20:05Z | - |
| `meta-ai-blog` | `feeds/meta-ai-blog.xml` | yes | 200 | 12 | 2026-07-27T00:00:00Z | 158.1 | no | YES | 1.8s | 2027-01-01T01:20:05Z | - |
| `mydrivers` | `feeds/mydrivers.xml` | yes | 200 | 20 | 2027-01-01T01:07:00Z | 0.0 | no | no | 12.5s | 2027-01-01T01:20:05Z | - |
| `nbd` | `feeds/nbd.xml` | yes | 200 | 50 | 2027-01-01T00:23:16Z | 0.0 | no | no | 36.4s | 2027-01-01T01:20:05Z | - |
| `nbd-332` | `feeds/nbd-332.xml` | yes | 200 | 20 | 2027-01-01T00:46:47Z | 0.0 | no | no | 19.1s | 2027-01-01T01:20:05Z | - |
| `paulgraham-articles` | `feeds/paulgraham-articles.xml` | yes | 200 | 30 | - | - | no | no | 16.8s | 2027-01-01T01:20:05Z | - |
| `pingwest-status` | `feeds/pingwest-status.xml` | yes | 200 | 31 | 2026-12-31T09:13:51Z | 0.7 | no | no | 2.0s | 2027-01-01T01:20:05Z | - |
| `sina-finance-china` | `feeds/sina-finance-china.xml` | yes | 200 | 50 | 2027-01-01T01:18:17Z | 0.0 | no | no | 26.9s | 2027-01-01T01:20:05Z | - |
| `sina-finance-rollnews` | `feeds/sina-finance-rollnews.xml` | yes | 200 | 50 | 2027-01-01T01:18:21Z | 0.0 | no | no | 20.5s | 2027-01-01T01:20:05Z | - |
| `sina-finance-stock-usstock` | `feeds/sina-finance-stock-usstock.xml` | yes | 200 | 20 | 2027-01-01T01:01:15Z | 0.0 | no | no | 14.3s | 2027-01-01T01:20:05Z | - |
| `stcn-article-list-kx` | `feeds/stcn-article-list-kx.xml` | yes | 200 | 30 | 2027-01-01T01:00:00Z | 0.0 | no | no | 13.0s | 2027-01-01T01:20:05Z | - |
| `stcn-article-list-yw` | `feeds/stcn-article-list-yw.xml` | yes | 200 | 10 | 2027-01-01T00:18:00Z | 0.0 | no | no | 3.2s | 2027-01-01T01:20:05Z | - |
| `thepaper-featured` | `feeds/thepaper-featured.xml` | yes | 200 | 21 | 2027-01-01T01:16:07Z | 0.0 | no | no | 6.2s | 2027-01-01T01:20:05Z | - |
| `tmtpost-nictation` | `feeds/tmtpost-nictation.xml` | yes | 200 | 40 | 2027-01-01T01:15:42Z | 0.0 | no | no | 3.0s | 2027-01-01T01:20:05Z | - |
| `wallstreetcn-hot` | `feeds/wallstreetcn-hot.xml` | yes | 200 | 10 | 2026-12-31T23:30:41Z | 0.1 | no | no | 9.0s | 2027-01-01T01:20:05Z | - |
| `wallstreetcn-live` | `feeds/wallstreetcn-live.xml` | yes | 200 | 100 | 2027-01-01T01:05:01Z | 0.0 | no | no | 2.1s | 2027-01-01T01:20:05Z | - |
| `wallstreetcn-news` | `feeds/wallstreetcn-news.xml` | yes | 200 | 26 | 2027-01-01T01:12:15Z | 0.0 | no | no | 16.0s | 2027-01-01T01:20:05Z | - |
| `xueqiu-hots` | `feeds/xueqiu-hots.xml` | yes | 200 | 10 | 2026-12-31T21:11:13Z | 0.2 | no | no | 5.5s | 2027-01-01T01:20:05Z | - |
| `xueqiu-today` | `feeds/xueqiu-today.xml` | yes | 200 | 15 | 2027-01-01T00:30:48Z | 0.0 | no | no | 6.3s | 2027-01-01T01:20:05Z | - |
| `yahoo-finance-latest-news` | `feeds/yahoo-finance-latest-news.xml` | yes | 200 | 20 | 2027-01-01T01:05:37Z | 0.0 | no | no | 10.7s | 2027-01-01T01:20:05Z | - |
| `yicai-brief` | `feeds/yicai-brief.xml` | yes | 200 | 50 | 2027-01-01T01:01:30Z | 0.0 | no | no | 2.7s | 2027-01-01T01:20:05Z | - |
| `yicai-latest` | `feeds/yicai-latest.xml` | yes | 200 | 30 | 2027-01-01T01:01:33Z | 0.0 | no | no | 16.6s | 2027-01-01T01:20:05Z | - |
| `yicai-news` | `feeds/yicai-news.xml` | yes | 200 | 30 | 2027-01-01T00:25:55Z | 0.0 | no | no | 16.9s | 2027-01-01T01:20:05Z | - |
| `zaobao-realtime-zfinance` | `feeds/zaobao-realtime-zfinance.xml` | yes | 200 | 27 | 2026-12-31T23:00:00Z | 0.1 | no | no | 8.8s | 2027-01-01T01:20:05Z | - |
| `zhitongcaijing` | `feeds/zhitongcaijing.xml` | yes | 200 | 20 | 2027-01-01T01:02:03Z | 0.0 | no | no | 19.9s | 2027-01-01T01:20:05Z | - |
