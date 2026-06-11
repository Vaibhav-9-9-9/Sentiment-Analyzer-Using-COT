from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel,Field



class pyd_object(BaseModel):
  Positive : list = Field(description='Summarize Statements Supporting Positive Sentiment Of Review Concisely')
  Negative : list = Field(description='Summarize Statements Supporting Negative Sentiment Of Review Concisely')
  Contradictions : list = Field(description='Summarize Statements that leading to contradictions or mixed sentiment Concisely')
  Final_Sentiment : str = Field(description='Sentiment Label after analyzing the whole review clearly')
  Reason : str = Field(description='Give Supporting Statement For the final sentiment precisely and concisely as short as possible')



parser=PydanticOutputParser(pydantic_object=pyd_object)
parser


fi=parser.get_format_instructions()
fi