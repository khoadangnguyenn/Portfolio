---
title: "HCMUT Tutoring"
tagline: "A Django and MongoDB backend for a university tutoring programme: role-based login for students, tutors and managers."
collection: portfolio
when: "Nov – Dec 2025"
start: "2025-11"
end: "2025-12"
stack: [Python, Django, Django REST Framework, MongoDB, HTML, CSS, JavaScript]
code: "https://github.com/khoadangnguyenn/HCMUT-TUTORING"
teaser: /images/work/hcmut-tutoring/home.jpg
teaser_alt: "The HCMUT Tutoring home page: a blue hero with a search box, a start button and a row of statistics"
teaser_caption: "The public landing page of the tutoring portal."
card_summary: "Django REST backend on MongoDB for HCMUT's tutor programme: three-role login, password reset, and a landing page fed by API."
permalink: /portfolio/hcmut-tutoring/
---

I built HCMUT Tutoring, the front door of a tutor programme at HCMUT, as a Django REST Framework backend on MongoDB. It handles sign-up, login by role, password reset and a public home page.

## Role first, then login

Users pick student, tutor or manager before they sign in. A login is rejected when the chosen role does not match the account, and each sign-in stores the IP and user agent. A seed command creates one demo account per role.

<div class="pj-pair"><figure><img src="{{ site.baseurl }}/images/work/hcmut-tutoring/role-select.jpg" alt="Role chooser with three buttons: student, tutor and management" loading="lazy" /><figcaption><b>A role is chosen before login.</b> Student, tutor or management.</figcaption></figure><figure><img src="{{ site.baseurl }}/images/work/hcmut-tutoring/login.jpg" alt="Login form with email, password and a forgot-password link" loading="lazy" /><figcaption><b>The login form.</b> Screens come from a local run with demo accounts.</figcaption></figure></div>

## Password reset

Reset issues a token that expires after 30 minutes and works once. The request answers the same way whether or not the email exists, so registered addresses stay private.

<figure><img src="{{ site.baseurl }}/images/work/hcmut-tutoring/forgot-password.jpg" alt="Forgot-password page with an email field and a Submit button" loading="lazy" /><figcaption><b>Recovery asks for an email and nothing else.</b></figcaption></figure>

## The API behind it

Endpoints cover profile, password change and logout. Read-only endpoints serve statistics, top categories, courses, instructors and testimonials.

<figure><img src="{{ site.baseurl }}/images/work/hcmut-tutoring/api-roles-browsable.jpg" alt="Django REST framework page for GET /api/roles/ with HTTP 200 and a JSON list of three roles" loading="lazy" /><figcaption><b>A REST endpoint lists the three roles.</b> This is the browsable API view on a local MongoDB run with demo data.</figcaption></figure>

<!--lang:vi-->

Mình xây HCMUT Tutoring, cửa ngõ vào chương trình Tutor của ĐH Bách khoa, thành backend Django REST Framework chạy trên MongoDB. Hệ thống lo đăng ký, đăng nhập theo vai trò, đặt lại mật khẩu và trang chủ công khai.

## Chọn vai trò trước, đăng nhập sau

Người dùng chọn sinh viên, tutor hay người quản lý trước khi đăng nhập. Nếu vai trò đã chọn không khớp với tài khoản, lần đăng nhập bị từ chối, và mỗi lần đăng nhập hệ thống ghi lại IP và user agent. Lệnh seed tạo sẵn cho mỗi vai trò một tài khoản demo.

<div class="pj-pair"><figure><img src="{{ site.baseurl }}/images/work/hcmut-tutoring/role-select.jpg" alt="Màn hình chọn vai trò với ba nút: sinh viên, tutor và ban quản lý" loading="lazy" /><figcaption><b>Vai trò được chọn trước khi đăng nhập.</b> Sinh viên, tutor hoặc ban quản lý.</figcaption></figure><figure><img src="{{ site.baseurl }}/images/work/hcmut-tutoring/login.jpg" alt="Form đăng nhập có email, mật khẩu và liên kết quên mật khẩu" loading="lazy" /><figcaption><b>Form đăng nhập.</b> Các màn hình lấy từ một lần chạy cục bộ với tài khoản demo.</figcaption></figure></div>

