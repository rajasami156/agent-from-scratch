from main import OpenaiClient
from openai import OpenAI
from dotenv import load_dotenv
import re


load_dotenv(override=True)
client = OpenAI()


class Agent:
    def __init__(self,system=""):
        self.system = system
        self.messages = []
        if self.system:
            self.messages.append({"role": "system", "content": system})
    
    def __call__(self, message):
        self.messages.append({"role": "user", "content": message})
        result = self.execute()
        self.messages.append({"role": "assistant", "content": result})
        return result

    def execute(self):
        completion = client.chat.completions.create(
            model = "gpt-4o",
            temperature= 0.3,
            messages = self.messages)
        return completion.choices[0].message.content 
    


prompt = """
You run in a loop of Thought, Action, PAUSE, Observation.
At the end of the loop you output an Answer.
Use Thought to describe your reasoning.
Use Action to run one of the actions available to you - then return PAUSE.
Observation will be the result of running those actions.

Your available actions are:

calculate:
e.g. calculate: 49.99 * 2 + 10
Runs a calculation and returns the number - uses Python so be sure to use floating point syntax if necessary

product_price:
e.g. product_price: iPhone 15
returns the price (in USD) of a product when given its name

Example session:

Question: How much would 3 AirPods cost in total?
Thought: I should first look up the price of AirPods
Action: product_price: AirPods
PAUSE

You will be called again with this:

Observation: AirPods cost 129 USD

You then continue:

Thought: Now I should calculate the cost of 3 units
Action: calculate: 129 * 3
PAUSE

You will be called again with this:

Observation: 387

You then output:

Answer: The total cost of 3 AirPods is 387 USD

""".strip()
    
def calculate(what):
    return eval(what)

def product_price(products):
    if products in "Iphone15":
        return ("Iphone15 average price is 999 USD")
    elif products in "AirPods":
        return ("AirPods average price is 60 USD")
    else:
        return "Product average price is $500 USD"

known_actions = {
    "calculate":calculate,
    "product_price":product_price
    }

abot = Agent(prompt)


action_required = re.compile('^Action: (\w+): (.+)$')

def query(question, max_turns = 3):
    i = 0
    bot = Agent(prompt)
    next_prompt = question
    while i < max_turns:
        i  = i+1
        result = bot(next_prompt)
        print(result)
        actions = [
            action_required.match(a)
            for a in result.split('\n')
            if action_required.match(a)
        ]

        if actions:
            action, action_input = actions[0].groups()
            if action not in known_actions:
                raise Exception("Unknown action: {}: {}".format(action, action_input))
            print(" === running {} {}". format(action, action_input))
            observation = known_actions[action](action_input)
            print("==Observation==:", observation)
            next_prompt = "Observation: {}".format(observation)
        else:
            return 
        

question = "How much would 4 AirPods and 5 iphone15 cost in total?"
query(question)