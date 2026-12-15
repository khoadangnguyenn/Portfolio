---
title: "Blockchain-integrated IoT system"
excerpt: "A prototype where a simulated device signs its readings, a backend verifies them, and the data hash is stored in a smart contract."
tagline: "A prototype that signs IoT readings per device, verifies them in a FastAPI backend and anchors their hashes in a Solidity contract."
collection: portfolio
when: "Aug 2025"   # first/last push month on GitHub, from _data/projects.yml
start: "2025-08"
end: "2025-08"
stack: [Python, FastAPI, Solidity, web3.py, IPFS, ECDSA]
code: "https://github.com/khoadangnguyenn/Blockchain-integrated-IoT-System"
teaser: /images/work/blockchain-iot/dashboard.jpg
teaser_video: /images/work/blockchain-iot/dashboard.mp4   # 2026-12-15 demo UI (PR #2), local Ganache chain + IPFS
teaser_alt: "The IoT blockchain dashboard: on-chain record count, registered device and a table of readings with transaction hash, block, IPFS CID and a check mark"
teaser_caption: "The dashboard fills in live as the device simulator sends readings. A check mark means the data read back from IPFS matches the hash stored on-chain."
card_summary: "IoT prototype: devices sign readings with ECDSA, a FastAPI backend verifies them, raw data goes to IPFS and its hash to a Solidity contract."
permalink: /portfolio/blockchain-iot/
---
I built a prototype for IoT sensor readings. A simulated device signs each reading, a FastAPI backend verifies the signature, and the data hash goes into a Solidity contract. I ran it end to end on a local chain, and every signed reading came back from IPFS.

## Device to backend

A simulated device makes mock temperature and humidity readings, hashes them with SHA-256 and signs the hash with ECDSA on secp256k1. It registers its public key and posts the payload. This guards against forged readings and readings altered on the way.

<figure><img src="{{ site.baseurl }}/images/work/blockchain-iot/fastapi-docs-upload-expanded.jpg" alt="Swagger page with the upload endpoint expanded, showing a request body with device ID, data and signature" loading="lazy" /><figcaption><b>The upload endpoint takes a device ID, the data and a signature.</b> The other endpoint registers a device's public key.</figcaption></figure>

## Genuine and forged readings

The backend checks that the device is registered and verifies the signature before it stores the reading.

Device console: a genuine reading gets a 200 with its IPFS content ID and transaction hash, and a reading signed with another key gets a 401:

```text
INFO:DeviceSimulator:Register response: 200 {"message":"Device registered successfully"}
INFO:DeviceSimulator:Server response: 200 {"message":"Upload successful","device_id":"IOT-7F3A9C21","ipfs_cid":"QmbuH8KewhRGVNrDb4iUW56D25eDBizm7yxsN3hQZxiuDe","tx_hash":"0xa3f8b18458dd6ebfcdff2050a4fd7136ebbd951cac1c146c0814f18ddd425b87"}
INFO:DeviceSimulator:Sent data from IOT-7F3A9C21 to http://localhost:8000/api/iot/upload
```

## Stored on chain

The backend adds the JSON to IPFS and writes the content ID and data hash to the chain with web3. The Solidity contract, about 296 lines and built on OpenZeppelin, keeps a device registry with DIDs, stores data hashes, answers integrity checks and handles expiring access grants. Deployment targets Polygon Amoy or a local node.

Read-back from a local chain: four records are stored, and each content ID returns the reading from IPFS:

```text
getTotalDataRecords(): 4
tx 0xa3f8b18458dd6ebfcdff2050a4fd7136ebbd951cac1c146c0814f18ddd425b87 block 7 status 1 gasUsed 389346
  CID QmbuH8KewhRGVNrDb4iUW56D25eDBizm7yxsN3hQZxiuDe -> ipfs cat: {"temperature": 28.34, "humidity": 51.34, "timestamp": 1797333628}
  CID QmVrTQ4jYmsy5aEGKDRMTJANUHFXwJtdPFQJKE4t5s993L -> ipfs cat: {"temperature": 20.42, "humidity": 50.42, "timestamp": 1797333630}
  CID Qmac2BgQUpsgmyebzRnJfXVRE4k9dEsZYwR7fwiChj9RtV -> ipfs cat: {"temperature": 22.5, "humidity": 52.5, "timestamp": 1797333632}
  CID QmfJHptpNJ3MerUr8FdBH3DxsDHUFeF5tFWLwTG8ozAZZ3 -> ipfs cat: {"temperature": 24.57, "humidity": 51.57, "timestamp": 1797333634}
```

