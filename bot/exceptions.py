class TradingBotError(Exception):
    pass


class ValidationError(TradingBotError):
    pass


class APIRequestError(TradingBotError):
    pass