# RSSHub static feeds status

- Generated at: `2026-12-29T00:10:30Z`
- Workflow run: https://github.com/chq201019/rss-feeds/actions/runs/52414127639
- Routes: **54** total, **52** ok, **2** failed, **2** frozen, **1** stale-by-age (threshold default 30 days; see freshness.json)
- A failed route keeps the last good XML file; that file is **frozen**, never counted as a normal success.

## ⚠️ Alerts (frozen / stale)

- **FROZEN (fetch failed, retained previous file):** `fortunechina`, `sina-finance-rollnews`
- **STALE (latest entry older than threshold):** `meta-ai-blog`

| Type | Slug | File | Latest entry | Age (days) | Limit | Detail |
|---|---|---|---|---|---|---|
| FROZEN | `fortunechina` | `feeds/fortunechina.xml` | 2026-12-28T00:00:00Z | 1.0 | 30 | fetch failed: HTTP 503; frozen: fetch failed (HTTP 503), previous file retained |
| FROZEN | `sina-finance-rollnews` | `feeds/sina-finance-rollnews.xml` | 2026-12-28T14:46:40Z | 0.4 | 30 | fetch failed: HTTP 503; frozen: fetch failed (HTTP 503), previous file retained |
| STALE | `meta-ai-blog` | `feeds/meta-ai-blog.xml` | 2026-07-27T00:00:00Z | 155.0 | 30 | latest entry is 155.0 days old (> 30 days) |

## All routes

