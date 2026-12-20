# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
import hashlib

from pydantic import BaseModel, field_validator


class Upload(BaseModel):
    digest: str

    @field_validator("digest")
    def check_digest(cls, value):
        return hashlib.sha224(value.encode()).hexdigest()
