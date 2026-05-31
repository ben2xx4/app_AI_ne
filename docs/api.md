# API backend

## Nguyen tac
- Response JSON ro rang
- Co `updated_at` va `sources` neu phu hop
- Input duoc validation bang Pydantic
- Loi nghiep vu tra ve HTTP status hop ly

## Endpoint bat buoc
- `GET /health`
- `GET /news/hot`
- `GET /news/search`
- `GET /prices/latest`
- `GET /prices/compare`
- `GET /weather/latest`
- `GET /weather/latest/batch`
- `GET /policies/search`
- `GET /traffic/latest`
- `POST /auth/register`
- `POST /auth/login`
- `POST /chat/query`

## Xác thực chat
- `/auth/register` và `/auth/login` trả về `auth_token`.
- `POST /chat/query` yêu cầu header `Authorization: Bearer <auth_token>`.
- Token hết hạn theo `AUTH_TOKEN_TTL_SECONDS`, mặc định là `604800` giây.

## Mot so tham so chinh
- `/news/hot?limit=5`
- `/news/search?q=giao+duc&limit=10`
- `/prices/latest?item_name=gia-vang-sjc`
- `/prices/compare?item_name=gia-vang-sjc`
- `/weather/latest?location=Ha%20Noi`
- `/weather/latest/batch?locations=Ha%20Noi&locations=Hai%20Phong`
- `/policies/search?query=giao+duc`
- `/traffic/latest?location=TP.HCM`

## Swagger
Khi chay API, tai lieu OpenAPI co san tai:
- `/docs`
- `/openapi.json`
