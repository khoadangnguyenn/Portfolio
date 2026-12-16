---
title: "ADAS-L4-VinBEVFusion"
about: "Lane & Freespace 3D Segmentation Detection Models"   # 2026-12-15, the repo's GitHub About line (repo is private)
excerpt: "URA × VinFast engineering project, completed. BEVFusion road maps from Vietnamese test drives, 0.74 mean IoU."
tagline: "BEVFusion road maps trained on VinFast test drives in Vietnam: 0.74 mean IoU and 99.3% lane detection."
collection: portfolio
when: "Jan – Oct 2026"   # from CV PDF 2026-11-08
start: "2026-01"
end: "2026-10"
role: "Technical lead, 5 people"
context: "URA group, VNPT Lab × VinFast"
stack: [BEVFusion, nuScenes format, LiDAR, six cameras]
results:
  - "74.2% mIoU and 89.4% drivable-area IoU on the 460 validation frames, for BEVFusion trained on Vietnamese driving data."
  - "Mean IoU rose from about 0.40 to about 0.74 on the same validation frames after the label heading was corrected."
  - "Lane detection rate rose from 62.8% to 99.3%, against a 70% target."
teaser: /images/vinbev/drive13-poster.jpg
teaser_video: /images/vinbev/drive13.mp4   # 2026-12-16, from final-evidence (inference video, drive 2026-05-10), 60-180 s at 4x, cameras blurred
teaser_alt: "Six blurred camera views from the car above three map views: the LiDAR map, the label and the model's map"
teaser_caption: "The model on a test drive of 10 May 2026, which was not in the training data. Top: the six cameras, blurred. Bottom, left to right: the LiDAR map, the label from the HD map, and the model's map. Yellow is drivable area, purple is pedestrian crossings, green is lane dividers. Four times real speed."
card_summary: "BEVFusion bird's-eye-view maps of lanes, crossings and drivable area, trained on VinFast test drives in Vietnam."
card_result: "74.2% mIoU, 89.4% drivable-area IoU"
venue: "URA × VinFast"
summary: "A BEVFusion model that maps lanes, crossings and drivable area around a VinFast test car. Fixing the car's heading in the training labels raised mean IoU from 0.40 to 0.74."
thumb: /images/work/vinbev.jpg
card_thumb: /images/work/vinbev.jpg   # 2026-12-16: crop of the Bayes-fused map (final-evidence, drive 2026-05-10)
thumb_alt: "The model's road map over a neighbourhood: drivable area, crossings and lane dividers"
permalink: /projects/vinbevfusion/
redirect_from:   # 2026-12-16: the pages used to live under /portfolio/ (a leftover of the template)
  - /portfolio/vinbevfusion/
---
I led a five-person team that trained BEVFusion to map Vietnamese streets from VinFast test drives. On the 460 validation frames, our final model reaches 0.74 mean IoU and detects the lane in 99.3% of them, above the 0.60 and 70% targets.

## From a 22-minute drive to 2,354 training frames

One 22-minute drive gave 13,200 LiDAR sweeps. I wrote the tools that turned them into 2,354 keyframes in the nuScenes format, with labels cut from the test site's HD map: 1,894 for training and 460 for validation. Along the way we fixed a crop that hid the horizon and labels that mixed road edges into the lane dividers.

## Finding the error in the labels

<figure><img src="{{ site.baseurl }}/images/vinbev/evidence.jpg" alt="Three blurred front camera views above the label map and the predicted map for one validation frame" loading="lazy" /><figcaption>The car had just stopped at a charging bay and its GPS heading read 0°, so the label (left) runs diagonally across a straight road. Right: the first model's map for the same frame.</figcaption></figure>

Below 0.1 m/s the single-antenna GPS writes a heading of 0°. The car was that slow for 24.5% of the drive, so 33,757 of 138,009 pose records turned the label due east. We switched to the INS heading, which holds the true direction at a standstill.

