---
title: "Neuro-Symbolic RAG"
tagline: "A retrieval and solver pipeline that answers physics and logic questions with Z3 and SymPy instead of letting a small LLM guess."
collection: portfolio
when: "Mar – Jul 2026"
start: "2026-03"
end: "2026-07"
role: "Team lead, 4 people"
context: "IEEE IJCNN 2026 EXACT challenge"
stack: [Python, Qwen3-8B, ChromaDB, NetworkX, Z3, SymPy, spaCy, Docker]
code: "https://github.com/khoadangnguyenn/Neuro-Symbolic-RAG"
links:
  - {label: "Solution report (PDF)", url: "https://github.com/khoadangnguyenn/Neuro-Symbolic-RAG/blob/main/EXACT_Pipeline_Report.pdf"}
results:
  - "22 of 25 physics problems solved (88%) in round 1 of the IEEE IJCNN 2026 EXACT challenge."
teaser: /images/work/neuro-symbolic-rag/pipeline.png   # 2026-12-16: redrawn with the diagram-design skill; source in project-repos/_assets/neuro-symbolic-rag/make_pipeline_diagram.py
teaser_alt: "Flow diagram: a question goes to a router. Easy questions take a fast path that never calls the LLM. Hard ones go through the HybridDB, one shared Qwen3-8B and a sandbox that runs Z3 or SymPy, then return a JSON answer."
teaser_caption: "How a question becomes an answer. The router sends easy questions down a fast path and hard ones through the hybrid database, one shared Qwen3-8B and a sandbox."
card_summary: "A neuro-symbolic hybrid database behind retrieval-augmented generation: an 8B LLM translates, Z3 and SymPy solve."
card_result: "22/25 (88%) physics problems, EXACT round 1"
permalink: /portfolio/neuro-symbolic-rag/
---
I led a four-person team that built Neuro-Symbolic RAG, which solved 22 of 25 physics problems (88%) in round 1 of the IEEE IJCNN 2026 EXACT challenge. I designed the hybrid database that both reasoning engines share.

## The full pipeline

Every question enters an adaptive router. Easy ones take a fast path. Hard ones go through the hybrid vector and graph database and a template to the shared LLM, which writes code for Z3 or SymPy.

<figure><img src="{{ site.baseurl }}/images/work/neuro-symbolic-rag/worked-example.png" alt="Six steps for one physics question: the question, the hybrid router decision, three retrieved formulas, the SymPy script the model wrote, the sandbox result and the final answer of 1.0 ohm" width="2400" height="1696" loading="lazy" /><figcaption><b>One question from the contest set, from router to answer.</b> The router chooses the hybrid path, the database supplies three formulas, Qwen3-8B writes a SymPy script and the sandbox runs it. Re-run on a laptop with a 4-bit Qwen3-8B.</figcaption></figure>

## Round 1 results

The organizers scored 25 physics problems in round 1. 22 were correct, 2 had a wrong answer and 1 a wrong unit. Each took 7 to 23 seconds.

<figure><img src="{{ site.baseurl }}/images/work/neuro-symbolic-rag/results-round1.png" alt="Bar chart of the 25 round 1 physics problems: 22 correct, 2 wrong answers and 1 wrong unit, with the answer time of each between 7 and 23 seconds" width="2400" height="1140" loading="lazy" /><figcaption><b>22 of 25 physics problems correct in round 1.</b> Bar height is the answer time for each problem. Source: the organizers' scoring log.</figcaption></figure>

## Staying within 8B

One Qwen3-8B serves every generative step, which keeps the system inside the 8B limit. The two auxiliary encoders are 0.03B and 0.56B. Generated scripts run in a sandbox that kills any script after 4 seconds.

<!--lang:vi-->

Mình là trưởng nhóm bốn người đã xây Neuro-Symbolic RAG, hệ thống giải đúng 22 trên 25 bài vật lý (88%) ở vòng 1 cuộc thi EXACT của IEEE IJCNN 2026. Mình thiết kế cơ sở dữ liệu lai mà cả hai bộ máy suy luận cùng dùng.

## Toàn bộ pipeline

Mỗi câu hỏi đi qua một bộ định tuyến thích ứng. Câu dễ đi nhánh nhanh. Câu khó đi qua cơ sở dữ liệu vector và đồ thị lai, qua một template, rồi tới LLM dùng chung để viết mã cho Z3 hoặc SymPy.

