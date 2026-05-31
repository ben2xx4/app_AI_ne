# Giải thích toàn bộ project và cơ chế chat bám dữ liệu

## 1. Project này làm gì?

Project xây dựng một nền tảng dữ liệu thông tin hằng ngày tại Việt Nam.

Hệ thống có 5 nhóm dữ liệu:

1. Tin tức.
2. Giá vàng, xăng dầu và tỷ giá.
3. Thời tiết.
4. Chính sách, văn bản công báo.
5. Giao thông.

Luồng tổng quát:

```text
Nguồn internet hoặc fixture demo
-> Fetch có timeout và retry
-> Lưu raw payload
-> Parse và chuẩn hóa
-> Dedup, lọc retention
-> Lưu database
-> Service layer truy vấn dữ liệu
-> FastAPI cung cấp API
-> Chat gọi service hoặc tool nội bộ
-> Streamlit hiển thị dashboard, Explorer và Trợ lý AI
```

Chat không được thiết kế để tự duyệt web. Chat chỉ đọc dữ liệu đã đi qua pipeline và
được lưu trong database, ngoại trừ giá cổ phiếu SSI là lookup API riêng khi đã cấu hình
credential.

## 2. Cấu trúc thư mục gốc

| Thư mục hoặc file | Mục đích |
| --- | --- |
| `app/` | Mã nguồn chạy thật của backend, pipeline, agent và UI. |
| `config/` | Cấu hình nguồn crawl và retention. |
| `data/fixtures/` | Dữ liệu mẫu để demo và test không phụ thuộc internet. |
| `data/raw/` | Payload gốc đã fetch, phục vụ debug và đối chiếu. Thư mục phát sinh khi chạy. |
| `data/processed/` | Trạng thái scheduler và dữ liệu xử lý phát sinh. |
| `alembic/` | Migration database. |
| `scripts/` | Lệnh vận hành: seed, crawl, scheduler, cleanup, build retrieval index. |
| `tests/` | Unit test và integration test. |
| `docker/` | Dockerfile cho API và UI. |
| `docs/` | Tài liệu sử dụng, kiến trúc, API, pipeline, AI agent và UI. |
| `00_tong_quan/` | Phạm vi, yêu cầu và brief ban đầu. |
| `01_kien_truc/` | Thiết kế kiến trúc tổng thể và sơ đồ Mermaid. |
| `02_pipeline/` | Tài liệu thiết kế chung và từng pipeline. |
| `03_du_lieu_va_db/` | Schema SQL, chiến lược lưu trữ và dedup. |
| `04_backend_api/` | Thiết kế API và service layer. |
| `05_ai_agent/` | Thiết kế agent, tool-calling và retrieval/RAG. |
| `06_deployment/` | Runbook và stack deployment tham khảo. |
| `07_tien_do_va_task/` | Tiến độ, backlog và changelog UI. |
| `08_prompts/` | Prompt hướng dẫn triển khai theo từng giai đoạn. Không phải prompt runtime chính. |
| `09_mau_file/` | File mẫu: config nguồn, response JSON, cây thư mục, pseudocode chat. |
| `10_kiem_thu/` | Acceptance criteria, kế hoạch E2E và rủi ro. |
| `README.md` | Tổng quan project và hướng dẫn chạy. |
| `START_HERE.txt` | Thứ tự đọc tài liệu khi bắt đầu. |
| `HUONG_DAN_CHAY_NHANH.md` | Các bước chạy local nhanh. |
| `docker-compose.yml` | Stack PostgreSQL, API, UI, scheduler, seed và refresh live. |
| `pyproject.toml` | Dependency Python, cấu hình pytest và ruff. |
| `.env.example` | Biến môi trường mẫu cho local. |
| `.env.production.example` | Biến môi trường mẫu cho Docker hoặc production. |

Các thư mục như `.venv/`, `.git/`, `.pytest_cache/`, `.ruff_cache/`, `__pycache__/`
và `*.egg-info/` là dữ liệu môi trường hoặc cache, không phải logic nghiệp vụ.

