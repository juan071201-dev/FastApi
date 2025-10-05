from pydantic import BaseModel
from datetime import datetime

class ReportBase(BaseModel):
    title: str
    description: str

class ReportCreate(ReportBase):
    pass

class ReportUpdate(ReportBase):
    pass

class Report(ReportBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        orm_mode = True