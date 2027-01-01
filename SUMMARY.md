# RSSHub static feeds status

- Generated at: `2027-01-01T08:51:27Z`
- Workflow run: https://github.com/chq201019/rss-feeds/actions/runs/53115220423
- Routes: **54** total, **52** ok, **2** failed, **2** frozen, **1** stale-by-age (threshold default 30 days; see freshness.json)
- A failed route keeps the last good XML file; that file is **frozen**, never counted as a normal success.

## ⚠️ Alerts (frozen / stale)

- **FROZEN (fetch failed, retained previous file):** `eeo-kuaixun`, `sina-finance-rollnews`
- **STALE (latest entry older than threshold):** `meta-ai-blog`

| Type | Slug | File | Latest entry | Age (days) | Limit | Detail |
|---|---|---|---|---|---|---|
| FROZEN | `eeo-kuaixun` | `feeds/eeo-kuaixun.xml` | 2026-12-29T10:47:07Z | 2.9 | 30 | fetch failed: HTTP 503; frozen: fetch failed (HTTP 503), previous file retained |
| FROZEN | `sina-finance-rollnews` | `feeds/sina-finance-rollnews.xml` | 2027-01-01T01:18:21Z | 0.3 | 30 | fetch failed: HTTP 503; frozen: fetch failed (HTTP 503), previous file retained |
| STALE | `meta-ai-blog` | `feeds/meta-ai-blog.xml` | 2026-07-27T00:00:00Z | 158.4 | 30 | latest entry is 158.4 days old (> 30 days) |

## All routes

