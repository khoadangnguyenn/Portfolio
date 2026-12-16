---
title: "E-Commerce Chatbot AI"
tagline: "A FastAPI chatbot backend that answers users with an OpenAI assistant, stores chat history and token usage in MongoDB, and replies on Facebook Messenger."
collection: portfolio
stack: [Python, FastAPI, OpenAI Assistants API, MongoDB, Docker, pytest]
code: "https://github.com/khoadangnguyenn/E-Commerce-Chatbot-AI"
card_summary: "A FastAPI chatbot service for e-commerce: OpenAI assistant replies, MongoDB chat history and token tracking, Facebook Messenger webhook."
teaser: /images/work/e-commerce-chatbot-ai/swagger-docs.jpg
teaser_alt: "Interactive API documentation page listing the webhook, chatbot, chat history, token tracker and health check routes"
teaser_caption: "The API docs that FastAPI generates for the service."
permalink: /portfolio/e-commerce-chatbot-ai/
---
I built a FastAPI backend for a shop chatbot that replies on Facebook Messenger through an OpenAI assistant and stores chat history and token usage in MongoDB. Its 18 pytest tests cover the chat flow, MongoDB access and token tracking.

**Archived (2025–2026).** The code still calls OpenAI's Assistants API (`client.beta.threads`), which OpenAI shut down on 26 August 2026. The project stays here as a record of that version and has not been moved to the Responses API.

## One chat endpoint

A user message of 1 to 4,000 characters hits a single chat endpoint. The service creates or loads the session, saves both sides, records token usage and sends the last five messages to an OpenAI Assistant thread for the reply.

## Messenger webhook

The webhook answers Facebook's verification handshake and checks the HMAC-SHA256 signature when an app secret is configured. Text messages go to the chatbot, and the reply goes back through the Graph API.

## Storage

Chat history and token counts, per user and per session, live in MongoDB. A Docker Compose file starts MongoDB together with Mongo Express.

<!--lang:vi-->
Mình xây backend FastAPI cho chatbot của một cửa hàng, trả lời trên Facebook Messenger bằng một OpenAI assistant và lưu lịch sử chat cùng lượng token đã dùng trong MongoDB. Bộ test gồm 18 bài pytest, kiểm luồng chat, phần truy cập MongoDB và phần theo dõi token.

**Bản lưu (2025–2026).** Mã nguồn vẫn gọi Assistants API của OpenAI (`client.beta.threads`), API này đã ngừng hoạt động từ 26/08/2026. Dự án được giữ lại như bản ghi của phiên bản đó, chưa chuyển sang Responses API.

## Một endpoint chat

Tin nhắn của người dùng, dài từ 1 đến 4.000 ký tự, đi vào một endpoint chat duy nhất. Dịch vụ tạo mới hoặc nạp lại phiên, lưu tin nhắn của cả hai phía, ghi lại lượng token và gửi năm tin nhắn gần nhất vào một thread của OpenAI Assistant để soạn câu trả lời.

## Webhook Messenger

Webhook trả lời bước bắt tay xác minh của Facebook. Khi có cấu hình app secret, webhook còn kiểm chữ ký HMAC-SHA256. Tin nhắn văn bản được chuyển cho chatbot, còn câu trả lời đi ngược lại qua Graph API.

## Lưu trữ

MongoDB lưu lịch sử chat và số token theo từng người dùng và từng phiên. Một file Docker Compose khởi động MongoDB cùng Mongo Express.

<!--lang:ja-->
私は、Facebook Messengerで返信するショップ用チャットボットのバックエンドをFastAPIで作りました。OpenAIのアシスタントが応答を作り、チャット履歴とトークン使用量はMongoDBに保存します。pytestのテスト18件で、チャットの流れ、MongoDBへのアクセス、トークンの記録を確認しています。

**アーカイブ（2025〜2026年）。** コードは今もOpenAIのAssistants API（`client.beta.threads`）を呼び出していますが、このAPIは2026年8月26日に終了しました。このプロジェクトは当時の版の記録として残しており、Responses APIには移行していません。

## 1つのチャット用エンドポイント

ユーザーのメッセージ（1〜4,000文字）は、1つのチャット用エンドポイントに届きます。サービスはセッションを作成または読み込み、双方のメッセージを保存してトークン使用量を記録し、直近5件のメッセージをOpenAI Assistantのスレッドに送って返信を作ります。

## Messengerのwebhook

webhookは、Facebookの検証用ハンドシェイクに応答します。アプリシークレットが設定されていれば、HMAC-SHA256署名も検証します。テキストメッセージはチャットボットに渡し、返信はGraph API経由で送り返します。

## 保存

チャット履歴とトークン数は、ユーザー単位・セッション単位でMongoDBに保存します。Docker Composeファイルを使うと、MongoDBとMongo Expressをまとめて起動できます。
