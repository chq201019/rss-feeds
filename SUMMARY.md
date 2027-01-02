# RSSHub static feeds status

- Generated at: `2027-01-02T03:14:56Z`
- Workflow run: https://github.com/chq201019/rss-feeds/actions/runs/53240372368
- Routes: **54** total, **53** ok, **1** failed, **1** frozen, **1** stale-by-age (threshold default 30 days; see freshness.json)
- A failed route keeps the last good XML file; that file is **frozen**, never counted as a normal success.

## ⚠️ Alerts (frozen / stale)

- **FROZEN (fetch failed, retained previous file):** `eeo-kuaixun`
- **STALE (latest entry older than threshold):** `meta-ai-blog`

| Type | Slug | File | Latest entry | Age (days) | Limit | Detail |
|---|---|---|---|---|---|---|
| FROZEN | `eeo-kuaixun` | `feeds/eeo-kuaixun.xml` | 2026-12-29T10:47:07Z | 3.7 | 30 | fetch failed: HTTP 503; frozen: fetch failed (HTTP 503), previous file retained |
| STALE | `meta-ai-blog` | `feeds/meta-ai-blog.xml` | 2026-07-27T00:00:00Z | 159.1 | 30 | latest entry is 159.1 days old (> 30 days) |

## All routes

| Slug | File | OK | HTTP | Items | Latest entry | Age (d) | Frozen | Stale | Duration | Last success | Error |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `10jqka-realtimenews` | `feeds/10jqka-realtimenews.xml` | yes | 200 | 20 | 2027-01-02T03:09:37Z | 0.0 | no | no | 2.8s | 2027-01-02T03:14:56Z | - |
| `21caijing-channel-redian` | `feeds/21caijing-channel-redian.xml` | yes | 200 | 20 | 2027-01-02T03:02:17Z | 0.0 | no | no | 30.2s | 2027-01-02T03:14:56Z | - |
| `36kr-hot-list` | `feeds/36kr-hot-list.xml` | yes | 200 | 8 | 2027-01-02T01:00:23Z | 0.1 | no | no | 9.3s | 2027-01-02T03:14:56Z | - |
| `36kr-newsflashes` | `feeds/36kr-newsflashes.xml` | yes | 200 | 20 | 2027-01-02T03:01:06Z | 0.0 | no | no | 3.5s | 2027-01-02T03:14:56Z | - |
| `anthropic-news` | `feeds/anthropic-news.xml` | yes | 200 | 10 | 2026-12-21T00:00:00Z | 12.1 | no | no | 1.3s | 2027-01-02T03:14:56Z | - |
| `barronschina` | `feeds/barronschina.xml` | yes | 200 | 20 | 2027-01-02T03:07:58Z | 0.0 | no | no | 1.5s | 2027-01-02T03:14:56Z | - |
| `caixin-database` | `feeds/caixin-database.xml` | yes | 200 | 25 | 2027-01-02T02:04:55Z | 0.0 | no | no | 5.3s | 2027-01-02T03:14:56Z | - |
| `caixin-latest` | `feeds/caixin-latest.xml` | yes | 200 | 20 | 2027-01-02T02:49:19Z | 0.0 | no | no | 7.8s | 2027-01-02T03:14:56Z | - |
| `caixin-weekly` | `feeds/caixin-weekly.xml` | yes | 200 | 10 | 2026-12-28T00:00:00Z | 5.1 | no | no | 4.9s | 2027-01-02T03:14:56Z | - |
| `caixinglobal-latest` | `feeds/caixinglobal-latest.xml` | yes | 200 | 20 | 2027-01-02T01:00:00Z | 0.1 | no | no | 13.0s | 2027-01-02T03:14:56Z | - |
| `chinaventure-news` | `feeds/chinaventure-news.xml` | yes | 200 | 20 | 2027-01-02T02:29:53Z | 0.0 | no | no | 8.5s | 2027-01-02T03:14:56Z | - |
| `cls-depth-1000` | `feeds/cls-depth-1000.xml` | yes | 200 | 35 | 2027-01-02T02:35:18Z | 0.0 | no | no | 14.7s | 2027-01-02T03:14:56Z | - |
| `cls-hot` | `feeds/cls-hot.xml` | yes | 200 | 13 | 2027-01-02T00:14:20Z | 0.1 | no | no | 3.3s | 2027-01-02T03:14:56Z | - |
| `cls-telegraph` | `feeds/cls-telegraph.xml` | yes | 200 | 20 | 2027-01-02T03:12:10Z | 0.0 | no | no | 2.0s | 2027-01-02T03:14:56Z | - |
| `cyzone` | `feeds/cyzone.xml` | yes | 200 | 5 | 2027-01-02T03:00:46Z | 0.0 | no | no | 12.7s | 2027-01-02T03:14:56Z | - |
| `eastmoney-report-strategyreport` | `feeds/eastmoney-report-strategyreport.xml` | yes | 200 | 50 | 2026-12-31T16:00:00Z | 1.5 | no | no | 28.9s | 2027-01-02T03:14:56Z | - |
| `eeo-kuaixun` | `feeds/eeo-kuaixun.xml` | NO | 503 | 50 | 2026-12-29T10:47:07Z | 3.7 | YES | YES | 14.9s | 2027-01-01T01:20:05Z | HTTP 503 |
| `fortunechina` | `feeds/fortunechina.xml` | yes | 200 | 15 | 2027-01-01T00:00:00Z | 1.1 | no | no | 10.7s | 2027-01-02T03:14:56Z | - |
| `geekpark` | `feeds/geekpark.xml` | yes | 200 | 20 | 2027-01-02T00:15:10Z | 0.1 | no | no | 13.8s | 2027-01-02T03:14:56Z | - |
| `gelonghui-home` | `feeds/gelonghui-home.xml` | yes | 200 | 12 | 2027-01-02T03:05:56Z | 0.0 | no | no | 3.2s | 2027-01-02T03:14:56Z | - |
| `gelonghui-hot-article` | `feeds/gelonghui-hot-article.xml` | yes | 200 | 10 | 2027-01-02T02:13:09Z | 0.0 | no | no | 2.6s | 2027-01-02T03:14:56Z | - |
| `gelonghui-live` | `feeds/gelonghui-live.xml` | yes | 200 | 15 | 2027-01-02T03:09:57Z | 0.0 | no | no | 1.7s | 2027-01-02T03:14:56Z | - |
| `guokr-scientific` | `feeds/guokr-scientific.xml` | yes | 200 | 10 | 2026-12-31T10:15:08Z | 1.7 | no | no | 3.8s | 2027-01-02T03:14:56Z | - |
| `huxiu-article` | `feeds/huxiu-article.xml` | yes | 200 | 20 | 2027-01-02T03:08:43Z | 0.0 | no | no | 7.5s | 2027-01-02T03:14:56Z | - |
| `huxiu-moment` | `feeds/huxiu-moment.xml` | yes | 200 | 20 | 2027-01-02T03:11:32Z | 0.0 | no | no | 4.7s | 2027-01-02T03:14:56Z | - |
| `jiemian-lists-65` | `feeds/jiemian-lists-65.xml` | yes | 200 | 9 | 2027-01-01T04:02:10Z | 1.0 | no | no | 9.8s | 2027-01-02T03:14:56Z | - |
| `jin10` | `feeds/jin10.xml` | yes | 200 | 21 | 2027-01-02T03:11:35Z | 0.0 | no | no | 2.9s | 2027-01-02T03:14:56Z | - |
| `jin10-category-36` | `feeds/jin10-category-36.xml` | yes | 200 | 74 | 2027-01-02T02:29:58Z | 0.0 | no | no | 1.8s | 2027-01-02T03:14:56Z | - |
| `jisilu-explore` | `feeds/jisilu-explore.xml` | yes | 200 | 29 | 2027-01-02T02:04:00Z | 0.0 | no | no | 9.8s | 2027-01-02T03:14:56Z | - |
| `juejin-trending-ai-monthly` | `feeds/juejin-trending-ai-monthly.xml` | yes | 200 | 20 | 2026-12-22T17:41:14Z | 10.4 | no | no | 16.1s | 2027-01-02T03:14:56Z | - |
| `meta-ai-blog` | `feeds/meta-ai-blog.xml` | yes | 200 | 12 | 2026-07-27T00:00:00Z | 159.1 | no | YES | 2.5s | 2027-01-02T03:14:56Z | - |
| `mydrivers` | `feeds/mydrivers.xml` | yes | 200 | 20 | 2027-01-02T02:56:00Z | 0.0 | no | no | 10.5s | 2027-01-02T03:14:56Z | - |
| `nbd` | `feeds/nbd.xml` | yes | 200 | 50 | 2027-01-02T01:45:33Z | 0.1 | no | no | 38.7s | 2027-01-02T03:14:56Z | - |
| `nbd-332` | `feeds/nbd-332.xml` | yes | 200 | 20 | 2027-01-02T02:56:56Z | 0.0 | no | no | 14.7s | 2027-01-02T03:14:56Z | - |
| `paulgraham-articles` | `feeds/paulgraham-articles.xml` | yes | 200 | 30 | - | - | no | no | 13.9s | 2027-01-02T03:14:56Z | - |
| `pingwest-status` | `feeds/pingwest-status.xml` | yes | 200 | 31 | 2027-01-01T14:15:02Z | 0.5 | no | no | 1.6s | 2027-01-02T03:14:56Z | - |
| `sina-finance-china` | `feeds/sina-finance-china.xml` | yes | 200 | 50 | 2027-01-02T03:12:55Z | 0.0 | no | no | 32.5s | 2027-01-02T03:14:56Z | - |
| `sina-finance-rollnews` | `feeds/sina-finance-rollnews.xml` | yes | 200 | 50 | 2027-01-02T03:06:38Z | 0.0 | no | no | 26.4s | 2027-01-02T03:14:56Z | - |
| `sina-finance-stock-usstock` | `feeds/sina-finance-stock-usstock.xml` | yes | 200 | 20 | 2027-01-02T01:27:25Z | 0.1 | no | no | 14.6s | 2027-01-02T03:14:56Z | - |
| `stcn-article-list-kx` | `feeds/stcn-article-list-kx.xml` | yes | 200 | 30 | 2027-01-02T03:09:00Z | 0.0 | no | no | 16.2s | 2027-01-02T03:14:56Z | - |
| `stcn-article-list-yw` | `feeds/stcn-article-list-yw.xml` | yes | 200 | 10 | 2027-01-02T00:08:00Z | 0.1 | no | no | 3.2s | 2027-01-02T03:14:56Z | - |
| `thepaper-featured` | `feeds/thepaper-featured.xml` | yes | 200 | 21 | 2027-01-02T03:10:39Z | 0.0 | no | no | 7.3s | 2027-01-02T03:14:56Z | - |
| `tmtpost-nictation` | `feeds/tmtpost-nictation.xml` | yes | 200 | 40 | 2027-01-02T03:07:58Z | 0.0 | no | no | 2.1s | 2027-01-02T03:14:56Z | - |
| `wallstreetcn-hot` | `feeds/wallstreetcn-hot.xml` | yes | 200 | 10 | 2027-01-01T23:23:53Z | 0.2 | no | no | 4.3s | 2027-01-02T03:14:56Z | - |
| `wallstreetcn-live` | `feeds/wallstreetcn-live.xml` | yes | 200 | 100 | 2027-01-02T03:12:45Z | 0.0 | no | no | 1.0s | 2027-01-02T03:14:56Z | - |
| `wallstreetcn-news` | `feeds/wallstreetcn-news.xml` | yes | 200 | 28 | 2027-01-02T02:15:45Z | 0.0 | no | no | 15.8s | 2027-01-02T03:14:56Z | - |
| `xueqiu-hots` | `feeds/xueqiu-hots.xml` | yes | 200 | 10 | 2027-01-02T02:40:38Z | 0.0 | no | no | 6.7s | 2027-01-02T03:14:56Z | - |
| `xueqiu-today` | `feeds/xueqiu-today.xml` | yes | 200 | 16 | 2027-01-02T02:21:56Z | 0.0 | no | no | 6.3s | 2027-01-02T03:14:56Z | - |
| `yahoo-finance-latest-news` | `feeds/yahoo-finance-latest-news.xml` | yes | 200 | 20 | 2027-01-01T23:40:21Z | 0.1 | no | no | 9.5s | 2027-01-02T03:14:56Z | - |
| `yicai-brief` | `feeds/yicai-brief.xml` | yes | 200 | 50 | 2027-01-02T03:04:39Z | 0.0 | no | no | 2.4s | 2027-01-02T03:14:56Z | - |
| `yicai-latest` | `feeds/yicai-latest.xml` | yes | 200 | 30 | 2027-01-02T03:04:42Z | 0.0 | no | no | 15.3s | 2027-01-02T03:14:56Z | - |
| `yicai-news` | `feeds/yicai-news.xml` | yes | 200 | 30 | 2027-01-02T02:58:56Z | 0.0 | no | no | 17.3s | 2027-01-02T03:14:56Z | - |
| `zaobao-realtime-zfinance` | `feeds/zaobao-realtime-zfinance.xml` | yes | 200 | 27 | 2027-01-01T13:16:46Z | 0.6 | no | no | 8.6s | 2027-01-02T03:14:56Z | - |
| `zhitongcaijing` | `feeds/zhitongcaijing.xml` | yes | 200 | 20 | 2027-01-02T01:37:59Z | 0.1 | no | no | 18.7s | 2027-01-02T03:14:56Z | - |