## Đặt lại mật khẩu

Hệ thống cấp một token chỉ dùng được một lần và hết hạn sau 30 phút. Endpoint nhận yêu cầu luôn trả lời giống nhau, dù email có tồn tại hay không, nên địa chỉ đã đăng ký được giữ kín.

<figure><img src="{{ site.baseurl }}/images/work/hcmut-tutoring/forgot-password.jpg" alt="Trang quên mật khẩu với ô email và nút Submit" loading="lazy" /><figcaption><b>Trang khôi phục chỉ hỏi email.</b></figcaption></figure>

## API phía sau

Các endpoint lo hồ sơ, đổi mật khẩu và đăng xuất. Các endpoint chỉ đọc trả về số liệu thống kê, danh mục nổi bật, khoá học, giảng viên và cảm nhận của người học.

<figure><img src="{{ site.baseurl }}/images/work/hcmut-tutoring/api-roles-browsable.jpg" alt="Trang Django REST framework của GET /api/roles/ với HTTP 200 và danh sách JSON gồm ba vai trò" loading="lazy" /><figcaption><b>Một endpoint REST liệt kê ba vai trò.</b> Đây là giao diện browsable API trong một lần chạy cục bộ trên MongoDB với dữ liệu demo.</figcaption></figure>

<!--lang:ja-->

私はHCMUT Tutoringを、HCMUTのチューター制度の入り口となるDjango REST FrameworkとMongoDBのバックエンドとして作りました。ユーザー登録、ロール別のログイン、パスワード再設定、公開ホームページを受け持ちます。

## まずロール、次にログイン

ユーザーはサインインの前に、学生、チューター、管理者のいずれかを選びます。選んだロールがアカウントと合わない場合、ログインは拒否され、サインインのたびにIPアドレスとユーザーエージェントを記録します。seedコマンドで、ロールごとにデモアカウントを1つずつ作ります。

<div class="pj-pair"><figure><img src="{{ site.baseurl }}/images/work/hcmut-tutoring/role-select.jpg" alt="学生、チューター、管理部門の3つのボタンが並ぶロール選択画面" loading="lazy" /><figcaption><b>ログインの前にロールを選びます。</b>学生、チューター、管理部門です。</figcaption></figure><figure><img src="{{ site.baseurl }}/images/work/hcmut-tutoring/login.jpg" alt="メールアドレス、パスワード、パスワードを忘れた場合のリンクがあるログインフォーム" loading="lazy" /><figcaption><b>ログインフォームです。</b>画面はデモアカウントを使ったローカル実行のものです。</figcaption></figure></div>

## パスワード再設定

30分で期限が切れる1回限りのトークンを発行します。申請用のエンドポイントは、メールアドレスが存在するかどうかに関係なく同じ応答を返すので、登録済みのアドレスは外から分かりません。

<figure><img src="{{ site.baseurl }}/images/work/hcmut-tutoring/forgot-password.jpg" alt="メール欄と送信ボタンがあるパスワード再設定ページ" loading="lazy" /><figcaption><b>再設定ページで入力するのはメールアドレスだけです。</b></figcaption></figure>

## 背後のAPI

プロフィール、パスワード変更、ログアウトのエンドポイントがあります。読み取り専用のエンドポイントは、統計、人気カテゴリ、コース、講師、受講者の声を返します。

<figure><img src="{{ site.baseurl }}/images/work/hcmut-tutoring/api-roles-browsable.jpg" alt="GET /api/roles/ のDjango REST frameworkのページ。HTTP 200で3つのロールのJSONリストを返している" loading="lazy" /><figcaption><b>RESTエンドポイントが3つのロールを一覧で返します。</b>ローカルのMongoDB上でデモデータを使って実行したときの、ブラウザブルAPIの画面です。</figcaption></figure>
