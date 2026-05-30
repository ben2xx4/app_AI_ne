# Giới thiệu chức năng và cách làm giao diện hiện tại

## 1. Mục đích tài liệu

Tài liệu này giới thiệu giao diện web hiện tại của hệ thống Tin tức + AI hỏi đáp và giải thích cách giao diện được triển khai bằng Streamlit.

Nội dung tập trung vào:

- các chức năng người dùng có thể thao tác
- cấu trúc 4 workspace chính
- cách tạo nút bấm và chuyển trang
- cách lưu trạng thái UI bằng `st.session_state`
- cách làm card, tab, bảng dữ liệu, chat và popover
- bảng màu và style đang được áp dụng thực tế
- vị trí cần chỉnh sửa khi muốn mở rộng giao diện

## 2. Công nghệ và file chính

Giao diện dùng:

- `Streamlit`: render UI, button, form, tab, sidebar, dataframe và popover
- `FastAPI`: cung cấp API cho dashboard và chat
- `SQLAlchemy`: đọc dữ liệu cho Explorer
- HTML + CSS tùy chỉnh: tạo card, màu sắc, khoảng cách và responsive

Các file quan trọng:

| File | Vai trò |
|---|---|
| `app/ui/streamlit_app.py` | Entrypoint UI, dựng workspace và xử lý thao tác |
| `app/ui/styles.py` | CSS, icon, avatar chat nổi và responsive |
| `app/ui/navigation.py` | Khai báo danh sách workspace và helper điều hướng |
| `app/ui/flow.py` | Chuẩn hóa dữ liệu khi mở detail hoặc chuyển sang Explorer |
| `app/ui/data_browser.py` | Danh sách dataset, lọc, sort và preview dữ liệu |
| `app/ui/chat_state.py` | Lịch sử hội thoại và request gửi chat API |
| `app/ui/experience.py` | Quick start, gợi ý câu hỏi và cảnh báo dữ liệu mỏng |
| `app/ui/runtime.py` | Xác định trạng thái dữ liệu Demo, Live hoặc Mixed |

Chạy giao diện:

```bash
.venv/bin/streamlit run app/ui/streamlit_app.py --server.port 8501
```

## 3. Cấu trúc giao diện

Sidebar chia giao diện thành 4 workspace:

| Workspace | Key nội bộ | Chức năng |
|---|---|---|
| `Tổng quan` | `dashboard` | Xem preview, KPI và tín hiệu nổi bật |
| `Trợ lý AI` | `assistant` | Hỏi đáp bằng tiếng Việt trên dữ liệu đã ingest |
| `Explorer` | `explorer` | Lọc, xem chi tiết và tải CSV preview |
| `Hệ thống` | `system` | Theo dõi runtime, scheduler và sức khỏe nguồn |

Danh sách này được khai báo tập trung trong `app/ui/navigation.py`:

```python
NAVIGATION_ITEMS = (
    NavigationItem(key="dashboard", label="Tổng quan", ...),
    NavigationItem(key="assistant", label="Trợ lý AI", ...),
    NavigationItem(key="explorer", label="Explorer", ...),
    NavigationItem(key="system", label="Hệ thống", ...),
)
```

Muốn thêm workspace mới, cần thêm một `NavigationItem`, tạo hàm render và bổ sung nhánh render ở cuối `app/ui/streamlit_app.py`.

## 4. Chức năng theo workspace

### 4.1. Tổng quan

Đây là trang mặc định khi mở UI.

Thành phần chính:

- hero giới thiệu hệ thống
- badge trạng thái API, database và chế độ dữ liệu
- 3 card bắt đầu nhanh: `Xem tin mới`, `Hỏi AI`, `Mở Explorer`
- quy mô dữ liệu và biểu đồ nhanh
- tab `Tin tức & điều phối`
- tab `Giá & thời tiết`
- tab `Chính sách & giao thông`
- avatar chat nổi ở góc phải

Mỗi nhóm dữ liệu có hai nút:

- `Xem thêm trong ...`: chuyển sang Explorer
- `Chuẩn bị câu hỏi AI`: điền sẵn câu hỏi và chuyển sang Trợ lý AI

### 4.2. Trợ lý AI

Workspace này dùng chung lịch sử với avatar chat nổi.

Chức năng:

- nhập câu hỏi bằng tiếng Việt
- gọi `POST /chat/query`
- hiển thị intent, tool, nguồn và thời gian cập nhật
- xem tối đa 3 item liên quan trong mỗi câu trả lời
- bấm `Thao tác ▼` để xem chi tiết, tóm tắt lại hoặc mở nguồn
- bấm gợi ý câu hỏi theo nhóm
- bấm câu hỏi gần đây
- bấm follow-up suggestion
- xóa hội thoại
- chuyển sang Explorer từ kết quả chat gần nhất
- lưu sở thích và cào feed cá nhân

