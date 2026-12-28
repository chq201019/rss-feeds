# RSSHub static feeds status

- Generated at: `2026-12-28T14:49:09Z`
- Workflow run: https://github.com/chq201019/rss-feeds/actions/runs/52318050507
- Routes: **54** total, **50** ok, **4** failed, **4** frozen, **1** stale-by-age (threshold default 30 days; see freshness.json)
- A failed route keeps the last good XML file; that file is **frozen**, never counted as a normal success.

## ⚠️ Alerts (frozen / stale)

- **FROZEN (fetch failed, retained previous file):** `fortunechina`, `gelonghui-home`, `gelonghui-hot-article`, `jiemian-lists-65`
- **STALE (latest entry older than threshold):** `meta-ai-blog`

| Type | Slug | File | Latest entry | Age (days) | Limit | Detail |
|---|---|---|---|---|---|---|
| FROZEN | `fortunechina` | `feeds/fortunechina.xml` | 2026-12-28T00:00:00Z | 0.6 | 30 | fetch failed: HTTP 503; frozen: fetch failed (HTTP 503), previous file retained |
| FROZEN | `gelonghui-home` | `feeds/gelonghui-home.xml` | 2026-12-27T23:18:50Z | 0.6 | 30 | fetch failed: TimeoutError: timed out; frozen: fetch failed (TimeoutError: timed out), previous file retained |
| FROZEN | `gelonghui-hot-article` | `feeds/gelonghui-hot-article.xml` | 2026-12-26T18:02:00Z | 1.9 | 30 | fetch failed: TimeoutError: timed out; frozen: fetch failed (TimeoutError: timed out), previous file retained |
| FROZEN | `jiemian-lists-65` | `feeds/jiemian-lists-65.xml` | 2026-12-28T04:42:30Z | 0.4 | 30 | fetch failed: HTTP 503; frozen: fetch failed (HTTP 503), previous file retained |
| STALE | `meta-ai-blog` | `feeds/meta-ai-blog.xml` | 2026-07-27T00:00:00Z | 154.6 | 30 | latest entry is 154.6 days old (> 30 days) |

## All routes

