---
title: "Crowd navigation with deep RL"
about: "A SARL robot policy trained on real pedestrian scenarios"
tagline: "A robot policy that learns to walk through a crowd: 8 of 8 validation scenarios reached with no collision."
collection: portfolio
when: "Mar – Apr 2026"
start: "2026-03"
end: "2026-04"
role: "Research intern"
context: "Internship, EyeCode Tech"
stack: [PyTorch, SARL, CrowdNav, imitation learning, Docker]
results:
  - "8 of 8 validation scenarios reached with no collision at the final checkpoint, up from 4 of 8 after imitation learning."
  - "83% of the last 100 training episodes reached the goal."
teaser: /images/work/rl-crowd-nav/curve.jpg
teaser_alt: "Left: share of training episodes that reached the goal and that collided, as a moving average. Right: validation scenarios reaching the goal every 100 episodes"
teaser_caption: "From the training log. Left: training episodes, moving average of 50. Right: the 8 validation scenarios, checked every 100 episodes."
card_summary: "A SARL crowd-navigation policy, warm-started by imitation learning and fine-tuned with RL on real pedestrian scenarios."
card_result: "8/8 validation scenarios, no collision"
card_thumb: /images/work/rl-crowd-nav/thumb.jpg
permalink: /portfolio/rl-crowd-navigation/
---
During my internship at EyeCode Tech I trained a robot to reach a goal through moving pedestrians. At the final checkpoint the policy reaches the goal in all 8 validation scenarios without touching anyone.

## From a baseline to real scenarios

I first reproduced CADRL on the official CrowdNav simulator, so the team had a reference point. I then moved to SARL, which scores each pedestrian with attention and plans from the whole crowd at once. Instead of random circles of people, I trained it on the company's recorded pedestrian scenarios: 74 for training, 8 for validation, and two held-out test sets.

## Training

The robot first copies ORCA, a classic collision-avoidance planner, for 300 episodes. Reinforcement learning then takes over for about 1,000 episodes, with exploration falling from 50% to 10%. Each step the robot picks one of 81 moves: 5 speeds in 16 directions, or stop.

<figure><img src="{{ site.baseurl }}/images/work/rl-crowd-nav/curve.jpg" alt="Left: share of training episodes that reached the goal and that collided, as a moving average. Right: validation scenarios reaching the goal every 100 episodes" loading="lazy" /><figcaption><b>Validation climbs from 4 of 8 scenarios after imitation learning to 8 of 8, with no collision, at the final checkpoint.</b> In training, 83% of the last 100 episodes reached the goal.</figcaption></figure>

## On scenarios it has never seen

The test videos come straight from the simulator. Yellow is the robot, the red star is its goal, and the numbered circles are pedestrians.

<div class="pj-pair"><figure><video controls muted loop playsinline preload="metadata" poster="{{ site.baseurl }}/images/work/rl-crowd-nav/sarl-unseen-poster.jpg" src="{{ site.baseurl }}/images/work/rl-crowd-nav/sarl-unseen.mp4"></video><figcaption><b>SARL on the unseen test set.</b> Two episodes: the robot moves up past the group of pedestrians and stops on the goal. One frame per second of simulation.</figcaption></figure><figure><video controls muted loop playsinline preload="metadata" poster="{{ site.baseurl }}/images/work/rl-crowd-nav/cadrl-poster.jpg" src="{{ site.baseurl }}/images/work/rl-crowd-nav/cadrl.mp4"></video><figcaption><b>CADRL baseline on CrowdNav.</b> The robot swings wide around a pedestrian crossing its path, then turns back to the goal.</figcaption></figure></div>

<p class="pj-credit">CrowdNav and SARL are by the VITA lab at EPFL (Chen et al., ICRA 2019); CADRL is by Chen et al. (ICRA 2017). The pedestrian scenarios belong to EyeCode Tech.</p>

<!--lang:vi-->

Trong đợt thực tập ở EyeCode Tech, mình huấn luyện một robot đi tới đích xuyên qua dòng người đang di chuyển. Ở checkpoint cuối, policy tới đích ở cả 8 kịch bản kiểm định mà không chạm vào ai.

## Từ baseline đến kịch bản thật

Đầu tiên, mình tái hiện CADRL trên bộ mô phỏng CrowdNav chính thức để nhóm có mốc so sánh. Sau đó mình chuyển sang SARL, phương pháp dùng attention để chấm từng người đi bộ và lập kế hoạch dựa trên cả đám đông cùng lúc. Thay vì những vòng tròn người sinh ngẫu nhiên, mình huấn luyện trên các kịch bản người đi bộ mà công ty đã ghi lại: 74 kịch bản để huấn luyện, 8 để kiểm định, và hai tập kiểm thử riêng.

## Huấn luyện

Robot bắt chước ORCA, một bộ lập kế hoạch tránh va chạm cổ điển, trong 300 episode đầu. Sau đó học tăng cường tiếp quản trong khoảng 1.000 episode, với tỷ lệ khám phá giảm từ 50% xuống 10%. Mỗi bước, robot chọn một trong 81 cách đi: 5 mức tốc độ theo 16 hướng, hoặc dừng lại.

