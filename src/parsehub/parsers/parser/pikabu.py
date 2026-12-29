from ...types.platform import Platform
from ..base.ytdlp import YtMp4VideoParseResult, YtParser


class PikabuParse(YtParser):
    __platform__ = Platform.PIKABU
    __supported_type__ = ["视频"]
    __match__ = r"^(https?://)?(?:www\.)?pikabu\.ru/story/[^\s/?#]+"

    @property
    def _video_parse_result_type(self) -> type[YtMp4VideoParseResult]:
        return YtMp4VideoParseResult


__all__ = ["PikabuParse"]
