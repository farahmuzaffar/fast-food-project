from dotenv import load_dotenv
from agents import Agent,Runner ,function_tool,ModelSettings,RunContextWrapper
import rich
from datetime import datetime ,time

# -------------------------------------
load_dotenv()


# -------------------------------------
def is_business_hours():
    now=datetime.now().time()
    business_start= time(9,0)
    business_end= time(23,0)
    return (business_start <= now ) and (now <= business_end)

def closed_tool_switcher(ctx:RunContextWrapper,agent:Agent)->bool:
    """Enable shop_closed tool only when shop is closed."""
    return not is_business_hours()

def burger_tool_switcher(ctx:RunContextWrapper,agent:Agent)->bool:
    if ctx.context.order_type == "burger":
        return True
    return False


def pizza_tool_switcher(ctx:RunContextWrapper, agent:Agent)->bool:
    if ctx.context.order_type == "pizza":
        return True
    return False
# ------------------------------------
@function_tool(is_enabled=burger_tool_switcher)
def burger_order():
    """provide an update for the status of the user's burger order."""
    return "your burger is in ready to process.. please wait for 10 minutes."
    

    
# -------------------------------------

@function_tool(is_enabled=pizza_tool_switcher)
def pizza_order():
    """provide an update for the status of the user's burger order."""
    return "your pizza is in ready to process.. please wait for 10 minutes."

@function_tool(is_enabled=closed_tool_switcher)
def  shop_closed()->str:
    """return a standard shop closed notice """
    return "shop is closed please come back during business hours.(9am to 11pm)"



# ------------------------------------

my_order_agent = Agent(
    name="my_order_agent",
    instructions="""Always first check timing of shop by using shop_closed tool.
    you are an order taker manager for a fast food restaurant.
    always use available tools provided to you.
    if the shop_closed tool is availabe use it immediately.
    Never respond with your own text.always use a tool.
    """,
    model="gpt-4.1-mini",
    tools=[burger_order, pizza_order,shop_closed],
    model_settings=ModelSettings(temperature=0.3,tool_choice="required")
)