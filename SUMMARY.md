# RSSHub static feeds status

- Generated at: `2026-12-28T05:31:07Z`
- Workflow run: https://github.com/chq201019/rss-feeds/actions/runs/52231306770
- Routes: **54** total, **50** ok, **4** failed, **4** frozen, **1** stale-by-age (threshold default 30 days; see freshness.json)
- A failed route keeps the last good XML file; that file is **frozen**, never counted as a normal success.

## ⚠️ Alerts (frozen / stale)

- **FROZEN (fetch failed, retained previous file):** `21caijing-channel-redian`, `fortunechina`, `gelonghui-home`, `gelonghui-hot-article`
- **STALE (latest entry older than threshold):** `meta-ai-blog`

| Type | Slug | File | Latest entry | Age (days) | Limit | Detail |
|---|---|---|---|---|---|---|
| FROZEN | `21caijing-channel-redian` | `feeds/21caijing-channel-redian.xml` | 2026-12-27T23:40:36Z | 0.2 | 30 | fetch failed: TimeoutError: timed out; frozen: fetch failed (TimeoutError: timed out), previous file retained |
| FROZEN | `fortunechina` | `feeds/fortunechina.xml` | 2026-12-28T00:00:00Z | 0.2 | 30 | fetch failed: HTTP 503; frozen: fetch failed (HTTP 503), previous file retained |
| FROZEN | `gelonghui-home` | `feeds/gelonghui-home.xml` | 2026-12-27T23:18:50Z | 0.3 | 30 | fetch failed: TimeoutError: timed out; frozen: fetch failed (TimeoutError: timed out), previous file retained |
| FROZEN | `gelonghui-hot-article` | `feeds/gelonghui-hot-article.xml` | 2026-12-26T18:02:00Z | 1.5 | 30 | fetch failed: TimeoutError: timed out; frozen: fetch failed (TimeoutError: timed out), previous file retained |
| STALE | `meta-ai-blog` | `feeds/meta-ai-blog.xml` | 2026-07-27T00:00:00Z | 154.2 | 30 | latest entry is 154.2 days old (> 30 days) |

## All routes

