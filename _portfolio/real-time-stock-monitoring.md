---
title: "Real-time stock monitoring"
tagline: "A Java console service that polls prices from two exchange feeds and notifies price alerts, a live view and a ticker."
collection: portfolio
when: "May 2025"
start: "2025-05"
end: "2025-05"
stack: [Java, Maven, org.json]
code: "https://github.com/khoadangnguyenn/Real-time-Stock-Monitoring-System"
card_summary: "A Java service that pulls stock prices from HOSE and HNX adapters and pushes them to alert, real-time and ticker views."
permalink: /portfolio/real-time-stock-monitoring/
teaser: /images/work/real-time-stock-monitoring/dashboard.jpg
teaser_video: /images/work/real-time-stock-monitoring/dashboard.mp4   # 2026-12-15 demo UI (PR #1), Java SSE feed, simulated prices
teaser_alt: "The web dashboard: a live price chart, alert list and one card per stock code, marked simulated HOSE / HNX feed"
teaser_caption: "The web dashboard I added streams every price, alert and ticker line from the Java monitor. The feed is simulated."
---
I built a Java 8 and Maven service that polls two exchange feeds, HOSE and HNX, and turns their formats into one price type. It pushes prices to alert, live and ticker views. The demo runs on simulated feeds.

## What the monitor prints

Three viewers watch each price. The alert fires when the price crosses a high or low threshold, and only on the crossing. The real-time view logs a price when it changes. The ticker prints open, high, low, close, volume and average every 10 seconds.

Console of the running monitor for VIC:

```text
[ALERT] VIC price changed significantly to $61250.0
[TICKER] Stock: VIC   | High: 61250.00 | Low: 61250.00 | Open: 61250.00 | Close: 61250.00 | Volume:    12000 | Avg Price: 61250.00 | Timestamp: 2024-03-25 18:00:00
[REALTIME] Realtime Price Update: VIC is now $61000.0
[TICKER] Stock: VIC   | High: 61250.00 | Low: 61000.00 | Open: 61250.00 | Close: 61000.00 | Volume:    10500 | Avg Price: 61125.00 | Timestamp: 2024-03-25 17:00:00
[REALTIME] Realtime Price Update: VIC is now $61250.0
[TICKER] Stock: VIC   | High: 61250.00 | Low: 61000.00 | Open: 61250.00 | Close: 61250.00 | Volume:    12000 | Avg Price: 61166.67 | Timestamp: 2024-03-25 18:00:00
```

## The alert thresholds

The demo watches Vingroup (VIC) with a high and a low alert threshold. A fetch manager runs all fetchers once a minute, for four HOSE and three HNX codes.

<figure><img src="{{ site.baseurl }}/images/work/real-time-stock-monitoring/dashboard-cards.jpg" alt="Stock cards with price, change, session high and low, and alert thresholds, above the ticker lines" loading="lazy" /><figcaption><b>Every code gets a live card, and VIC shows its alert band of 55,000 to 60,000.</b> The ticker lines below come from the same run.</figcaption></figure>

## How it is built

One adapter per exchange turns its data into the common price type behind a shared fetcher interface. A singleton feeder keeps the viewers of each stock code, rejects a second viewer of the same kind per code and notifies the rest on each new price.

<!--lang:vi-->

Mình viết một dịch vụ bằng Java 8 và Maven, định kỳ lấy giá từ hai nguồn dữ liệu của sàn HOSE và HNX, rồi đưa hai định dạng khác nhau về một kiểu giá chung. Dịch vụ đẩy giá tới các màn hình cảnh báo, giá trực tiếp và bảng giá chạy. Bản demo chạy trên các nguồn giá giả lập.

## Màn hình in ra gì

Ba loại màn hình theo dõi mỗi mức giá. Cảnh báo bật khi giá vượt ngưỡng trên hoặc ngưỡng dưới, và chỉ bật đúng lúc vượt. Màn hình thời gian thực ghi log khi giá đổi. Bảng giá chạy (ticker) in giá mở cửa, cao nhất, thấp nhất, đóng cửa, khối lượng và giá trung bình sau mỗi 10 giây.

Console của monitor đang chạy cho mã VIC:

```text
[ALERT] VIC price changed significantly to $61250.0
[TICKER] Stock: VIC   | High: 61250.00 | Low: 61250.00 | Open: 61250.00 | Close: 61250.00 | Volume:    12000 | Avg Price: 61250.00 | Timestamp: 2024-03-25 18:00:00
[REALTIME] Realtime Price Update: VIC is now $61000.0
[TICKER] Stock: VIC   | High: 61250.00 | Low: 61000.00 | Open: 61250.00 | Close: 61000.00 | Volume:    10500 | Avg Price: 61125.00 | Timestamp: 2024-03-25 17:00:00
[REALTIME] Realtime Price Update: VIC is now $61250.0
[TICKER] Stock: VIC   | High: 61250.00 | Low: 61000.00 | Open: 61250.00 | Close: 61250.00 | Volume:    12000 | Avg Price: 61166.67 | Timestamp: 2024-03-25 18:00:00
```

## Ngưỡng cảnh báo

Bản demo theo dõi Vingroup (VIC) với một ngưỡng cảnh báo trên và một ngưỡng dưới. Fetch manager chạy tất cả fetcher mỗi phút một lần, cho bốn mã HOSE và ba mã HNX.

<figure><img src="{{ site.baseurl }}/images/work/real-time-stock-monitoring/dashboard-cards.jpg" alt="Các thẻ cổ phiếu với giá, mức thay đổi, giá cao và thấp trong phiên, ngưỡng cảnh báo, phía trên các dòng ticker" loading="lazy" /><figcaption><b>Mỗi mã có một thẻ cập nhật trực tiếp, và thẻ VIC hiện vùng cảnh báo từ 55.000 đến 60.000.</b> Các dòng ticker bên dưới lấy từ cùng lần chạy.</figcaption></figure>

## Cách xây

Mỗi sàn có một adapter chuyển dữ liệu về kiểu giá chung, đặt sau một interface fetcher dùng chung. Một feeder dạng singleton giữ các màn hình theo dõi của từng mã, từ chối màn hình thứ hai cùng loại trên một mã và báo cho các màn hình còn lại mỗi khi có giá mới.

<!--lang:ja-->

私はJava 8とMavenで、HOSEとHNXという2つの取引所のフィードを定期的に取得し、形式の違うデータを1つの価格型にそろえるサービスを作りました。価格はアラート、リアルタイム表示、ティッカーのビューに配信します。デモはシミュレーションのフィードで動きます。

## モニターの出力

ビューアーは3つあり、すべての価格を見ています。アラートは価格が上限か下限のしきい値をまたいだときだけ発火します。リアルタイム表示は価格が変わったときにログに出力します。ティッカーは10秒ごとに始値、高値、安値、終値、出来高、平均を表示します。

VICを監視中のモニターのコンソール出力です。

```text
[ALERT] VIC price changed significantly to $61250.0
[TICKER] Stock: VIC   | High: 61250.00 | Low: 61250.00 | Open: 61250.00 | Close: 61250.00 | Volume:    12000 | Avg Price: 61250.00 | Timestamp: 2024-03-25 18:00:00
[REALTIME] Realtime Price Update: VIC is now $61000.0
[TICKER] Stock: VIC   | High: 61250.00 | Low: 61000.00 | Open: 61250.00 | Close: 61000.00 | Volume:    10500 | Avg Price: 61125.00 | Timestamp: 2024-03-25 17:00:00
[REALTIME] Realtime Price Update: VIC is now $61250.0
[TICKER] Stock: VIC   | High: 61250.00 | Low: 61000.00 | Open: 61250.00 | Close: 61250.00 | Volume:    12000 | Avg Price: 61166.67 | Timestamp: 2024-03-25 18:00:00
```

## アラートのしきい値

デモではVingroup（VIC）を監視し、アラートのしきい値を上限と下限に1つずつ設定しています。フェッチマネージャーは1分に1回、HOSEの4銘柄とHNXの3銘柄ですべてのフェッチャーを実行します。

<figure><img src="{{ site.baseurl }}/images/work/real-time-stock-monitoring/dashboard-cards.jpg" alt="価格、変動、セッションの高値・安値、アラートしきい値を示す銘柄カードと、その下のティッカー行" loading="lazy" /><figcaption><b>銘柄ごとにライブ更新のカードがあり、VICには55,000〜60,000のアラート帯が表示されます。</b>下のティッカー行は同じ実行のものです。</figcaption></figure>

## 構成

取引所ごとにアダプタが1つあり、共通のフェッチャーインターフェースの背後でデータを共通の価格型に変換します。シングルトンのフィーダーが銘柄コードごとのビューアーを管理し、同じコードに同じ種類のビューアーが2つ目に登録されようとすると拒否して、新しい価格が届くたびに残りに通知します。