<!--lang:vi-->

Mình xây một nguyên mẫu cho số liệu cảm biến IoT. Một thiết bị mô phỏng ký số từng số liệu, backend FastAPI xác minh chữ ký, rồi ghi mã băm dữ liệu vào một hợp đồng Solidity. Mình chạy trọn quy trình trên một chuỗi khối cục bộ, và mọi số liệu đã ký đều đọc lại được từ IPFS.

## Từ thiết bị tới backend

Một thiết bị mô phỏng sinh số liệu nhiệt độ và độ ẩm giả lập, băm bằng SHA-256 rồi ký số mã băm bằng ECDSA trên đường cong secp256k1. Thiết bị đăng ký khoá công khai và gửi payload lên backend. Cách này chống số liệu giả và số liệu bị sửa trên đường đi.

<figure><img src="{{ site.baseurl }}/images/work/blockchain-iot/fastapi-docs-upload-expanded.jpg" alt="Trang Swagger với endpoint tải dữ liệu lên được mở rộng, hiện body request gồm ID thiết bị, dữ liệu và chữ ký" loading="lazy" /><figcaption><b>Endpoint tải dữ liệu lên nhận ID thiết bị, dữ liệu và chữ ký.</b> Endpoint còn lại đăng ký khoá công khai của thiết bị.</figcaption></figure>

## Số liệu thật và số liệu giả

Backend kiểm tra thiết bị đã đăng ký chưa và xác minh chữ ký rồi mới lưu số liệu.

Console của thiết bị: số liệu thật nhận về mã 200 kèm content ID IPFS và mã băm giao dịch, còn số liệu ký bằng khoá khác nhận về mã 401:

```text
INFO:DeviceSimulator:Register response: 200 {"message":"Device registered successfully"}
INFO:DeviceSimulator:Server response: 200 {"message":"Upload successful","device_id":"IOT-7F3A9C21","ipfs_cid":"QmbuH8KewhRGVNrDb4iUW56D25eDBizm7yxsN3hQZxiuDe","tx_hash":"0xa3f8b18458dd6ebfcdff2050a4fd7136ebbd951cac1c146c0814f18ddd425b87"}
INFO:DeviceSimulator:Sent data from IOT-7F3A9C21 to http://localhost:8000/api/iot/upload
```

## Lưu lên chuỗi

Backend đưa bản JSON lên IPFS rồi dùng web3 ghi content ID và mã băm dữ liệu lên chuỗi. Hợp đồng Solidity dài khoảng 296 dòng, dựa trên OpenZeppelin, giữ sổ đăng ký thiết bị kèm DID, lưu mã băm dữ liệu, trả lời kiểm tra toàn vẹn và quản lý quyền truy cập có thời hạn. Script triển khai nhắm tới Polygon Amoy hoặc một node cục bộ.

Đọc lại từ một chuỗi cục bộ: bốn bản ghi đã được lưu, và mỗi content ID trả về đúng số liệu từ IPFS:

```text
getTotalDataRecords(): 4
tx 0xa3f8b18458dd6ebfcdff2050a4fd7136ebbd951cac1c146c0814f18ddd425b87 block 7 status 1 gasUsed 389346
  CID QmbuH8KewhRGVNrDb4iUW56D25eDBizm7yxsN3hQZxiuDe -> ipfs cat: {"temperature": 28.34, "humidity": 51.34, "timestamp": 1797333628}
  CID QmVrTQ4jYmsy5aEGKDRMTJANUHFXwJtdPFQJKE4t5s993L -> ipfs cat: {"temperature": 20.42, "humidity": 50.42, "timestamp": 1797333630}
  CID Qmac2BgQUpsgmyebzRnJfXVRE4k9dEsZYwR7fwiChj9RtV -> ipfs cat: {"temperature": 22.5, "humidity": 52.5, "timestamp": 1797333632}
  CID QmfJHptpNJ3MerUr8FdBH3DxsDHUFeF5tFWLwTG8ozAZZ3 -> ipfs cat: {"temperature": 24.57, "humidity": 51.57, "timestamp": 1797333634}
```

