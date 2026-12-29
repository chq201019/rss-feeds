# RSSHub static feeds status

- Generated at: `2026-12-29T07:38:41Z`
- Workflow run: https://github.com/chq201019/rss-feeds/actions/runs/52473944600
- Routes: **54** total, **53** ok, **1** failed, **1** frozen, **1** stale-by-age (threshold default 30 days; see freshness.json)
- A failed route keeps the last good XML file; that file is **frozen**, never counted as a normal success.

## ⚠️ Alerts (frozen / stale)

- **FROZEN (fetch failed, retained previous file):** `sina-finance-rollnews`
- **STALE (latest entry older than threshold):** `meta-ai-blog`

| Type | Slug | File | Latest entry | Age (days) | Limit | Detail |
|---|---|---|---|---|---|---|
| FROZEN | `sina-finance-rollnews` | `feeds/sina-finance-rollnews.xml` | 2026-12-28T14:46:40Z | 0.7 | 30 | fetch failed: HTTP 503; frozen: fetch failed (HTTP 503), previous file retained |
| STALE | `meta-ai-blog` | `feeds/meta-ai-blog.xml` | 2026-07-27T00:00:00Z | 155.3 | 30 | latest entry is 155.3 days old (> 30 days) |

## All routes

| Slug | File | OK | HTTP | Items | Latest entry | Age (d) | Frozen | Stale | Duration | Last success | Error |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `10jqka-realtimenews` | `feeds/10jqka-realtimenews.xml` | yes | 200 | 20 | 2026-12-29T07:32:52Z | 0.0 | no | no | 3.2s | 2026-12-29T07:38:41Z | - |
| `21caijing-channel-redian` | `feeds/21caijing-channel-redian.xml` | yes | 200 | 20 | 2026-12-29T07:36:05Z | 0.0 | no | no | 80.8s | 2026-12-29T07:38:41Z | - |
| `36kr-hot-list` | `feeds/36kr-hot-list.xml` | yes | 200 | 8 | 2026-12-29T02:10:02Z | 0.2 | no | no | 8.0s | 2026-12-29T07:38:41Z | - |
| `36kr-newsflashes` | `feeds/36kr-newsflashes.xml` | yes | 200 | 20 | 2026-12-29T07:32:31Z | 0.0 | no | no | 5.4s | 2026-12-29T07:38:41Z | - |
| `anthropic-news` | `feeds/anthropic-news.xml` | yes | 200 | 10 | 2026-12-21T00:00:00Z | 8.3 | no | no | 1.3s | 2026-12-29T07:38:41Z | - |
| `barronschina` | `feeds/barronschina.xml` | yes | 200 | 20 | 2026-12-29T07:34:33Z | 0.0 | no | no | 1.6s | 2026-12-29T07:38:41Z | - |
| `caixin-database` | `feeds/caixin-database.xml` | yes | 200 | 25 | 2026-12-29T02:58:30Z | 0.2 | no | no | 4.6s | 2026-12-29T07:38:41Z | - |
| `caixin-latest` | `feeds/caixin-latest.xml` | yes | 200 | 20 | 2026-12-29T07:23:56Z | 0.0 | no | no | 9.2s | 2026-12-29T07:38:41Z | - |
| `caixin-weekly` | `feeds/caixin-weekly.xml` | yes | 200 | 10 | 2026-12-28T00:00:00Z | 1.3 | no | no | 5.8s | 2026-12-29T07:38:41Z | - |
| `caixinglobal-latest` | `feeds/caixinglobal-latest.xml` | yes | 200 | 20 | 2026-12-29T02:12:29Z | 0.2 | no | no | 10.0s | 2026-12-29T07:38:41Z | - |
| `chinaventure-news` | `feeds/chinaventure-news.xml` | yes | 200 | 20 | 2026-12-29T07:05:34Z | 0.0 | no | no | 12.3s | 2026-12-29T07:38:41Z | - |
| `cls-depth-1000` | `feeds/cls-depth-1000.xml` | yes | 200 | 28 | 2026-12-29T07:34:04Z | 0.0 | no | no | 7.7s | 2026-12-29T07:38:41Z | - |
| `cls-hot` | `feeds/cls-hot.xml` | yes | 200 | 13 | 2026-12-29T04:51:53Z | 0.1 | no | no | 8.0s | 2026-12-29T07:38:41Z | - |
| `cls-telegraph` | `feeds/cls-telegraph.xml` | yes | 200 | 20 | 2026-12-29T07:34:28Z | 0.0 | no | no | 2.1s | 2026-12-29T07:38:41Z | - |
| `cyzone` | `feeds/cyzone.xml` | yes | 200 | 5 | 2026-12-29T07:12:29Z | 0.0 | no | no | 11.3s | 2026-12-29T07:38:41Z | - |
| `eastmoney-report-strategyreport` | `feeds/eastmoney-report-strategyreport.xml` | yes | 200 | 50 | 2026-12-28T16:00:00Z | 0.7 | no | no | 24.9s | 2026-12-29T07:38:41Z | - |
| `eeo-kuaixun` | `feeds/eeo-kuaixun.xml` | yes | 200 | 50 | 2026-12-24T10:20:08Z | 4.9 | no | no | 33.4s | 2026-12-29T07:38:41Z | - |
| `fortunechina` | `feeds/fortunechina.xml` | yes | 200 | 15 | 2026-12-29T00:00:00Z | 0.3 | no | no | 7.6s | 2026-12-29T07:38:41Z | - |
| `geekpark` | `feeds/geekpark.xml` | yes | 200 | 20 | 2026-12-29T06:12:41Z | 0.1 | no | no | 19.8s | 2026-12-29T07:38:41Z | - |
| `gelonghui-home` | `feeds/gelonghui-home.xml` | yes | 200 | 12 | 2026-12-29T07:33:14Z | 0.0 | no | no | 6.6s | 2026-12-29T07:38:41Z | - |
| `gelonghui-hot-article` | `feeds/gelonghui-hot-article.xml` | yes | 200 | 10 | 2026-12-28T20:33:00Z | 0.5 | no | no | 3.2s | 2026-12-29T07:38:41Z | - |
| `gelonghui-live` | `feeds/gelonghui-live.xml` | yes | 200 | 15 | 2026-12-29T07:32:56Z | 0.0 | no | no | 2.0s | 2026-12-29T07:38:41Z | - |
| `guokr-scientific` | `feeds/guokr-scientific.xml` | yes | 200 | 10 | 2026-12-29T05:15:04Z | 0.1 | no | no | 5.7s | 2026-12-29T07:38:41Z | - |
| `huxiu-article` | `feeds/huxiu-article.xml` | yes | 200 | 20 | 2026-12-29T07:25:37Z | 0.0 | no | no | 6.9s | 2026-12-29T07:38:41Z | - |
| `huxiu-moment` | `feeds/huxiu-moment.xml` | yes | 200 | 20 | 2026-12-29T07:32:10Z | 0.0 | no | no | 4.3s | 2026-12-29T07:38:41Z | - |
| `jiemian-lists-65` | `feeds/jiemian-lists-65.xml` | yes | 200 | 9 | 2026-12-29T07:18:17Z | 0.0 | no | no | 13.2s | 2026-12-29T07:38:41Z | - |
| `jin10` | `feeds/jin10.xml` | yes | 200 | 20 | 2026-12-29T07:35:50Z | 0.0 | no | no | 1.9s | 2026-12-29T07:38:41Z | - |
| `jin10-category-36` | `feeds/jin10-category-36.xml` | yes | 200 | 96 | 2026-12-29T07:33:12Z | 0.0 | no | no | 1.8s | 2026-12-29T07:38:41Z | - |
| `jisilu-explore` | `feeds/jisilu-explore.xml` | yes | 200 | 30 | 2026-12-29T05:40:00Z | 0.1 | no | no | 10.2s | 2026-12-29T07:38:41Z | - |
| `juejin-trending-ai-monthly` | `feeds/juejin-trending-ai-monthly.xml` | yes | 200 | 20 | 2026-12-22T17:41:14Z | 6.6 | no | no | 12.6s | 2026-12-29T07:38:41Z | - |
| `meta-ai-blog` | `feeds/meta-ai-blog.xml` | yes | 200 | 12 | 2026-07-27T00:00:00Z | 155.3 | no | YES | 1.7s | 2026-12-29T07:38:41Z | - |
| `mydrivers` | `feeds/mydrivers.xml` | yes | 200 | 20 | 2026-12-29T07:36:00Z | 0.0 | no | no | 12.8s | 2026-12-29T07:38:41Z | - |
| `nbd` | `feeds/nbd.xml` | yes | 200 | 50 | 2026-12-29T07:30:19Z | 0.0 | no | no | 39.0s | 2026-12-29T07:38:41Z | - |
| `nbd-332` | `feeds/nbd-332.xml` | yes | 200 | 20 | 2026-12-29T07:34:11Z | 0.0 | no | no | 22.3s | 2026-12-29T07:38:41Z | - |
| `paulgraham-articles` | `feeds/paulgraham-articles.xml` | yes | 200 | 30 | - | - | no | no | 11.5s | 2026-12-29T07:38:41Z | - |
| `pingwest-status` | `feeds/pingwest-status.xml` | yes | 200 | 31 | 2026-12-29T06:35:44Z | 0.0 | no | no | 4.5s | 2026-12-29T07:38:41Z | - |
| `sina-finance-china` | `feeds/sina-finance-china.xml` | yes | 200 | 50 | 2026-12-29T07:37:15Z | 0.0 | no | no | 27.2s | 2026-12-29T07:38:41Z | - |
| `sina-finance-rollnews` | `feeds/sina-finance-rollnews.xml` | NO | 503 | 50 | 2026-12-28T14:46:40Z | 0.7 | YES | YES | 10.5s | 2026-12-28T14:49:09Z | HTTP 503 |
| `sina-finance-stock-usstock` | `feeds/sina-finance-stock-usstock.xml` | yes | 200 | 20 | 2026-12-29T07:30:27Z | 0.0 | no | no | 12.4s | 2026-12-29T07:38:41Z | - |
| `stcn-article-list-kx` | `feeds/stcn-article-list-kx.xml` | yes | 200 | 30 | 2026-12-29T07:27:00Z | 0.0 | no | no | 17.2s | 2026-12-29T07:38:41Z | - |
| `stcn-article-list-yw` | `feeds/stcn-article-list-yw.xml` | yes | 200 | 10 | 2026-12-29T02:48:00Z | 0.2 | no | no | 2.8s | 2026-12-29T07:38:41Z | - |
| `thepaper-featured` | `feeds/thepaper-featured.xml` | yes | 200 | 21 | 2026-12-29T07:36:36Z | 0.0 | no | no | 6.7s | 2026-12-29T07:38:41Z | - |
| `tmtpost-nictation` | `feeds/tmtpost-nictation.xml` | yes | 200 | 40 | 2026-12-29T07:34:33Z | 0.0 | no | no | 3.8s | 2026-12-29T07:38:41Z | - |
| `wallstreetcn-hot` | `feeds/wallstreetcn-hot.xml` | yes | 200 | 10 | 2026-12-29T00:07:09Z | 0.3 | no | no | 3.3s | 2026-12-29T07:38:41Z | - |
| `wallstreetcn-live` | `feeds/wallstreetcn-live.xml` | yes | 200 | 100 | 2026-12-29T07:37:45Z | 0.0 | no | no | 0.7s | 2026-12-29T07:38:41Z | - |
| `wallstreetcn-news` | `feeds/wallstreetcn-news.xml` | yes | 200 | 26 | 2026-12-29T07:27:40Z | 0.0 | no | no | 14.5s | 2026-12-29T07:38:41Z | - |
| `xueqiu-hots` | `feeds/xueqiu-hots.xml` | yes | 200 | 10 | 2026-12-29T05:02:09Z | 0.1 | no | no | 5.3s | 2026-12-29T07:38:41Z | - |
| `xueqiu-today` | `feeds/xueqiu-today.xml` | yes | 200 | 15 | 2026-12-29T06:54:46Z | 0.0 | no | no | 7.1s | 2026-12-29T07:38:41Z | - |
| `yahoo-finance-latest-news` | `feeds/yahoo-finance-latest-news.xml` | yes | 200 | 20 | 2026-12-29T07:26:39Z | 0.0 | no | no | 10.4s | 2026-12-29T07:38:41Z | - |
| `yicai-brief` | `feeds/yicai-brief.xml` | yes | 200 | 50 | 2026-12-29T07:34:01Z | 0.0 | no | no | 3.1s | 2026-12-29T07:38:41Z | - |
| `yicai-latest` | `feeds/yicai-latest.xml` | yes | 200 | 30 | 2026-12-29T07:34:04Z | 0.0 | no | no | 11.2s | 2026-12-29T07:38:41Z | - |
| `yicai-news` | `feeds/yicai-news.xml` | yes | 200 | 30 | 2026-12-29T07:26:22Z | 0.0 | no | no | 10.5s | 2026-12-29T07:38:41Z | - |
| `zaobao-realtime-zfinance` | `feeds/zaobao-realtime-zfinance.xml` | yes | 200 | 27 | 2026-12-29T05:50:41Z | 0.1 | no | no | 6.7s | 2026-12-29T07:38:41Z | - |
| `zhitongcaijing` | `feeds/zhitongcaijing.xml` | yes | 200 | 20 | 2026-12-29T07:18:12Z | 0.0 | no | no | 14.8s | 2026-12-29T07:38:41Z | - |
