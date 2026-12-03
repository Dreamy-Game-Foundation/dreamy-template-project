# Dreamy Data Config

Source version `1.0.2`; commit `df0a952f2ce95e3742b13d3607af2eb8dcb7df3c`. Trạng thái: observed-source; chưa phải chứng nhận tương thích runtime.

## Dùng nhanh

Bản đồ API đọc từ source; xem signature tại file được dẫn trước khi gọi. Các thao tác dưới đây không thay thế hướng dẫn tích hợp hoặc bằng chứng runtime.

- [`DataConfigService.Register`](https://github.com/Dreamy-Game-Foundation/com.dreamy.dataconfig/blob/df0a952f2ce95e3742b13d3607af2eb8dcb7df3c/Runtime/DataConfigService.cs)
- [`DataConfigService.RegisterAllConfigs`](https://github.com/Dreamy-Game-Foundation/com.dreamy.dataconfig/blob/df0a952f2ce95e3742b13d3607af2eb8dcb7df3c/Runtime/DataConfigService.cs)
- [`DataConfigService.InitializeAsync`](https://github.com/Dreamy-Game-Foundation/com.dreamy.dataconfig/blob/df0a952f2ce95e3742b13d3607af2eb8dcb7df3c/Runtime/DataConfigService.cs)
- [`DataConfigService.GetTable`](https://github.com/Dreamy-Game-Foundation/com.dreamy.dataconfig/blob/df0a952f2ce95e3742b13d3607af2eb8dcb7df3c/Runtime/DataConfigService.cs)
- [`DataConfigService.TryGetTable`](https://github.com/Dreamy-Game-Foundation/com.dreamy.dataconfig/blob/df0a952f2ce95e3742b13d3607af2eb8dcb7df3c/Runtime/DataConfigService.cs)

**Asmdef:** `Dreamy.DataConfig.Editor`, `Dreamy.DataConfig.Runtime`.

**Dependency:** `com.unity.nuget.newtonsoft-json` ≥ 3.2.1, `com.cysharp.unitask` ≥ 2.5.10.

Cài dependency trước khi import sample. Khởi tạo tại composition root, truyền dependency xuống consumer; owner giải phóng subscription/tác vụ/handle khi kết thúc. Đọc README đầy đủ để chọn integration/sample đúng owner.

Thay đổi local chưa publish có thể khác commit liên kết; khi đó đọc source sandbox và catalog fingerprint.

[Package README](https://github.com/Dreamy-Game-Foundation/com.dreamy.dataconfig) · [Quy trình package-first](../agents/package-first.md)