Các nhóm gợi ý hiện có:

- tin tức
- giá cả
- thời tiết và giao thông
- chính sách

### 4.3. Explorer

Explorer hỗ trợ xem dữ liệu mà không cần viết SQL.

Hai tab:

- `Dữ liệu nghiệp vụ`
- `Bảng kỹ thuật`

Dataset nghiệp vụ:

- tin tức
- giá cả
- thời tiết
- chính sách
- giao thông

Dataset kỹ thuật:

- nguồn dữ liệu
- lịch sử crawl
- raw documents
- retrieval index

Bộ lọc:

- từ khóa
- số dòng hiển thị: từ `10` đến `200`
- sắp xếp mới nhất hoặc cũ nhất
- từ ngày và đến ngày theo định dạng `YYYY-MM-DD`
- pipeline
- nguồn
- địa điểm
- mặt hàng

Ngoài bảng preview, người dùng có thể chọn một bản ghi để:

- xem detail nội bộ
- tóm tắt bằng AI
- mở nguồn nếu bản ghi có URL
- tải CSV preview

### 4.4. Hệ thống

Workspace này dành cho theo dõi vận hành.

Chức năng:

- xem trạng thái API
- xem database runtime
- xem chat runtime
- xem retrieval đang bật hay tắt
- xem nguồn khỏe, đến lịch, đang lỗi hoặc thiếu snapshot
- xem tổng số bản ghi theo pipeline
- xem runbook nhanh để refresh dữ liệu, chạy scheduler và cleanup

## 5. Cách làm nút bấm chuyển trang

Streamlit không dùng router như React. Giao diện hiện tại dùng `st.session_state` để lưu workspace đang chọn.

Hai state quan trọng:

```python
st.session_state["nav_section"] = "dashboard"
st.session_state["nav_request"] = None
```

### 5.1. Nút chuyển trang trực tiếp trong sidebar

Trong `render_sidebar_navigation()`, mỗi workspace là một `st.button()`:

```python
if st.button(
    item.label,
    key=f"nav_button_{item.key}",
    width="stretch",
    type="primary" if is_active else "secondary",
    icon=item.material_icon,
):
    st.session_state["nav_section"] = item.key
    st.session_state["nav_section_widget"] = item.label
    st.rerun()
```

Nguyên tắc:

- `key` phải duy nhất
- workspace đang mở dùng `type="primary"`
- khi bấm nút, cập nhật state
- gọi `st.rerun()` để render lại giao diện ngay

### 5.2. Chuyển trang từ một hành động khác

Các nút như `Mở Explorer` hoặc `Hỏi AI` không đổi trang ngay trong cùng hàm. Chúng gọi:

```python
def queue_navigation(section_key: str) -> None:
    st.session_state["nav_request"] = section_key
```

Ở đầu lượt render tiếp theo:

```python
def apply_pending_navigation_request() -> None:
    requested_section = st.session_state.pop("nav_request", None)
    if requested_section:
        st.session_state.update(build_navigation_state(requested_section))
```

Cách này phù hợp khi cần vừa chuyển trang vừa điền sẵn dữ liệu cho trang đích.

### 5.3. Chuyển sang Explorer và điền sẵn bộ lọc

```python
def switch_to_data_browser(dataset_title: str, *, keyword: str = "") -> None:
    apply_browser_prefill(build_browser_prefill(dataset_title, keyword=keyword))
```

Ví dụ:

```python
if st.button("Xem thêm trong Tin tức", key="news_browser_action"):
    switch_to_data_browser("Tin tức")
    st.rerun()
```

Khi mở Explorer từ một item, hệ thống còn điền sẵn dataset, keyword và structured filter phù hợp.

### 5.4. Chuyển sang AI và điền sẵn câu hỏi

```python
def prepare_chat_draft(question: str) -> None:
    queue_navigation("assistant")
    st.session_state["floating_chat_input"] = question
    st.session_state["assistant_chat_input"] = question
```

Ví dụ:

```python
if st.button("Chuẩn bị câu hỏi AI", key="price_chat_action"):
    prepare_chat_draft("Giá vàng SJC hôm nay bao nhiêu?")
    st.rerun()
```

## 6. Cách làm nút thao tác cho card

Card tin tức, giá, chính sách, giao thông và kết quả chat dùng chung hàm:

```python
render_item_actions(item, ...)
```

Các action được hỗ trợ:

| Action | Chức năng |
|---|---|
| `detail` | Mở detail panel nội bộ |
| `ai` | Chuyển sang AI để tóm tắt hoặc hỏi về item |
| `explorer` | Chuyển sang Explorer và điền sẵn filter |
| `source` | Mở URL nguồn bên ngoài |

