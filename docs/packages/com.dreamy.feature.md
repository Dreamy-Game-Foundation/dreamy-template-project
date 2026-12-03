# Dreamy Feature

Source version `0.2.0`; commit `fec5ceeb850964c4a76d5b763cef3c1db406fec1`. Trạng thái: observed-source; chưa phải chứng nhận tương thích runtime.

## Dùng nhanh

Bản đồ API đọc từ source; xem signature tại file được dẫn trước khi gọi. Các thao tác dưới đây không thay thế hướng dẫn tích hợp hoặc bằng chứng runtime.

- [`FeaturePresenter.Show`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature/blob/fec5ceeb850964c4a76d5b763cef3c1db406fec1/Runtime/FeaturePresenter.cs)
- [`FeaturePresenter.Refresh`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature/blob/fec5ceeb850964c4a76d5b763cef3c1db406fec1/Runtime/FeaturePresenter.cs)

**Asmdef:** `Dreamy.Feature.Runtime`.

**Dependency:** .

Cài dependency trước khi import sample. Khởi tạo tại composition root, truyền dependency xuống consumer; owner giải phóng subscription/tác vụ/handle khi kết thúc. Đọc README đầy đủ để chọn integration/sample đúng owner.

Thay đổi local chưa publish có thể khác commit liên kết; khi đó đọc source sandbox và catalog fingerprint.

[Package README](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature) · [Quy trình package-first](../agents/package-first.md)
