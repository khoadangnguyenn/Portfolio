---
title: "D-LAPA feature analysis"
tagline: "A rerun of the feature analysis for the D-LAPA depth-injection paper: does adding depth features help a probe on LIBERO-10 frames?"
collection: portfolio
when: "Jun 2026"
start: "2026-06"
end: "2026-06"
context: "Analysis for the D-LAPA depth-injection paper"
stack: [Python, PyTorch, scikit-learn, UMAP, SciPy]
code: "https://github.com/khoadangnguyenn/D-LAPA-Feature-Analysis"
links:
  - {label: "Analysis report (PDF)", url: "https://github.com/khoadangnguyenn/D-LAPA-Feature-Analysis/blob/main/pdf/feature_analysis_redone.pdf"}
results:
  - "Ridge probe R² 0.454 for RGB alone, 0.520 for RGB plus the Model 2 or Model 6.1 depth features (+0.066)."
teaser: /images/work/d-lapa-feature-analysis/teaser.png
teaser_alt: "Bar chart of held-out Ridge R² for RGB alone and RGB combined with ground-truth depth and each model variant"
teaser_caption: "Held-out Ridge R² on LIBERO-10; the y-axis starts at 0.40."
card_summary: "Redone feature analysis for D-LAPA depth injection: Ridge probes, depth alignment and UMAP smoothness on 138,090 LIBERO-10 frame pairs."
card_result: "RGB R² 0.454 to 0.520 with depth features"
permalink: /portfolio/d-lapa-feature-analysis/
---
I redid the feature analysis for the D-LAPA depth-injection paper. Adding Model 2 or Model 6.1 depth features lifts a Ridge probe's R² on LIBERO-10 frames from 0.454 to 0.520. I also rewrote the claims.

## Probe scores

Ridge probes predict translation magnitude from RGB and from RGB plus each of seven model variants. The data is 138,090 frame pairs, split by video into 400 for training and 100 for testing (seed 42).

<figure><img src="{{ site.baseurl }}/images/work/d-lapa-feature-analysis/repo-ridge-r2-probe-bars.jpg" alt="Bar chart of held-out Ridge R² on LIBERO-10: RGB alone, RGB plus ground-truth depth and RGB plus each of the Model 1 to 7.1 features" loading="lazy" /><figcaption><b>Model 2 or Model 6.1 features lift R² from 0.454 to 0.520, a gain of 0.066.</b> RGB plus ground-truth depth gives 0.478, and Model 3, an RGB-only control, gains just 0.003.</figcaption></figure>

## Depth alignment

Alignment points the other way. Only Model 7.1 tracks the teacher depth feature, with cosine 0.806 and MSE 0.025. Models 2 and 6.1 have cosine near zero (0.023 and -0.003) yet give the largest gain.

<figure><img src="{{ site.baseurl }}/images/work/d-lapa-feature-analysis/chart-depth-cosine-alignment.jpg" alt="Bar chart of mean cosine to the ground-truth depth feature for Models 1 to 7.1, with Model 7.1 far above the rest" loading="lazy" /><figcaption><b>Only Model 7.1 reproduces the ground-truth depth feature.</b></figcaption></figure>

## UMAP smoothness

A UMAP of 3,000 held-out pairs is scored with Moran's I. Model 4 has the smoothest map (0.472) and a probe R² of 0.481.

<figure><img src="{{ site.baseurl }}/images/work/d-lapa-feature-analysis/chart-moran-vs-r2.jpg" alt="Scatter plot of probe R² against Moran's I on UMAP for RGB and Models 1 to 7.1" loading="lazy" /><figcaption><b>Smoother UMAP structure goes with higher R².</b> Model 4 is the smoothest, with a modest R².</figcaption></figure>

<!--lang:vi-->

Mình làm lại phần phân tích đặc trưng cho bài báo D-LAPA về depth injection. Thêm đặc trưng độ sâu của Model 2 hoặc Model 6.1 đưa R² của Ridge probe trên khung hình LIBERO-10 từ 0,454 lên 0,520. Mình cũng viết lại các nhận định.

## Điểm của probe

Ridge probe dự đoán độ lớn chuyển động tịnh tiến từ RGB và từ RGB ghép với đặc trưng của từng biến thể trong bảy biến thể mô hình. Dữ liệu là 138.090 cặp khung hình, chia theo video thành 400 để huấn luyện và 100 để kiểm tra (seed 42).