Có hai kiểu hiển thị:

- `action_style="inline"`: các nút hiện ngang trực tiếp
- `action_style="menu"`: chỉ hiện `Thao tác ▼`, bấm vào mới mở các nút con

Kiểu menu giúp card gọn hơn khi màn hình có nhiều item.

## 7. Cách làm detail panel

Detail panel dùng hai state:

```python
st.session_state["active_detail_item"]
st.session_state["active_detail_origin"]
```

Khi bấm `Xem chi tiết`:

```python
def show_detail_item(item: dict, *, origin: str) -> None:
    st.session_state["active_detail_item"] = item
    st.session_state["active_detail_origin"] = origin
```

Panel hiển thị:

- loại item
- nguồn mở panel
- tiêu đề
- mô tả
- metadata
- tóm tắt bằng AI
- hỏi AI về mục này
- mở trong Explorer
- mở nguồn
- đóng chi tiết

Detail panel được gọi ở đầu workspace Tổng quan, Trợ lý AI và Explorer để người dùng không mất ngữ cảnh khi di chuyển.

## 8. Cách làm giao diện bằng HTML và CSS

Streamlit cung cấp widget chức năng. Các card và layout trang được dựng thêm bằng HTML:

```python
render_html_block(
    """
    <section class="section-shell">
        <div class="section-kicker">Tra cứu sâu hơn</div>
        <h3 class="section-title">Explorer cho phép lọc dữ liệu mà không cần viết SQL</h3>
    </section>
    """
)
```

Helper `render_html_block()` ưu tiên `st.html()` nếu phiên bản Streamlit hỗ trợ, nếu không sẽ fallback về:

```python
st.markdown(html, unsafe_allow_html=True)
```

### 8.1. Màu sắc đang áp dụng thực tế

Trong `app/ui/styles.py` có style cũ ở phần đầu. Tuy nhiên, lớp CSS `HotNews AI redesign` cuối file ghi đè lại. Giao diện thực tế hiện dùng bảng màu sáng, trung tính với accent xanh:

| Biến CSS | Màu | Vai trò |
|---|---|---|
| `--bg` | `#f7f8fa` | nền tổng quát |
| `--ink` | `#172033` | chữ chính |
| `--muted` | `#667085` | chữ phụ |
| `--paper` | `#ffffff` | nền card |
| `--line` | `#e5e7eb` | viền |
| `--accent` | `#0f766e` | màu nhấn teal |
| `--accent-soft` | `#f0fdfa` | nền teal nhạt |
| `--support` | `#0f766e` | teal chính cho nút và trạng thái |
| `--support-soft` | `#f0fdfa` | nền teal nhạt |
| `--deep` | `#134e4a` | màu đậm bổ trợ |

Màu trạng thái:

| Trạng thái | Màu nền |
|---|---|
| tốt | `#f0fdf4` |
| cảnh báo | `#fffbeb` |
| lỗi | `#fef2f2` |

### 8.2. Style nút bấm

Nút thông thường:

- nền trắng
- viền `#e5e7eb`
- bo góc `10px`
- hover chuyển nền `#f1f4ff`
- hover dùng chữ teal `#0f766e`

Nút sidebar đang active:

- nền teal nhạt `#f0fdfa`
- chữ teal `#0f766e`
- chữ trắng
- shadow xanh tím nhẹ

### 8.3. Style card

Card hiện tại dùng:

- nền trắng
- viền xám xanh nhạt
- bo góc từ `14px` đến `20px`
- shadow nhẹ
- khoảng cách giữa các khối bằng `st.columns(..., gap="large")`

Các class thường gặp:

| Class | Dùng cho |
|---|---|
| `.hero-shell` | khối giới thiệu lớn |
| `.page-shell` | header của workspace |
| `.section-shell` | khối nội dung chung |
| `.quick-action-card` | card bắt đầu nhanh |
| `.feature-card` | card dữ liệu |
| `.spotlight-card` | tin nổi bật |
| `.mini-card` | preview ngắn |
| `.detail-shell` | detail panel |
| `.system-card` | trạng thái hệ thống |

### 8.4. Tab và bảng

Tab dùng `st.tabs()` và CSS selector:

```css
[data-testid="stTabs"] button[aria-selected="true"] {
    background: var(--support-soft);
    color: var(--support);
}
```

Bảng dùng:

```python
st.dataframe(dataframe, width="stretch", height=420)
```

Nút tải CSV:

```python
st.download_button(
    label="Tải CSV preview",
    data=dataframe.to_csv(index=False).encode("utf-8"),
    file_name=f"{selected_dataset.key}_preview.csv",
    mime="text/csv",
)
```

## 9. Cách làm chat nổi

Avatar chat nổi dùng `st.popover()`:

```python
with st.popover("Mở trợ lý AI", help="Mở trợ lý AI"):
    ...
```

CSS cố định popover ở góc phải phía dưới, dùng avatar SVG inline và animation nhẹ.

Popover chat nhanh và workspace `Trợ lý AI` dùng chung:

```python
st.session_state["chat_messages"]
```

Vì vậy người dùng có thể:

1. hỏi nhanh từ dashboard
2. chuyển sang workspace AI
3. tiếp tục hội thoại mà không mất lịch sử

## 10. Responsive

CSS có breakpoint:

- dưới `900px`: card grid giảm số cột
- dưới `760px`: system grid và health grid về một cột, chat popover đổi vị trí bubble

Ví dụ:

```css
@media (max-width: 900px) {
    .hero-grid {
        grid-template-columns: 1fr;
    }
}
```

## 11. Luồng render tổng quát

Cuối `app/ui/streamlit_app.py`, giao diện chạy theo thứ tự:

1. gọi `st.set_page_config()`
2. gọi `render_styles()`
3. khởi tạo state bằng `ensure_ui_state()`
4. áp dụng yêu cầu chuyển trang đang chờ
5. lấy health và dữ liệu cần thiết
6. render sidebar
7. render workspace theo `active_section`
8. render avatar chat nổi

Pseudo-code:

```python
render_styles()
ensure_ui_state()
apply_pending_navigation_request()

active_section = render_sidebar_navigation(...)

if active_section == "dashboard":
    render_dashboard_workspace(...)
elif active_section == "assistant":
    render_ai_workspace(...)
elif active_section == "explorer":
    render_explorer_workspace(...)
else:
    render_system_workspace(...)

render_chat_assistant()
```

## 12. Cách mở rộng giao diện

### Thêm một nút chuyển sang Explorer

```python
if st.button("Xem dữ liệu giao thông", key="open_traffic"):
    switch_to_data_browser("Giao thông")
    st.rerun()
```

### Thêm một nút chuẩn bị câu hỏi AI

```python
if st.button("Hỏi tình hình giao thông", key="ask_traffic"):
    prepare_chat_draft("Có tuyến đường nào đang bị cấm không?")
    st.rerun()
```

### Thêm một workspace mới

1. thêm item trong `app/ui/navigation.py`
2. viết hàm `render_<ten>_workspace()`
3. thêm nhánh render cuối `app/ui/streamlit_app.py`
4. nếu cần style mới, bổ sung class trong `app/ui/styles.py`

### Thêm một dataset Explorer

1. thêm `DatasetDefinition` trong `app/ui/data_browser.py`
2. thêm logic fetch row trong `_fetch_dataset_rows()`
3. thêm field sort trong `DATASET_SORT_FIELDS`
4. thêm filter trong `DATASET_FILTER_FIELDS` nếu cần

## 13. Lưu ý kỹ thuật

- Luôn đặt `key` duy nhất cho từng widget Streamlit.
- Sau khi cập nhật state để đổi trang hoặc mở menu, gọi `st.rerun()`.
- Dùng `escape()` khi đưa dữ liệu từ API vào HTML.
- Không đưa logic query database trực tiếp vào hàm render nếu đã có helper trong `data_browser.py`.
- Khi thêm màu hoặc class mới, nên chỉnh ở lớp CSS cuối `styles.py` vì đây là lớp override đang quyết định giao diện thực tế.
- Streamlit không phải SPA framework; điều hướng hiện tại là render lại dựa trên state, không phải thay URL route.

## 14. Tóm tắt

Giao diện hiện tại được tổ chức theo hướng dễ demo nhưng vẫn đủ chức năng vận hành:

- `Tổng quan` để xem nhanh
- `Trợ lý AI` để hỏi đáp
- `Explorer` để tra cứu sâu
- `Hệ thống` để theo dõi runtime

Cách triển khai cốt lõi là kết hợp widget Streamlit, `st.session_state`, `st.rerun()`, HTML card và CSS override tập trung trong `app/ui/styles.py`.

## 15. Đăng ký và đăng nhập

Sidebar có khu `Tài khoản` dạng expander. Người dùng có thể đăng ký, đăng nhập và đăng xuất.
Nếu chưa đăng nhập, hệ thống vẫn hoạt động ở chế độ khách để giữ luồng demo.

Khi đăng nhập thành công:

- thông tin tài khoản được giữ trong `st.session_state["auth_user"]`
- feed sở thích dùng `user_id` của tài khoản
- mật khẩu chỉ gửi tới API đăng ký hoặc đăng nhập
- database chỉ lưu password hash PBKDF2-HMAC-SHA256

File liên quan:

- `app/api/routes/auth.py`
- `app/services/auth_service.py`
- `app/core/passwords.py`
- `app/models/entities.py`
- `alembic/versions/0003_users.py`
