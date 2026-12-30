# RSSHub static feeds status

- Generated at: `2026-12-30T02:58:32Z`
- Workflow run: https://github.com/chq201019/rss-feeds/actions/runs/52666660031
- Routes: **54** total, **53** ok, **1** failed, **1** frozen, **1** stale-by-age (threshold default 30 days; see freshness.json)
- A failed route keeps the last good XML file; that file is **frozen**, never counted as a normal success.

## ⚠️ Alerts (frozen / stale)

- **FROZEN (fetch failed, retained previous file):** `21caijing-channel-redian`
- **STALE (latest entry older than threshold):** `meta-ai-blog`

| Type | Slug | File | Latest entry | Age (days) | Limit | Detail |
|---|---|---|---|---|---|---|
| FROZEN | `21caijing-channel-redian` | `feeds/21caijing-channel-redian.xml` | 2026-12-29T23:00:00Z | 0.2 | 30 | fetch failed: HTTP 503; frozen: fetch failed (HTTP 503), previous file retained |
| STALE | `meta-ai-blog` | `feeds/meta-ai-blog.xml` | 2026-07-27T00:00:00Z | 156.1 | 30 | latest entry is 156.1 days old (> 30 days) |

## All routes

| Slug | File | OK | HTTP | Items | Latest entry | Age (d) | Frozen | Stale | Duration | Last success | Error |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `10jqka-realtimenews` | `feeds/10jqka-realtimenews.xml` | yes | 200 | 20 | 2026-12-30T02:49:59Z | 0.0 | no | no | 3.4s | 2026-12-30T02:58:32Z | - |
| `21caijing-channel-redian` | `feeds/21caijing-channel-redian.xml` | NO | 503 | 20 | 2026-12-29T23:00:00Z | 0.2 | YES | YES | 41.1s | 2026-12-29T22:23:28Z | HTTP 503 |
| `36kr-hot-list` | `feeds/36kr-hot-list.xml` | yes | 200 | 8 | 2026-12-30T00:04:08Z | 0.1 | no | no | 7.9s | 2026-12-30T02:58:32Z | - |
| `36kr-newsflashes` | `feeds/36kr-newsflashes.xml` | yes | 200 | 20 | 2026-12-30T02:54:54Z | 0.0 | no | no | 8.8s | 2026-12-30T02:58:32Z | - |
| `anthropic-news` | `feeds/anthropic-news.xml` | yes | 200 | 10 | 2026-12-21T00:00:00Z | 9.1 | no | no | 4.9s | 2026-12-30T02:58:32Z | - |
| `barronschina` | `feeds/barronschina.xml` | yes | 200 | 20 | 2026-12-30T02:53:51Z | 0.0 | no | no | 2.4s | 2026-12-30T02:58:32Z | - |
| `caixin-database` | `feeds/caixin-database.xml` | yes | 200 | 25 | 2026-12-29T07:57:09Z | 0.8 | no | no | 7.1s | 2026-12-30T02:58:32Z | - |
| `caixin-latest` | `feeds/caixin-latest.xml` | yes | 200 | 20 | 2026-12-30T02:50:09Z | 0.0 | no | no | 10.3s | 2026-12-30T02:58:32Z | - |
| `caixin-weekly` | `feeds/caixin-weekly.xml` | yes | 200 | 10 | 2026-12-28T00:00:00Z | 2.1 | no | no | 7.2s | 2026-12-30T02:58:32Z | - |
| `caixinglobal-latest` | `feeds/caixinglobal-latest.xml` | yes | 200 | 20 | 2026-12-30T02:24:37Z | 0.0 | no | no | 8.3s | 2026-12-30T02:58:32Z | - |
| `chinaventure-news` | `feeds/chinaventure-news.xml` | yes | 200 | 20 | 2026-12-30T02:46:20Z | 0.0 | no | no | 8.0s | 2026-12-30T02:58:32Z | - |
| `cls-depth-1000` | `feeds/cls-depth-1000.xml` | yes | 200 | 50 | 2026-12-30T02:51:21Z | 0.0 | no | no | 17.0s | 2026-12-30T02:58:32Z | - |
| `cls-hot` | `feeds/cls-hot.xml` | yes | 200 | 13 | 2026-12-30T00:38:40Z | 0.1 | no | no | 3.2s | 2026-12-30T02:58:32Z | - |
| `cls-telegraph` | `feeds/cls-telegraph.xml` | yes | 200 | 20 | 2026-12-30T02:50:30Z | 0.0 | no | no | 2.3s | 2026-12-30T02:58:32Z | - |
| `cyzone` | `feeds/cyzone.xml` | yes | 200 | 5 | 2026-12-30T02:53:05Z | 0.0 | no | no | 12.3s | 2026-12-30T02:58:32Z | - |
| `eastmoney-report-strategyreport` | `feeds/eastmoney-report-strategyreport.xml` | yes | 200 | 50 | 2026-12-29T16:00:00Z | 0.5 | no | no | 32.3s | 2026-12-30T02:58:32Z | - |
| `eeo-kuaixun` | `feeds/eeo-kuaixun.xml` | yes | 200 | 50 | 2026-12-25T06:09:36Z | 4.9 | no | no | 32.9s | 2026-12-30T02:58:32Z | - |
| `fortunechina` | `feeds/fortunechina.xml` | yes | 200 | 15 | 2026-12-30T00:00:00Z | 0.1 | no | no | 12.8s | 2026-12-30T02:58:32Z | - |
| `geekpark` | `feeds/geekpark.xml` | yes | 200 | 20 | 2026-12-30T00:26:34Z | 0.1 | no | no | 12.4s | 2026-12-30T02:58:32Z | - |
| `gelonghui-home` | `feeds/gelonghui-home.xml` | yes | 200 | 12 | 2026-12-30T02:38:34Z | 0.0 | no | no | 3.5s | 2026-12-30T02:58:32Z | - |
| `gelonghui-hot-article` | `feeds/gelonghui-hot-article.xml` | yes | 200 | 10 | 2026-12-29T23:56:51Z | 0.1 | no | no | 7.7s | 2026-12-30T02:58:32Z | - |
| `gelonghui-live` | `feeds/gelonghui-live.xml` | yes | 200 | 15 | 2026-12-30T02:56:04Z | 0.0 | no | no | 1.1s | 2026-12-30T02:58:32Z | - |
| `guokr-scientific` | `feeds/guokr-scientific.xml` | yes | 200 | 10 | 2026-12-29T14:15:06Z | 0.5 | no | no | 5.2s | 2026-12-30T02:58:32Z | - |
| `huxiu-article` | `feeds/huxiu-article.xml` | yes | 200 | 20 | 2026-12-30T02:55:19Z | 0.0 | no | no | 7.7s | 2026-12-30T02:58:32Z | - |
| `huxiu-moment` | `feeds/huxiu-moment.xml` | yes | 200 | 20 | 2026-12-30T02:54:19Z | 0.0 | no | no | 1.5s | 2026-12-30T02:58:32Z | - |
| `jiemian-lists-65` | `feeds/jiemian-lists-65.xml` | yes | 200 | 9 | 2026-12-30T02:14:58Z | 0.0 | no | no | 13.2s | 2026-12-30T02:58:32Z | - |
| `jin10` | `feeds/jin10.xml` | yes | 200 | 20 | 2026-12-30T02:55:27Z | 0.0 | no | no | 3.4s | 2026-12-30T02:58:32Z | - |
| `jin10-category-36` | `feeds/jin10-category-36.xml` | yes | 200 | 90 | 2026-12-30T02:56:56Z | 0.0 | no | no | 1.6s | 2026-12-30T02:58:32Z | - |
| `jisilu-explore` | `feeds/jisilu-explore.xml` | yes | 200 | 30 | 2026-12-30T02:09:00Z | 0.0 | no | no | 9.6s | 2026-12-30T02:58:32Z | - |
| `juejin-trending-ai-monthly` | `feeds/juejin-trending-ai-monthly.xml` | yes | 200 | 20 | 2026-12-22T17:41:14Z | 7.4 | no | no | 12.3s | 2026-12-30T02:58:32Z | - |
| `meta-ai-blog` | `feeds/meta-ai-blog.xml` | yes | 200 | 12 | 2026-07-27T00:00:00Z | 156.1 | no | YES | 2.2s | 2026-12-30T02:58:32Z | - |
| `mydrivers` | `feeds/mydrivers.xml` | yes | 200 | 20 | 2026-12-30T02:51:00Z | 0.0 | no | no | 10.6s | 2026-12-30T02:58:32Z | - |
| `nbd` | `feeds/nbd.xml` | yes | 200 | 50 | 2026-12-30T02:48:12Z | 0.0 | no | no | 40.8s | 2026-12-30T02:58:32Z | - |
| `nbd-332` | `feeds/nbd-332.xml` | yes | 200 | 20 | 2026-12-30T02:55:31Z | 0.0 | no | no | 17.8s | 2026-12-30T02:58:32Z | - |
| `paulgraham-articles` | `feeds/paulgraham-articles.xml` | yes | 200 | 30 | - | - | no | no | 11.3s | 2026-12-30T02:58:32Z | - |
| `pingwest-status` | `feeds/pingwest-status.xml` | yes | 200 | 31 | 2026-12-30T02:33:59Z | 0.0 | no | no | 2.3s | 2026-12-30T02:58:32Z | - |
| `sina-finance-china` | `feeds/sina-finance-china.xml` | yes | 200 | 50 | 2026-12-30T02:56:54Z | 0.0 | no | no | 26.8s | 2026-12-30T02:58:32Z | - |
| `sina-finance-rollnews` | `feeds/sina-finance-rollnews.xml` | yes | 200 | 50 | 2026-12-30T02:56:41Z | 0.0 | no | no | 26.8s | 2026-12-30T02:58:32Z | - |
| `sina-finance-stock-usstock` | `feeds/sina-finance-stock-usstock.xml` | yes | 200 | 20 | 2026-12-30T02:49:34Z | 0.0 | no | no | 15.8s | 2026-12-30T02:58:32Z | - |
| `stcn-article-list-kx` | `feeds/stcn-article-list-kx.xml` | yes | 200 | 30 | 2026-12-30T02:56:00Z | 0.0 | no | no | 13.8s | 2026-12-30T02:58:32Z | - |
| `stcn-article-list-yw` | `feeds/stcn-article-list-yw.xml` | yes | 200 | 10 | 2026-12-29T22:50:00Z | 0.2 | no | no | 5.2s | 2026-12-30T02:58:32Z | - |
| `thepaper-featured` | `feeds/thepaper-featured.xml` | yes | 200 | 21 | 2026-12-30T02:55:35Z | 0.0 | no | no | 10.1s | 2026-12-30T02:58:32Z | - |
| `tmtpost-nictation` | `feeds/tmtpost-nictation.xml` | yes | 200 | 40 | 2026-12-30T02:53:51Z | 0.0 | no | no | 1.7s | 2026-12-30T02:58:32Z | - |
| `wallstreetcn-hot` | `feeds/wallstreetcn-hot.xml` | yes | 200 | 10 | 2026-12-30T00:06:09Z | 0.1 | no | no | 4.0s | 2026-12-30T02:58:32Z | - |
| `wallstreetcn-live` | `feeds/wallstreetcn-live.xml` | yes | 200 | 100 | 2026-12-30T02:57:27Z | 0.0 | no | no | 0.7s | 2026-12-30T02:58:32Z | - |
| `wallstreetcn-news` | `feeds/wallstreetcn-news.xml` | yes | 200 | 26 | 2026-12-30T02:51:21Z | 0.0 | no | no | 13.8s | 2026-12-30T02:58:32Z | - |
| `xueqiu-hots` | `feeds/xueqiu-hots.xml` | yes | 200 | 7 | 2026-12-30T01:11:49Z | 0.1 | no | no | 6.1s | 2026-12-30T02:58:32Z | - |
| `xueqiu-today` | `feeds/xueqiu-today.xml` | yes | 200 | 15 | 2026-12-30T02:14:09Z | 0.0 | no | no | 7.6s | 2026-12-30T02:58:32Z | - |
| `yahoo-finance-latest-news` | `feeds/yahoo-finance-latest-news.xml` | yes | 200 | 20 | 2026-12-30T02:25:05Z | 0.0 | no | no | 6.6s | 2026-12-30T02:58:32Z | - |
| `yicai-brief` | `feeds/yicai-brief.xml` | yes | 200 | 50 | 2026-12-30T02:51:11Z | 0.0 | no | no | 1.6s | 2026-12-30T02:58:32Z | - |
| `yicai-latest` | `feeds/yicai-latest.xml` | yes | 200 | 30 | 2026-12-30T02:54:08Z | 0.0 | no | no | 14.7s | 2026-12-30T02:58:32Z | - |
| `yicai-news` | `feeds/yicai-news.xml` | yes | 200 | 30 | 2026-12-30T02:37:12Z | 0.0 | no | no | 14.2s | 2026-12-30T02:58:32Z | - |
| `zaobao-realtime-zfinance` | `feeds/zaobao-realtime-zfinance.xml` | yes | 200 | 27 | 2026-12-30T02:54:31Z | 0.0 | no | no | 8.1s | 2026-12-30T02:58:32Z | - |
| `zhitongcaijing` | `feeds/zhitongcaijing.xml` | yes | 200 | 20 | 2026-12-30T02:38:27Z | 0.0 | no | no | 17.5s | 2026-12-30T02:58:32Z | - |