## 3. Chi tiết thư mục `app/`

### 3.1. Entry point và cấu hình

| File | Chức năng |
| --- | --- |
| `app/main.py` | Tạo FastAPI app, chuẩn bị thư mục lưu trữ, tạo schema SQLite fallback và gắn router. |
| `app/core/settings.py` | Đọc `.env`, cấu hình database, đường dẫn storage, provider chat, retrieval, SSI và auth token. |
| `app/core/logging.py` | Chuẩn hóa logging. |
| `app/core/exceptions.py` | Các exception dùng chung. |

### 3.2. Xác thực người dùng

| File | Chức năng |
| --- | --- |
| `app/core/passwords.py` | Hash và verify mật khẩu bằng PBKDF2 SHA-256. |
| `app/core/auth_tokens.py` | Tạo và kiểm tra Bearer token ký HMAC SHA-256, có TTL. |
| `app/services/auth_service.py` | Đăng ký, đăng nhập, cấp token và kiểm tra token. |
| `app/repositories/user_repository.py` | Đọc và tạo user trong database. |
| `app/api/routes/auth.py` | API `POST /auth/register` và `POST /auth/login`. |
| `app/api/routes/chat.py` | Chặn `POST /chat/query` nếu không có Bearer token hợp lệ. |

Luồng auth:

```text
Đăng ký hoặc đăng nhập
-> backend trả auth_token
-> UI lưu token trong Streamlit session
-> UI gửi Authorization: Bearer <token> khi gọi /chat/query
-> backend verify chữ ký, TTL và trạng thái user
-> hợp lệ mới cho phép hỏi chat
```

### 3.3. Database

| File | Chức năng |
| --- | --- |
| `app/db/base.py` | Base class SQLAlchemy. |
| `app/db/session.py` | Tạo engine, session, PostgreSQL probe và SQLite fallback. |
| `app/models/entities.py` | Khai báo toàn bộ bảng ORM. |

Các bảng chính:

| Bảng | Dữ liệu |
| --- | --- |
| `sources` | Danh sách nguồn crawl và metadata. |
| `crawl_jobs` | Nhật ký mỗi lần chạy pipeline. |
| `raw_documents` | Metadata payload gốc đã fetch. |
| `articles` | Tin tức chuẩn hóa. |
| `article_clusters` | Cụm tin gần trùng nhau. |
| `price_snapshots` | Snapshot giá theo thời điểm. |
| `weather_snapshots` | Snapshot thời tiết. |
| `policy_documents` | Văn bản chính sách. |
| `traffic_events` | Sự kiện giao thông. |
| `document_embeddings` | Chunk và sparse vector retrieval experimental. |
| `users` | Tài khoản đăng nhập. |
| `user_preferences` | Chủ đề người dùng quan tâm. |

### 3.4. Pipeline ingestion

| Thư mục | Chức năng |
| --- | --- |
| `app/pipelines/common/` | Khung chạy chung, fetch, retry, raw storage, normalize và records. |
| `app/pipelines/news/` | Parse RSS, enrich detail Tuổi Trẻ, dedup và lưu article. |
| `app/pipelines/price/` | Parse vàng, xăng dầu, tỷ giá và lưu snapshot. |
| `app/pipelines/weather/` | Parse Open-Meteo và fixture thời tiết. |
| `app/pipelines/policy/` | Parse listing/detail Công báo và lưu văn bản. |
| `app/pipelines/traffic/` | Parse VOV Giao thông, VnExpress Giao thông và lọc bài đúng chủ đề. |

Các file quan trọng trong `app/pipelines/common/`:

| File | Chức năng |
| --- | --- |
| `base.py` | Quy trình chuẩn: sync source, tạo crawl job, fetch, lưu raw, parse, store và ghi trạng thái. |
| `fetcher.py` | HTTP fetch có timeout, retry, header trình duyệt và fallback fixture. |
| `source_loader.py` | Đọc `config/sources.yml`. |
| `raw_storage.py` | Lưu payload gốc xuống `data/raw/`. |
| `processing.py` | Normalize, hash, parse datetime, retention, similarity, cluster key và chunking. |
| `records.py` | Dataclass trung gian giữa parser và database. |

### 3.5. Repository layer

`app/repositories/` chỉ phụ trách truy cập database:

| File | Dữ liệu phụ trách |
| --- | --- |
| `news_repository.py` | Article, cluster, search news. |
| `price_repository.py` | Snapshot giá mới nhất và lịch sử so sánh. |
| `weather_repository.py` | Snapshot thời tiết. |
| `policy_repository.py` | Văn bản chính sách và xếp hạng kết quả. |
| `traffic_repository.py` | Sự kiện giao thông, retention và ưu tiên live. |
| `source_repository.py` | Đồng bộ source từ YAML vào database. |
| `job_repository.py` | Crawl job. |
| `raw_repository.py` | Raw document. |
| `embedding_repository.py` | Chunk retrieval. |
| `user_repository.py` | Tài khoản. |
| `user_preference_repository.py` | Sở thích người dùng. |

### 3.6. Service layer

`app/services/` chứa nghiệp vụ, nằm giữa API/agent và repository:

| File | Chức năng |
| --- | --- |
| `news_service.py` | Tin hot, tìm tin, tóm tắt topic và so sánh nguồn. |
| `price_service.py` | Giá mới nhất, so sánh lần trước, ưu tiên live hơn demo. |
| `weather_service.py` | Thời tiết theo địa điểm, batch và cảnh báo. |
| `policy_service.py` | Search policy, ưu tiên live và semantic fallback. |
| `traffic_service.py` | Cập nhật giao thông theo địa điểm và focus. |
| `chat_service.py` | Chọn provider chat: `internal`, `openai` hoặc `gemini`. |
| `chat_presenter.py` | Chuẩn hóa response chat và item click được. |
| `topic_ingestion_service.py` | Khi hỏi một topic hỗ trợ, kiểm tra độ mới và crawl lại tối đa 2 nguồn phù hợp nếu cần. |
| `retrieval_index_service.py` | Build sparse vector local-first cho article và policy. |
| `retrieval_service.py` | Tìm chunk gần query bằng cosine score. |
| `scheduler_service.py` | Chạy nguồn đến hạn và ghi trạng thái scheduler. |
| `cleanup_service.py` | Xóa dữ liệu cũ theo retention. |
| `retention_config.py` | Đọc `config/retention.yml`. |
| `personalization_service.py` | Lưu topic quan tâm, tạo feed riêng và crawl theo sở thích. |
| `stock_quote_service.py` | Lookup giá cổ phiếu qua SSI FastConnect khi có credential. |

### 3.7. API layer

| File | Endpoint |
| --- | --- |
| `app/api/router.py` | Gắn toàn bộ router. |
| `routes/health.py` | `GET /health`. |
| `routes/auth.py` | Đăng ký và đăng nhập. |
| `routes/news.py` | Tin hot và tìm kiếm tin. |
| `routes/prices.py` | Giá mới nhất và so sánh giá. |
| `routes/weather.py` | Thời tiết đơn lẻ và batch. |
| `routes/policies.py` | Tìm chính sách. |
| `routes/traffic.py` | Giao thông mới nhất. |
| `routes/personalization.py` | Sở thích và feed cá nhân. |
| `routes/chat.py` | Chat có yêu cầu đăng nhập. |

### 3.8. AI agent