<figure><img src="{{ site.baseurl }}/images/work/d-lapa-feature-analysis/repo-ridge-r2-probe-bars.jpg" alt="Biểu đồ cột R² của Ridge trên tập giữ lại LIBERO-10: chỉ RGB, RGB cộng độ sâu thật và RGB cộng đặc trưng của từng Model từ 1 đến 7.1" loading="lazy" /><figcaption><b>Đặc trưng của Model 2 hoặc Model 6.1 đưa R² từ 0,454 lên 0,520, tăng 0,066.</b> RGB cộng độ sâu thật đạt 0,478, còn Model 3, bản đối chứng chỉ dùng RGB, chỉ tăng 0,003.</figcaption></figure>

## Độ khớp độ sâu

Phép đo độ khớp cho kết quả ngược lại. Chỉ Model 7.1 bám theo đặc trưng độ sâu của teacher, với cosine 0,806 và MSE 0,025. Model 2 và Model 6.1 có cosine gần bằng 0 (0,023 và -0,003) nhưng lại cho mức tăng lớn nhất.

<figure><img src="{{ site.baseurl }}/images/work/d-lapa-feature-analysis/chart-depth-cosine-alignment.jpg" alt="Biểu đồ cột cosine trung bình so với đặc trưng độ sâu thật của Model 1 đến 7.1, Model 7.1 cao hơn hẳn các mô hình còn lại" loading="lazy" /><figcaption><b>Chỉ Model 7.1 tái tạo được đặc trưng độ sâu thật.</b></figcaption></figure>

## Độ mượt của UMAP

UMAP của 3.000 cặp giữ lại được chấm bằng Moran's I. Model 4 có bản đồ mượt nhất (0,472) và R² của probe là 0,481.

<figure><img src="{{ site.baseurl }}/images/work/d-lapa-feature-analysis/chart-moran-vs-r2.jpg" alt="Biểu đồ phân tán R² của probe theo Moran's I trên UMAP cho RGB và Model 1 đến 7.1" loading="lazy" /><figcaption><b>Cấu trúc UMAP càng mượt thì R² càng cao.</b> Model 4 mượt nhất nhưng R² ở mức vừa phải.</figcaption></figure>

<!--lang:ja-->

私はD-LAPAの深度注入論文のために、特徴量分析をやり直しました。Model 2かModel 6.1の深度特徴を加えると、LIBERO-10のフレームに対するRidgeプローブのR²は0.454から0.520に上がります。主張も書き直しました。

## プローブのスコア

Ridgeプローブは、RGBのみ、およびRGBと7つのモデルバリアントそれぞれの特徴を組み合わせた入力から、並進量の大きさを予測します。データは138,090組のフレームペアで、動画単位で学習用400、テスト用100に分けています（シード42）。

<figure><img src="{{ site.baseurl }}/images/work/d-lapa-feature-analysis/repo-ridge-r2-probe-bars.jpg" alt="LIBERO-10のホールドアウトでのRidge R²の棒グラフ。RGBのみ、RGBと正解の深度、RGBとModel 1から7.1までの各特徴" loading="lazy" /><figcaption><b>Model 2かModel 6.1の特徴で、R²は0.454から0.520に上がり、向上幅は0.066です。</b>RGBと正解の深度では0.478で、RGBのみの対照であるModel 3は0.003しか上がりません。</figcaption></figure>

## 深度の整合

整合の結果は逆の傾向を示しています。教師の深度特徴に追従しているのはModel 7.1だけで、コサイン類似度は0.806、MSEは0.025です。Model 2とModel 6.1はコサイン類似度がほぼゼロ（0.023と-0.003）なのに、向上幅は最も大きくなっています。

<figure><img src="{{ site.baseurl }}/images/work/d-lapa-feature-analysis/chart-depth-cosine-alignment.jpg" alt="Model 1から7.1の、正解の深度特徴との平均コサイン類似度の棒グラフ。Model 7.1だけが突出して高い" loading="lazy" /><figcaption><b>正解の深度特徴を再現できているのはModel 7.1だけです。</b></figcaption></figure>

## UMAPの滑らかさ

ホールドアウトした3,000ペアのUMAPを、Moran's Iでスコア化します。Model 4はUMAPが最も滑らか（0.472）で、プローブのR²は0.481です。

<figure><img src="{{ site.baseurl }}/images/work/d-lapa-feature-analysis/chart-moran-vs-r2.jpg" alt="UMAPのMoran's Iに対するプローブR²の散布図。RGBとModel 1から7.1" loading="lazy" /><figcaption><b>UMAPの構造が滑らかなほど、R²は高くなる傾向があります。</b>Model 4は最も滑らかですが、R²は中程度です。</figcaption></figure>
