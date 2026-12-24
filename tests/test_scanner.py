from bot.scanner import market_from_raw


def test_market_without_ticker_is_skipped():
    assert market_from_raw({"status": "open", "yes_ask_dollars": "0.5"}) is None


def test_market_with_only_required_fields():
    market = market_from_raw({"ticker": "T", "status": "open", "yes_ask_dollars": "0.5"})
    assert market.ticker == "T"
    assert market.volume_24h == 0
