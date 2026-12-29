from ...types.platform import Platform
from ..base.ytdlp import YtMp4VideoParseResult, YtParser


class DzenParse(YtParser):
    __platform__ = Platform.DZEN
    __supported_type__ = ["视频"]
    __match__ = (
        r"^(https?://)?(?:(?:www|m)\.)?(?:dzen\.ru|zen\.yandex\.(?:ru|com))/"
        r"(?:video/watch/|shorts/|embed/)[a-zA-Z0-9_-]+"
    )
    __cookie_domain__ = "dzen.ru"

    @property
    def _video_parse_result_type(self) -> type[YtMp4VideoParseResult]:
        return YtMp4VideoParseResult


__all__ = ["DzenParse"]
