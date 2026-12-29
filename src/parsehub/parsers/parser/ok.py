from ...types.platform import Platform
from ..base.ytdlp import YtMp4VideoParseResult, YtParser


class OKParse(YtParser):
    __platform__ = Platform.OK
    __supported_type__ = ["视频"]
    __match__ = r"^(https?://)?(?:(?:www|m)\.)?(?:ok\.ru|odnoklassniki\.ru)/(?:video|videoembed|live)/\d+"
    __cookie_domain__ = "ok.ru"

    @property
    def _video_parse_result_type(self) -> type[YtMp4VideoParseResult]:
        return YtMp4VideoParseResult


__all__ = ["OKParse"]
