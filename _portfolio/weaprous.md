---
title: "WeApRous"
excerpt: "Course assignment. An HTTP server, a virtual-host reverse proxy with round-robin and a peer-to-peer chat, all written on raw TCP sockets in Python."
tagline: "A small HTTP stack on raw TCP sockets: a virtual-host reverse proxy with round-robin, a REST router and two peer-to-peer chats."
collection: portfolio
when: "Nov 2025"   # first/last push month on GitHub, from _data/projects.yml
start: "2025-11"
end: "2025-11"
context: "Course assignment, CO3093/CO3094 (HCMUT)"
stack: [Python, TCP sockets, threading, Flask]
code: "https://github.com/khoadangnguyenn/WeApRous"
teaser: /images/work/weaprous/flask-chat.jpg
teaser_alt: "Chat page of the Flask demo after login, with one message sent"
teaser_caption: "The Flask demo's chat page after login, with a demo account."
card_summary: "Network programming assignment: a threaded HTTP backend, a round-robin reverse proxy and two peer-to-peer chats on raw Python sockets."
permalink: /portfolio/weaprous/
---
I wrote the core of WeApRous, a small HTTP stack on raw TCP sockets in Python: a threaded backend, a round-robin reverse proxy and two peer-to-peer chats. It is a networking course assignment (CO3093/CO3094 at HCMUT).

## Round-robin across three backends

Each backend starts one thread per client and routes by method and path. The proxy in front picks a backend from the Host header, with a counter per host. An unknown host gets a 404. The sample config lists two backends, and this run used three.

<figure><img src="{{ site.baseurl }}/images/work/weaprous/rr-requests-per-backend.jpg" alt="Bar chart of 10 requests per backend and a dot plot showing the three backends taking turns across 30 requests" loading="lazy" /><figcaption><b>The proxy spread 30 requests evenly, 10 to each of the three backends.</b> Each dot on the right is one request, and the backends take turns in strict rotation.</figcaption></figure>

Proxy log for the first three requests, each sent to the next backend:

```text
[Proxy] Applying round-robin for app2.local
[Proxy] Host name app2.local is forwarded to 127.0.0.1:9002
[Proxy] Applying round-robin for app2.local
[Proxy] Host name app2.local is forwarded to 127.0.0.1:9003
[Proxy] Applying round-robin for app2.local
[Proxy] Host name app2.local is forwarded to 127.0.0.1:9004
```

## Two peer-to-peer chats

One chat is one-to-one over TCP: one side listens on a port and the other connects. The other chat uses a tracker. Each peer registers, asks for the peer list as JSON and messages every peer directly.

Consoles of two peers on one machine, the listening peer first, then the connecting peer:

```text
Listening on 0.0.0.0:9101 — waiting for peer...
Connected by ('127.0.0.1', 49620)
Peer: hello A, this is peer B
Connecting to 127.0.0.1:9101 ...
Connected — you can type messages. Type /quit to exit.
Peer: hi from peer A
```

## Flask demo with login

A Flask demo adds login and registration. It issues a signed token valid for one hour and serves the chat page shown at the top.

<figure><img src="{{ site.baseurl }}/images/work/weaprous/flask-login.jpg" alt="Login form of the Flask demo with username and password fields" loading="lazy" /><figcaption><b>The demo's login form, with a link to register.</b></figcaption></figure>

<!--lang:vi-->

Mình viết phần lõi của WeApRous, một chồng HTTP nhỏ chạy thẳng trên socket TCP bằng Python: backend đa luồng, reverse proxy chia tải round-robin và hai ứng dụng chat peer-to-peer. Đây là bài tập lớn của môn mạng máy tính (CO3093/CO3094 ở ĐH Bách khoa).

## Round-robin trên ba backend

Mỗi backend mở một thread cho mỗi client và định tuyến theo method và path. Proxy đứng trước chọn backend từ header Host, với một bộ đếm riêng cho từng host. Host lạ nhận về 404. Config mẫu khai báo hai backend, còn lần chạy này dùng ba.

<figure><img src="{{ site.baseurl }}/images/work/weaprous/rr-requests-per-backend.jpg" alt="Biểu đồ cột 10 request cho mỗi backend và biểu đồ chấm cho thấy ba backend nhận lần lượt qua 30 request" loading="lazy" /><figcaption><b>Proxy chia đều 30 request, mỗi backend trong ba backend nhận 10.</b> Mỗi chấm bên phải là một request, và các backend nhận lần lượt theo vòng.</figcaption></figure>