| File | Chức năng |
| --- | --- |
| `app/agent/intents.py` | Rule-based router nhận diện câu hỏi tiếng Việt. |
| `app/agent/fallback_agent.py` | Agent nội bộ deterministic, gọi service và format câu trả lời. |
| `app/agent/tool_registry.py` | Whitelist tool cho OpenAI function calling. |
| `app/agent/openai_agent.py` | OpenAI Responses API, tool-calling và fallback nội bộ khi lỗi. |
| `app/agent/gemini_agent.py` | Gemini grounded-only: chỉ chấp nhận output trùng hoàn toàn câu trả lời nội bộ. |
| `app/agent/system_prompt.py` | Prompt runtime yêu cầu chỉ trả lời theo dữ liệu tool nội bộ. |

Các intent chính:

```text
hot_news
price_lookup
price_compare
stock_price_lookup
weather_lookup
policy_lookup
traffic_lookup
topic_summary
source_compare
preference_update
personalized_feed
smalltalk
unknown
```

### 3.9. UI Streamlit

| File | Chức năng |
| --- | --- |
| `app/ui/streamlit_app.py` | UI chính: dashboard, Trợ lý AI, Explorer, Hệ thống và form auth trong workspace AI. |
| `app/ui/styles.py` | CSS giao diện. |
| `app/ui/navigation.py` | 4 workspace sidebar. |
| `app/ui/data_browser.py` | Explorer đọc preview dataset local. |
| `app/ui/flow.py` | Điều hướng, detail state và auth guard trước khi hỏi chat. |
| `app/ui/http_errors.py` | Hiển thị lỗi backend thân thiện cho form auth. |
| `app/ui/chat_state.py` | Message history và payload chat. |
| `app/ui/experience.py` | Gợi ý câu hỏi, CTA và follow-up. |
| `app/ui/presentation.py` | Format label nguồn và dữ liệu biểu đồ. |
| `app/ui/runtime.py` | Tổng hợp trạng thái live/demo cho sidebar. |
| `app/ui/source_health.py` | Hiển thị health scheduler. |

UI hiện không còn form auth ở sidebar và không còn avatar chat nổi. Khi khách bấm hỏi AI,
UI chuyển sang workspace `Trợ lý AI`, yêu cầu đăng nhập hoặc đăng ký rồi mới gửi request.

## 4. Dữ liệu được crawl từ đâu?

Nguồn thật được khai báo tập trung trong `config/sources.yml`.

### 4.1. Tin tức

| Nhà cung cấp | Loại | Nguồn |
| --- | --- | --- |
| VnExpress | RSS | Tin mới, thời sự, kinh doanh, thế giới, giáo dục, thể thao, sức khỏe, đời sống, giải trí, du lịch, công nghệ và xe. |
| Dân Trí | RSS | Trang chủ, thế giới, kinh doanh, bất động sản, việc làm, pháp luật, du lịch, ô tô, giáo dục và thể thao. |
| Thanh Niên | RSS | Trang chủ, thời sự, thế giới, giáo dục và kinh tế. |
| Tuổi Trẻ | RSS + HTML detail | Feed tin mới và enrich nội dung chi tiết. |

### 4.2. Giá cả

| Dữ liệu | Nguồn live |
| --- | --- |
| Giá vàng | `https://www.vang.today/api/prices`. |
| Giá vàng SJC chính thức | Có config nhưng đang `active: false` do endpoint gặp Cloudflare challenge. |
| Giá xăng dầu | Petrolimex CMS API. |
| Tỷ giá NHNN | Trang HTML tỷ giá của Ngân hàng Nhà nước. |
| Tỷ giá ngân hàng | XML tỷ giá Vietcombank. |

### 4.3. Thời tiết

Open-Meteo API cho:

```text
Hà Nội
TP.HCM
Đà Nẵng
Hải Phòng
Cần Thơ
Nha Trang
```

### 4.4. Chính sách

HTML listing và detail từ `https://congbao.chinhphu.vn`:

```text
Chính phủ
Thủ tướng Chính phủ
Quốc hội
```

### 4.5. Giao thông

```text
https://vovgiaothong.vn/giao-thong
https://vnexpress.net/thoi-su/giao-thong
```

### 4.6. Fixture demo