| Slug | File | OK | HTTP | Items | Latest entry | Age (d) | Frozen | Stale | Duration | Last success | Error |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `10jqka-realtimenews` | `feeds/10jqka-realtimenews.xml` | yes | 200 | 20 | 2026-12-28T05:22:23Z | 0.0 | no | no | 3.0s | 2026-12-28T05:31:07Z | - |
| `21caijing-channel-redian` | `feeds/21caijing-channel-redian.xml` | NO | - | 20 | 2026-12-27T23:40:36Z | 0.2 | YES | YES | 90.1s | 2026-12-27T23:43:22Z | TimeoutError: timed out |
| `36kr-hot-list` | `feeds/36kr-hot-list.xml` | yes | 200 | 8 | 2026-12-28T01:01:31Z | 0.2 | no | no | 6.5s | 2026-12-28T05:31:07Z | - |
| `36kr-newsflashes` | `feeds/36kr-newsflashes.xml` | yes | 200 | 20 | 2026-12-28T05:20:21Z | 0.0 | no | no | 6.8s | 2026-12-28T05:31:07Z | - |
| `anthropic-news` | `feeds/anthropic-news.xml` | yes | 200 | 10 | 2026-12-21T00:00:00Z | 7.2 | no | no | 1.7s | 2026-12-28T05:31:07Z | - |
| `barronschina` | `feeds/barronschina.xml` | yes | 200 | 20 | 2026-12-28T05:23:56Z | 0.0 | no | no | 1.8s | 2026-12-28T05:31:07Z | - |
| `caixin-database` | `feeds/caixin-database.xml` | yes | 200 | 25 | 2026-12-28T01:27:41Z | 0.2 | no | no | 8.7s | 2026-12-28T05:31:07Z | - |
| `caixin-latest` | `feeds/caixin-latest.xml` | yes | 200 | 20 | 2026-12-28T05:18:55Z | 0.0 | no | no | 9.8s | 2026-12-28T05:31:07Z | - |
| `caixin-weekly` | `feeds/caixin-weekly.xml` | yes | 200 | 10 | 2026-12-28T00:00:00Z | 0.2 | no | no | 5.5s | 2026-12-28T05:31:07Z | - |
| `caixinglobal-latest` | `feeds/caixinglobal-latest.xml` | yes | 200 | 20 | 2026-12-28T04:50:41Z | 0.0 | no | no | 7.2s | 2026-12-28T05:31:07Z | - |
| `chinaventure-news` | `feeds/chinaventure-news.xml` | yes | 200 | 20 | 2026-12-28T03:18:04Z | 0.1 | no | no | 4.5s | 2026-12-28T05:31:07Z | - |
| `cls-depth-1000` | `feeds/cls-depth-1000.xml` | yes | 200 | 40 | 2026-12-28T05:17:10Z | 0.0 | no | no | 12.2s | 2026-12-28T05:31:07Z | - |
| `cls-hot` | `feeds/cls-hot.xml` | yes | 200 | 13 | 2026-12-28T03:13:22Z | 0.1 | no | no | 6.4s | 2026-12-28T05:31:07Z | - |
| `cls-telegraph` | `feeds/cls-telegraph.xml` | yes | 200 | 20 | 2026-12-28T05:24:54Z | 0.0 | no | no | 1.0s | 2026-12-28T05:31:07Z | - |
| `cyzone` | `feeds/cyzone.xml` | yes | 200 | 5 | 2026-12-28T04:27:57Z | 0.0 | no | no | 9.5s | 2026-12-28T05:31:07Z | - |
| `eastmoney-report-strategyreport` | `feeds/eastmoney-report-strategyreport.xml` | yes | 200 | 50 | 2026-12-27T16:00:00Z | 0.6 | no | no | 26.6s | 2026-12-28T05:31:07Z | - |
| `eeo-kuaixun` | `feeds/eeo-kuaixun.xml` | yes | 200 | 50 | 2026-12-23T13:32:56Z | 4.7 | no | no | 30.6s | 2026-12-28T05:31:07Z | - |
| `fortunechina` | `feeds/fortunechina.xml` | NO | 503 | 15 | 2026-12-28T00:00:00Z | 0.2 | YES | YES | 3.7s | 2026-12-27T23:43:22Z | HTTP 503 |
| `geekpark` | `feeds/geekpark.xml` | yes | 200 | 20 | 2026-12-28T00:57:48Z | 0.2 | no | no | 18.1s | 2026-12-28T05:31:07Z | - |
| `gelonghui-home` | `feeds/gelonghui-home.xml` | NO | - | 12 | 2026-12-27T23:18:50Z | 0.3 | YES | YES | 90.0s | 2026-12-27T23:43:22Z | TimeoutError: timed out |
| `gelonghui-hot-article` | `feeds/gelonghui-hot-article.xml` | NO | - | 10 | 2026-12-26T18:02:00Z | 1.5 | YES | YES | 90.1s | 2026-12-27T23:43:22Z | TimeoutError: timed out |
| `gelonghui-live` | `feeds/gelonghui-live.xml` | yes | 200 | 15 | 2026-12-28T05:26:51Z | 0.0 | no | no | 0.9s | 2026-12-28T05:31:07Z | - |
| `guokr-scientific` | `feeds/guokr-scientific.xml` | yes | 200 | 10 | 2026-12-28T05:15:03Z | 0.0 | no | no | 4.2s | 2026-12-28T05:31:07Z | - |
| `huxiu-article` | `feeds/huxiu-article.xml` | yes | 200 | 20 | 2026-12-28T05:27:37Z | 0.0 | no | no | 6.2s | 2026-12-28T05:31:07Z | - |
| `huxiu-moment` | `feeds/huxiu-moment.xml` | yes | 200 | 20 | 2026-12-28T05:20:37Z | 0.0 | no | no | 1.8s | 2026-12-28T05:31:07Z | - |
| `jiemian-lists-65` | `feeds/jiemian-lists-65.xml` | yes | 200 | 9 | 2026-12-28T04:42:30Z | 0.0 | no | no | 6.5s | 2026-12-28T05:31:07Z | - |
| `jin10` | `feeds/jin10.xml` | yes | 200 | 20 | 2026-12-28T05:22:32Z | 0.0 | no | no | 2.6s | 2026-12-28T05:31:07Z | - |
| `jin10-category-36` | `feeds/jin10-category-36.xml` | yes | 200 | 96 | 2026-12-28T05:28:05Z | 0.0 | no | no | 2.0s | 2026-12-28T05:31:07Z | - |
| `jisilu-explore` | `feeds/jisilu-explore.xml` | yes | 200 | 28 | 2026-12-28T04:16:00Z | 0.1 | no | no | 5.3s | 2026-12-28T05:31:07Z | - |
| `juejin-trending-ai-monthly` | `feeds/juejin-trending-ai-monthly.xml` | yes | 200 | 20 | 2026-12-22T17:41:14Z | 5.5 | no | no | 12.5s | 2026-12-28T05:31:07Z | - |
| `meta-ai-blog` | `feeds/meta-ai-blog.xml` | yes | 200 | 12 | 2026-07-27T00:00:00Z | 154.2 | no | YES | 3.0s | 2026-12-28T05:31:07Z | - |
| `mydrivers` | `feeds/mydrivers.xml` | yes | 200 | 20 | 2026-12-28T05:00:00Z | 0.0 | no | no | 12.4s | 2026-12-28T05:31:07Z | - |
| `nbd` | `feeds/nbd.xml` | yes | 200 | 50 | 2026-12-28T05:24:34Z | 0.0 | no | no | 36.8s | 2026-12-28T05:31:07Z | - |
| `nbd-332` | `feeds/nbd-332.xml` | yes | 200 | 20 | 2026-12-28T05:29:01Z | 0.0 | no | no | 18.4s | 2026-12-28T05:31:07Z | - |
| `paulgraham-articles` | `feeds/paulgraham-articles.xml` | yes | 200 | 30 | - | - | no | no | 16.7s | 2026-12-28T05:31:07Z | - |
| `pingwest-status` | `feeds/pingwest-status.xml` | yes | 200 | 31 | 2026-12-28T04:33:11Z | 0.0 | no | no | 2.3s | 2026-12-28T05:31:07Z | - |
| `sina-finance-china` | `feeds/sina-finance-china.xml` | yes | 200 | 50 | 2026-12-28T04:57:31Z | 0.0 | no | no | 28.8s | 2026-12-28T05:31:07Z | - |
| `sina-finance-rollnews` | `feeds/sina-finance-rollnews.xml` | yes | 200 | 50 | 2026-12-28T05:29:50Z | 0.0 | no | no | 25.4s | 2026-12-28T05:31:07Z | - |
| `sina-finance-stock-usstock` | `feeds/sina-finance-stock-usstock.xml` | yes | 200 | 20 | 2026-12-28T05:10:14Z | 0.0 | no | no | 20.0s | 2026-12-28T05:31:07Z | - |
| `stcn-article-list-kx` | `feeds/stcn-article-list-kx.xml` | yes | 200 | 30 | 2026-12-28T05:23:00Z | 0.0 | no | no | 13.5s | 2026-12-28T05:31:07Z | - |
| `stcn-article-list-yw` | `feeds/stcn-article-list-yw.xml` | yes | 200 | 10 | 2026-12-28T00:27:00Z | 0.2 | no | no | 3.5s | 2026-12-28T05:31:07Z | - |
| `thepaper-featured` | `feeds/thepaper-featured.xml` | yes | 200 | 21 | 2026-12-28T05:29:11Z | 0.0 | no | no | 4.5s | 2026-12-28T05:31:07Z | - |
| `tmtpost-nictation` | `feeds/tmtpost-nictation.xml` | yes | 200 | 40 | 2026-12-28T05:25:47Z | 0.0 | no | no | 1.6s | 2026-12-28T05:31:07Z | - |
| `wallstreetcn-hot` | `feeds/wallstreetcn-hot.xml` | yes | 200 | 10 | 2026-12-28T00:55:55Z | 0.2 | no | no | 4.9s | 2026-12-28T05:31:07Z | - |
| `wallstreetcn-live` | `feeds/wallstreetcn-live.xml` | yes | 200 | 100 | 2026-12-28T05:22:08Z | 0.0 | no | no | 2.8s | 2026-12-28T05:31:07Z | - |
| `wallstreetcn-news` | `feeds/wallstreetcn-news.xml` | yes | 200 | 28 | 2026-12-28T05:06:29Z | 0.0 | no | no | 12.8s | 2026-12-28T05:31:07Z | - |
| `xueqiu-hots` | `feeds/xueqiu-hots.xml` | yes | 200 | 9 | 2026-12-28T03:17:22Z | 0.1 | no | no | 5.2s | 2026-12-28T05:31:07Z | - |
| `xueqiu-today` | `feeds/xueqiu-today.xml` | yes | 200 | 16 | 2026-12-28T04:32:28Z | 0.0 | no | no | 7.8s | 2026-12-28T05:31:07Z | - |
| `yahoo-finance-latest-news` | `feeds/yahoo-finance-latest-news.xml` | yes | 200 | 20 | 2026-12-28T05:19:38Z | 0.0 | no | no | 8.3s | 2026-12-28T05:31:07Z | - |
| `yicai-brief` | `feeds/yicai-brief.xml` | yes | 200 | 50 | 2026-12-28T05:20:56Z | 0.0 | no | no | 3.7s | 2026-12-28T05:31:07Z | - |
| `yicai-latest` | `feeds/yicai-latest.xml` | yes | 200 | 30 | 2026-12-28T05:22:35Z | 0.0 | no | no | 15.3s | 2026-12-28T05:31:07Z | - |
| `yicai-news` | `feeds/yicai-news.xml` | yes | 200 | 30 | 2026-12-28T05:22:35Z | 0.0 | no | no | 16.7s | 2026-12-28T05:31:07Z | - |
| `zaobao-realtime-zfinance` | `feeds/zaobao-realtime-zfinance.xml` | yes | 200 | 27 | 2026-12-28T05:00:00Z | 0.0 | no | no | 9.3s | 2026-12-28T05:31:07Z | - |
| `zhitongcaijing` | `feeds/zhitongcaijing.xml` | yes | 200 | 20 | 2026-12-28T04:10:57Z | 0.1 | no | no | 19.1s | 2026-12-28T05:31:07Z | - |
