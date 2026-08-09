from typing import List,Optional,Dict
from datetime import datetime
from pydantic import BaseModel

class storyOptionsSchema(BaseModel):
    text:str
    node_id:Optional[int]=None

# This schema describes one part of your story (one story node).
#Create a data structure called StoryNodebase."
#It will be used to check story node data.
#"Every story node must have content, and the content must be text."

class StoryNodebase(BaseModel):
    content:str
    is_ending:bool
    is_winning_ending:bool=False

class completeStoryNodeResponce(StoryNodebase):
    id:int
    options:List[storyOptionsSchema]=[]

    class Config:
        form_attribute=True

#Use SQLAlchemy Base when you are talking about database tables.
class storyBase(BaseModel):
    title:str
    session_id: Optional[str] = None #session_id should normally be text. But it is allowed to be empty.

    class config:
        from_attribute=True

class CreateStoryRequest(BaseModel):
    theme:str


class completeStoryResponse(storyBase):
    id:int
    created_at:datetime
    root_node:completeStoryNodeResponce
    all_nodes: Dict[int,completeStoryNodeResponce]

    class Config:
        from_attribute=True


        # schemas = how stories enter and leave your API.