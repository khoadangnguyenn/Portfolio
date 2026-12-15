---
title: "Video Retrieval AI Agent"
tagline: "A Vietnamese-first video search system: text queries find matching frames through CLIP embeddings and a FAISS index, behind a FastAPI and React app."
collection: portfolio
when: "Nov 2025 – Mar 2026"
start: "2025-11"
end: "2026-03"
context: "AI Challenge 2025"
stack: [Python, FastAPI, CLIP, FAISS, React, TypeScript, Vite, Tailwind, Docker]
code: "https://github.com/khoadangnguyenn/Video-Retrieval-AI-Agent"
card_summary: "Text-to-frame video search for Vietnamese content: CLIP embeddings, FAISS index, OCR-aware filtering, FastAPI backend and React frontend."
teaser: /images/work/video-retrieval-ai-agent/search-en-rabbit.jpg
teaser_alt: "The React search UI showing ten frames returned for the query a rabbit under a tree, each with frame number, score and timestamp"
teaser_caption: "The React search UI returns the top 10 matches for a text query in 0.03 s. These screens use a demo index built from Big Buck Bunny."
permalink: /portfolio/video-retrieval-ai-agent/
---

I built a Vietnamese-first video search system for AI Challenge 2025. You type a description, and it finds the matching frame in hours of video through CLIP embeddings and a FAISS index, behind a FastAPI and React app.

## From a query to a frame

CLIP ViT-B/32 (512-d) embeds frames and objects into FAISS indexes for text or image search. Queries about on-screen text, such as tickers, take an OCR-filtering path. Each result opens its source YouTube video at the matching frame.

<figure><img src="{{ site.baseurl }}/images/work/video-retrieval-ai-agent/search-en-butterfly.jpg" alt="Search page showing ten frames returned for the query a butterfly, each with frame number, score and timestamp" loading="lazy" /><figcaption><b>A short query finds the butterfly frames.</b> The top three scores are 0.2958, 0.2856 and 0.2731.</figcaption></figure>

## Four queries in the live interface

I typed four queries into the real UI and recorded the run.

<figure><video controls muted loop playsinline preload="metadata" src="{{ site.baseurl }}/images/work/video-retrieval-ai-agent/query-demo.mp4"></video><figcaption><b>Four queries typed into the real UI, in 9.5 seconds.</b> Each result shows its frame, score and timestamp.</figcaption></figure>

<p class="pj-credit">Demo frames: Big Buck Bunny, © Blender Foundation, www.bigbuckbunny.org, CC BY 3.0.</p>

<!--lang:vi-->

Mình làm một hệ thống tìm kiếm video ưu tiên tiếng Việt cho AI Challenge 2025. Gõ một câu mô tả, hệ thống tìm ra khung hình khớp trong hàng giờ video, qua embedding CLIP và chỉ mục FAISS, đằng sau một app FastAPI và React.

## Từ câu truy vấn đến khung hình

CLIP ViT-B/32 (512 chiều) tạo embedding cho khung hình và vật thể, lưu vào các chỉ mục FAISS để tìm bằng văn bản hoặc bằng ảnh. Câu hỏi về chữ trên màn hình, như dòng ticker, đi theo nhánh lọc OCR. Mỗi kết quả mở video YouTube gốc tại đúng khung hình khớp.

<figure><img src="{{ site.baseurl }}/images/work/video-retrieval-ai-agent/search-en-butterfly.jpg" alt="Trang tìm kiếm hiển thị mười khung hình trả về cho truy vấn a butterfly, mỗi khung có số thứ tự, điểm và mốc thời gian" loading="lazy" /><figcaption><b>Một truy vấn ngắn tìm ra các khung hình có con bướm.</b> Ba điểm cao nhất là 0,2958, 0,2856 và 0,2731.</figcaption></figure>

## Bốn truy vấn trong giao diện thật

Mình gõ bốn truy vấn vào giao diện thật và quay lại.

<figure><video controls muted loop playsinline preload="metadata" src="{{ site.baseurl }}/images/work/video-retrieval-ai-agent/query-demo.mp4"></video><figcaption><b>Bốn truy vấn gõ trực tiếp vào giao diện thật, dài 9,5 giây.</b> Mỗi kết quả hiện khung hình, điểm và mốc thời gian.</figcaption></figure>

<p class="pj-credit">Khung hình demo: Big Buck Bunny, © Blender Foundation, www.bigbuckbunny.org, CC BY 3.0.</p>

<!--lang:ja-->

私はAI Challenge 2025向けに、ベトナム語を第一に考えた動画検索システムを作りました。説明文を入力すると、CLIPの埋め込みとFAISSインデックスを通じて、何時間分もの動画から一致するフレームを探し出します。FastAPIとReactのアプリとして動きます。

## クエリからフレームへ

CLIP ViT-B/32（512次元）でフレームと物体を埋め込みに変換し、FAISSインデックスに保存して、テキストでも画像でも検索できます。画面上の文字に関するクエリ（テロップなど）は、OCRで絞り込む経路を通ります。各結果からは、元のYouTube動画を該当フレームの位置で開けます。

<figure><img src="{{ site.baseurl }}/images/work/video-retrieval-ai-agent/search-en-butterfly.jpg" alt="クエリ a butterfly で返された10フレームの検索ページ。各フレームにフレーム番号、スコア、時刻が表示されている" loading="lazy" /><figcaption><b>短いクエリで、蝶が映るフレームが見つかります。</b> 上位3件のスコアは0.2958、0.2856、0.2731です。</figcaption></figure>

## 実際の画面での4つのクエリ

実際のUIに4つのクエリを入力し、その様子を録画しました。

<figure><video controls muted loop playsinline preload="metadata" src="{{ site.baseurl }}/images/work/video-retrieval-ai-agent/query-demo.mp4"></video><figcaption><b>実際のUIに4つのクエリを入力した9.5秒の録画です。</b> 各結果にフレーム、スコア、時刻が表示されます。</figcaption></figure>

<p class="pj-credit">デモ用フレーム: Big Buck Bunny, © Blender Foundation, www.bigbuckbunny.org, CC BY 3.0.</p>