<figure><img src="{{ site.baseurl }}/images/work/neuro-symbolic-rag/worked-example.png" alt="Sáu bước cho một câu hỏi vật lý: câu hỏi, quyết định của bộ định tuyến lai, ba công thức truy xuất, script SymPy do mô hình viết, kết quả của sandbox và đáp án cuối cùng 1,0 ohm" width="2400" height="1696" loading="lazy" /><figcaption><b>Một câu hỏi trong bộ đề thi, từ bộ định tuyến đến đáp án.</b> Bộ định tuyến chọn nhánh lai, cơ sở dữ liệu đưa ra ba công thức, Qwen3-8B viết một script SymPy và sandbox chạy script đó. Chạy lại trên laptop với Qwen3-8B nén 4 bit.</figcaption></figure>

## Kết quả vòng 1

Ban tổ chức chấm 25 bài vật lý ở vòng 1. 22 bài đúng, 2 bài sai đáp án và 1 bài sai đơn vị. Mỗi bài trả lời trong 7 đến 23 giây.

<figure><img src="{{ site.baseurl }}/images/work/neuro-symbolic-rag/results-round1.png" alt="Biểu đồ cột 25 bài vật lý vòng 1: 22 bài đúng, 2 bài sai đáp án và 1 bài sai đơn vị, thời gian trả lời mỗi bài từ 7 đến 23 giây" width="2400" height="1140" loading="lazy" /><figcaption><b>22 trên 25 bài vật lý đúng ở vòng 1.</b> Chiều cao cột là thời gian trả lời của từng bài. Nguồn: nhật ký chấm điểm của ban tổ chức.</figcaption></figure>

## Giữ trong giới hạn 8B

Mọi bước sinh văn bản dùng chung một Qwen3-8B, nhờ vậy cả hệ thống nằm trong giới hạn 8B. Hai encoder phụ có kích thước 0,03B và 0,56B. Script sinh ra chạy trong sandbox, và sandbox dừng mọi script chạy quá 4 giây.

<!--lang:ja-->

私は4人チームのリーダーとして、Neuro-Symbolic RAGを作りました。IEEE IJCNN 2026のEXACTチャレンジ第1ラウンドで、物理問題25問中22問（88%）に正解しています。私は2つの推論エンジンが共有するハイブリッドデータベースを設計しました。

## パイプライン全体

すべての質問は適応型ルーターに入ります。簡単な質問は高速パスを通ります。難しい質問はハイブリッドのベクトル・グラフデータベースとテンプレートを経て、共有LLMがZ3かSymPy用のコードを書きます。

<figure><img src="{{ site.baseurl }}/images/work/neuro-symbolic-rag/worked-example.png" alt="1つの物理問題を6段階で示した図：問題文、ハイブリッド経路の判定、検索された3つの公式、モデルが書いたSymPyスクリプト、サンドボックスの結果、最終的な答え1.0オーム" width="2400" height="1696" loading="lazy" /><figcaption><b>大会の問題から1問、ルーターから答えまで。</b> ルーターがハイブリッド経路を選び、データベースが3つの公式を返し、Qwen3-8BがSymPyスクリプトを書き、サンドボックスが実行します。4ビットに圧縮したQwen3-8Bをノートパソコンで再実行したものです。</figcaption></figure>

## 第1ラウンドの結果

主催者は第1ラウンドで物理問題25問を採点しました。22問が正解、2問が答えの誤り、1問が単位の誤りでした。回答時間は1問あたり7〜23秒です。

<figure><img src="{{ site.baseurl }}/images/work/neuro-symbolic-rag/results-round1.png" alt="第1ラウンドの物理問題25問の棒グラフ：22問が正解、2問が答えの誤り、1問が単位の誤りで、回答時間は1問あたり7〜23秒" width="2400" height="1140" loading="lazy" /><figcaption><b>第1ラウンドで物理問題25問中22問に正解。</b> 棒の高さは1問あたりの回答時間です。出典：主催者の採点ログ。</figcaption></figure>

## 8Bの制限内に収める

生成を行うステップはすべて1つのQwen3-8Bが担当するので、システム全体が8Bの制限内に収まります。2つの補助エンコーダは0.03Bと0.56Bです。生成したスクリプトはサンドボックスで実行し、4秒を超えたものは強制終了します。
