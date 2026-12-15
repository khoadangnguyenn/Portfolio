---
title: "NeuroDrive-K"
tagline: "A modular path planner for autonomous driving that predicts behaviour, scores risk, applies safety rules and plans with A*."
collection: portfolio
when: "Jan – May 2026"
start: "2026-01"
end: "2026-05"
role: "Team lead, 4 people"
context: "Course project, Introduction to AI, HCMUT"
stack: [Python, XGBoost, scikit-learn, SHAP, A*, Bayesian inference]
code: "https://github.com/khoadangnguyenn/NeuroDrive-K"
links:
  - {label: "Report (PDF, Vietnamese)", url: "https://github.com/khoadangnguyenn/NeuroDrive-K/blob/main/reports/A%20Path%20Planning%20Modular%20Framework%20for%20Autonomous%20Driving%20Systems.pdf"}
results:
  - "XGBoost reaches 78.2% accuracy on five-class traffic-behaviour prediction (Random Forest 76.2%, Naive Bayes 67.9%)."
  - "XGBoost risk regression reaches R² 0.9944 and MAE 0.0077 (Decision Tree R² 0.9534)."
  - "A* search takes 24–33 ms per scenario. It found a valid path in 90% of urban runs and 100% of highway and fog runs."
teaser: /images/work/neurodrive-k/rerun-scenario-14.jpg
teaser_alt: "Grid map of an overtake scenario: the ego vehicle steers around an obstacle to a goal along a cyan path"
teaser_caption: "Scenario 14 from the simulator: the planner overtakes an obstacle (risk score 0.63)."
card_summary: "A hybrid driving planner: XGBoost behaviour and risk prediction, a Bayesian risk update, safety rules and A* search on a 120×80 cost grid."
card_result: "78.2% behaviour accuracy, R² 0.9944, A* under 35 ms"
permalink: /portfolio/neurodrive-k/
---
I led a four-person team that built NeuroDrive-K, a path planner for self-driving cars. Its XGBoost model predicts traffic behaviour at 78.2% accuracy. I designed the hybrid architecture, built the path-planning module and trained the models.

## What the model reads

Physics features such as time to collision and braking urgency feed the models, which predict one of five behaviours and a risk score. A Bayesian update, IF-THEN safety rules and A* on a 120×80 cost grid turn that into a path.

<figure><img src="{{ site.baseurl }}/images/work/neurodrive-k/repo-shap-importance.jpg" alt="Horizontal bar chart of the top 15 SHAP features, with obstacle distance longest" loading="lazy" /><figcaption><b>Obstacle distance dominates the behaviour model.</b></figcaption></figure>

## Scores on simulated data

XGBoost reaches 78.2% accuracy on five-class behaviour prediction, ahead of Random Forest (76.2%) and Naive Bayes (67.9%). For risk it reaches R² 0.9944 and MAE 0.0077, against R² 0.9534 for Decision Tree.

<figure><img src="{{ site.baseurl }}/images/work/neurodrive-k/chart-model-comparison.jpg" alt="Two bar charts: accuracy of four behaviour models and R² of three risk models, with XGBoost highest in both" loading="lazy" /><figcaption><b>XGBoost leads both tasks on the simulated data.</b></figcaption></figure>

## An overtake, step by step

In scenario 14 the planner routes around an obstacle on a risk-weighted cost grid. The vehicle then drives the path to the goal.

<figure><video controls muted loop playsinline preload="metadata" src="{{ site.baseurl }}/images/work/neurodrive-k/scenario-14.mp4"></video><figcaption><b>The vehicle follows the planned path past the obstacle to the goal.</b></figcaption></figure>

## Search time and more scenarios

A* search ran in 33.4 ms (urban), 29.7 ms (highway) and 24.2 ms (fog). It found a valid path in 90% of urban runs and 100% of highway and fog runs.

<div class="pj-pair">
<figure><img src="{{ site.baseurl }}/images/work/neurodrive-k/rerun-scenario-0.jpg" alt="Grid map of a follow scenario with a cyan path from the ego vehicle to the goal" loading="lazy" /><figcaption><b>A follow scenario, planned the same way.</b></figcaption></figure>
<figure><img src="{{ site.baseurl }}/images/work/neurodrive-k/rerun-scenario-5.jpg" alt="Grid map of a stop scenario with a cyan path from the ego vehicle to the goal" loading="lazy" /><figcaption><b>A stop scenario, planned the same way.</b></figcaption></figure>
</div>

<!--lang:vi-->

Mình là trưởng nhóm bốn người đã xây NeuroDrive-K, bộ lập đường đi cho xe tự lái. Mô hình XGBoost của nó dự đoán hành vi giao thông với độ chính xác 78,2%. Mình thiết kế kiến trúc lai, viết mô-đun lập đường đi và huấn luyện các mô hình.

## Mô hình đọc những gì

Các đặc trưng vật lý như thời gian đến va chạm và mức khẩn cấp khi phanh được đưa vào các mô hình, và chúng dự đoán một trong năm hành vi cùng một điểm rủi ro. Một bước cập nhật Bayes, luật an toàn IF-THEN và A* trên lưới chi phí 120×80 biến kết quả đó thành đường đi.

<figure><img src="{{ site.baseurl }}/images/work/neurodrive-k/repo-shap-importance.jpg" alt="Biểu đồ cột ngang 15 đặc trưng SHAP hàng đầu, khoảng cách tới vật cản dài nhất" loading="lazy" /><figcaption><b>Khoảng cách tới vật cản chi phối mô hình dự đoán hành vi.</b></figcaption></figure>

