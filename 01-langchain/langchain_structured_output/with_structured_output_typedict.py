from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from typing import TypedDict, Annotated, Optional

# Load environment variables from .env file
load_dotenv()

model = ChatOpenAI(model="gpt-4o")

#Schema
class ProductReview(TypedDict):
    summary: Annotated[str, "A brief summary of the product review"]
    sentiment: Annotated[str, "The sentiment of the review, either positive or negative"]
    key_themes: Annotated[list[str], "A list of key themes mentioned in the review"]
    pros: Annotated[Optional[list[str]], "A list of pros mentioned in the review"]
    cons: Annotated[Optional[list[str]], "A list of cons mentioned in the review"]

structured_output = model.with_structured_output(ProductReview)    

result = structured_output.invoke("""
I've been using the Sony WH-1000XM5 headphones daily for the past three months, both for 
work-from-home calls and long commutes, and they've genuinely changed how I experience audio.

The noise cancellation is in a league of its own — whether I'm on a crowded metro or sitting 
next to a loud AC unit, it blocks everything out almost completely. The sound quality is warm 
and detailed, with deep bass that doesn't bleed into the mids. Call quality is also excellent; 
people on the other end say I sound crystal clear even in noisy environments. Battery life is 
outstanding — I charge it once every 3-4 days with heavy use.

That said, there are real frustrations. The ear cups trap heat badly during summer — after 
about 90 minutes my ears feel uncomfortably warm. The touch controls on the right earcup are 
way too sensitive; I accidentally pause music or skip tracks just by adjusting the headphones. 
The companion app is also buggy — it crashes occasionally and sometimes doesn't remember EQ 
settings. And at $400, this is a serious investment that not everyone can justify.

Overall, the noise cancellation and audio quality make these the best headphones I've owned, 
but the heat buildup, finicky touch controls, and app issues stop them from being perfect. 
Recommended for frequent travelers and remote workers, but think twice if you're in a hot climate.
""")

print(result)