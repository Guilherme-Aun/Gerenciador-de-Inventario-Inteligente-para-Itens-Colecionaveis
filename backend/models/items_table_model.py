from pydantic import BaseModel

class items_table(BaseModel):
    id: int
    item_name: str
    item_detail: str
    item_icon: str