## Results

With fixed labels the model passed the old best score after two epochs and the 0.60 target after four. Every class and every distance range improved on the same 460 validation frames. The lane detection rate rose from 62.8% to 99.3%.

<figure><img src="{{ site.baseurl }}/images/vinbev/curve.jpg" alt="Validation mean IoU per epoch for the old and the fixed labels" loading="lazy" /><figcaption>Grey: the first run, from its training log. Blue: the retrained run.</figcaption></figure>

<figure><img src="{{ site.baseurl }}/images/vinbev/iou.jpg" alt="IoU per class and per distance range before and after the fix" loading="lazy" /></figure>

## From one drive to 13 maps

After the fix, the project lead extended training to about 13 maps, including Ocean Park 1 and 2, so the model no longer learns from a single drive. The scores below come from a different test, over about 13 maps, so they are not comparable with the 0.74 on the 460 validation frames.

Mean IoU stays above the 60% target in every view, reaching 70.1% per frame and 70.4% when the frames are fused into one large map.

<figure><img src="{{ site.baseurl }}/images/vinbev/maps13.jpg" alt="IoU per class over about 13 maps for three views: per frame, merged map averaged, merged map with Bayesian fusion" loading="lazy" /></figure>

<figure><img src="{{ site.baseurl }}/images/vinbev/map-whole.jpg" alt="A whole neighbourhood from the 10 May 2026 drive: the label map on the left, the model's fused map on the right" loading="lazy" /><figcaption>Drive of 10 May 2026, not in the training data. Left: the label from the HD map. Right: the model's frames merged with Bayesian fusion. Yellow is drivable area, purple is pedestrian crossings, green is lane dividers.</figcaption></figure>

<figure><img src="{{ site.baseurl }}/images/vinbev/map-t.jpg" alt="Two parallel streets joined by a cross street from the 19 March 2026 drive: label on the left, the model's merged map on the right" loading="lazy" /><figcaption>Drive of 19 March 2026, not in the training data. Left: the label. Right: the model's frames merged by averaging.</figcaption></figure>

<p class="pj-credit">The camera video and map data belong to VinFast and are shown with permission. The camera views are shrunk and blurred so that faces and number plates cannot be read. BEVFusion is by MIT HAN Lab (Liu et al., ICRA 2023).</p>

<!--lang:vi-->

Mình đã dẫn dắt nhóm năm người huấn luyện BEVFusion để vẽ bản đồ đường phố Việt Nam từ dữ liệu lái thử của VinFast. Trên 460 khung hình kiểm định, mô hình cuối cùng đạt mean IoU 0,74 và phát hiện được làn ở 99,3 % số khung hình, vượt mục tiêu 0,60 và 70 %.

## Từ 22 phút lái xe đến 2354 khung huấn luyện

Một chuyến lái 22 phút ghi được 13.200 lượt quét LiDAR. Mình viết bộ công cụ biến chúng thành 2354 keyframe theo định dạng nuScenes, kèm nhãn cắt từ HD map của khu thử nghiệm: 1894 khung để huấn luyện và 460 khung để kiểm định. Trong quá trình đó, chúng mình còn sửa lỗi cắt ảnh làm mất đường chân trời và lỗi nhãn lẫn mép đường vào vạch phân làn.

## Tìm ra lỗi trong nhãn

<figure><img src="{{ site.baseurl }}/images/vinbev/evidence.jpg" alt="Ba ảnh camera trước đã làm mờ, bên dưới là bản đồ nhãn và bản đồ dự đoán của một khung kiểm định" loading="lazy" /><figcaption>Xe vừa dừng ở chỗ sạc và hướng GPS ghi 0°, nên nhãn (bên trái) nằm chéo trên một con đường thẳng. Bên phải: bản đồ mà mô hình đầu tiên dự đoán cho cùng khung hình.</figcaption></figure>

