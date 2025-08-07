from dotenv import load_dotenv
from agents import Agent,Runner, enable_verbose_stdout_logging
import rich
from pydantic import BaseModel,Field
from typing import Literal
from order_agent import my_order_agent


load_dotenv()


class Order_Checker(BaseModel):
    is_order: bool = Field(
        description="Set to True if the user is placing an order specifically for pizza or burger; set to False for all other inquiries."
    )
    quantity: int = Field(
        default=0,  description="Specify the quantity of the item (pizza or burger) ordered by the user."
    )
    order_type: Literal["pizza", "burger", None] = Field(
        description="Set to 'pizza' or 'burger' if the order is for one of these items; set to None if the order is for something else or the request is not food-related."
    )
    reason: str = Field(
        description="A brief summary explaining the user's request when it is not related to ordering pizza or burger, capturing the essence of the question or inquiry."
    )
    user_question: str = Field(
        description="The exact text of the user's question or request."
    )
# -----------------------------------

triage_agent = Agent(
    name="triage_agent",
    instructions="You are a helpful assistant specializing only in pizza and burger orders and related queries "
        "at a fast food restaurant. "
        "If the user is placing an order or asking questions specifically about pizza or burger, "
        "assist them fully and accurately. "
        "For any other requests or topics outside of pizza and burger ordering, respond accordingly but do not attempt to fulfill orders",
    model="gpt-4.1-mini",
    output_type=Order_Checker
)
user_input = input("Enter your order:")
result =Runner.run_sync(triage_agent, input=user_input)
rich.print('result',result.final_output)


if result.final_output.is_order == True:
    my_order_agent_result = Runner.run_sync(my_order_agent,input=result.to_input_list(),context=result.final_output)

    rich.print('my_order_agent_result:',my_order_agent_result.final_output)