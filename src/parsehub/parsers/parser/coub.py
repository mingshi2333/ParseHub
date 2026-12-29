from ...types.platform import Platform
from ..base.ytdlp import YtMp4VideoParseResult, YtParser


class CoubParse(YtParser):
    __platform__ = Platform.COUB
    __supported_type__ = ["视频"]
    __match__ = r"^(https?://)?(?:www\.)?coub\.com/(?:view|embed)/[a-zA-Z0-9]+"

    @property
    def _video_parse_result_type(self) -> type[YtMp4VideoParseResult]:
        return YtMp4VideoParseResult


__all__ = ["CoubParse"]
