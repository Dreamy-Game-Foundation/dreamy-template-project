# Dreamy Connectivity

Source version `0.1.1`; commit `522f4a4d7e47911e2683f32ecd34af11b5a1c1e4`. Trạng thái: observed-source; chưa phải chứng nhận tương thích runtime.

## Dùng nhanh

Bản đồ API đọc từ source; xem signature tại file được dẫn trước khi gọi. Các thao tác dưới đây không thay thế hướng dẫn tích hợp hoặc bằng chứng runtime.

- [`ConnectivityService.CheckAsync`](https://github.com/Dreamy-Game-Foundation/com.dreamy.connectivity/blob/522f4a4d7e47911e2683f32ecd34af11b5a1c1e4/Runtime/Domain/ConnectivityService.cs)
- [`ConnectivityService.Invalidate`](https://github.com/Dreamy-Game-Foundation/com.dreamy.connectivity/blob/522f4a4d7e47911e2683f32ecd34af11b5a1c1e4/Runtime/Domain/ConnectivityService.cs)

**Asmdef:** `Dreamy.Connectivity.Unity`, `Dreamy.Connectivity.Runtime`.

**Dependency:** `com.cysharp.unitask` ≥ 2.5.10, `com.unity.modules.unitywebrequest` ≥ 1.0.0, `com.unity.modules.androidjni` ≥ 1.0.0.

Cài dependency trước khi import sample. Khởi tạo tại composition root, truyền dependency xuống consumer; owner giải phóng subscription/tác vụ/handle khi kết thúc. Đọc README đầy đủ để chọn integration/sample đúng owner.

Thay đổi local chưa publish có thể khác commit liên kết; khi đó đọc source sandbox và catalog fingerprint.

[Package README](https://github.com/Dreamy-Game-Foundation/com.dreamy.connectivity) · [Quy trình package-first](../agents/package-first.md)
