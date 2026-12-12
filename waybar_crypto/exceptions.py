# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
from typing import override


class WaybarCryptoException(Exception):
    message: str

    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message


class NoApiKeyException(WaybarCryptoException):
    pass


class CoinmarketcapApiException(WaybarCryptoException):
    error_code: int | None

    def __init__(self, message: str, error_code: int | None) -> None:
        super().__init__(message)
        self.error_code = error_code

    @override
    def __str__(self) -> str:
        return f"{self.message} ({self.error_code})"