<figure><img src="{{ site.baseurl }}/images/work/rl-crowd-nav/curve.jpg" alt="Trái: tỷ lệ episode huấn luyện tới đích và va chạm, trung bình trượt. Phải: số kịch bản kiểm định tới đích sau mỗi 100 episode" loading="lazy" /><figcaption><b>Kết quả kiểm định tăng từ 4/8 kịch bản sau giai đoạn bắt chước lên 8/8, không va chạm, ở checkpoint cuối.</b> Trong huấn luyện, 83% của 100 episode cuối tới được đích.</figcaption></figure>

## Trên các kịch bản chưa từng gặp

Video kiểm thử lấy thẳng từ bộ mô phỏng. Vàng là robot, ngôi sao đỏ là đích, các vòng tròn có số là người đi bộ.

<div class="pj-pair"><figure><video controls muted loop playsinline preload="metadata" poster="{{ site.baseurl }}/images/work/rl-crowd-nav/sarl-unseen-poster.jpg" src="{{ site.baseurl }}/images/work/rl-crowd-nav/sarl-unseen.mp4"></video><figcaption><b>SARL trên tập kiểm thử chưa từng gặp.</b> Hai episode: robot đi lên, vượt qua nhóm người đi bộ và dừng đúng ở đích. Mỗi khung hình là một giây mô phỏng.</figcaption></figure><figure><video controls muted loop playsinline preload="metadata" poster="{{ site.baseurl }}/images/work/rl-crowd-nav/cadrl-poster.jpg" src="{{ site.baseurl }}/images/work/rl-crowd-nav/cadrl.mp4"></video><figcaption><b>Baseline CADRL trên CrowdNav.</b> Robot vòng rộng quanh một người đang cắt ngang đường, rồi quay lại hướng về đích.</figcaption></figure></div>

<p class="pj-credit">CrowdNav và SARL là công trình của phòng VITA, EPFL (Chen và cộng sự, ICRA 2019); CADRL là của Chen và cộng sự (ICRA 2017). Các kịch bản người đi bộ thuộc về EyeCode Tech.</p>

<!--lang:ja-->

EyeCode Techでのインターンで、動く歩行者の間を抜けてゴールに向かうロボットを学習させました。最終チェックポイントでは、8つの検証シナリオすべてで誰にも触れずにゴールに到達します。

## ベースラインから実シナリオへ

まず公式のCrowdNavシミュレータでCADRLを再現し、チームの比較基準を作りました。次にSARLに移りました。SARLはattentionで歩行者一人ひとりを評価し、群衆全体をまとめて見て経路を決めます。ランダムに円状に配置した人ではなく、会社が記録した歩行者シナリオで学習させました。学習用74、検証用8、さらに別のテストセットが2つあります。

## 学習

ロボットは最初の300エピソードで、古典的な衝突回避プランナーであるORCAを模倣します。その後、約1,000エピソードを強化学習で進め、探索率を50%から10%に下げました。各ステップでロボットは81通りの動きから1つを選びます。5段階の速度×16方向、または停止です。

<figure><img src="{{ site.baseurl }}/images/work/rl-crowd-nav/curve.jpg" alt="左：学習エピソードのゴール到達率と衝突率（移動平均）。右：100エピソードごとの検証シナリオのゴール到達数" loading="lazy" /><figcaption><b>検証結果は、模倣学習後の8シナリオ中4から、最終チェックポイントで8中8（衝突なし）まで上がりました。</b>学習では、最後の100エピソードの83%がゴールに到達しました。</figcaption></figure>

## 未知のシナリオで

テスト動画はシミュレータの出力そのままです。黄色がロボット、赤い星がゴール、番号付きの円が歩行者です。

<div class="pj-pair"><figure><video controls muted loop playsinline preload="metadata" poster="{{ site.baseurl }}/images/work/rl-crowd-nav/sarl-unseen-poster.jpg" src="{{ site.baseurl }}/images/work/rl-crowd-nav/sarl-unseen.mp4"></video><figcaption><b>未知テストセットでのSARL。</b> 2エピソード：ロボットは歩行者の集団の横を抜けて進み、ゴールで止まります。1フレームがシミュレーションの1秒です。</figcaption></figure><figure><video controls muted loop playsinline preload="metadata" poster="{{ site.baseurl }}/images/work/rl-crowd-nav/cadrl-poster.jpg" src="{{ site.baseurl }}/images/work/rl-crowd-nav/cadrl.mp4"></video><figcaption><b>CrowdNavでのCADRLベースライン。</b> 進路を横切る歩行者を大きく回り込み、ゴールへ戻ります。</figcaption></figure></div>

<p class="pj-credit">CrowdNavとSARLはEPFLのVITAラボによるもの（Chen et al., ICRA 2019）、CADRLはChen et al.（ICRA 2017）によるものです。歩行者シナリオはEyeCode Techに帰属します。</p>
