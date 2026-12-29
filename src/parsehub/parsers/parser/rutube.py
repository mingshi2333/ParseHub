from ...types.platform import Platform
from ..base.ytdlp import YtMp4VideoParseResult, YtParser


class RutubeParse(YtParser):
    __platform__ = Platform.RUTUBE
    __supported_type__ = ["视频"]
    __match__ = (
        r"^(https?://)?(?:(?:www|m)\.)?rutube\.ru/"
        r"(?:video/(?:private/)?[a-fA-F0-9]+|shorts/[a-fA-F0-9]+|play/embed/\d+|yappy/[a-zA-Z0-9_-]+)"
    )
    __reserved_parameters__ = ["p"]
    __cookie_domain__ = "rutube.ru"

    @property
    def _video_parse_result_type(self) -> type[YtMp4VideoParseResult]:
        return YtMp4VideoParseResult


__all__ = ["RutubeParse"]
