from ...types.platform import Platform
from ..base.ytdlp import YtMp4VideoParseResult, YtParser


class VKParse(YtParser):
    __platform__ = Platform.VK
    __supported_type__ = ["视频"]
    __match__ = (
        r"^(https?://)?(?:(?:www|m)\.)?"
        r"(?:vk\.(?:com|ru)|vkvideo\.ru)/"
        r"(?:(?:video|clip)-?\d+_\d+|video_ext\.php\b|.*(?:\?|&)z=(?:video|clip)-?\d+_\d+)"
    )
    __reserved_parameters__ = ["z", "oid", "id", "hash", "list"]
    __cookie_domain__ = "vk.com"

    @property
    def _video_parse_result_type(self) -> type[YtMp4VideoParseResult]:
        return YtMp4VideoParseResult


__all__ = ["VKParse"]
