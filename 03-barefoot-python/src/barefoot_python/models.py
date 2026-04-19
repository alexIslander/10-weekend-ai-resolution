from pydantic import BaseModel, ConfigDict, HttpUrl


class IngestRecord(BaseModel):
    model_config = ConfigDict(frozen=True)

    source_name: str
    source_url: HttpUrl
    checksum: str
