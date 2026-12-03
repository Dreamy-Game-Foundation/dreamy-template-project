# Dreamy Economy Contracts

Source version `0.8.1`; commit `2ed43e881a879d93eab9d67f88e5c1c50b0ad77e`. Trạng thái: observed-source; chưa phải chứng nhận tương thích runtime.

## Dùng nhanh

Bản đồ API đọc từ source; xem signature tại file được dẫn trước khi gọi. Các thao tác dưới đây không thay thế hướng dẫn tích hợp hoặc bằng chứng runtime.

- [`DatasaveResourceWallet.GetBalance`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.economy/blob/2ed43e881a879d93eab9d67f88e5c1c50b0ad77e/Runtime/DatasaveResourceWallet.cs)
- [`DatasaveResourceWallet.TryGrant`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.economy/blob/2ed43e881a879d93eab9d67f88e5c1c50b0ad77e/Runtime/DatasaveResourceWallet.cs)
- [`DatasaveResourceWallet.TryExchange`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.economy/blob/2ed43e881a879d93eab9d67f88e5c1c50b0ad77e/Runtime/DatasaveResourceWallet.cs)
- [`DatasaveResourceWallet.Validate`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.economy/blob/2ed43e881a879d93eab9d67f88e5c1c50b0ad77e/Runtime/DatasaveResourceWallet.cs)
- [`DatasaveResourceWallet.Deliver`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.economy/blob/2ed43e881a879d93eab9d67f88e5c1c50b0ad77e/Runtime/DatasaveResourceWallet.cs)

**Asmdef:** `Dreamy.Economy.UI.Editor`, `Dreamy.Economy.UI.Integration`, `Dreamy.Economy.Recovery.Unity`, `Dreamy.Economy.Runtime`, `Dreamy.Economy.UI.Runtime`.

**Dependency:** `com.dreamy.core` ≥ 1.1.2, `com.dreamy.ui` ≥ 1.0.5, `com.dreamy.datasave` ≥ 0.2.0, `com.cysharp.unitask` ≥ 2.5.10, `com.unity.ugui` ≥ 2.0.0, `com.dreamy.feature` ≥ 0.2.0.

Cài dependency trước khi import sample. Khởi tạo tại composition root, truyền dependency xuống consumer; owner giải phóng subscription/tác vụ/handle khi kết thúc. Đọc README đầy đủ để chọn integration/sample đúng owner.

Thay đổi local chưa publish có thể khác commit liên kết; khi đó đọc source sandbox và catalog fingerprint.

[Package README](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.economy) · [Quy trình package-first](../agents/package-first.md)
