from prompts import prompt
from parsers import parser
from model import llm


chain=llm | prompt | parser

response=chain.invoke('''I've been using this mobile app for several months,
                                          and it has made managing my finances much easier.
                              The interface is simple, transactions are fast, and I've never experienced any issues.''')
print(response)