from onyx.db.llm import _strip_empty_strings
from shared_configs.enums import EmbeddingProvider


def test_strip_empty_strings_blanks_become_none() -> None:
    data = {
        "provider_type": EmbeddingProvider.BEDROCK,
        "api_key": "   ",
        "api_url": "",
        "api_version": None,
        "deployment_name": "prod",
    }
    result = _strip_empty_strings(data)
    assert result["api_key"] is None
    assert result["api_url"] is None
    assert result["api_version"] is None
    assert result["deployment_name"] == "prod"
    # Non-string values (the enum) pass through unchanged.
    assert result["provider_type"] == EmbeddingProvider.BEDROCK
