# RSSHub static feeds status

- Generated at: `2027-01-02T10:47:44Z`
- Workflow run: https://github.com/chq201019/rss-feeds/actions/runs/53286270385
- Routes: **54** total, **51** ok, **3** failed, **3** frozen, **1** stale-by-age (threshold default 30 days; see freshness.json)
- A failed route keeps the last good XML file; that file is **frozen**, never counted as a normal success.

## ⚠️ Alerts (frozen / stale)

- **FROZEN (fetch failed, retained previous file):** `eeo-kuaixun`, `jiemian-lists-65`, `sina-finance-rollnews`
- **STALE (latest entry older than threshold):** `meta-ai-blog`

| Type | Slug | File | Latest entry | Age (days) | Limit | Detail |
|---|---|---|---|---|---|---|
| FROZEN | `eeo-kuaixun` | `feeds/eeo-kuaixun.xml` | 2026-12-29T10:47:07Z | 4.0 | 30 | fetch failed: HTTP 503; frozen: fetch failed (HTTP 503), previous file retained |
| FROZEN | `jiemian-lists-65` | `feeds/jiemian-lists-65.xml` | 2027-01-01T04:02:10Z | 1.3 | 30 | fetch failed: TimeoutError: timed out; frozen: fetch failed (TimeoutError: timed out), previous file retained |
| FROZEN | `sina-finance-rollnews` | `feeds/sina-finance-rollnews.xml` | 2027-01-02T03:06:38Z | 0.3 | 30 | fetch failed: HTTP 503; frozen: fetch failed (HTTP 503), previous file retained |
| STALE | `meta-ai-blog` | `feeds/meta-ai-blog.xml` | 2026-07-27T00:00:00Z | 159.4 | 30 | latest entry is 159.4 days old (> 30 days) |

## All routes

