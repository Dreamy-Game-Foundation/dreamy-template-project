# Dreamy Daily Reward

Source version `0.3.0`; commit `db539e91ffa1705f6c6adb87414797885b3ceaef`. Trạng thái: observed-source; chưa phải chứng nhận tương thích runtime.

## Dùng nhanh

Bản đồ API đọc từ source; xem signature tại file được dẫn trước khi gọi. Các thao tác dưới đây không thay thế hướng dẫn tích hợp hoặc bằng chứng runtime.

- [`DailyRewardInstaller.RegisterConfig`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.daily-reward/blob/db539e91ffa1705f6c6adb87414797885b3ceaef/Runtime/Installation/DailyRewardInstaller.cs)
- [`DailyRewardInstaller.Install`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.daily-reward/blob/db539e91ffa1705f6c6adb87414797885b3ceaef/Runtime/Installation/DailyRewardInstaller.cs)
- [`DailyRewardModel.GetState`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.daily-reward/blob/db539e91ffa1705f6c6adb87414797885b3ceaef/Runtime/Domain/DailyRewardModel.cs)
- [`DailyRewardModel.Claim`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.daily-reward/blob/db539e91ffa1705f6c6adb87414797885b3ceaef/Runtime/Domain/DailyRewardModel.cs)

**Asmdef:** `Dreamy.DailyReward.RewardPresentation`, `Dreamy.DailyReward.Runtime`.

**Dependency:** `com.dreamy.core` ≥ 1.1.2, `com.dreamy.dataconfig` ≥ 0.2.0, `com.dreamy.datasave` ≥ 0.2.0, `com.dreamy.audio` ≥ 0.1.0, `com.dreamy.feature.economy` ≥ 0.7.0, `com.dreamy.feature` ≥ 0.2.0, `com.dreamy.ui` ≥ 0.2.0, `com.cysharp.unitask` ≥ 2.5.10, `com.dreamy.feedback` ≥ 0.4.0.

Cài dependency trước khi import sample. Khởi tạo tại composition root, truyền dependency xuống consumer; owner giải phóng subscription/tác vụ/handle khi kết thúc. Đọc README đầy đủ để chọn integration/sample đúng owner.

Thay đổi local chưa publish có thể khác commit liên kết; khi đó đọc source sandbox và catalog fingerprint.

[Package README](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.daily-reward) · [Quy trình package-first](../agents/package-first.md)
