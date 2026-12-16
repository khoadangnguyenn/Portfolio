---
title: "Cutting stock heuristics"
excerpt: "Course assignment. First Fit Decreasing and Best Fit Decreasing policies for a 2D cutting stock environment."
tagline: "First Fit Decreasing and Best Fit Decreasing policies that decide where each piece is cut in a 2D cutting stock environment."
collection: portfolio
when: "Nov 2025"   # first/last push month on GitHub, from _data/projects.yml
start: "2025-11"
end: "2025-11"
context: "University course assignment"
stack: [Python, NumPy, Gymnasium, gym-cutting-stock]
code: "https://github.com/khoadangnguyenn/CSP-FitHeuristics"
teaser: /images/work/csp-fit-heuristics/ffd-bfd-step48.jpg
teaser_video: /images/work/csp-fit-heuristics/ffd-bfd.mp4   # 2026-12-15, env's own renderer, episode 0, FFD left, BFD right
teaser_alt: "Two grids of stock sheets side by side, First Fit Decreasing on the left and Best Fit Decreasing on the right, with coloured pieces being placed"
teaser_caption: "Both policies placing pieces in the same episode, drawn by the environment's own renderer. Left: First Fit Decreasing. Right: Best Fit Decreasing."
card_result: "First Fit Decreasing used 12.6% of the sheets, Best Fit Decreasing 27.6%"
card_summary: "Two bin-packing heuristics, First Fit Decreasing and Best Fit Decreasing, written as policies for a 2D cutting stock Gymnasium environment."
permalink: /portfolio/csp-fit-heuristics/
---

My team and I wrote two policies for a 2D cutting stock environment in a university course: First Fit Decreasing and Best Fit Decreasing. Both decide where each piece is cut, and a test script runs 100 episodes per policy.

Cutting stock asks for the fewest stock sheets that still yield every piece demanded, a problem the README calls NP-hard. In this assignment, a policy sees the sheets and the remaining demand at each step and returns one placement: which sheet, what piece size and where. It runs inside the gym-cutting-stock environment.

A submission class picks one of the two policies by an id. Both sort pieces by area, largest first, and differ in how they choose a spot.

First Fit Decreasing also sorts the sheets by area, largest first. It scans positions on each sheet and takes the first spot where the piece fits, trying the rotated piece too.

Best Fit Decreasing scans every sheet and every position and keeps the placement that leaves the least free space. It remembers the last sheet it used and tries that one before the others.

The environment describes each sheet as a grid, with different codes for padding, free cells and placed pieces. The policies read that grid to test whether a piece fits.

I ran both policies for 100 episodes each, seeded by the episode index. First Fit Decreasing used 12.6% of the stock sheets on average against 27.6% for Best Fit Decreasing, with lower trim loss too (0.157 against 0.189).

<figure><img src="{{ site.baseurl }}/images/work/csp-fit-heuristics/ffd-vs-bfd.jpg" alt="Two scatter plots over 100 episodes: share of stock sheets used and trim loss, for both policies, with their means" loading="lazy" /><figcaption><b>First Fit Decreasing used fewer sheets and wasted less of each sheet it cut.</b> Each dot is one episode, lines are the means.</figcaption></figure>

<!--lang:vi-->

Mình cùng nhóm viết hai chính sách cho môi trường cắt vật liệu 2D trong một môn học ở đại học: First Fit Decreasing và Best Fit Decreasing. Cả hai quyết định cắt mỗi mảnh ở đâu, và một script kiểm thử chạy 100 episode cho mỗi chính sách.

Bài toán cắt vật liệu (cutting stock) tìm số tấm vật liệu ít nhất mà vẫn cắt đủ mọi mảnh được yêu cầu, và README của repo gọi đây là bài toán NP-khó. Trong bài tập này, ở mỗi bước, chính sách (policy) nhìn các tấm vật liệu cùng số mảnh còn phải cắt, rồi trả về đúng một lần đặt mảnh: tấm nào, mảnh kích thước bao nhiêu và đặt ở đâu. Chính sách chạy trong môi trường gym-cutting-stock.

