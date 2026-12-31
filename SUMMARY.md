# RSSHub static feeds status

- Generated at: `2026-12-31T12:03:30Z`
- Workflow run: https://github.com/chq201019/rss-feeds/actions/runs/52960578336
- Routes: **54** total, **53** ok, **1** failed, **1** frozen, **1** stale-by-age (threshold default 30 days; see freshness.json)
- A failed route keeps the last good XML file; that file is **frozen**, never counted as a normal success.

## ⚠️ Alerts (frozen / stale)

- **FROZEN (fetch failed, retained previous file):** `jiemian-lists-65`
- **STALE (latest entry older than threshold):** `meta-ai-blog`

| Type | Slug | File | Latest entry | Age (days) | Limit | Detail |
|---|---|---|---|---|---|---|
| FROZEN | `jiemian-lists-65` | `feeds/jiemian-lists-65.xml` | 2026-12-31T03:43:01Z | 0.3 | 30 | fetch failed: HTTP 503; frozen: fetch failed (HTTP 503), previous file retained |
| STALE | `meta-ai-blog` | `feeds/meta-ai-blog.xml` | 2026-07-27T00:00:00Z | 157.5 | 30 | latest entry is 157.5 days old (> 30 days) |

## All routes

| Slug | File | OK | HTTP | Items | Latest entry | Age (d) | Frozen | Stale | Duration | Last success | Error |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `10jqka-realtimenews` | `feeds/10jqka-realtimenews.xml` | yes | 200 | 20 | 2026-12-31T11:54:55Z | 0.0 | no | no | 2.8s | 2026-12-31T12:03:30Z | - |
| `21caijing-channel-redian` | `feeds/21caijing-channel-redian.xml` | yes | 200 | 20 | 2026-12-31T11:40:00Z | 0.0 | no | no | 10.9s | 2026-12-31T12:03:30Z | - |
| `36kr-hot-list` | `feeds/36kr-hot-list.xml` | yes | 200 | 8 | 2026-12-31T07:55:29Z | 0.2 | no | no | 6.0s | 2026-12-31T12:03:30Z | - |
| `36kr-newsflashes` | `feeds/36kr-newsflashes.xml` | yes | 200 | 20 | 2026-12-31T11:54:10Z | 0.0 | no | no | 4.2s | 2026-12-31T12:03:30Z | - |
| `anthropic-news` | `feeds/anthropic-news.xml` | yes | 200 | 10 | 2026-12-21T00:00:00Z | 10.5 | no | no | 2.6s | 2026-12-31T12:03:30Z | - |
| `barronschina` | `feeds/barronschina.xml` | yes | 200 | 20 | 2026-12-31T11:57:30Z | 0.0 | no | no | 1.9s | 2026-12-31T12:03:30Z | - |
| `caixin-database` | `feeds/caixin-database.xml` | yes | 200 | 25 | 2026-12-31T10:02:32Z | 0.1 | no | no | 11.2s | 2026-12-31T12:03:30Z | - |
| `caixin-latest` | `feeds/caixin-latest.xml` | yes | 200 | 20 | 2026-12-31T11:51:27Z | 0.0 | no | no | 13.2s | 2026-12-31T12:03:30Z | - |
| `caixin-weekly` | `feeds/caixin-weekly.xml` | yes | 200 | 10 | 2026-12-28T00:00:00Z | 3.5 | no | no | 6.2s | 2026-12-31T12:03:30Z | - |
| `caixinglobal-latest` | `feeds/caixinglobal-latest.xml` | yes | 200 | 20 | 2026-12-31T09:50:15Z | 0.1 | no | no | 11.8s | 2026-12-31T12:03:30Z | - |
| `chinaventure-news` | `feeds/chinaventure-news.xml` | yes | 200 | 20 | 2026-12-31T08:36:43Z | 0.1 | no | no | 9.7s | 2026-12-31T12:03:30Z | - |
| `cls-depth-1000` | `feeds/cls-depth-1000.xml` | yes | 200 | 43 | 2026-12-31T11:59:26Z | 0.0 | no | no | 15.4s | 2026-12-31T12:03:30Z | - |
| `cls-hot` | `feeds/cls-hot.xml` | yes | 200 | 13 | 2026-12-31T11:37:50Z | 0.0 | no | no | 4.0s | 2026-12-31T12:03:30Z | - |
| `cls-telegraph` | `feeds/cls-telegraph.xml` | yes | 200 | 20 | 2026-12-31T11:56:06Z | 0.0 | no | no | 2.9s | 2026-12-31T12:03:30Z | - |
| `cyzone` | `feeds/cyzone.xml` | yes | 200 | 5 | 2026-12-31T11:59:28Z | 0.0 | no | no | 11.9s | 2026-12-31T12:03:30Z | - |
| `eastmoney-report-strategyreport` | `feeds/eastmoney-report-strategyreport.xml` | yes | 200 | 50 | 2026-12-30T16:00:00Z | 0.8 | no | no | 66.4s | 2026-12-31T12:03:30Z | - |
| `eeo-kuaixun` | `feeds/eeo-kuaixun.xml` | yes | 200 | 50 | 2026-12-29T02:43:03Z | 2.4 | no | no | 30.4s | 2026-12-31T12:03:30Z | - |
| `fortunechina` | `feeds/fortunechina.xml` | yes | 200 | 15 | 2026-12-31T00:00:00Z | 0.5 | no | no | 10.1s | 2026-12-31T12:03:30Z | - |
| `geekpark` | `feeds/geekpark.xml` | yes | 200 | 20 | 2026-12-31T11:57:09Z | 0.0 | no | no | 17.8s | 2026-12-31T12:03:30Z | - |
| `gelonghui-home` | `feeds/gelonghui-home.xml` | yes | 200 | 12 | 2026-12-31T11:33:47Z | 0.0 | no | no | 5.4s | 2026-12-31T12:03:30Z | - |
| `gelonghui-hot-article` | `feeds/gelonghui-hot-article.xml` | yes | 200 | 10 | 2026-12-31T03:01:32Z | 0.4 | no | no | 4.1s | 2026-12-31T12:03:30Z | - |
| `gelonghui-live` | `feeds/gelonghui-live.xml` | yes | 200 | 15 | 2026-12-31T11:59:42Z | 0.0 | no | no | 1.3s | 2026-12-31T12:03:30Z | - |
| `guokr-scientific` | `feeds/guokr-scientific.xml` | yes | 200 | 10 | 2026-12-31T10:15:08Z | 0.1 | no | no | 4.3s | 2026-12-31T12:03:30Z | - |
| `huxiu-article` | `feeds/huxiu-article.xml` | yes | 200 | 20 | 2026-12-31T11:54:32Z | 0.0 | no | no | 6.9s | 2026-12-31T12:03:30Z | - |
| `huxiu-moment` | `feeds/huxiu-moment.xml` | yes | 200 | 20 | 2026-12-31T12:00:36Z | 0.0 | no | no | 3.1s | 2026-12-31T12:03:30Z | - |
| `jiemian-lists-65` | `feeds/jiemian-lists-65.xml` | NO | 503 | 9 | 2026-12-31T03:43:01Z | 0.3 | YES | YES | 35.2s | 2026-12-31T03:52:09Z | HTTP 503 |
| `jin10` | `feeds/jin10.xml` | yes | 200 | 20 | 2026-12-31T12:00:50Z | 0.0 | no | no | 5.8s | 2026-12-31T12:03:30Z | - |
| `jin10-category-36` | `feeds/jin10-category-36.xml` | yes | 200 | 91 | 2026-12-31T12:00:10Z | 0.0 | no | no | 2.7s | 2026-12-31T12:03:30Z | - |
| `jisilu-explore` | `feeds/jisilu-explore.xml` | yes | 200 | 25 | 2026-12-31T10:57:00Z | 0.0 | no | no | 6.1s | 2026-12-31T12:03:30Z | - |
| `juejin-trending-ai-monthly` | `feeds/juejin-trending-ai-monthly.xml` | yes | 200 | 20 | 2026-12-22T17:41:14Z | 8.8 | no | no | 10.1s | 2026-12-31T12:03:30Z | - |
| `meta-ai-blog` | `feeds/meta-ai-blog.xml` | yes | 200 | 12 | 2026-07-27T00:00:00Z | 157.5 | no | YES | 1.5s | 2026-12-31T12:03:30Z | - |
| `mydrivers` | `feeds/mydrivers.xml` | yes | 200 | 20 | 2026-12-31T12:01:00Z | 0.0 | no | no | 17.1s | 2026-12-31T12:03:30Z | - |
| `nbd` | `feeds/nbd.xml` | yes | 200 | 50 | 2026-12-31T12:00:01Z | 0.0 | no | no | 37.7s | 2026-12-31T12:03:30Z | - |
| `nbd-332` | `feeds/nbd-332.xml` | yes | 200 | 20 | 2026-12-31T12:00:15Z | 0.0 | no | no | 16.8s | 2026-12-31T12:03:30Z | - |
| `paulgraham-articles` | `feeds/paulgraham-articles.xml` | yes | 200 | 30 | - | - | no | no | 18.1s | 2026-12-31T12:03:30Z | - |
| `pingwest-status` | `feeds/pingwest-status.xml` | yes | 200 | 31 | 2026-12-31T09:13:51Z | 0.1 | no | no | 1.6s | 2026-12-31T12:03:30Z | - |
| `sina-finance-china` | `feeds/sina-finance-china.xml` | yes | 200 | 50 | 2026-12-31T12:01:49Z | 0.0 | no | no | 30.8s | 2026-12-31T12:03:30Z | - |
| `sina-finance-rollnews` | `feeds/sina-finance-rollnews.xml` | yes | 200 | 50 | 2026-12-31T11:59:58Z | 0.0 | no | no | 25.8s | 2026-12-31T12:03:30Z | - |
| `sina-finance-stock-usstock` | `feeds/sina-finance-stock-usstock.xml` | yes | 200 | 20 | 2026-12-31T11:58:32Z | 0.0 | no | no | 12.3s | 2026-12-31T12:03:30Z | - |
| `stcn-article-list-kx` | `feeds/stcn-article-list-kx.xml` | yes | 200 | 30 | 2026-12-31T12:00:00Z | 0.0 | no | no | 18.7s | 2026-12-31T12:03:30Z | - |
| `stcn-article-list-yw` | `feeds/stcn-article-list-yw.xml` | yes | 200 | 10 | 2026-12-31T11:45:00Z | 0.0 | no | no | 2.4s | 2026-12-31T12:03:30Z | - |
| `thepaper-featured` | `feeds/thepaper-featured.xml` | yes | 200 | 21 | 2026-12-31T12:00:15Z | 0.0 | no | no | 5.5s | 2026-12-31T12:03:30Z | - |
| `tmtpost-nictation` | `feeds/tmtpost-nictation.xml` | yes | 200 | 40 | 2026-12-31T12:02:55Z | 0.0 | no | no | 2.5s | 2026-12-31T12:03:30Z | - |
| `wallstreetcn-hot` | `feeds/wallstreetcn-hot.xml` | yes | 200 | 10 | 2026-12-31T03:25:05Z | 0.4 | no | no | 2.5s | 2026-12-31T12:03:30Z | - |
| `wallstreetcn-live` | `feeds/wallstreetcn-live.xml` | yes | 200 | 100 | 2026-12-31T11:59:32Z | 0.0 | no | no | 0.9s | 2026-12-31T12:03:30Z | - |
| `wallstreetcn-news` | `feeds/wallstreetcn-news.xml` | yes | 200 | 25 | 2026-12-31T11:34:44Z | 0.0 | no | no | 12.7s | 2026-12-31T12:03:30Z | - |
| `xueqiu-hots` | `feeds/xueqiu-hots.xml` | yes | 200 | 9 | 2026-12-31T07:17:13Z | 0.2 | no | no | 4.4s | 2026-12-31T12:03:30Z | - |
| `xueqiu-today` | `feeds/xueqiu-today.xml` | yes | 200 | 14 | 2026-12-31T11:05:41Z | 0.0 | no | no | 4.0s | 2026-12-31T12:03:30Z | - |
| `yahoo-finance-latest-news` | `feeds/yahoo-finance-latest-news.xml` | yes | 200 | 20 | 2026-12-31T11:36:43Z | 0.0 | no | no | 8.9s | 2026-12-31T12:03:30Z | - |
| `yicai-brief` | `feeds/yicai-brief.xml` | yes | 200 | 50 | 2026-12-31T11:57:07Z | 0.0 | no | no | 1.9s | 2026-12-31T12:03:30Z | - |
| `yicai-latest` | `feeds/yicai-latest.xml` | yes | 200 | 30 | 2026-12-31T11:57:10Z | 0.0 | no | no | 14.1s | 2026-12-31T12:03:30Z | - |
| `yicai-news` | `feeds/yicai-news.xml` | yes | 200 | 30 | 2026-12-31T11:51:17Z | 0.0 | no | no | 14.4s | 2026-12-31T12:03:30Z | - |
| `zaobao-realtime-zfinance` | `feeds/zaobao-realtime-zfinance.xml` | yes | 200 | 27 | 2026-12-31T11:56:35Z | 0.0 | no | no | 8.0s | 2026-12-31T12:03:30Z | - |
| `zhitongcaijing` | `feeds/zhitongcaijing.xml` | yes | 200 | 20 | 2026-12-31T12:00:16Z | 0.0 | no | no | 16.9s | 2026-12-31T12:03:30Z | - |