| Slug | File | OK | HTTP | Items | Latest entry | Age (d) | Frozen | Stale | Duration | Last success | Error |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `10jqka-realtimenews` | `feeds/10jqka-realtimenews.xml` | yes | 200 | 20 | 2027-01-02T10:42:37Z | 0.0 | no | no | 1.5s | 2027-01-02T10:47:44Z | - |
| `21caijing-channel-redian` | `feeds/21caijing-channel-redian.xml` | yes | 200 | 20 | 2027-01-02T10:43:53Z | 0.0 | no | no | 10.3s | 2027-01-02T10:47:44Z | - |
| `36kr-hot-list` | `feeds/36kr-hot-list.xml` | yes | 200 | 8 | 2027-01-02T04:30:43Z | 0.3 | no | no | 10.4s | 2027-01-02T10:47:44Z | - |
| `36kr-newsflashes` | `feeds/36kr-newsflashes.xml` | yes | 200 | 20 | 2027-01-02T09:00:38Z | 0.1 | no | no | 4.8s | 2027-01-02T10:47:44Z | - |
| `anthropic-news` | `feeds/anthropic-news.xml` | yes | 200 | 10 | 2026-12-21T00:00:00Z | 12.4 | no | no | 2.3s | 2027-01-02T10:47:44Z | - |
| `barronschina` | `feeds/barronschina.xml` | yes | 200 | 20 | 2027-01-02T10:31:00Z | 0.0 | no | no | 0.9s | 2027-01-02T10:47:44Z | - |
| `caixin-database` | `feeds/caixin-database.xml` | yes | 200 | 25 | 2027-01-02T02:24:26Z | 0.3 | no | no | 12.4s | 2027-01-02T10:47:44Z | - |
| `caixin-latest` | `feeds/caixin-latest.xml` | yes | 200 | 20 | 2027-01-02T08:26:20Z | 0.1 | no | no | 11.9s | 2027-01-02T10:47:44Z | - |
| `caixin-weekly` | `feeds/caixin-weekly.xml` | yes | 200 | 10 | 2027-01-04T00:00:00Z | -1.6 | no | no | 7.8s | 2027-01-02T10:47:44Z | - |
| `caixinglobal-latest` | `feeds/caixinglobal-latest.xml` | yes | 200 | 20 | 2027-01-02T01:00:00Z | 0.4 | no | no | 11.7s | 2027-01-02T10:47:44Z | - |
| `chinaventure-news` | `feeds/chinaventure-news.xml` | yes | 200 | 20 | 2027-01-02T07:31:47Z | 0.1 | no | no | 11.7s | 2027-01-02T10:47:44Z | - |
| `cls-depth-1000` | `feeds/cls-depth-1000.xml` | yes | 200 | 38 | 2027-01-02T10:31:33Z | 0.0 | no | no | 15.0s | 2027-01-02T10:47:44Z | - |
| `cls-hot` | `feeds/cls-hot.xml` | yes | 200 | 13 | 2027-01-02T02:35:18Z | 0.3 | no | no | 4.5s | 2027-01-02T10:47:44Z | - |
| `cls-telegraph` | `feeds/cls-telegraph.xml` | yes | 200 | 20 | 2027-01-02T10:42:30Z | 0.0 | no | no | 1.2s | 2027-01-02T10:47:44Z | - |
| `cyzone` | `feeds/cyzone.xml` | yes | 200 | 5 | 2027-01-02T10:36:41Z | 0.0 | no | no | 12.2s | 2027-01-02T10:47:44Z | - |
| `eastmoney-report-strategyreport` | `feeds/eastmoney-report-strategyreport.xml` | yes | 200 | 50 | 2026-12-31T16:00:00Z | 1.8 | no | no | 27.6s | 2027-01-02T10:47:44Z | - |
| `eeo-kuaixun` | `feeds/eeo-kuaixun.xml` | NO | 503 | 50 | 2026-12-29T10:47:07Z | 4.0 | YES | YES | 15.9s | 2027-01-01T01:20:05Z | HTTP 503 |
| `fortunechina` | `feeds/fortunechina.xml` | yes | 200 | 15 | 2027-01-01T00:00:00Z | 1.4 | no | no | 11.1s | 2027-01-02T10:47:44Z | - |
| `geekpark` | `feeds/geekpark.xml` | yes | 200 | 20 | 2027-01-02T00:15:10Z | 0.4 | no | no | 13.4s | 2027-01-02T10:47:44Z | - |
| `gelonghui-home` | `feeds/gelonghui-home.xml` | yes | 200 | 12 | 2027-01-02T09:24:36Z | 0.1 | no | no | 3.6s | 2027-01-02T10:47:44Z | - |
| `gelonghui-hot-article` | `feeds/gelonghui-hot-article.xml` | yes | 200 | 10 | 2027-01-02T09:44:46Z | 0.0 | no | no | 2.3s | 2027-01-02T10:47:44Z | - |
| `gelonghui-live` | `feeds/gelonghui-live.xml` | yes | 200 | 15 | 2027-01-02T10:43:12Z | 0.0 | no | no | 1.2s | 2027-01-02T10:47:44Z | - |
| `guokr-scientific` | `feeds/guokr-scientific.xml` | yes | 200 | 10 | 2026-12-31T10:15:08Z | 2.0 | no | no | 4.5s | 2027-01-02T10:47:44Z | - |
| `huxiu-article` | `feeds/huxiu-article.xml` | yes | 200 | 20 | 2027-01-02T10:33:04Z | 0.0 | no | no | 5.7s | 2027-01-02T10:47:44Z | - |
| `huxiu-moment` | `feeds/huxiu-moment.xml` | yes | 200 | 20 | 2027-01-02T10:24:38Z | 0.0 | no | no | 3.6s | 2027-01-02T10:47:44Z | - |
| `jiemian-lists-65` | `feeds/jiemian-lists-65.xml` | NO | - | 9 | 2027-01-01T04:02:10Z | 1.3 | YES | YES | 90.1s | 2027-01-02T03:14:56Z | TimeoutError: timed out |
| `jin10` | `feeds/jin10.xml` | yes | 200 | 21 | 2027-01-02T10:42:09Z | 0.0 | no | no | 1.7s | 2027-01-02T10:47:44Z | - |
| `jin10-category-36` | `feeds/jin10-category-36.xml` | yes | 200 | 79 | 2027-01-02T08:59:15Z | 0.1 | no | no | 1.6s | 2027-01-02T10:47:44Z | - |
| `jisilu-explore` | `feeds/jisilu-explore.xml` | yes | 200 | 30 | 2027-01-02T08:47:00Z | 0.1 | no | no | 9.2s | 2027-01-02T10:47:44Z | - |
| `juejin-trending-ai-monthly` | `feeds/juejin-trending-ai-monthly.xml` | yes | 200 | 20 | 2026-12-22T17:41:14Z | 10.7 | no | no | 14.2s | 2027-01-02T10:47:44Z | - |
| `meta-ai-blog` | `feeds/meta-ai-blog.xml` | yes | 200 | 12 | 2026-07-27T00:00:00Z | 159.4 | no | YES | 1.9s | 2027-01-02T10:47:44Z | - |
| `mydrivers` | `feeds/mydrivers.xml` | yes | 200 | 20 | 2027-01-02T09:53:00Z | 0.0 | no | no | 27.0s | 2027-01-02T10:47:44Z | - |
| `nbd` | `feeds/nbd.xml` | yes | 200 | 50 | 2027-01-02T10:07:25Z | 0.0 | no | no | 42.6s | 2027-01-02T10:47:44Z | - |
| `nbd-332` | `feeds/nbd-332.xml` | yes | 200 | 20 | 2027-01-02T10:28:48Z | 0.0 | no | no | 25.7s | 2027-01-02T10:47:44Z | - |
| `paulgraham-articles` | `feeds/paulgraham-articles.xml` | yes | 200 | 30 | - | - | no | no | 4.2s | 2027-01-02T10:47:44Z | - |
| `pingwest-status` | `feeds/pingwest-status.xml` | yes | 200 | 31 | 2027-01-01T14:15:02Z | 0.9 | no | no | 1.9s | 2027-01-02T10:47:44Z | - |
| `sina-finance-china` | `feeds/sina-finance-china.xml` | yes | 200 | 50 | 2027-01-02T10:45:36Z | 0.0 | no | no | 24.3s | 2027-01-02T10:47:44Z | - |
| `sina-finance-rollnews` | `feeds/sina-finance-rollnews.xml` | NO | 503 | 50 | 2027-01-02T03:06:38Z | 0.3 | YES | YES | 13.2s | 2027-01-02T03:14:56Z | HTTP 503 |
| `sina-finance-stock-usstock` | `feeds/sina-finance-stock-usstock.xml` | yes | 200 | 20 | 2027-01-02T10:40:07Z | 0.0 | no | no | 14.8s | 2027-01-02T10:47:44Z | - |
| `stcn-article-list-kx` | `feeds/stcn-article-list-kx.xml` | yes | 200 | 30 | 2027-01-02T10:44:00Z | 0.0 | no | no | 15.9s | 2027-01-02T10:47:44Z | - |
| `stcn-article-list-yw` | `feeds/stcn-article-list-yw.xml` | yes | 200 | 10 | 2027-01-02T00:08:00Z | 0.4 | no | no | 2.7s | 2027-01-02T10:47:44Z | - |
| `thepaper-featured` | `feeds/thepaper-featured.xml` | yes | 200 | 21 | 2027-01-02T10:43:40Z | 0.0 | no | no | 14.4s | 2027-01-02T10:47:44Z | - |
| `tmtpost-nictation` | `feeds/tmtpost-nictation.xml` | yes | 200 | 40 | 2027-01-02T10:43:23Z | 0.0 | no | no | 1.5s | 2027-01-02T10:47:44Z | - |
| `wallstreetcn-hot` | `feeds/wallstreetcn-hot.xml` | yes | 200 | 10 | 2027-01-02T09:24:28Z | 0.1 | no | no | 2.3s | 2027-01-02T10:47:44Z | - |
| `wallstreetcn-live` | `feeds/wallstreetcn-live.xml` | yes | 200 | 100 | 2027-01-02T10:42:52Z | 0.0 | no | no | 0.9s | 2027-01-02T10:47:44Z | - |
| `wallstreetcn-news` | `feeds/wallstreetcn-news.xml` | yes | 200 | 28 | 2027-01-02T10:45:54Z | 0.0 | no | no | 13.9s | 2027-01-02T10:47:44Z | - |
| `xueqiu-hots` | `feeds/xueqiu-hots.xml` | yes | 200 | 10 | 2027-01-02T06:24:43Z | 0.2 | no | no | 4.5s | 2027-01-02T10:47:44Z | - |
| `xueqiu-today` | `feeds/xueqiu-today.xml` | yes | 200 | 15 | 2027-01-02T09:29:40Z | 0.1 | no | no | 8.0s | 2027-01-02T10:47:44Z | - |
| `yahoo-finance-latest-news` | `feeds/yahoo-finance-latest-news.xml` | yes | 200 | 20 | 2027-01-02T10:00:21Z | 0.0 | no | no | 11.1s | 2027-01-02T10:47:44Z | - |
| `yicai-brief` | `feeds/yicai-brief.xml` | yes | 200 | 50 | 2027-01-02T10:46:00Z | 0.0 | no | no | 1.8s | 2027-01-02T10:47:44Z | - |
| `yicai-latest` | `feeds/yicai-latest.xml` | yes | 200 | 30 | 2027-01-02T10:46:03Z | 0.0 | no | no | 16.9s | 2027-01-02T10:47:44Z | - |
| `yicai-news` | `feeds/yicai-news.xml` | yes | 200 | 30 | 2027-01-02T09:09:15Z | 0.1 | no | no | 18.0s | 2027-01-02T10:47:44Z | - |
| `zaobao-realtime-zfinance` | `feeds/zaobao-realtime-zfinance.xml` | yes | 200 | 27 | 2027-01-02T06:19:49Z | 0.2 | no | no | 10.2s | 2027-01-02T10:47:44Z | - |
| `zhitongcaijing` | `feeds/zhitongcaijing.xml` | yes | 200 | 20 | 2027-01-02T09:48:27Z | 0.0 | no | no | 20.0s | 2027-01-02T10:47:44Z | - |