Lớp dùng để nộp bài chọn một trong hai chính sách theo id. Cả hai đều xếp các mảnh theo diện tích, mảnh lớn trước, và chỉ khác nhau ở cách chọn chỗ đặt.

First Fit Decreasing xếp cả các tấm vật liệu theo diện tích, tấm lớn trước. Nó dò lần lượt các vị trí trên từng tấm và đặt mảnh vào chỗ vừa đầu tiên tìm được, có thử cả khi xoay mảnh.

Best Fit Decreasing dò mọi tấm và mọi vị trí, rồi giữ cách đặt để lại ít chỗ trống nhất. Nó nhớ tấm vừa dùng gần nhất và thử tấm đó trước các tấm khác.

Môi trường biểu diễn mỗi tấm vật liệu thành một lưới, dùng mã riêng cho ô đệm (padding), ô trống và ô đã có mảnh. Hai chính sách đọc lưới này để kiểm xem mảnh có vừa hay không.

Mình chạy mỗi chính sách 100 episode, lấy chỉ số episode làm seed. Trung bình, First Fit Decreasing dùng 12,6% số tấm vật liệu, còn Best Fit Decreasing dùng 27,6%. Phần hao hụt (trim loss) của First Fit Decreasing cũng thấp hơn: 0,157 so với 0,189.

<figure><img src="{{ site.baseurl }}/images/work/csp-fit-heuristics/ffd-vs-bfd.jpg" alt="Hai biểu đồ chấm qua 100 episode: tỷ lệ số tấm vật liệu đã dùng và trim loss của hai chính sách, kèm giá trị trung bình" loading="lazy" /><figcaption><b>First Fit Decreasing dùng ít tấm hơn và hao hụt ít hơn trên mỗi tấm đã cắt.</b> Mỗi chấm là một episode, đường ngang là giá trị trung bình.</figcaption></figure>

<!--lang:ja-->

私はチームで、大学の授業で扱う2Dカッティングストック環境向けに、First Fit DecreasingとBest Fit Decreasingの2つのポリシーを書きました。どちらも各ピースをどこから切り出すかを決め、テストスクリプトはポリシーごとに100エピソードを実行します。

カッティングストック問題は、要求されたピースをすべて切り出しつつ、使う素材シートの枚数をできるだけ少なくする問題です。READMEではNP困難な問題とされています。この課題では、ポリシーが各ステップで素材シートと残りの需要を見て、配置を1つ返します。どのシートの、どこに、どのサイズのピースを置くかという配置です。実行環境はgym-cutting-stockです。

提出用のクラスがidで2つのポリシーのどちらを使うかを切り替えます。どちらもピースを面積の大きい順に並べ、違うのは置き場所の選び方だけです。

First Fit Decreasingは、素材シートも面積の大きい順に並べます。各シート上の位置を順に調べ、ピースが収まる最初の場所に置きます。ピースを回転させた向きも試します。

Best Fit Decreasingは、すべてのシートのすべての位置を調べ、残る空きが最も少ない配置を選びます。最後に使ったシートを覚えておき、ほかのシートより先にそのシートを試します。

環境は各シートをグリッドで表し、パディング、空きセル、配置済みのピースにそれぞれ別のコードを割り当てています。ポリシーはこのグリッドを読んで、ピースが収まるかどうかを判定します。

両方のポリシーを、エピソード番号をシードにしてそれぞれ100エピソード実行しました。使用した素材シートの割合は平均でFirst Fit Decreasingが12.6%、Best Fit Decreasingが27.6%で、トリムロスもFirst Fit Decreasingの方が低くなりました（0.157対0.189）。

<figure><img src="{{ site.baseurl }}/images/work/csp-fit-heuristics/ffd-vs-bfd.jpg" alt="100エピソードにわたる2つの散布図。両ポリシーの使用シートの割合とトリムロス、およびその平均" loading="lazy" /><figcaption><b>First Fit Decreasingは使うシートが少なく、切ったシートごとの無駄も少なくなりました。</b>点は1エピソード、線は平均です。</figcaption></figure>
