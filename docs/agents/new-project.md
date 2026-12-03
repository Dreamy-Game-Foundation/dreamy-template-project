# Dùng template ở máy hoặc game mới

## File cần mang theo

Giữ `Assets`, `Packages`, `ProjectSettings` và `.meta` cho Unity. Giữ thêm `AGENTS.md`, `CLAUDE.md`, `.agents`, `.claude`, `.codex`, `.mcp.json`, `docs` và `Tools` để dùng cùng hướng dẫn AI. Clone Git giữ các thư mục ẩn này; nếu copy bằng file manager, kiểm tra chúng không bị bỏ sót.

Không cần toolkit global, sibling sandbox hoặc `Library` của máy tác giả để kiểm tra hướng dẫn. File `.agents/toolkit-source.json` ghi provenance/selection; không chạy installer toàn bộ toolkit chỉ để dùng template. `Tools/update-package-catalog.py` là thao tác bảo trì cần source sandbox, không phải bước khởi động game mới.

## Kiểm trước khi mở client

Python 3.11+ là tùy chọn để chạy hai lệnh từ root:

```bash
python3 Tools/check-ai-docs.py
python3 Tools/sync-ai-skills.py --check
```

Có thể gọi script bằng đường dẫn tuyệt đối từ thư mục khác; nó tự xác định project root. Chúng không cần network/Unity/model, không tự sửa file ở chế độ check. Nếu copy Claude lệch, review nguồn rồi chạy sync không có `--check`; gặp skill lạ script giữ nguyên và báo.

Không có Python vẫn mở/chạy Unity được. Không cần sửa quyền hoặc cài package để chữa một lỗi docs; xem thông báo check chỉ ra đúng file thiếu/lệch.

Trước lần mở đầu, ProjectSettings không được mang marker `UNITY_MCP_READY`/`UNITY_MCP_DEPS_*` từ máy cũ khi không có DLL NuGet. Git baseline đã bỏ marker; plugin tự khôi phục dependency và sinh marker cục bộ khi sẵn sàng. Không commit lại marker, không copy cache hay NuGet từ checkout khác để làm bằng chứng clone sạch. Xem [first-open](../getting-started.md) khi dependency restore thất bại.

## Phiên Codex / Claude mới

- Mở client tại root game mới, đọc AGENTS; Claude nhập cùng luật qua CLAUDE. Chọn skill theo [task routing](task-routing.md), không dán toàn bộ README hoặc 31 guide vào prompt.
- Native project selection là 12 skill/4 agent; global/plugin của máy vẫn có thể được client giới thiệu thêm. Muốn kiểm riêng bộ project, dùng môi trường client riêng có chủ đích; không xóa hoặc disable toàn bộ global skills của các game khác.
- Cấu hình có thể cần trust/enable trong client. Kiểm parser/config không chứng minh phiên mới đã nạp đủ instruction/skill; kiểm danh sách của client sau khi mở, không tự gọi model nền để làm chứng nhận.
- Phiên đang chạy có thể giữ context cũ; mở phiên mới sau khi thay skill/config. Không gán số token tiết kiệm từ byte-size nếu chưa đo thực tế.

Ví dụ prompt đầu tiên: “Thêm popup nhiệm vụ theo base hiện tại; tìm package Dreamy trước, đọc đúng owner và chỉ thay phần project cần thiết”. Xem [ba luồng](task-examples.md); đây là chỉ dẫn sử dụng, không phải benchmark.

## MCP khi dùng nhiều game

Hai config `.codex/config.toml` và `.mcp.json` phải trỏ cùng endpoint của game đó; Unity plugin phải dùng đúng cổng. Khi game mới chạy song song template, chọn cổng local còn trống và sửa URL ở cả hai config, rồi đổi host trong cửa sổ AI Game Dev của project mới. Không đổi package để đổi cổng.

Trước mọi mutation, đọc identity/project path, Unity version, scene dirty/prefab stage và Console từ server. Nếu server trả về game khác, dừng thao tác Editor và chỉnh endpoint; không tiếp tục vì URL HTTP đã trả lời. Hướng dẫn và diagnostic path có dấu cách ở [AI setup](ai-setup.md).

## Phạm vi chưa được chứng minh bởi clone check

Clone/check pass xác nhận các file portable và liên kết/config nội bộ. UPM tải Git dependencies vẫn cần Git, mạng/quyền repo và đúng Unity; xem [GitHub private + preset](../packages/registry.md) để cấu hình auth và merge dependency. Không coi kiểm docs là compile pass trên máy mới. Package/Debugger đã được tiếp tục; registry Dreamy bỏ khỏi plan. Landscape, player build và test thiết bị nằm ngoài phạm vi hiện hành; host gateways và phiên native model cần bằng chứng riêng.
