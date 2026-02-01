def build_currency_bias(news_events):
    bias = {}

    for event in news_events:
        cur = event["currency"]
        impact = event.get("impact", "high")

        if cur not in bias:
            bias[cur] = 0

        # simple macro logic (can be expanded later)
        bias[cur] += 1 if impact == "positive" else -1

    return bias

def aligned_bias(pair, technical_bias, fundamental_bias):
    base, quote = pair[:3], pair[3:]

    fund_bias = fundamental_bias.get(base, 0) - fundamental_bias.get(quote, 0)

    if technical_bias == "bullish" and fund_bias >= 0:
        return True
    if technical_bias == "bearish" and fund_bias <= 0:
        return True

    return False


