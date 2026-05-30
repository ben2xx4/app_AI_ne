from __future__ import annotations

from decimal import Decimal, InvalidOperation

import httpx

from app.core.settings import get_settings

SSI_API_BASE_URL = "https://fc-data.ssi.com.vn/api/v2/Market"


class StockQuoteService:
    def get_latest_quote(self, symbol: str) -> dict:
        normalized_symbol = symbol.strip().upper()
        settings = get_settings()
        if not settings.ssi_consumer_id or not settings.ssi_consumer_secret:
            return {
                "symbol": normalized_symbol,
                "configured": False,
                "provider": "SSI FastConnect Data",
                "message": (
                    "Chưa cấu hình SSI_CONSUMER_ID và SSI_CONSUMER_SECRET "
                    "nên hệ thống chưa thể lấy giá cổ phiếu."
                ),
            }

        token_response = httpx.post(
            f"{SSI_API_BASE_URL}/AccessToken",
            json={
                "consumerID": settings.ssi_consumer_id,
                "consumerSecret": settings.ssi_consumer_secret,
            },
            timeout=15.0,
        )
        token_response.raise_for_status()
        access_token = str((token_response.json().get("data") or {}).get("accessToken") or "")
        if not access_token:
            raise ValueError("SSI FastConnect không trả access token")

        quote_response = httpx.get(
            f"{SSI_API_BASE_URL}/DailyStockPrice",
            params={"symbol": normalized_symbol, "pageIndex": 1, "pageSize": 10},
            headers={"Authorization": f"Bearer {access_token}"},
            timeout=15.0,
        )
        quote_response.raise_for_status()
        rows = quote_response.json().get("data") or []
        row = next(
            (item for item in rows if str(item.get("Symbol") or "").upper() == normalized_symbol),
            rows[0] if rows else None,
        )
        if not row:
            return {
                "symbol": normalized_symbol,
                "configured": True,
                "provider": "SSI FastConnect Data",
                "found": False,
            }
        close_price = self._decimal(row.get("Closeprice"))
        return {
            "symbol": normalized_symbol,
            "configured": True,
            "provider": "SSI FastConnect Data",
            "found": True,
            "close_price": close_price,
            "display_close_price": self._display_price(close_price),
            "trading_date": row.get("Tradingdate"),
            "time": row.get("Time"),
            "market": row.get("Market"),
            "source": "ssi_fastconnect_stock_live",
        }

    @staticmethod
    def _decimal(value: object) -> Decimal | None:
        if value in {None, ""}:
            return None
        try:
            return Decimal(str(value).replace(",", ""))
        except InvalidOperation:
            return None

    @staticmethod
    def _display_price(value: Decimal | None) -> str:
        if value is None:
            return "Chưa có giá đóng cửa"
        return f"{value:,.0f}".replace(",", ".") + " VNĐ"