| Slug | File | OK | HTTP | Items | Latest entry | Age (d) | Frozen | Stale | Duration | Last success | Error |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `10jqka-realtimenews` | `feeds/10jqka-realtimenews.xml` | yes | 200 | 20 | 2026-12-28T14:42:43Z | 0.0 | no | no | 2.2s | 2026-12-28T14:49:09Z | - |
| `21caijing-channel-redian` | `feeds/21caijing-channel-redian.xml` | yes | 200 | 20 | 2026-12-28T14:34:11Z | 0.0 | no | no | 18.4s | 2026-12-28T14:49:09Z | - |
| `36kr-hot-list` | `feeds/36kr-hot-list.xml` | yes | 200 | 8 | 2026-12-28T08:18:52Z | 0.3 | no | no | 9.3s | 2026-12-28T14:49:09Z | - |
| `36kr-newsflashes` | `feeds/36kr-newsflashes.xml` | yes | 200 | 20 | 2026-12-28T13:03:42Z | 0.1 | no | no | 4.6s | 2026-12-28T14:49:09Z | - |
| `anthropic-news` | `feeds/anthropic-news.xml` | yes | 200 | 10 | 2026-12-21T00:00:00Z | 7.6 | no | no | 1.3s | 2026-12-28T14:49:09Z | - |
| `barronschina` | `feeds/barronschina.xml` | yes | 200 | 20 | 2026-12-28T14:41:00Z | 0.0 | no | no | 1.5s | 2026-12-28T14:49:09Z | - |
| `caixin-database` | `feeds/caixin-database.xml` | yes | 200 | 25 | 2026-12-28T08:30:58Z | 0.3 | no | no | 5.1s | 2026-12-28T14:49:09Z | - |
| `caixin-latest` | `feeds/caixin-latest.xml` | yes | 200 | 20 | 2026-12-28T14:15:22Z | 0.0 | no | no | 10.0s | 2026-12-28T14:49:09Z | - |
| `caixin-weekly` | `feeds/caixin-weekly.xml` | yes | 200 | 10 | 2026-12-28T00:00:00Z | 0.6 | no | no | 9.0s | 2026-12-28T14:49:09Z | - |
| `caixinglobal-latest` | `feeds/caixinglobal-latest.xml` | yes | 200 | 20 | 2026-12-28T14:25:23Z | 0.0 | no | no | 12.3s | 2026-12-28T14:49:09Z | - |
| `chinaventure-news` | `feeds/chinaventure-news.xml` | yes | 200 | 20 | 2026-12-28T09:37:45Z | 0.2 | no | no | 6.3s | 2026-12-28T14:49:09Z | - |
| `cls-depth-1000` | `feeds/cls-depth-1000.xml` | yes | 200 | 41 | 2026-12-28T14:06:19Z | 0.0 | no | no | 16.7s | 2026-12-28T14:49:09Z | - |
| `cls-hot` | `feeds/cls-hot.xml` | yes | 200 | 13 | 2026-12-28T13:19:51Z | 0.1 | no | no | 9.4s | 2026-12-28T14:49:09Z | - |
| `cls-telegraph` | `feeds/cls-telegraph.xml` | yes | 200 | 20 | 2026-12-28T14:42:30Z | 0.0 | no | no | 2.4s | 2026-12-28T14:49:09Z | - |
| `cyzone` | `feeds/cyzone.xml` | yes | 200 | 5 | 2026-12-28T12:01:12Z | 0.1 | no | no | 12.8s | 2026-12-28T14:49:09Z | - |
| `eastmoney-report-strategyreport` | `feeds/eastmoney-report-strategyreport.xml` | yes | 200 | 50 | 2026-12-27T16:00:00Z | 1.0 | no | no | 26.9s | 2026-12-28T14:49:09Z | - |
| `eeo-kuaixun` | `feeds/eeo-kuaixun.xml` | yes | 200 | 50 | 2026-12-24T08:11:00Z | 4.3 | no | no | 34.7s | 2026-12-28T14:49:09Z | - |
| `fortunechina` | `feeds/fortunechina.xml` | NO | 503 | 15 | 2026-12-28T00:00:00Z | 0.6 | YES | YES | 3.6s | 2026-12-27T23:43:22Z | HTTP 503 |
| `geekpark` | `feeds/geekpark.xml` | yes | 200 | 20 | 2026-12-28T10:43:24Z | 0.2 | no | no | 25.4s | 2026-12-28T14:49:09Z | - |
| `gelonghui-home` | `feeds/gelonghui-home.xml` | NO | - | 12 | 2026-12-27T23:18:50Z | 0.6 | YES | YES | 90.0s | 2026-12-27T23:43:22Z | TimeoutError: timed out |
| `gelonghui-hot-article` | `feeds/gelonghui-hot-article.xml` | NO | - | 10 | 2026-12-26T18:02:00Z | 1.9 | YES | YES | 90.1s | 2026-12-27T23:43:22Z | TimeoutError: timed out |
| `gelonghui-live` | `feeds/gelonghui-live.xml` | yes | 200 | 15 | 2026-12-28T14:43:28Z | 0.0 | no | no | 1.2s | 2026-12-28T14:49:09Z | - |
| `guokr-scientific` | `feeds/guokr-scientific.xml` | yes | 200 | 10 | 2026-12-28T09:15:03Z | 0.2 | no | no | 6.8s | 2026-12-28T14:49:09Z | - |
| `huxiu-article` | `feeds/huxiu-article.xml` | yes | 200 | 20 | 2026-12-28T14:33:16Z | 0.0 | no | no | 6.5s | 2026-12-28T14:49:09Z | - |
| `huxiu-moment` | `feeds/huxiu-moment.xml` | yes | 200 | 20 | 2026-12-28T14:45:07Z | 0.0 | no | no | 1.4s | 2026-12-28T14:49:09Z | - |
| `jiemian-lists-65` | `feeds/jiemian-lists-65.xml` | NO | 503 | 9 | 2026-12-28T04:42:30Z | 0.4 | YES | YES | 38.2s | 2026-12-28T05:31:07Z | HTTP 503 |
| `jin10` | `feeds/jin10.xml` | yes | 200 | 20 | 2026-12-28T14:43:31Z | 0.0 | no | no | 1.4s | 2026-12-28T14:49:09Z | - |
| `jin10-category-36` | `feeds/jin10-category-36.xml` | yes | 200 | 97 | 2026-12-28T14:41:21Z | 0.0 | no | no | 1.8s | 2026-12-28T14:49:09Z | - |
| `jisilu-explore` | `feeds/jisilu-explore.xml` | yes | 200 | 29 | 2026-12-28T13:59:00Z | 0.0 | no | no | 7.6s | 2026-12-28T14:49:09Z | - |
| `juejin-trending-ai-monthly` | `feeds/juejin-trending-ai-monthly.xml` | yes | 200 | 20 | 2026-12-22T17:41:14Z | 5.9 | no | no | 16.7s | 2026-12-28T14:49:09Z | - |
| `meta-ai-blog` | `feeds/meta-ai-blog.xml` | yes | 200 | 12 | 2026-07-27T00:00:00Z | 154.6 | no | YES | 3.6s | 2026-12-28T14:49:09Z | - |
| `mydrivers` | `feeds/mydrivers.xml` | yes | 200 | 20 | 2026-12-28T14:43:00Z | 0.0 | no | no | 11.0s | 2026-12-28T14:49:09Z | - |
| `nbd` | `feeds/nbd.xml` | yes | 200 | 50 | 2026-12-28T14:41:12Z | 0.0 | no | no | 34.2s | 2026-12-28T14:49:09Z | - |
| `nbd-332` | `feeds/nbd-332.xml` | yes | 200 | 20 | 2026-12-28T14:41:12Z | 0.0 | no | no | 15.1s | 2026-12-28T14:49:09Z | - |
| `paulgraham-articles` | `feeds/paulgraham-articles.xml` | yes | 200 | 30 | - | - | no | no | 13.5s | 2026-12-28T14:49:09Z | - |
| `pingwest-status` | `feeds/pingwest-status.xml` | yes | 200 | 31 | 2026-12-28T10:22:05Z | 0.2 | no | no | 2.2s | 2026-12-28T14:49:09Z | - |
| `sina-finance-china` | `feeds/sina-finance-china.xml` | yes | 200 | 50 | 2026-12-28T14:31:33Z | 0.0 | no | no | 30.5s | 2026-12-28T14:49:09Z | - |
| `sina-finance-rollnews` | `feeds/sina-finance-rollnews.xml` | yes | 200 | 50 | 2026-12-28T14:46:40Z | 0.0 | no | no | 26.0s | 2026-12-28T14:49:09Z | - |
| `sina-finance-stock-usstock` | `feeds/sina-finance-stock-usstock.xml` | yes | 200 | 20 | 2026-12-28T14:39:29Z | 0.0 | no | no | 13.5s | 2026-12-28T14:49:09Z | - |
| `stcn-article-list-kx` | `feeds/stcn-article-list-kx.xml` | yes | 200 | 30 | 2026-12-28T14:41:00Z | 0.0 | no | no | 20.9s | 2026-12-28T14:49:09Z | - |
| `stcn-article-list-yw` | `feeds/stcn-article-list-yw.xml` | yes | 200 | 10 | 2026-12-28T00:27:00Z | 0.6 | no | no | 4.0s | 2026-12-28T14:49:09Z | - |
| `thepaper-featured` | `feeds/thepaper-featured.xml` | yes | 200 | 21 | 2026-12-28T14:35:38Z | 0.0 | no | no | 6.3s | 2026-12-28T14:49:09Z | - |
| `tmtpost-nictation` | `feeds/tmtpost-nictation.xml` | yes | 200 | 40 | 2026-12-28T14:41:00Z | 0.0 | no | no | 2.0s | 2026-12-28T14:49:09Z | - |
| `wallstreetcn-hot` | `feeds/wallstreetcn-hot.xml` | yes | 200 | 10 | 2026-12-28T12:00:28Z | 0.1 | no | no | 4.6s | 2026-12-28T14:49:09Z | - |
| `wallstreetcn-live` | `feeds/wallstreetcn-live.xml` | yes | 200 | 100 | 2026-12-28T14:47:23Z | 0.0 | no | no | 1.5s | 2026-12-28T14:49:09Z | - |
| `wallstreetcn-news` | `feeds/wallstreetcn-news.xml` | yes | 200 | 27 | 2026-12-28T14:25:27Z | 0.0 | no | no | 10.9s | 2026-12-28T14:49:09Z | - |
| `xueqiu-hots` | `feeds/xueqiu-hots.xml` | yes | 200 | 10 | 2026-12-28T14:07:31Z | 0.0 | no | no | 6.6s | 2026-12-28T14:49:09Z | - |
| `xueqiu-today` | `feeds/xueqiu-today.xml` | yes | 200 | 12 | 2026-12-28T14:20:44Z | 0.0 | no | no | 7.0s | 2026-12-28T14:49:09Z | - |
| `yahoo-finance-latest-news` | `feeds/yahoo-finance-latest-news.xml` | yes | 200 | 20 | 2026-12-28T14:38:58Z | 0.0 | no | no | 8.4s | 2026-12-28T14:49:09Z | - |
| `yicai-brief` | `feeds/yicai-brief.xml` | yes | 200 | 50 | 2026-12-28T14:42:47Z | 0.0 | no | no | 4.5s | 2026-12-28T14:49:09Z | - |
| `yicai-latest` | `feeds/yicai-latest.xml` | yes | 200 | 30 | 2026-12-28T14:42:50Z | 0.0 | no | no | 15.7s | 2026-12-28T14:49:09Z | - |
| `yicai-news` | `feeds/yicai-news.xml` | yes | 200 | 30 | 2026-12-28T13:22:32Z | 0.1 | no | no | 17.1s | 2026-12-28T14:49:09Z | - |
| `zaobao-realtime-zfinance` | `feeds/zaobao-realtime-zfinance.xml` | yes | 200 | 27 | 2026-12-28T13:55:49Z | 0.0 | no | no | 6.7s | 2026-12-28T14:49:09Z | - |
| `zhitongcaijing` | `feeds/zhitongcaijing.xml` | yes | 200 | 20 | 2026-12-28T14:39:06Z | 0.0 | no | no | 19.1s | 2026-12-28T14:49:09Z | - |
