from pydantic import BaseModel

# Base class for URL model representing the URL schema
class URLBase(BaseModel):
    original_url: str
    click_count: int = 0


#child class for URLBase representing the URL model with additional fields
class URL(URLBase):
    id: int
    short_url: str

