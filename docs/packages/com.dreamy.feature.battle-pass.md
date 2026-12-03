# Dreamy Battle Pass

Source version `0.1.1`; commit `not an independent repository`. Trạng thái: observed-source; chưa phải chứng nhận tương thích runtime.

## Dùng nhanh

Bản đồ API đọc từ source; xem signature tại file được dẫn trước khi gọi. Các thao tác dưới đây không thay thế hướng dẫn tích hợp hoặc bằng chứng runtime.

- [`BattlePassInstaller.RegisterConfig`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.battle-pass/blob/main/Runtime/Installation/BattlePassInstaller.cs)
- [`BattlePassInstaller.Install`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.battle-pass/blob/main/Runtime/Installation/BattlePassInstaller.cs)
- [`BattlePassInstaller.HasAccess`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.battle-pass/blob/main/Runtime/Installation/BattlePassInstaller.cs)
- [`BattlePassModel.Refresh`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.battle-pass/blob/main/Runtime/Domain/BattlePassModel.cs)
- [`BattlePassModel.Enroll`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.battle-pass/blob/main/Runtime/Domain/BattlePassModel.cs)

**Asmdef:** `Dreamy.BattlePass.RewardPresentation`, `Dreamy.BattlePass.Runtime`.

**Dependency:** `com.dreamy.core` ≥ 1.1.2, `com.dreamy.feature` ≥ 0.2.0, `com.dreamy.dataconfig` ≥ 0.2.0, `com.dreamy.datasave` ≥ 0.2.0, `com.dreamy.feature.economy` ≥ 0.7.0, `com.unity.nuget.newtonsoft-json` ≥ 3.2.1, `com.cysharp.unitask` ≥ 2.5.10.

Cài dependency trước khi import sample. Khởi tạo tại composition root, truyền dependency xuống consumer; owner giải phóng subscription/tác vụ/handle khi kết thúc. Đọc README đầy đủ để chọn integration/sample đúng owner.

Thay đổi local chưa publish có thể khác commit liên kết; khi đó đọc source sandbox và catalog fingerprint.

[Package README](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.battle-pass) · [Quy trình package-first](../agents/package-first.md)
