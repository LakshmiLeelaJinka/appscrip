from pydantic import BaseModel
from typing import Optional, Dict

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None

class SectorRequest(BaseModel):
    sector: str

class AnalysisResponse(BaseModel):
    sector: str
    report: str
    sources_count: int
