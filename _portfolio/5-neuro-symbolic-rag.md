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
teaser: /images/work/neuro-symbolic-rag/teaser.png
teaser_alt: "Pipeline diagram: a router sends each question to a fast path or to hybrid retrieval over a vector and graph database, then on to logic or physics templates"
teaser_caption: "The routing and retrieval half of the pipeline. The solver half sits to the right."
card_summary: "A neuro-symbolic hybrid database behind retrieval-augmented generation: an 8B LLM translates, Z3 and SymPy solve."
card_result: "22/25 (88%) physics problems, EXACT round 1"
permalink: /portfolio/neuro-symbolic-rag/
---
I led a four-person team that built Neuro-Symbolic RAG, which solved 22 of 25 physics problems (88%) in round 1 of the IEEE IJCNN 2026 EXACT challenge. I designed the hybrid database that both reasoning engines share.

## The full pipeline

Every question enters an adaptive router. Easy ones take a fast path. Hard ones go through the hybrid vector and graph database and a template to the shared LLM, which writes code for Z3 or SymPy.

<figure><img src="{{ site.baseurl }}/images/work/neuro-symbolic-rag/diagram-full-pipeline-exact.jpg" alt="Flow diagram: a router sends easy questions to a fast symbolic or formula path and hard ones through hybrid retrieval, a shared LLM engine and a Python sandbox running Z3 or SymPy, then a final JSON response" loading="lazy" /><figcaption><b>An adaptive router chooses between a cheap deterministic path and retrieval plus LLM plus a sandboxed solver.</b></figcaption></figure>

## Staying within 8B

One Qwen3-8B serves every generative step, which keeps the system inside the 8B limit. The two auxiliary encoders are 0.03B and 0.56B. Generated scripts run in a sandbox that kills any script after 4 seconds.

<!--lang:vi-->

Mình là trưởng nhóm bốn người đã xây Neuro-Symbolic RAG, hệ thống giải đúng 22 trên 25 bài vật lý (88%) ở vòng 1 cuộc thi EXACT của IEEE IJCNN 2026. Mình thiết kế cơ sở dữ liệu lai mà cả hai bộ máy suy luận cùng dùng.

## Toàn bộ pipeline

Mỗi câu hỏi đi qua một bộ định tuyến thích ứng. Câu dễ đi nhánh nhanh. Câu khó đi qua cơ sở dữ liệu vector và đồ thị lai, qua một template, rồi tới LLM dùng chung để viết mã cho Z3 hoặc SymPy.

<figure><img src="{{ site.baseurl }}/images/work/neuro-symbolic-rag/diagram-full-pipeline-exact.jpg" alt="Sơ đồ luồng: bộ định tuyến đưa câu dễ vào nhánh ký hiệu hoặc công thức nhanh, câu khó đi qua truy xuất lai, một LLM dùng chung và sandbox Python chạy Z3 hoặc SymPy, rồi trả phản hồi JSON cuối cùng" loading="lazy" /><figcaption><b>Bộ định tuyến thích ứng chọn giữa nhánh tất định rẻ và nhánh truy xuất kèm LLM và bộ giải chạy trong sandbox.</b></figcaption></figure>

## Giữ trong giới hạn 8B

Mọi bước sinh văn bản dùng chung một Qwen3-8B, nhờ vậy cả hệ thống nằm trong giới hạn 8B. Hai encoder phụ có kích thước 0,03B và 0,56B. Script sinh ra chạy trong sandbox, và sandbox dừng mọi script chạy quá 4 giây.

<!--lang:ja-->

私は4人チームのリーダーとして、Neuro-Symbolic RAGを作りました。IEEE IJCNN 2026のEXACTチャレンジ第1ラウンドで、物理問題25問中22問（88%）に正解しています。私は2つの推論エンジンが共有するハイブリッドデータベースを設計しました。

## パイプライン全体

すべての質問は適応型ルーターに入ります。簡単な質問は高速パスを通ります。難しい質問はハイブリッドのベクトル・グラフデータベースとテンプレートを経て、共有LLMがZ3かSymPy用のコードを書きます。

<figure><img src="{{ site.baseurl }}/images/work/neuro-symbolic-rag/diagram-full-pipeline-exact.jpg" alt="フロー図。ルーターが簡単な質問を高速なシンボリックまたは数式のパスへ、難しい質問をハイブリッド検索、共有LLMエンジン、Z3またはSymPyを動かすPythonサンドボックスへ送り、最後にJSONで応答する" loading="lazy" /><figcaption><b>適応型ルーターが、低コストの決定的なパスと、検索・LLM・サンドボックス内ソルバーのパスを選び分けます。</b></figcaption></figure>

## 8Bの制限内に収める

生成を行うステップはすべて1つのQwen3-8Bが担当するので、システム全体が8Bの制限内に収まります。2つの補助エンコーダは0.03Bと0.56Bです。生成したスクリプトはサンドボックスで実行し、4秒を超えたものは強制終了します。