Log của proxy cho ba request đầu, mỗi request đi tới một backend kế tiếp:

```text
[Proxy] Applying round-robin for app2.local
[Proxy] Host name app2.local is forwarded to 127.0.0.1:9002
[Proxy] Applying round-robin for app2.local
[Proxy] Host name app2.local is forwarded to 127.0.0.1:9003
[Proxy] Applying round-robin for app2.local
[Proxy] Host name app2.local is forwarded to 127.0.0.1:9004
```

## Hai ứng dụng chat peer-to-peer

Một chat là một-một qua TCP: một bên lắng nghe trên một cổng, bên kia kết nối vào. Chat còn lại dùng tracker. Mỗi peer đăng ký, xin danh sách peer dạng JSON rồi nhắn trực tiếp cho từng peer.

Console của hai peer trên cùng một máy, peer lắng nghe trước, rồi tới peer kết nối:

```text
Listening on 0.0.0.0:9101 — waiting for peer...
Connected by ('127.0.0.1', 49620)
Peer: hello A, this is peer B
Connecting to 127.0.0.1:9101 ...
Connected — you can type messages. Type /quit to exit.
Peer: hi from peer A
```

## Bản demo Flask có đăng nhập

Bản demo Flask bổ sung đăng nhập và đăng ký. Nó cấp token có chữ ký, hiệu lực một giờ, và phục vụ trang chat ở đầu bài.

<figure><img src="{{ site.baseurl }}/images/work/weaprous/flask-login.jpg" alt="Form đăng nhập của bản demo Flask với ô tên đăng nhập và mật khẩu" loading="lazy" /><figcaption><b>Form đăng nhập của bản demo, có liên kết sang trang đăng ký.</b></figcaption></figure>

<!--lang:ja-->

私はWeApRousの中核部分を書きました。PythonでTCPソケットの上に直接作った小さなHTTPスタックで、マルチスレッドのバックエンド、ラウンドロビンのリバースプロキシ、2種類のピアツーピアチャットを備えています。HCMUTのネットワーク科目（CO3093/CO3094）の課題です。

## 3つのバックエンドへのラウンドロビン

各バックエンドはクライアントごとにスレッドを1つ立て、メソッドとパスでルーティングします。手前のプロキシはHostヘッダーでバックエンドを選び、ホストごとにカウンタを持ちます。未知のホストには404を返します。サンプル設定のバックエンドは2つで、この実行では3つ使いました。

<figure><img src="{{ site.baseurl }}/images/work/weaprous/rr-requests-per-backend.jpg" alt="バックエンドごとに10件のリクエストを示す棒グラフと、30件のリクエストで3つのバックエンドが交代する様子を示す点のグラフ" loading="lazy" /><figcaption><b>プロキシは30件のリクエストを均等に振り分け、3つのバックエンドが各10件ずつ受け取りました。</b> 右の点が1リクエストで、バックエンドは厳密な順番で交代します。</figcaption></figure>

最初の3リクエストのプロキシログです。リクエストごとに次のバックエンドへ転送されています。

```text
[Proxy] Applying round-robin for app2.local
[Proxy] Host name app2.local is forwarded to 127.0.0.1:9002
[Proxy] Applying round-robin for app2.local
[Proxy] Host name app2.local is forwarded to 127.0.0.1:9003
[Proxy] Applying round-robin for app2.local
[Proxy] Host name app2.local is forwarded to 127.0.0.1:9004
```

## 2種類のピアツーピアチャット

1つは1対1のTCPチャットで、一方がポートで待ち受け、もう一方が接続します。もう1つはトラッカーを使います。各ピアが登録し、ピア一覧をJSONで受け取って、それぞれのピアに直接メッセージを送ります。

同じマシン上の2つのピアのコンソールです。先に待ち受け側、次に接続側です。

```text
Listening on 0.0.0.0:9101 — waiting for peer...
Connected by ('127.0.0.1', 49620)
Peer: hello A, this is peer B
Connecting to 127.0.0.1:9101 ...
Connected — you can type messages. Type /quit to exit.
Peer: hi from peer A
```

## ログイン付きのFlaskデモ

Flaskのデモでは、ログインとユーザー登録を追加しています。有効期限1時間の署名付きトークンを発行し、冒頭のチャットページを配信します。

<figure><img src="{{ site.baseurl }}/images/work/weaprous/flask-login.jpg" alt="Flaskデモのログインフォーム。ユーザー名とパスワードの入力欄がある" loading="lazy" /><figcaption><b>デモのログインフォームです。登録ページへのリンクがあります。</b></figcaption></figure>
