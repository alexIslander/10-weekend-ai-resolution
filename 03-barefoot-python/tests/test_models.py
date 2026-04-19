import pytest
from pydantic import ValidationError

from barefoot_python.models import IngestRecord


def test_ingest_record_accepts_valid_values() -> None:
    record = IngestRecord(
        source_name="example",
        source_url="https://example.com/feed",
        checksum="abc123",
    )

    assert record.source_name == "example"


def test_ingest_record_rejects_invalid_urls() -> None:
    with pytest.raises(ValidationError):
        IngestRecord(
            source_name="example",
            source_url="not-a-url",
            checksum="abc123",
        )