Khi chạy `--demo-only`, hoặc khi live fetch lỗi và `USE_DEMO_ON_FAILURE=true`, hệ thống có
thể đọc dữ liệu mẫu từ:

```text
data/fixtures/news/
data/fixtures/price/
data/fixtures/weather/
data/fixtures/policy/
data/fixtures/traffic/
```

## 5. Cách pipeline crawl và lưu dữ liệu

Mỗi pipeline dùng `BasePipeline.run()`:

```text
1. Đọc source active từ config/sources.yml.
2. Tạo hoặc cập nhật source trong bảng sources.
3. Tạo crawl_job trạng thái running.
4. Fetch URL với timeout và retry.
5. Nếu phù hợp, fallback sang fixture demo khi fetch lỗi.
6. Lưu payload gốc xuống data/raw/.
7. Ghi metadata raw vào bảng raw_documents.
8. Parse payload theo parser của source.
9. Chuẩn hóa và lọc dữ liệu.
10. Lưu record vào bảng nghiệp vụ.
11. Ghi crawl_job success hoặc failed.
```

Lệnh crawl:

```bash
# Crawl toàn bộ nguồn live
.venv/bin/python scripts/run_pipeline.py --pipeline all

# Crawl fixture demo
.venv/bin/python scripts/run_pipeline.py --pipeline all --demo-only

# Crawl một nguồn cụ thể
.venv/bin/python scripts/run_pipeline.py \
  --pipeline news \
  --source vnexpress_rss_tin_moi

# Refresh live nhiều pipeline
.venv/bin/python scripts/refresh_live_data.py

# Scheduler chạy liên tục
.venv/bin/python scripts/run_scheduler.py --tick-seconds 60
```

## 6. Chat lấy dữ liệu bằng cách nào?

### 6.1. Luồng request

```text
Người dùng nhập câu hỏi
-> UI kiểm tra đã đăng nhập chưa
-> UI gửi POST /chat/query kèm Bearer token
-> API verify token
-> ChatService chọn provider
-> Agent nhận diện intent hoặc gọi tool
-> Tool/service truy vấn database
-> Agent format câu trả lời
-> API trả answer, sources, updated_at, data và items
```

### 6.2. Fallback nội bộ lấy dữ liệu

`FallbackAgent` là đường chạy ổn định nhất:

```text
Câu hỏi
-> IntentRouter.detect()
-> chọn intent
-> gọi NewsService, PriceService, WeatherService,
   PolicyService, TrafficService hoặc PersonalizationService
-> service gọi repository
-> repository truy vấn database
-> FallbackAgent format câu trả lời bằng Python
```

Ví dụ:

```text
"Giá vàng SJC hôm nay bao nhiêu?"
-> price_lookup
-> PriceService.get_latest_price("gia-vang-sjc")
-> price_snapshots
-> câu trả lời có giá, nguồn và thời điểm
```

### 6.3. OpenAI lấy dữ liệu

Nếu `CHAT_PROVIDER=openai`, `CHAT_USE_OPENAI=true` và có `OPENAI_API_KEY`:

```text
Câu hỏi
-> OpenAI Responses API
-> model chỉ được thấy whitelist tool trong ToolRegistry
-> model gọi tool
-> ToolRegistry gọi service nội bộ
-> service đọc database
-> tool output được trả lại model
-> model tạo câu trả lời
```

Whitelist hiện có:

```text
get_hot_news
search_news
get_latest_price
compare_price
get_weather
search_policy
get_traffic_updates
```

Model không được cấp tool duyệt web và không được cấp quyền viết SQL.

### 6.4. Gemini lấy dữ liệu

Nếu `CHAT_PROVIDER=gemini`:

```text
Câu hỏi
-> FallbackAgent tạo câu trả lời grounded từ database trước
-> chỉ khi có evidence mới gọi Gemini
-> Gemini được yêu cầu trả nguyên văn answer nội bộ
-> nếu output khác answer nội bộ dù chỉ một phần, bỏ output Gemini
-> trả fallback nội bộ
```

