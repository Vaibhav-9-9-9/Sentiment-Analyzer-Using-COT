
from langchain_core.prompts import ChatPromptTemplate,HumanMessagePromptTemplate,SystemMessagePromptTemplate,AIMessagePromptTemplate
from parsers import fi





prompt=ChatPromptTemplate.from_messages([
  SystemMessagePromptTemplate.from_template(template='''You are a perfect sentiment analyzer from customer reviews
                                                  with precise justification for decision''') ,

  HumanMessagePromptTemplate.from_template(template='''

                        Analyze the given customer review clearly and

                            - “Identify all positive‑sentiment phrases.”
                            - “Identify all negative‑sentiment phrases.”
                            - “Check for contradictions or mixed sentiment.”
                            - “Decide the final label and explain why.”




                    example 1 : I recently purchased this laptop and I'm extremely satisfied with the performance.
                                The battery easily lasts a full workday, and the display quality is excellent.
                                The delivery was also faster than expected. Highly recommended!
  '''),
  AIMessagePromptTemplate.from_template(template='''


                                                  Sentiment : Positive,
                                                  Reason=[Performance is Best, Positive review regarding battery,
                                                              display got good feedback,Excellent feedback for delivery service,
                                                              So satisfied that recommending to others]




  '''),

  HumanMessagePromptTemplate.from_template(template='''

                        Analyze the given customer review clearly and

                            - “Identify all positive‑sentiment phrases.”
                            - “Identify all negative‑sentiment phrases.”
                            - “Check for contradictions or mixed sentiment.”
                            - “Decide the final label and explain why.”




                    example 2 : The product stopped working within two weeks of purchase.
                                      Customer support was difficult to reach, and when I finally got a response,
                                        the solution provided did not fix the issue. Very disappointed.



  '''),

  AIMessagePromptTemplate.from_template(template='''


                                                  Sentiment : Negative,
                                                  Reason=[product stopped working within two weeks of purchase ,
                                                                  Poor feedback regarding customer support,
                                                                   Even customer support couldn't fix the issue,
                                                                      overall very disappointed]




  '''),

  HumanMessagePromptTemplate.from_template(template='''

                        Analyze the given customer review clearly and

                            - “Identify all positive‑sentiment phrases.”
                            - “Identify all negative‑sentiment phrases.”
                            - “Check for contradictions or mixed sentiment.”
                            - “Decide the final label and explain why.”




                    example 3 : The phone's camera quality is fantastic and the design looks premium.
                                    However, the battery drains much faster than advertised.
                                        Overall, it's a decent device but has some important drawbacks.



  '''),

  AIMessagePromptTemplate.from_template(template='''


                                                  Sentiment : Neutral,
                                                  Reason=[Excellent Feedback regarding Camera quality and phone design ,
                                                                  Poor feedback regarding battery draining,
                                                                    Decent rating as there are few drawbacks to be addressed]




  '''),


  HumanMessagePromptTemplate.from_template(template='''

                        Analyze the given customer review clearly and

                            - “Identify all positive‑sentiment phrases.”
                            - “Identify all negative‑sentiment phrases.”
                            - “Check for contradictions or mixed sentiment.”
                            - “Decide the final label and explain why.”


                            {review}
                            {format_instructions}






  ''',partial_variables={'format_instructions' : fi})





])



prompt
