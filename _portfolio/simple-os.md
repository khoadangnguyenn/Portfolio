---
title: "Simple operating system"
excerpt: "Course assignment. A C simulation of an OS with a multi-level queue scheduler, paged virtual memory with swap, and system calls."
tagline: "A C simulation of an operating system: multi-level queue scheduling on several CPUs, paged virtual memory with swap, and system calls."
collection: portfolio
when: "Apr – May 2025"   # first/last push month on GitHub, from _data/projects.yml
start: "2025-04"
end: "2025-05"
context: "Course assignment, CO2018 (HCMUT)"
stack: [C, pthreads, Make]
code: "https://github.com/khoadangnguyenn/Simple-Operation-System"
teaser: /images/work/simple-os/viewer-gantt.jpg
teaser_alt: "Timeline of 8 processes scheduled on 4 CPUs, one colour per process"
teaser_caption: "Scheduler timeline from a real run: 8 processes time-sliced across 4 CPUs, parsed from the simulator's own output."
card_summary: "C simulation of an OS: a 140-level multi-level queue scheduler on several CPUs, paged memory with swap, and system calls."
card_result: "12 test configurations, each with a saved output"
permalink: /portfolio/simple-os/
---
I built the standard CO2018 operating-system simulation at HCMUT, about 2,550 lines of C. It has a multi-level queue scheduler on several CPUs, paged memory with swap and system calls. 12 test configurations each have a saved output trace.

## How the scheduler runs

The queue set has 140 priority levels behind a mutex. Queue number i gets 140 minus i time slots per round, and the counters reset once no queue can run. Each simulated CPU is a thread, and all share one clock.

Console output of the same run, first two time slots:

```text
Time slot   1
	Loaded a process at input/proc/p0s, PID: 1 PRIO: 130
	CPU 3: Dispatched process  1
Time slot   2
	Loaded a process at input/proc/s3, PID: 2 PRIO: 39
	CPU 2: Dispatched process  2
```

## Memory and system calls

Each process gets a page table with 256-byte pages, with RAM and up to four swap devices behind it. When RAM is full, the oldest page is swapped out (FIFO). Three system calls list the calls, map memory and kill all processes.

<figure><img src="{{ site.baseurl }}/images/work/simple-os/viewer-memory.jpg" alt="Stacked bytes allocated over time for processes 1, 3 and 5, reaching a peak of 900 bytes" loading="lazy" /><figcaption><b>Bytes allocated per process over the run, peaking at 900.</b> Taken from the simulator's own allocation log, with processes 1, 3 and 5.</figcaption></figure>

## Test configurations

A plain-text config sets time slice, CPU count, RAM and swap sizes, and each process's start time, program and priority. 14 program files hold the steps. The 12 configurations run from 1 CPU to 4 CPUs, with paging at 1 KB, 4 KB and 1 MB of RAM.

<!--lang:vi-->

Mình làm bài mô phỏng hệ điều hành chuẩn của môn CO2018 ở ĐH Bách khoa, viết bằng C, khoảng 2.550 dòng. Bài có bộ lập lịch hàng đợi đa mức chạy trên nhiều CPU, bộ nhớ phân trang có swap và các lời gọi hệ thống. Cả 12 cấu hình kiểm thử đều có sẵn output trace đã lưu.

## Bộ lập lịch chạy thế nào

Bộ lập lịch có 140 mức ưu tiên, có mutex bảo vệ. Hàng đợi thứ i được 140 trừ i khe thời gian mỗi vòng, và các bộ đếm đặt lại khi không còn hàng đợi nào chạy được. Mỗi CPU mô phỏng là một thread, và tất cả dùng chung một đồng hồ.

Output console của chính lần chạy này, hai khe thời gian đầu tiên:

```text
Time slot   1
	Loaded a process at input/proc/p0s, PID: 1 PRIO: 130
	CPU 3: Dispatched process  1
Time slot   2
	Loaded a process at input/proc/s3, PID: 2 PRIO: 39
	CPU 2: Dispatched process  2
```

## Bộ nhớ và lời gọi hệ thống

Mỗi tiến trình có một bảng trang với trang 256 byte, phía sau là RAM và tối đa bốn thiết bị swap. Khi RAM đầy, trang cũ nhất bị đẩy ra swap (FIFO). Ba lời gọi hệ thống liệt kê các lời gọi, ánh xạ bộ nhớ và kết thúc mọi tiến trình.

<figure><img src="{{ site.baseurl }}/images/work/simple-os/viewer-memory.jpg" alt="Biểu đồ chồng số byte đã cấp phát theo thời gian của tiến trình 1, 3 và 5, đạt đỉnh 900 byte" loading="lazy" /><figcaption><b>Số byte đã cấp phát cho từng tiến trình theo thời gian, cao nhất 900.</b> Lấy từ chính log cấp phát của bộ mô phỏng, gồm tiến trình 1, 3 và 5.</figcaption></figure>

## Cấu hình kiểm thử

Một file cấu hình dạng văn bản thuần đặt time slice, số CPU, dung lượng RAM và swap, cùng thời điểm bắt đầu, chương trình và độ ưu tiên của từng tiến trình. 14 file chương trình chứa các bước. 12 cấu hình chạy từ 1 CPU đến 4 CPU, có phân trang với RAM 1 KB, 4 KB và 1 MB.

<!--lang:ja-->

私はHCMUTの授業CO2018で使われる標準的なOSシミュレーションを、C言語で約2,550行書いて作りました。複数CPU上で動くマルチレベルキューのスケジューラ、スワップ付きのページングメモリ、システムコールを備えています。12種類のテスト設定には、それぞれ保存済みの出力トレースがあります。

## スケジューラの動き

キューは140段階の優先度で、mutexで保護しています。i番目のキューには1ラウンドごとに140 − i個のタイムスロットが割り当てられ、どのキューも実行できなくなるとカウンタがリセットされます。シミュレートするCPUはそれぞれスレッドで、全CPUが1つのクロックを共有します。

同じ実行のコンソール出力で、最初の2タイムスロットです。

```text
Time slot   1
	Loaded a process at input/proc/p0s, PID: 1 PRIO: 130
	CPU 3: Dispatched process  1
Time slot   2
	Loaded a process at input/proc/s3, PID: 2 PRIO: 39
	CPU 2: Dispatched process  2
```

## メモリとシステムコール

各プロセスは256バイト単位のページを持つページテーブルを持ち、その先にRAMと最大4台のスワップデバイスがあります。RAMがいっぱいになると最も古いページをスワップアウトします（FIFO）。システムコールは3つで、一覧表示、メモリのマッピング、全プロセスの終了です。

<figure><img src="{{ site.baseurl }}/images/work/simple-os/viewer-memory.jpg" alt="プロセス1、3、5の確保バイト数を積み上げた時間推移。ピークは900バイト" loading="lazy" /><figcaption><b>プロセスごとに確保されたバイト数の推移で、最大は900です。</b> シミュレータ自身の確保ログから作成しており、対象はプロセス1、3、5です。</figcaption></figure>

## テスト設定

プレーンテキストの設定ファイルで、タイムスライス、CPU数、RAMとスワップのサイズ、各プロセスの開始時刻、プログラム、優先度を決めます。14個のプログラムファイルに各ステップが入っています。12種類の設定は、1 CPUから4 CPUまで、RAMを1 KB、4 KB、1 MBにしたページングを含みます。