Gemini path hiện là grounded-only nghiêm ngặt nhất.

## 7. Fallback bằng cái gì?

Fallback không phải một LLM khác. Fallback chính là Python rule-based:

```text
IntentRouter + FallbackAgent + Service layer + Repository + Database
```

Fallback được dùng khi:

```text
Không có OPENAI_API_KEY
CHAT_USE_OPENAI=false
Import OpenAI SDK lỗi
OpenAI request lỗi hoặc quota lỗi
Gemini thiếu key
Gemini request lỗi
Gemini trả nội dung không khớp answer grounded nội bộ
Retrieval experimental tắt hoặc lỗi
```

Ưu điểm:

```text
Không phụ thuộc LLM
Không bịa thêm dữ liệu
Chạy được local
Luôn có sources và updated_at khi service cung cấp
Test được bằng dữ liệu seed
```

## 8. Làm sao ràng buộc chat chỉ trả lời trong dữ liệu có sẵn?

### 8.1. Các lớp ràng buộc hiện có

1. **Yêu cầu đăng nhập**

   `POST /chat/query` yêu cầu Bearer token ký HMAC hợp lệ.

2. **Agent không crawl web trực tiếp**

   Pipeline crawl riêng. Agent chủ yếu đọc database qua service.

3. **Không cho model viết SQL**

   OpenAI chỉ gọi tool whitelist. Tool gọi service đã kiểm soát.

4. **System prompt**

   `app/agent/system_prompt.py` yêu cầu chỉ trả lời theo tool outputs; thiếu dữ liệu phải nói rõ.

5. **Fallback deterministic**

   Khi provider lỗi, Python fallback format answer từ payload database.

6. **Gemini strict equality**

   Gemini output chỉ được dùng nếu trùng hoàn toàn answer nội bộ.

7. **Retrieval local-first**

   Retrieval chỉ tìm trong `document_embeddings`, không tìm internet.

8. **Retention và ưu tiên live**

   News có cửa sổ 30 ngày; traffic live có cửa sổ 14 ngày; price, policy và traffic có
   logic ưu tiên dữ liệu live phù hợp hơn fixture demo.

### 8.2. Điểm cần hiểu đúng về OpenAI path

OpenAI path hiện có tool whitelist và system prompt nhưng chưa có bước kiểm tra cuối để xác nhận
mọi câu trong output đều xuất phát từ tool output. Vì vậy:

```text
Fallback nội bộ: grounded chặt.
Gemini path: grounded chặt do strict equality.
OpenAI path: đã giới hạn tốt nhưng chưa thể cam kết grounded 100%.
```

Nếu cần ràng buộc tuyệt đối cho demo hoặc production nhạy cảm, có 2 lựa chọn:

```text
Lựa chọn đơn giản:
CHAT_PROVIDER=internal

Lựa chọn nâng cấp:
Cho OpenAI chỉ chọn tool và arguments.
Câu trả lời cuối luôn format bằng FallbackAgent hoặc template Python.
Không dùng prose tự do do model sinh ra.
```

## 9. Chat có tự crawl khi người dùng hỏi không?

Có, nhưng chỉ trong trường hợp giới hạn.

`TopicIngestionService` xử lý topic news đã cấu hình:

```text
1. Nhận topic như bóng đá, chứng khoán, công nghệ.
2. Map topic sang source news có topic_tags trong config/sources.yml.
3. Chọn tối đa 2 source.
4. Kiểm tra crawl_job thành công gần nhất.
5. Nếu dữ liệu còn đủ mới thì không crawl.
6. Nếu stale hoặc chưa có thì chạy NewsPipeline cho các source đó.
7. Sau đó query database để trả lời.
```

Chat không tự crawl tùy ý một URL do người dùng nhập. URL crawl vẫn phải nằm trong
`config/sources.yml`.

## 10. Retrieval experimental hoạt động thế nào?

Retrieval hiện chưa phải embedding AI hoặc RAG production.