| Slug | File | OK | HTTP | Items | Latest entry | Age (d) | Frozen | Stale | Duration | Last success | Error |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `10jqka-realtimenews` | `feeds/10jqka-realtimenews.xml` | yes | 200 | 20 | 2026-12-29T00:05:08Z | 0.0 | no | no | 2.4s | 2026-12-29T00:10:30Z | - |
| `21caijing-channel-redian` | `feeds/21caijing-channel-redian.xml` | yes | 200 | 20 | 2026-12-29T00:07:43Z | 0.0 | no | no | 27.1s | 2026-12-29T00:10:30Z | - |
| `36kr-hot-list` | `feeds/36kr-hot-list.xml` | yes | 200 | 8 | 2026-12-28T08:18:52Z | 0.7 | no | no | 10.9s | 2026-12-29T00:10:30Z | - |
| `36kr-newsflashes` | `feeds/36kr-newsflashes.xml` | yes | 200 | 20 | 2026-12-29T00:06:34Z | 0.0 | no | no | 2.9s | 2026-12-29T00:10:30Z | - |
| `anthropic-news` | `feeds/anthropic-news.xml` | yes | 200 | 10 | 2026-12-21T00:00:00Z | 8.0 | no | no | 1.5s | 2026-12-29T00:10:30Z | - |
| `barronschina` | `feeds/barronschina.xml` | yes | 200 | 20 | 2026-12-29T00:03:24Z | 0.0 | no | no | 1.0s | 2026-12-29T00:10:30Z | - |
| `caixin-database` | `feeds/caixin-database.xml` | yes | 200 | 25 | 2026-12-28T08:30:58Z | 0.7 | no | no | 9.0s | 2026-12-29T00:10:30Z | - |
| `caixin-latest` | `feeds/caixin-latest.xml` | yes | 200 | 20 | 2026-12-28T23:29:58Z | 0.0 | no | no | 13.2s | 2026-12-29T00:10:30Z | - |
| `caixin-weekly` | `feeds/caixin-weekly.xml` | yes | 200 | 10 | 2026-12-28T00:00:00Z | 1.0 | no | no | 7.7s | 2026-12-29T00:10:30Z | - |
| `caixinglobal-latest` | `feeds/caixinglobal-latest.xml` | yes | 200 | 20 | 2026-12-28T15:56:54Z | 0.3 | no | no | 10.2s | 2026-12-29T00:10:30Z | - |
| `chinaventure-news` | `feeds/chinaventure-news.xml` | yes | 200 | 20 | 2026-12-28T09:37:45Z | 0.6 | no | no | 9.5s | 2026-12-29T00:10:30Z | - |
| `cls-depth-1000` | `feeds/cls-depth-1000.xml` | yes | 200 | 46 | 2026-12-28T23:52:53Z | 0.0 | no | no | 15.6s | 2026-12-29T00:10:30Z | - |
| `cls-hot` | `feeds/cls-hot.xml` | yes | 200 | 13 | 2026-12-28T23:00:00Z | 0.0 | no | no | 9.8s | 2026-12-29T00:10:30Z | - |
| `cls-telegraph` | `feeds/cls-telegraph.xml` | yes | 200 | 20 | 2026-12-29T00:07:52Z | 0.0 | no | no | 1.4s | 2026-12-29T00:10:30Z | - |
| `cyzone` | `feeds/cyzone.xml` | yes | 200 | 5 | 2026-12-28T12:01:12Z | 0.5 | no | no | 13.5s | 2026-12-29T00:10:30Z | - |
| `eastmoney-report-strategyreport` | `feeds/eastmoney-report-strategyreport.xml` | yes | 200 | 50 | 2026-12-28T16:00:00Z | 0.3 | no | no | 30.6s | 2026-12-29T00:10:30Z | - |
| `eeo-kuaixun` | `feeds/eeo-kuaixun.xml` | yes | 200 | 50 | 2026-12-24T08:11:00Z | 4.7 | no | no | 29.6s | 2026-12-29T00:10:30Z | - |
| `fortunechina` | `feeds/fortunechina.xml` | NO | 503 | 15 | 2026-12-28T00:00:00Z | 1.0 | YES | YES | 2.4s | 2026-12-27T23:43:22Z | HTTP 503 |
| `geekpark` | `feeds/geekpark.xml` | yes | 200 | 20 | 2026-12-28T16:34:27Z | 0.3 | no | no | 15.2s | 2026-12-29T00:10:30Z | - |
| `gelonghui-home` | `feeds/gelonghui-home.xml` | yes | 200 | 12 | 2026-12-28T23:54:34Z | 0.0 | no | no | 6.9s | 2026-12-29T00:10:30Z | - |
| `gelonghui-hot-article` | `feeds/gelonghui-hot-article.xml` | yes | 200 | 10 | 2026-12-28T16:49:00Z | 0.3 | no | no | 6.5s | 2026-12-29T00:10:30Z | - |
| `gelonghui-live` | `feeds/gelonghui-live.xml` | yes | 200 | 15 | 2026-12-29T00:03:21Z | 0.0 | no | no | 1.4s | 2026-12-29T00:10:30Z | - |
| `guokr-scientific` | `feeds/guokr-scientific.xml` | yes | 200 | 10 | 2026-12-28T09:15:03Z | 0.6 | no | no | 4.7s | 2026-12-29T00:10:30Z | - |
| `huxiu-article` | `feeds/huxiu-article.xml` | yes | 200 | 20 | 2026-12-29T00:08:35Z | 0.0 | no | no | 7.1s | 2026-12-29T00:10:30Z | - |
| `huxiu-moment` | `feeds/huxiu-moment.xml` | yes | 200 | 20 | 2026-12-29T00:06:43Z | 0.0 | no | no | 6.4s | 2026-12-29T00:10:30Z | - |
| `jiemian-lists-65` | `feeds/jiemian-lists-65.xml` | yes | 200 | 9 | 2026-12-29T00:05:00Z | 0.0 | no | no | 6.5s | 2026-12-29T00:10:30Z | - |
| `jin10` | `feeds/jin10.xml` | yes | 200 | 21 | 2026-12-29T00:06:15Z | 0.0 | no | no | 1.2s | 2026-12-29T00:10:30Z | - |
| `jin10-category-36` | `feeds/jin10-category-36.xml` | yes | 200 | 98 | 2026-12-29T00:08:35Z | 0.0 | no | no | 1.5s | 2026-12-29T00:10:30Z | - |
| `jisilu-explore` | `feeds/jisilu-explore.xml` | yes | 200 | 30 | 2026-12-28T23:31:00Z | 0.0 | no | no | 9.0s | 2026-12-29T00:10:30Z | - |
| `juejin-trending-ai-monthly` | `feeds/juejin-trending-ai-monthly.xml` | yes | 200 | 20 | 2026-12-22T17:41:14Z | 6.3 | no | no | 15.4s | 2026-12-29T00:10:30Z | - |
| `meta-ai-blog` | `feeds/meta-ai-blog.xml` | yes | 200 | 12 | 2026-07-27T00:00:00Z | 155.0 | no | YES | 2.5s | 2026-12-29T00:10:30Z | - |
| `mydrivers` | `feeds/mydrivers.xml` | yes | 200 | 20 | 2026-12-29T00:04:00Z | 0.0 | no | no | 14.4s | 2026-12-29T00:10:30Z | - |
| `nbd` | `feeds/nbd.xml` | yes | 200 | 50 | 2026-12-29T00:00:03Z | 0.0 | no | no | 39.5s | 2026-12-29T00:10:30Z | - |
| `nbd-332` | `feeds/nbd-332.xml` | yes | 200 | 20 | 2026-12-29T00:06:59Z | 0.0 | no | no | 18.5s | 2026-12-29T00:10:30Z | - |
| `paulgraham-articles` | `feeds/paulgraham-articles.xml` | yes | 200 | 30 | - | - | no | no | 16.3s | 2026-12-29T00:10:30Z | - |
| `pingwest-status` | `feeds/pingwest-status.xml` | yes | 200 | 31 | 2026-12-28T10:22:05Z | 0.6 | no | no | 1.9s | 2026-12-29T00:10:30Z | - |
| `sina-finance-china` | `feeds/sina-finance-china.xml` | yes | 200 | 50 | 2026-12-28T23:54:18Z | 0.0 | no | no | 27.0s | 2026-12-29T00:10:30Z | - |
| `sina-finance-rollnews` | `feeds/sina-finance-rollnews.xml` | NO | 503 | 50 | 2026-12-28T14:46:40Z | 0.4 | YES | YES | 17.0s | 2026-12-28T14:49:09Z | HTTP 503 |
| `sina-finance-stock-usstock` | `feeds/sina-finance-stock-usstock.xml` | yes | 200 | 20 | 2026-12-29T00:02:29Z | 0.0 | no | no | 15.5s | 2026-12-29T00:10:30Z | - |
| `stcn-article-list-kx` | `feeds/stcn-article-list-kx.xml` | yes | 200 | 30 | 2026-12-29T00:07:00Z | 0.0 | no | no | 12.3s | 2026-12-29T00:10:30Z | - |
| `stcn-article-list-yw` | `feeds/stcn-article-list-yw.xml` | yes | 200 | 10 | 2026-12-28T22:53:00Z | 0.1 | no | no | 3.4s | 2026-12-29T00:10:30Z | - |
| `thepaper-featured` | `feeds/thepaper-featured.xml` | yes | 200 | 21 | 2026-12-29T00:08:18Z | 0.0 | no | no | 5.2s | 2026-12-29T00:10:30Z | - |
| `tmtpost-nictation` | `feeds/tmtpost-nictation.xml` | yes | 200 | 40 | 2026-12-29T00:03:24Z | 0.0 | no | no | 1.5s | 2026-12-29T00:10:30Z | - |
| `wallstreetcn-hot` | `feeds/wallstreetcn-hot.xml` | yes | 200 | 10 | 2026-12-28T23:11:31Z | 0.0 | no | no | 5.2s | 2026-12-29T00:10:30Z | - |
| `wallstreetcn-live` | `feeds/wallstreetcn-live.xml` | yes | 200 | 100 | 2026-12-29T00:03:28Z | 0.0 | no | no | 1.3s | 2026-12-29T00:10:30Z | - |
| `wallstreetcn-news` | `feeds/wallstreetcn-news.xml` | yes | 200 | 26 | 2026-12-29T00:07:09Z | 0.0 | no | no | 11.8s | 2026-12-29T00:10:30Z | - |
| `xueqiu-hots` | `feeds/xueqiu-hots.xml` | yes | 200 | 10 | 2026-12-28T14:07:31Z | 0.4 | no | no | 5.9s | 2026-12-29T00:10:30Z | - |
| `xueqiu-today` | `feeds/xueqiu-today.xml` | yes | 200 | 15 | 2026-12-28T22:55:58Z | 0.1 | no | no | 6.5s | 2026-12-29T00:10:30Z | - |
| `yahoo-finance-latest-news` | `feeds/yahoo-finance-latest-news.xml` | yes | 200 | 20 | 2026-12-29T00:03:42Z | 0.0 | no | no | 9.3s | 2026-12-29T00:10:30Z | - |
| `yicai-brief` | `feeds/yicai-brief.xml` | yes | 200 | 50 | 2026-12-29T00:04:44Z | 0.0 | no | no | 2.6s | 2026-12-29T00:10:30Z | - |
| `yicai-latest` | `feeds/yicai-latest.xml` | yes | 200 | 30 | 2026-12-29T00:04:47Z | 0.0 | no | no | 12.7s | 2026-12-29T00:10:30Z | - |
| `yicai-news` | `feeds/yicai-news.xml` | yes | 200 | 30 | 2026-12-28T23:02:47Z | 0.0 | no | no | 15.0s | 2026-12-29T00:10:30Z | - |
| `zaobao-realtime-zfinance` | `feeds/zaobao-realtime-zfinance.xml` | yes | 200 | 27 | 2026-12-28T16:12:25Z | 0.3 | no | no | 7.7s | 2026-12-29T00:10:30Z | - |
| `zhitongcaijing` | `feeds/zhitongcaijing.xml` | yes | 200 | 20 | 2026-12-28T23:41:08Z | 0.0 | no | no | 16.4s | 2026-12-29T00:10:30Z | - |