<!--lang:ja-->

私はIoTのセンサーデータ向けのプロトタイプを作りました。シミュレートしたデバイスが測定値ごとに署名し、FastAPIのバックエンドが署名を検証して、データのハッシュをSolidityのコントラクトに書き込みます。ローカルチェーン上で一連の処理をすべて実行し、署名付きの測定値はすべてIPFSから読み戻せました。

## デバイスからバックエンドへ

シミュレートしたデバイスが温度と湿度の模擬データを作り、SHA-256でハッシュ化して、そのハッシュにsecp256k1曲線のECDSAで署名します。公開鍵を登録し、ペイロードをバックエンドに送ります。これで、偽の測定値と途中で書き換えられた測定値を防ぎます。

<figure><img src="{{ site.baseurl }}/images/work/blockchain-iot/fastapi-docs-upload-expanded.jpg" alt="アップロード用エンドポイントを開いたSwaggerの画面。リクエストボディにデバイスID、データ、署名がある" loading="lazy" /><figcaption><b>アップロード用エンドポイントは、デバイスID、データ、署名を受け取ります。</b> もう1つのエンドポイントは、デバイスの公開鍵を登録します。</figcaption></figure>

## 本物の測定値と偽の測定値

バックエンドは、デバイスが登録済みかを確認し、署名を検証してから測定値を保存します。

デバイスのコンソールです。本物の測定値にはIPFSのコンテンツIDとトランザクションハッシュ付きの200が返り、別の鍵で署名した測定値には401が返ります。

```text
INFO:DeviceSimulator:Register response: 200 {"message":"Device registered successfully"}
INFO:DeviceSimulator:Server response: 200 {"message":"Upload successful","device_id":"IOT-7F3A9C21","ipfs_cid":"QmbuH8KewhRGVNrDb4iUW56D25eDBizm7yxsN3hQZxiuDe","tx_hash":"0xa3f8b18458dd6ebfcdff2050a4fd7136ebbd951cac1c146c0814f18ddd425b87"}
INFO:DeviceSimulator:Sent data from IOT-7F3A9C21 to http://localhost:8000/api/iot/upload
```

## チェーンへの保存

バックエンドはJSONをIPFSに追加し、コンテンツIDとデータのハッシュをweb3でチェーンに書き込みます。Solidityのコントラクトは約296行でOpenZeppelinを土台にしており、DID付きのデバイス登録簿を持ち、データのハッシュを保存し、完全性チェックに答え、期限付きのアクセス権の付与を扱います。デプロイスクリプトはPolygon Amoyかローカルノードを対象にしています。

ローカルチェーンからの読み戻しです。4件のレコードが保存されており、どのコンテンツIDからもIPFS上の測定値が返ります。

```text
getTotalDataRecords(): 4
tx 0xa3f8b18458dd6ebfcdff2050a4fd7136ebbd951cac1c146c0814f18ddd425b87 block 7 status 1 gasUsed 389346
  CID QmbuH8KewhRGVNrDb4iUW56D25eDBizm7yxsN3hQZxiuDe -> ipfs cat: {"temperature": 28.34, "humidity": 51.34, "timestamp": 1797333628}
  CID QmVrTQ4jYmsy5aEGKDRMTJANUHFXwJtdPFQJKE4t5s993L -> ipfs cat: {"temperature": 20.42, "humidity": 50.42, "timestamp": 1797333630}
  CID Qmac2BgQUpsgmyebzRnJfXVRE4k9dEsZYwR7fwiChj9RtV -> ipfs cat: {"temperature": 22.5, "humidity": 52.5, "timestamp": 1797333632}
  CID QmfJHptpNJ3MerUr8FdBH3DxsDHUFeF5tFWLwTG8ozAZZ3 -> ipfs cat: {"temperature": 24.57, "humidity": 51.57, "timestamp": 1797333634}
```