```text
Article và policy
-> chia thành chunk
-> build sparse vector local từ token, phrase và concept
-> lưu document_embeddings.embedding_vector_json
-> khi query semantic yếu, tính cosine score
-> lấy chunk phù hợp
-> map về document database
```

Retrieval được dùng cho:

```text
topic_summary của news
semantic fallback của policy_lookup
```

Bật bằng:

```bash
EXPERIMENTAL_RETRIEVAL_ENABLED=true
```

Backfill index:

```bash
.venv/bin/python scripts/build_retrieval_index.py --doc-type all
```

## 11. Các script vận hành

| Script | Chức năng |
| --- | --- |
| `scripts/seed_demo_data.py` | Xóa bảng demo liên quan và seed 5 pipeline bằng fixture. |
| `scripts/run_pipeline.py` | Chạy một hoặc toàn bộ pipeline. |
| `scripts/refresh_live_data.py` | Refresh live nhiều pipeline. |
| `scripts/refresh_live_prices.py` | Refresh riêng giá live. |
| `scripts/run_scheduler.py` | Chạy scheduler local hoặc xem trạng thái. |
| `scripts/run_cleanup.py` | Dry-run hoặc xóa dữ liệu cũ. |
| `scripts/build_retrieval_index.py` | Rebuild index experimental. |
| `scripts/demo_chat.py` | Demo câu hỏi chat. Lưu ý chat API hiện yêu cầu token khi gọi qua HTTP. |
| `scripts/smoke_ui_browser.py` | Smoke UI bằng Playwright. |
| `scripts/quick_test.sh` | Chạy kiểm tra nhanh. |

## 12. Migration database

| File | Nội dung |
| --- | --- |
| `alembic/env.py` | Cấu hình Alembic, hỗ trợ SQLite local. |
| `0001_initial_schema.py` | Schema dữ liệu ban đầu. |
| `0002_user_preferences.py` | Thêm sở thích người dùng. |
| `0003_users.py` | Thêm bảng tài khoản. |

Chạy migration:

```bash
.venv/bin/alembic upgrade head
```

## 13. Test

| Nhóm | Phạm vi |
| --- | --- |
| `tests/unit/` | Parser, pipeline, service, chat, auth token, retrieval, scheduler, cleanup và UI helper. |
| `tests/integration/` | API health, auth, endpoint dữ liệu và chat yêu cầu đăng nhập. |
| `tests/fixtures/live/` | Snapshot HTML, XML, JSON để test parser live mà không gọi mạng. |

Lệnh:

```bash
.venv/bin/ruff check app scripts tests
.venv/bin/pytest -q
```

## 14. Cấu hình quan trọng

```bash
# Database
DATABASE_URL=
SQLITE_FALLBACK_URL=sqlite:///./data/app.db

# Chat provider
CHAT_PROVIDER=internal
CHAT_USE_OPENAI=true
OPENAI_API_KEY=
GEMINI_API_KEY=

# Auth
AUTH_TOKEN_SECRET=change-this-auth-secret
AUTH_TOKEN_TTL_SECONDS=604800

# Fixture fallback
USE_DEMO_ON_FAILURE=true

# Retrieval
EXPERIMENTAL_RETRIEVAL_ENABLED=false
```

Khuyến nghị khi demo cần chắc chắn không sinh thêm nội dung ngoài database:

```bash
CHAT_PROVIDER=internal
```

## 15. Tóm tắt ngắn

```text
Pipeline chịu trách nhiệm crawl.
Database giữ dữ liệu chuẩn hóa.
Service layer là cửa truy vấn duy nhất.
Agent không được tự viết SQL.
Agent không được tự crawl URL ngoài config.
Fallback nội bộ trả lời bằng Python từ database.
Gemini chỉ được dùng khi output trùng answer nội bộ.
OpenAI dùng tool whitelist nhưng nên format answer cuối bằng Python nếu cần grounded tuyệt đối.
Chat API yêu cầu đăng nhập và Bearer token.
```
