# Dreamy Lucky Wheel

Source version `0.1.1`; commit `4819bd91663fa4eedb572ec1152fdcb663255b5b`. Trạng thái: observed-source; chưa phải chứng nhận tương thích runtime.

## Dùng nhanh

Bản đồ API đọc từ source; xem signature tại file được dẫn trước khi gọi. Các thao tác dưới đây không thay thế hướng dẫn tích hợp hoặc bằng chứng runtime.

- [`LuckyWheelInstaller.RegisterConfig`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.lucky-wheel/blob/4819bd91663fa4eedb572ec1152fdcb663255b5b/Runtime/Installation/LuckyWheelInstaller.cs)
- [`LuckyWheelInstaller.Install`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.lucky-wheel/blob/4819bd91663fa4eedb572ec1152fdcb663255b5b/Runtime/Installation/LuckyWheelInstaller.cs)
- [`LuckyWheelModel.GetState`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.lucky-wheel/blob/4819bd91663fa4eedb572ec1152fdcb663255b5b/Runtime/Domain/LuckyWheelModel.cs)
- [`LuckyWheelModel.TrySpin`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.lucky-wheel/blob/4819bd91663fa4eedb572ec1152fdcb663255b5b/Runtime/Domain/LuckyWheelModel.cs)
- [`LuckyWheelModel.RetryPendingGrant`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.lucky-wheel/blob/4819bd91663fa4eedb572ec1152fdcb663255b5b/Runtime/Domain/LuckyWheelModel.cs)

**Asmdef:** `Dreamy.LuckyWheel.Runtime`.

**Dependency:** `com.dreamy.core` ≥ 1.1.2, `com.dreamy.dataconfig` ≥ 0.2.0, `com.dreamy.datasave` ≥ 0.2.0, `com.dreamy.feature.economy` ≥ 0.1.0, `com.dreamy.feature` ≥ 0.1.0, `com.dreamy.ui` ≥ 0.2.0, `com.unity.nuget.newtonsoft-json` ≥ 3.2.1, `com.unity.ugui` ≥ 2.0.0, `com.cysharp.unitask` ≥ 2.5.10.

Cài dependency trước khi import sample. Khởi tạo tại composition root, truyền dependency xuống consumer; owner giải phóng subscription/tác vụ/handle khi kết thúc. Đọc README đầy đủ để chọn integration/sample đúng owner.

Thay đổi local chưa publish có thể khác commit liên kết; khi đó đọc source sandbox và catalog fingerprint.

[Package README](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.lucky-wheel) · [Quy trình package-first](../agents/package-first.md)
