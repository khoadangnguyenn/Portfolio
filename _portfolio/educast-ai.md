---
title: "EduCast AI"
tagline: "A gradient-boosting ensemble that predicts the probability a student passes, from lab-report submission logs."
collection: portfolio
when: "Mar 2026"
start: "2026-03"
end: "2026-03"
stack: [Python, LightGBM, XGBoost, CatBoost, scikit-learn, pandas]
code: "https://github.com/khoadangnguyenn/EduCast-AI"
card_result: "AUPRC 0.89 to 0.96 on every validation fold"
card_summary: "Predicts student pass probability from lab-report logs with LightGBM, XGBoost and CatBoost, stacked and scored by AUPRC."
teaser: /images/work/educast-ai/dashboard-folds.jpg
teaser_alt: "Grouped bars of validation AUPRC for LightGBM, XGBoost, CatBoost and their blend across 7 folds"
teaser_caption: "Validation AUPRC per fold stays between 0.89 and 0.96. The fold means are 0.941 for LightGBM, 0.934 for XGBoost, 0.947 for CatBoost and 0.940 for the blend."
permalink: /projects/educast-ai/
redirect_from:   # 2026-12-16: the pages used to live under /portfolio/ (a leftover of the template)
  - /portfolio/educast-ai/
---

I wrote EduCast AI, a gradient-boosting ensemble that predicts a student's pass probability from lab-report logs. One script blends LightGBM, XGBoost and CatBoost, reports AUPRC for each fold and writes predictions for 383 test students.

## From logs to one score

About 25,000 lab reports become one row per student. Three depth-4 boosters train under stratified 7-fold cross-validation. Two blends are averaged: fixed weights of 0.35, 0.35 and 0.30, and a logistic-regression meta-learner (C=0.1).

## Scores from the run

Only 893 students have a pass label, and the labels are imbalanced. So I score with AUPRC, per fold and out of fold.

```text
==================================================
OOF AUPRC: 0.92739
Mean Fold AUPRC: 0.93965 ± 0.01593
==================================================
```

## Predictions for the test students

Most test students are predicted to pass with high confidence. Among the 382 students with lab reports, a small tail sits between 0.3 and 0.7 and the mean is 0.763.

<figure><img src="{{ site.baseurl }}/images/work/educast-ai/dashboard-students.jpg" alt="Histogram of predicted pass probability for 382 test students, mostly near 0.9, with a dashed line at the mean of 0.763" loading="lazy" /></figure>

<!--lang:vi-->

Mình viết EduCast AI, một mô hình tổ hợp (ensemble) gradient boosting dự đoán xác suất qua môn của sinh viên từ nhật ký nộp báo cáo thí nghiệm. Một script duy nhất trộn LightGBM, XGBoost và CatBoost, báo cáo AUPRC của từng fold và ghi ra dự đoán cho 383 sinh viên trong tập test.

## Từ nhật ký đến một điểm số

Khoảng 25.000 báo cáo thí nghiệm được gộp thành một dòng cho mỗi sinh viên. Ba mô hình boosting độ sâu 4 huấn luyện theo kiểm định chéo 7 phần phân tầng. Kết quả của hai cách blend được lấy trung bình: trọng số cố định 0,35, 0,35 và 0,30, và một meta-learner hồi quy logistic (C = 0,1).

## Điểm số của lần chạy

Chỉ 893 sinh viên có nhãn qua môn, và nhãn bị mất cân bằng. Vì vậy mình chấm bằng AUPRC, theo từng fold và theo out-of-fold.

```text
==================================================
OOF AUPRC: 0.92739
Mean Fold AUPRC: 0.93965 ± 0.01593
==================================================
```

## Dự đoán cho sinh viên trong tập test

Phần lớn sinh viên test được dự đoán qua môn với độ tin cậy cao. Trong 382 sinh viên có báo cáo thí nghiệm, một nhóm nhỏ nằm trong khoảng 0,3 đến 0,7, và giá trị trung bình là 0,763.

<figure><img src="{{ site.baseurl }}/images/work/educast-ai/dashboard-students.jpg" alt="Histogram xác suất qua môn dự đoán cho 382 sinh viên trong tập test, phần lớn gần 0,9, có đường nét đứt ở giá trị trung bình 0,763" loading="lazy" /></figure>

<!--lang:ja-->

私はEduCast AIを書きました。実験レポートの提出ログから学生の合格確率を予測する、勾配ブースティングのアンサンブルです。1本のスクリプトでLightGBM、XGBoost、CatBoostをブレンドし、各foldのAUPRCを出力して、テストセットの383人分の予測を書き出します。

## ログから1つのスコアへ

約25,000件の実験レポートを、学生ごとに1行へ集約します。深さ4のブースティングモデル3つを、層化7分割交差検証で学習します。ブレンドは2通りで、0.35、0.35、0.30の固定重みと、ロジスティック回帰のメタ学習器（C=0.1）の平均を取ります。

## 実行結果のスコア

合否ラベルが付いているのは893人だけで、ラベルは不均衡です。そのため、foldごととout-of-foldのAUPRCで評価します。

```text
==================================================
OOF AUPRC: 0.92739
Mean Fold AUPRC: 0.93965 ± 0.01593
==================================================
```

## テスト学生の予測

テスト学生の大半は、高い確信度で合格と予測されています。実験レポートのある382人のうち、少数が0.3から0.7の間に分布し、平均は0.763です。

<figure><img src="{{ site.baseurl }}/images/work/educast-ai/dashboard-students.jpg" alt="テスト学生382人の予測合格確率のヒストグラム。大半は0.9付近で、平均0.763に破線が引かれている" loading="lazy" /></figure>