| Slug | File | OK | HTTP | Items | Latest entry | Age (d) | Frozen | Stale | Duration | Last success | Error |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `10jqka-realtimenews` | `feeds/10jqka-realtimenews.xml` | yes | 200 | 20 | 2027-01-01T08:46:00Z | 0.0 | no | no | 1.8s | 2027-01-01T08:51:27Z | - |
| `21caijing-channel-redian` | `feeds/21caijing-channel-redian.xml` | yes | 200 | 20 | 2027-01-01T08:48:56Z | 0.0 | no | no | 31.8s | 2027-01-01T08:51:27Z | - |
| `36kr-hot-list` | `feeds/36kr-hot-list.xml` | yes | 200 | 8 | 2027-01-01T02:27:41Z | 0.3 | no | no | 6.0s | 2027-01-01T08:51:27Z | - |
| `36kr-newsflashes` | `feeds/36kr-newsflashes.xml` | yes | 200 | 20 | 2027-01-01T07:51:28Z | 0.0 | no | no | 4.6s | 2027-01-01T08:51:27Z | - |
| `anthropic-news` | `feeds/anthropic-news.xml` | yes | 200 | 10 | 2026-12-21T00:00:00Z | 11.4 | no | no | 2.2s | 2027-01-01T08:51:27Z | - |
| `barronschina` | `feeds/barronschina.xml` | yes | 200 | 20 | 2027-01-01T08:42:21Z | 0.0 | no | no | 1.2s | 2027-01-01T08:51:27Z | - |
| `caixin-database` | `feeds/caixin-database.xml` | yes | 200 | 25 | 2026-12-31T10:02:32Z | 1.0 | no | no | 4.7s | 2027-01-01T08:51:27Z | - |
| `caixin-latest` | `feeds/caixin-latest.xml` | yes | 200 | 20 | 2027-01-01T06:04:44Z | 0.1 | no | no | 8.7s | 2027-01-01T08:51:27Z | - |
| `caixin-weekly` | `feeds/caixin-weekly.xml` | yes | 200 | 10 | 2026-12-28T00:00:00Z | 4.4 | no | no | 5.8s | 2027-01-01T08:51:27Z | - |
| `caixinglobal-latest` | `feeds/caixinglobal-latest.xml` | yes | 200 | 20 | 2027-01-01T02:30:00Z | 0.3 | no | no | 7.8s | 2027-01-01T08:51:27Z | - |
| `chinaventure-news` | `feeds/chinaventure-news.xml` | yes | 200 | 20 | 2027-01-01T04:03:34Z | 0.2 | no | no | 6.6s | 2027-01-01T08:51:27Z | - |
| `cls-depth-1000` | `feeds/cls-depth-1000.xml` | yes | 200 | 49 | 2027-01-01T08:47:55Z | 0.0 | no | no | 15.3s | 2027-01-01T08:51:27Z | - |
| `cls-hot` | `feeds/cls-hot.xml` | yes | 200 | 13 | 2027-01-01T04:09:40Z | 0.2 | no | no | 9.0s | 2027-01-01T08:51:27Z | - |
| `cls-telegraph` | `feeds/cls-telegraph.xml` | yes | 200 | 20 | 2027-01-01T08:34:54Z | 0.0 | no | no | 1.3s | 2027-01-01T08:51:27Z | - |
| `cyzone` | `feeds/cyzone.xml` | yes | 200 | 5 | 2027-01-01T03:18:26Z | 0.2 | no | no | 12.2s | 2027-01-01T08:51:27Z | - |
| `eastmoney-report-strategyreport` | `feeds/eastmoney-report-strategyreport.xml` | yes | 200 | 50 | 2026-12-31T16:00:00Z | 0.7 | no | no | 32.3s | 2027-01-01T08:51:27Z | - |
| `eeo-kuaixun` | `feeds/eeo-kuaixun.xml` | NO | 503 | 50 | 2026-12-29T10:47:07Z | 2.9 | YES | YES | 13.7s | 2027-01-01T01:20:05Z | HTTP 503 |
| `fortunechina` | `feeds/fortunechina.xml` | yes | 200 | 15 | 2026-12-31T00:00:00Z | 1.4 | no | no | 14.3s | 2027-01-01T08:51:27Z | - |
| `geekpark` | `feeds/geekpark.xml` | yes | 200 | 20 | 2027-01-01T00:44:12Z | 0.3 | no | no | 12.9s | 2027-01-01T08:51:27Z | - |
| `gelonghui-home` | `feeds/gelonghui-home.xml` | yes | 200 | 12 | 2027-01-01T07:44:56Z | 0.0 | no | no | 2.5s | 2027-01-01T08:51:27Z | - |
| `gelonghui-hot-article` | `feeds/gelonghui-hot-article.xml` | yes | 200 | 10 | 2027-01-01T02:49:53Z | 0.3 | no | no | 2.5s | 2027-01-01T08:51:27Z | - |
| `gelonghui-live` | `feeds/gelonghui-live.xml` | yes | 200 | 15 | 2027-01-01T08:38:35Z | 0.0 | no | no | 1.9s | 2027-01-01T08:51:27Z | - |
| `guokr-scientific` | `feeds/guokr-scientific.xml` | yes | 200 | 10 | 2026-12-31T10:15:08Z | 0.9 | no | no | 3.9s | 2027-01-01T08:51:27Z | - |
| `huxiu-article` | `feeds/huxiu-article.xml` | yes | 200 | 20 | 2027-01-01T08:42:20Z | 0.0 | no | no | 7.0s | 2027-01-01T08:51:27Z | - |
| `huxiu-moment` | `feeds/huxiu-moment.xml` | yes | 200 | 20 | 2027-01-01T08:36:17Z | 0.0 | no | no | 4.9s | 2027-01-01T08:51:27Z | - |
| `jiemian-lists-65` | `feeds/jiemian-lists-65.xml` | yes | 200 | 9 | 2027-01-01T04:02:10Z | 0.2 | no | no | 8.7s | 2027-01-01T08:51:27Z | - |
| `jin10` | `feeds/jin10.xml` | yes | 200 | 20 | 2027-01-01T08:49:14Z | 0.0 | no | no | 2.7s | 2027-01-01T08:51:27Z | - |
| `jin10-category-36` | `feeds/jin10-category-36.xml` | yes | 200 | 82 | 2027-01-01T06:30:03Z | 0.1 | no | no | 1.2s | 2027-01-01T08:51:27Z | - |
| `jisilu-explore` | `feeds/jisilu-explore.xml` | yes | 200 | 29 | 2027-01-01T04:47:00Z | 0.2 | no | no | 7.9s | 2027-01-01T08:51:27Z | - |
| `juejin-trending-ai-monthly` | `feeds/juejin-trending-ai-monthly.xml` | yes | 200 | 20 | 2026-12-22T17:41:14Z | 9.6 | no | no | 15.5s | 2027-01-01T08:51:27Z | - |
| `meta-ai-blog` | `feeds/meta-ai-blog.xml` | yes | 200 | 12 | 2026-07-27T00:00:00Z | 158.4 | no | YES | 3.0s | 2027-01-01T08:51:27Z | - |
| `mydrivers` | `feeds/mydrivers.xml` | yes | 200 | 20 | 2027-01-01T08:37:00Z | 0.0 | no | no | 12.3s | 2027-01-01T08:51:27Z | - |
| `nbd` | `feeds/nbd.xml` | yes | 200 | 50 | 2027-01-01T08:35:56Z | 0.0 | no | no | 31.8s | 2027-01-01T08:51:27Z | - |
| `nbd-332` | `feeds/nbd-332.xml` | yes | 200 | 20 | 2027-01-01T08:35:56Z | 0.0 | no | no | 13.6s | 2027-01-01T08:51:27Z | - |
| `paulgraham-articles` | `feeds/paulgraham-articles.xml` | yes | 200 | 30 | - | - | no | no | 14.7s | 2027-01-01T08:51:27Z | - |
| `pingwest-status` | `feeds/pingwest-status.xml` | yes | 200 | 31 | 2026-12-31T09:13:51Z | 1.0 | no | no | 2.4s | 2027-01-01T08:51:27Z | - |
| `sina-finance-china` | `feeds/sina-finance-china.xml` | yes | 200 | 50 | 2027-01-01T08:49:59Z | 0.0 | no | no | 21.6s | 2027-01-01T08:51:27Z | - |
| `sina-finance-rollnews` | `feeds/sina-finance-rollnews.xml` | NO | 503 | 50 | 2027-01-01T01:18:21Z | 0.3 | YES | YES | 9.1s | 2027-01-01T01:20:05Z | HTTP 503 |
| `sina-finance-stock-usstock` | `feeds/sina-finance-stock-usstock.xml` | yes | 200 | 20 | 2027-01-01T08:12:48Z | 0.0 | no | no | 10.5s | 2027-01-01T08:51:27Z | - |
| `stcn-article-list-kx` | `feeds/stcn-article-list-kx.xml` | yes | 200 | 30 | 2027-01-01T08:28:00Z | 0.0 | no | no | 15.1s | 2027-01-01T08:51:27Z | - |
| `stcn-article-list-yw` | `feeds/stcn-article-list-yw.xml` | yes | 200 | 10 | 2027-01-01T05:46:00Z | 0.1 | no | no | 2.6s | 2027-01-01T08:51:27Z | - |
| `thepaper-featured` | `feeds/thepaper-featured.xml` | yes | 200 | 21 | 2027-01-01T08:15:33Z | 0.0 | no | no | 9.4s | 2027-01-01T08:51:27Z | - |
| `tmtpost-nictation` | `feeds/tmtpost-nictation.xml` | yes | 200 | 40 | 2027-01-01T08:42:21Z | 0.0 | no | no | 1.6s | 2027-01-01T08:51:27Z | - |
| `wallstreetcn-hot` | `feeds/wallstreetcn-hot.xml` | yes | 200 | 10 | 2027-01-01T05:49:22Z | 0.1 | no | no | 6.3s | 2027-01-01T08:51:27Z | - |
| `wallstreetcn-live` | `feeds/wallstreetcn-live.xml` | yes | 200 | 100 | 2027-01-01T08:28:49Z | 0.0 | no | no | 0.7s | 2027-01-01T08:51:27Z | - |
| `wallstreetcn-news` | `feeds/wallstreetcn-news.xml` | yes | 200 | 29 | 2027-01-01T08:29:22Z | 0.0 | no | no | 12.9s | 2027-01-01T08:51:27Z | - |
| `xueqiu-hots` | `feeds/xueqiu-hots.xml` | yes | 200 | 8 | 2027-01-01T00:28:08Z | 0.3 | no | no | 5.3s | 2027-01-01T08:51:27Z | - |
| `xueqiu-today` | `feeds/xueqiu-today.xml` | yes | 200 | 12 | 2027-01-01T08:05:10Z | 0.0 | no | no | 3.1s | 2027-01-01T08:51:27Z | - |
| `yahoo-finance-latest-news` | `feeds/yahoo-finance-latest-news.xml` | yes | 200 | 20 | 2027-01-01T08:08:32Z | 0.0 | no | no | 7.6s | 2027-01-01T08:51:27Z | - |
| `yicai-brief` | `feeds/yicai-brief.xml` | yes | 200 | 50 | 2027-01-01T08:38:34Z | 0.0 | no | no | 1.3s | 2027-01-01T08:51:27Z | - |
| `yicai-latest` | `feeds/yicai-latest.xml` | yes | 200 | 30 | 2027-01-01T08:38:37Z | 0.0 | no | no | 13.5s | 2027-01-01T08:51:27Z | - |
| `yicai-news` | `feeds/yicai-news.xml` | yes | 200 | 30 | 2027-01-01T08:18:20Z | 0.0 | no | no | 16.5s | 2027-01-01T08:51:27Z | - |
| `zaobao-realtime-zfinance` | `feeds/zaobao-realtime-zfinance.xml` | yes | 200 | 27 | 2027-01-01T07:51:05Z | 0.0 | no | no | 9.2s | 2027-01-01T08:51:27Z | - |
| `zhitongcaijing` | `feeds/zhitongcaijing.xml` | yes | 200 | 20 | 2027-01-01T07:58:06Z | 0.0 | no | no | 18.6s | 2027-01-01T08:51:27Z | - |