## Điểm số trên dữ liệu mô phỏng

XGBoost đạt độ chính xác 78,2% khi dự đoán năm nhóm hành vi, cao hơn Random Forest (76,2%) và Naive Bayes (67,9%). Với rủi ro, XGBoost đạt R² 0,9944 và MAE 0,0077, còn Decision Tree đạt R² 0,9534.

<figure><img src="{{ site.baseurl }}/images/work/neurodrive-k/chart-model-comparison.jpg" alt="Hai biểu đồ cột: độ chính xác của bốn mô hình hành vi và R² của ba mô hình rủi ro, XGBoost cao nhất ở cả hai" loading="lazy" /><figcaption><b>XGBoost dẫn đầu cả hai bài toán trên dữ liệu mô phỏng.</b></figcaption></figure>

## Một pha vượt xe, từng bước

Ở kịch bản 14, bộ lập kế hoạch tìm đường vòng qua vật cản trên lưới chi phí có trọng số rủi ro. Sau đó xe chạy theo đường đó đến đích.

<figure><video controls muted loop playsinline preload="metadata" src="{{ site.baseurl }}/images/work/neurodrive-k/scenario-14.mp4"></video><figcaption><b>Xe đi theo đường đã lập, vượt qua vật cản và đến đích.</b></figcaption></figure>

## Thời gian tìm kiếm và các kịch bản khác

Tìm kiếm A* chạy mất 33,4 ms (đô thị), 29,7 ms (cao tốc) và 24,2 ms (sương mù). A* tìm được đường đi hợp lệ trong 90% số lần chạy ở đô thị và 100% ở cao tốc và sương mù.

<div class="pj-pair">
<figure><img src="{{ site.baseurl }}/images/work/neurodrive-k/rerun-scenario-0.jpg" alt="Bản đồ lưới của một kịch bản bám xe, có đường màu cyan từ xe đến đích" loading="lazy" /><figcaption><b>Một kịch bản bám xe, lập đường theo cách tương tự.</b></figcaption></figure>
<figure><img src="{{ site.baseurl }}/images/work/neurodrive-k/rerun-scenario-5.jpg" alt="Bản đồ lưới của một kịch bản dừng xe, có đường màu cyan từ xe đến đích" loading="lazy" /><figcaption><b>Một kịch bản dừng xe, lập đường theo cách tương tự.</b></figcaption></figure>
</div>

<!--lang:ja-->

私は4人チームのリーダーとして、自動運転車向けの経路プランナーNeuroDrive-Kを作りました。XGBoostモデルは交通行動を精度78.2%で予測します。私はハイブリッドアーキテクチャの設計、経路計画モジュールの開発、モデルの学習を担当しました。

## モデルが読み取るもの

衝突までの時間やブレーキの緊急度といった物理的な特徴量をモデルに入力し、5種類の行動の1つとリスクスコアを予測します。ベイズ更新、IF-THEN形式の安全ルール、120×80のコストグリッド上のA*が、それを経路に変えます。

<figure><img src="{{ site.baseurl }}/images/work/neurodrive-k/repo-shap-importance.jpg" alt="上位15個のSHAP特徴量を示す横棒グラフ。障害物までの距離が最も長い" loading="lazy" /><figcaption><b>障害物までの距離が、行動予測モデルで最も効いています。</b></figcaption></figure>

## シミュレーションデータでのスコア

XGBoostは5種類の行動予測で精度78.2%に達し、Random Forest（76.2%）とNaive Bayes（67.9%）を上回りました。リスク回帰ではR² 0.9944、MAE 0.0077で、Decision TreeのR²は0.9534です。

<figure><img src="{{ site.baseurl }}/images/work/neurodrive-k/chart-model-comparison.jpg" alt="2つの棒グラフ。4つの行動モデルの精度と3つのリスクモデルのR²で、どちらもXGBoostが最高" loading="lazy" /><figcaption><b>シミュレーションデータでは、XGBoostが両方のタスクでトップです。</b></figcaption></figure>

## 追い越しをステップごとに

シナリオ14では、プランナーがリスクで重み付けしたコストグリッド上で障害物を避ける経路を作ります。車両はその経路をたどってゴールに向かいます。

<figure><video controls muted loop playsinline preload="metadata" src="{{ site.baseurl }}/images/work/neurodrive-k/scenario-14.mp4"></video><figcaption><b>車両は計画した経路に沿って障害物を越え、ゴールに着きます。</b></figcaption></figure>

## 探索時間とほかのシナリオ

A*探索にかかった時間は33.4 ms（市街地）、29.7 ms（高速道路）、24.2 ms（霧）でした。市街地の実行の90%、高速道路と霧の実行の100%で有効な経路を見つけました。

<div class="pj-pair">
<figure><img src="{{ site.baseurl }}/images/work/neurodrive-k/rerun-scenario-0.jpg" alt="追従シナリオのグリッドマップ。自車からゴールまでシアンの経路が通っている" loading="lazy" /><figcaption><b>追従シナリオも、同じ方法で計画します。</b></figcaption></figure>
<figure><img src="{{ site.baseurl }}/images/work/neurodrive-k/rerun-scenario-5.jpg" alt="停止シナリオのグリッドマップ。自車からゴールまでシアンの経路が通っている" loading="lazy" /><figcaption><b>停止シナリオも、同じ方法で計画します。</b></figcaption></figure>
</div>