Dưới 0,1 m/s, GPS một ăng-ten ghi hướng là 0°. Xe chạy chậm như vậy trong 24,5 % thời gian, nên 33.757 trên 138.009 bản ghi tư thế xe xoay nhãn về đúng hướng Đông. Chúng mình chuyển sang hướng từ INS, vốn giữ đúng hướng xe cả khi đứng yên.

## Kết quả

Với nhãn đã sửa, mô hình vượt điểm cao nhất cũ sau hai epoch và vượt mục tiêu 0,60 sau bốn epoch. Mọi lớp và mọi khoảng cách đều tăng trên cùng 460 khung kiểm định. Tỷ lệ phát hiện làn tăng từ 62,8 % lên 99,3 %.

<figure><img src="{{ site.baseurl }}/images/vinbev/curve.jpg" alt="Mean IoU trên tập kiểm định theo từng epoch, nhãn cũ và nhãn đã sửa" loading="lazy" /><figcaption>Xám: lần chạy đầu, lấy từ log huấn luyện. Xanh: lần huấn luyện lại.</figcaption></figure>

<figure><img src="{{ site.baseurl }}/images/vinbev/iou.jpg" alt="IoU theo từng lớp và từng khoảng cách, trước và sau khi sửa" loading="lazy" /></figure>

## Từ một chuyến lái đến 13 bản đồ

Sau khi sửa lỗi, trưởng dự án mở rộng dữ liệu huấn luyện lên khoảng 13 bản đồ, trong đó có Ocean Park 1 và 2. Nhờ vậy mô hình không còn học từ một chuyến lái duy nhất. Các điểm số bên dưới đến từ một phép đo khác, trên khoảng 13 bản đồ, nên không so sánh được với 0,74 trên 460 khung hình kiểm định.

Mean IoU vượt mục tiêu 60 % ở cả ba cách tính, đạt 70,1 % khi tính theo từng khung hình và 70,4 % khi gộp các khung thành một bản đồ lớn.

<figure><img src="{{ site.baseurl }}/images/vinbev/maps13.jpg" alt="IoU theo từng lớp trên khoảng 13 bản đồ, theo ba cách tính: từng khung hình, bản đồ lớn gộp bằng trung bình, bản đồ lớn gộp bằng Bayes" loading="lazy" /></figure>

<figure><img src="{{ site.baseurl }}/images/vinbev/map-whole.jpg" alt="Cả một khu phố từ chuyến lái ngày 10/5/2026: bản đồ nhãn bên trái, bản đồ gộp của mô hình bên phải" loading="lazy" /><figcaption>Chuyến lái ngày 10/5/2026, không nằm trong dữ liệu huấn luyện. Trái: nhãn lấy từ HD map. Phải: các khung của mô hình gộp bằng Bayes. Vàng là vùng xe đi được, tím là vạch qua đường, xanh lá là vạch phân làn.</figcaption></figure>

<figure><img src="{{ site.baseurl }}/images/vinbev/map-t.jpg" alt="Hai con đường song song nối bằng một đường ngang, từ chuyến lái ngày 19/3/2026: nhãn bên trái, bản đồ gộp của mô hình bên phải" loading="lazy" /><figcaption>Chuyến lái ngày 19/3/2026, không nằm trong dữ liệu huấn luyện. Trái: nhãn. Phải: các khung của mô hình gộp bằng trung bình.</figcaption></figure>

<p class="pj-credit">Video camera và dữ liệu bản đồ thuộc về VinFast, được đăng ở đây khi đã có phép. Ảnh camera được thu nhỏ và làm mờ để không ai nhận ra khuôn mặt hay đọc được biển số xe. BEVFusion là công trình của MIT HAN Lab (Liu và cộng sự, ICRA 2023).</p>

<!--lang:ja-->

