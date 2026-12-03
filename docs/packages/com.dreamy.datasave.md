# Dreamy Datasave

Source version `1.0.1`; commit `8e8fcc82ff953c92986167c794e7c076b0d48236`. Trạng thái: observed-source; chưa phải chứng nhận tương thích runtime.

## Dùng nhanh

Bản đồ API đọc từ source; xem signature tại file được dẫn trước khi gọi. Các thao tác dưới đây không thay thế hướng dẫn tích hợp hoặc bằng chứng runtime.

- [`DatasaveService.Load`](https://github.com/Dreamy-Game-Foundation/com.dreamy.datasave/blob/8e8fcc82ff953c92986167c794e7c076b0d48236/Runtime/DatasaveService.cs)
- [`DatasaveService.Save`](https://github.com/Dreamy-Game-Foundation/com.dreamy.datasave/blob/8e8fcc82ff953c92986167c794e7c076b0d48236/Runtime/DatasaveService.cs)
- [`DatasaveService.SaveAll`](https://github.com/Dreamy-Game-Foundation/com.dreamy.datasave/blob/8e8fcc82ff953c92986167c794e7c076b0d48236/Runtime/DatasaveService.cs)
- [`DatasaveService.Exists`](https://github.com/Dreamy-Game-Foundation/com.dreamy.datasave/blob/8e8fcc82ff953c92986167c794e7c076b0d48236/Runtime/DatasaveService.cs)
- [`DatasaveService.Delete`](https://github.com/Dreamy-Game-Foundation/com.dreamy.datasave/blob/8e8fcc82ff953c92986167c794e7c076b0d48236/Runtime/DatasaveService.cs)

**Asmdef:** `Dreamy.Datasave.Editor`, `Dreamy.Datasave.Runtime`.

**Dependency:** `com.unity.nuget.newtonsoft-json` ≥ 3.2.1.

Cài dependency trước khi import sample. Khởi tạo tại composition root, truyền dependency xuống consumer; owner giải phóng subscription/tác vụ/handle khi kết thúc. Đọc README đầy đủ để chọn integration/sample đúng owner.

Thay đổi local chưa publish có thể khác commit liên kết; khi đó đọc source sandbox và catalog fingerprint.

[Package README](https://github.com/Dreamy-Game-Foundation/com.dreamy.datasave) · [Quy trình package-first](../agents/package-first.md)
