---
title: "Vision Interface for Lite 3"
tagline: "A browser interface that drives the Lite3 quadruped robot and streams its camera live, built at VNPT Lab with Coteccons."
collection: portfolio
when: "Jan – Mar 2026"
start: "2026-01"
end: "2026-03"
role: "Backend, 3 people"
context: "VNPT Lab × Coteccons"
stack: [Python, Flask, OpenCV, UDP, RTSP, JavaScript, Docker]
teaser: /images/work/lite3/towing-poster.jpg
teaser_video: /images/work/lite3/towing.mp4   # 2026-12-15, team demo video (Downloads/Demo_robotDog/Demo.mp4), audio removed
teaser_alt: "The Lite3 robot dog pulling a wheeled cart across a lab floor"
card_summary: "A Flask and JavaScript interface that drives the Lite3 quadruped over UDP and streams its camera to the browser."
card_thumb: /images/work/lite3/robot.jpg
thumb: /images/work/lite3/robot.jpg
thumb_alt: "The Lite3 quadruped robot standing on a paved path"
permalink: /projects/lite3-vision-interface/
redirect_from:   # 2026-12-16: the pages used to live under /portfolio/ (a leftover of the template)
  - /portfolio/lite3-vision-interface/
---
In a team of three at VNPT Lab, working with Coteccons, I wrote the backend of a web interface for the Lite3 quadruped robot. It drives the robot from a browser and shows its camera live.

## Driving from the browser

<figure><img src="{{ site.baseurl }}/images/work/lite3/dashboard.jpg" alt="The control page on a laptop: the robot's live camera view above the movement keys and speed settings" loading="lazy" /></figure>

W, A, S and D move the robot, Q and E turn it. Three speed modes scale motion to 75%, 100% or 120%. Buttons make it stand, sit or stop at once.

## On the floor

<div class="pj-pair"><figure><video controls muted loop playsinline preload="metadata" poster="{{ site.baseurl }}/images/work/lite3/corridor-poster.jpg" src="{{ site.baseurl }}/images/work/lite3/corridor.mp4"></video><figcaption>Walking down a corridor.</figcaption></figure><figure><video controls muted loop playsinline preload="metadata" poster="{{ site.baseurl }}/images/work/lite3/turns-poster.jpg" src="{{ site.baseurl }}/images/work/lite3/turns.mp4"></video><figcaption>Turning between chairs.</figcaption></figure></div>

## How the backend talks to the robot

The Flask API sends each command to the robot's motion host as a UDP packet and keeps the link alive with a heartbeat twice a second. OpenCV reads the robot's RTSP camera stream and serves it to the page as MJPEG. The app ships in a Docker image.

<!--lang:vi-->

Trong một nhóm ba người ở VNPT Lab, hợp tác với Coteccons, mình viết backend cho giao diện web điều khiển robot bốn chân Lite3. Giao diện lái robot ngay trên trình duyệt và hiển thị trực tiếp hình ảnh từ camera của robot.

## Lái robot trên trình duyệt

<figure><img src="{{ site.baseurl }}/images/work/lite3/dashboard.jpg" alt="Trang điều khiển trên laptop: hình camera trực tiếp của robot nằm trên các phím di chuyển và phần chỉnh tốc độ" loading="lazy" /></figure>

W, A, S, D để đi, Q và E để xoay. Ba chế độ tốc độ điều chỉnh chuyển động xuống 75 %, giữ 100 % hoặc tăng lên 120 %. Các nút bấm cho robot đứng dậy, ngồi xuống hoặc dừng ngay.

## Chạy thật

<div class="pj-pair"><figure><video controls muted loop playsinline preload="metadata" poster="{{ site.baseurl }}/images/work/lite3/corridor-poster.jpg" src="{{ site.baseurl }}/images/work/lite3/corridor.mp4"></video><figcaption>Đi dọc hành lang.</figcaption></figure><figure><video controls muted loop playsinline preload="metadata" poster="{{ site.baseurl }}/images/work/lite3/turns-poster.jpg" src="{{ site.baseurl }}/images/work/lite3/turns.mp4"></video><figcaption>Xoay hướng giữa những chiếc ghế.</figcaption></figure></div>

## Backend nói chuyện với robot thế nào

API Flask gửi từng lệnh tới motion host của robot dưới dạng gói UDP, và giữ kết nối bằng heartbeat hai lần mỗi giây. OpenCV đọc dòng hình RTSP từ camera của robot rồi phát lên trang dưới dạng MJPEG. Ứng dụng đóng gói sẵn trong một Docker image.

<!--lang:ja-->

VNPT LabでCotecconsと協力した3人チームで、私は四足歩行ロボットLite3を操作するWebインターフェースのバックエンドを書きました。ブラウザからロボットを動かし、カメラ映像をライブで表示します。

## ブラウザからの操作

<figure><img src="{{ site.baseurl }}/images/work/lite3/dashboard.jpg" alt="ノートPCに表示した操作ページ。ロボットのライブカメラ映像の下に移動キーと速度設定があります" loading="lazy" /></figure>

W、A、S、Dで移動し、QとEで旋回します。3つの速度モードで、動きを75%、100%、120%に切り替えます。ボタンで立つ、座る、即時停止ができます。

## 実際の動き

<div class="pj-pair"><figure><video controls muted loop playsinline preload="metadata" poster="{{ site.baseurl }}/images/work/lite3/corridor-poster.jpg" src="{{ site.baseurl }}/images/work/lite3/corridor.mp4"></video><figcaption>廊下を歩く様子。</figcaption></figure><figure><video controls muted loop playsinline preload="metadata" poster="{{ site.baseurl }}/images/work/lite3/turns-poster.jpg" src="{{ site.baseurl }}/images/work/lite3/turns.mp4"></video><figcaption>椅子の間で向きを変える様子。</figcaption></figure></div>

## バックエンドとロボットの通信

Flask APIは各コマンドをUDPパケットとしてロボットのモーションホストに送り、毎秒2回のハートビートで接続を保ちます。OpenCVがロボットのRTSPカメラ映像を読み込み、MJPEGとしてページに配信します。アプリはDockerイメージで配布しています。