5人チームを率いて、VinFastの試験走行データからベトナムの道路マップを作るようBEVFusionを学習させました。検証フレーム460枚で、最終モデルは平均IoU 0.74、車線検出率99.3%を達成し、目標の0.60と70%を上回りました。

## 22分の走行から2,354の学習フレームへ

22分間の走行1回から、13,200回のLiDARスキャンが得られました。私はこれをnuScenes形式の2,354キーフレームに変換するツールを書き、試験エリアのHDマップからラベルを切り出しました。学習用が1,894、検証用が460フレームです。その過程で、地平線を切り落としていたクロップと、道路端が車線区分線に混ざっていたラベルも修正しました。

## ラベルの誤りを突き止める

<figure><img src="{{ site.baseurl }}/images/vinbev/evidence.jpg" alt="ぼかした前方カメラ3台の映像と、ある検証フレームのラベルマップと予測マップ" loading="lazy" /><figcaption>車は充電スペースで止まった直後でGPSの向きが0°だったため、ラベル（左）は直線の道路を斜めに横切っています。右：同じフレームでの最初のモデルのマップ。</figcaption></figure>

速度が0.1 m/s未満になると、1本アンテナのGPSは向きを0°と記録します。走行時間の24.5%がこの状態だったため、138,009件の姿勢レコードのうち33,757件でラベルが真東を向いていました。私たちは、停車中も正しい向きを保つINSの向きに切り替えました。

## 結果

ラベルを修正すると、モデルは2エポックで旧モデルの最高値を、4エポックで目標の0.60を超えました。同じ460の検証フレームで、すべてのクラスとすべての距離帯が向上しました。車線検出率は62.8%から99.3%に上がりました。

<figure><img src="{{ site.baseurl }}/images/vinbev/curve.jpg" alt="旧ラベルと修正後ラベルでのエポックごとの検証平均IoU" loading="lazy" /><figcaption>灰色：最初の学習（学習ログより）。青：再学習。</figcaption></figure>

<figure><img src="{{ site.baseurl }}/images/vinbev/iou.jpg" alt="修正前後のクラス別・距離帯別IoU" loading="lazy" /></figure>

## 1回の走行から13のマップへ

修正後、プロジェクトリーダーが学習データをOcean Park 1と2を含む約13のマップに広げました。これにより、モデルは1回の走行だけから学習するのではなくなりました。以下のスコアは別のテスト（約13のマップ）によるもので、検証フレーム460枚での0.74とは直接比較できません。

平均IoUはどの見方でも目標の60%を上回り、フレームごとでは70.1%、フレームを1枚の大きなマップに統合すると70.4%です。

<figure><img src="{{ site.baseurl }}/images/vinbev/maps13.jpg" alt="約13のマップでのクラス別IoU。フレームごと、統合マップ（平均）、統合マップ（ベイズ融合）の3つの見方" loading="lazy" /></figure>

<figure><img src="{{ site.baseurl }}/images/vinbev/map-whole.jpg" alt="2026年5月10日の走行による街区全体。左がラベル、右がモデルの統合マップ" loading="lazy" /><figcaption>2026年5月10日の走行（学習データ外）。左：HDマップから作ったラベル。右：ベイズ融合で統合したモデルの出力。黄色は走行可能領域、紫は横断歩道、緑は車線区分線です。</figcaption></figure>

<figure><img src="{{ site.baseurl }}/images/vinbev/map-t.jpg" alt="2026年3月19日の走行による、横の道でつながった平行な2本の道路。左がラベル、右がモデルの統合マップ" loading="lazy" /><figcaption>2026年3月19日の走行（学習データ外）。左：ラベル。右：平均で統合したモデルの出力。</figcaption></figure>

<p class="pj-credit">カメラ動画とマップデータはVinFastに帰属し、許可を得て掲載しています。顔やナンバープレートが読み取れないよう、カメラ映像は縮小してぼかしています。BEVFusionはMIT HAN Labによるものです（Liu et al., ICRA 2023）。</p>
