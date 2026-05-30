from __future__ import annotations

from app.core.settings import get_settings
from app.services.stock_quote_service import StockQuoteService


def test_stock_quote_requires_ssi_credentials(monkeypatch) -> None:
    monkeypatch.delenv("SSI_CONSUMER_ID", raising=False)
    monkeypatch.delenv("SSI_CONSUMER_SECRET", raising=False)
    get_settings.cache_clear()

    payload = StockQuoteService().get_latest_quote("fpt")

    assert payload["symbol"] == "FPT"
    assert payload["configured"] is False

    get_settings.cache_clear()


def test_stock_quote_reads_ssi_daily_stock_price(monkeypatch) -> None:
    class FakeResponse:
        def __init__(self, payload: dict) -> None:
            self.payload = payload

        def raise_for_status(self) -> None:
            return None

        def json(self) -> dict:
            return self.payload

    monkeypatch.setenv("SSI_CONSUMER_ID", "consumer-id")
    monkeypatch.setenv("SSI_CONSUMER_SECRET", "consumer-secret")
    get_settings.cache_clear()
    monkeypatch.setattr(
        "app.services.stock_quote_service.httpx.post",
        lambda *_args, **_kwargs: FakeResponse({"data": {"accessToken": "test-token"}}),
    )
    monkeypatch.setattr(
        "app.services.stock_quote_service.httpx.get",
        lambda *_args, **_kwargs: FakeResponse(
            {
                "data": [
                    {
                        "Symbol": "FPT",
                        "Closeprice": "123400",
                        "Tradingdate": "30/05/2026",
                        "Time": "15:00:00",
                        "Market": "HOSE",
                    }
                ]
            }
        ),
    )

    payload = StockQuoteService().get_latest_quote("fpt")

    assert payload["configured"] is True
    assert payload["found"] is True
    assert payload["display_close_price"] == "123.400 VNĐ"
    assert payload["source"] == "ssi_fastconnect_stock_live"

    get_settings.cache_clear()
