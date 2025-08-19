🧠 Python AI Agent

A lightweight AI Agent built from scratch in Python using OpenAI GPT-4o.It follows a Thought → Action → Observation → Answer loop and can perform real-world tasks like product price lookup and calculations.
✨ Features

🔄 Reasoning loop: Thought → Action → Observation → Answer
🧮 Custom actions: calculate, product_price
🛒 Handles shopping cost estimation (e.g., "How much do 4 AirPods and 5 iPhones cost?")
⚡ Built with Python + OpenAI API
📦 Easily extensible — add your own actions

🚀 Example
question = "How much would 4 AirPods and 5 iPhone15 cost in total?"
query(question)

Output:
Thought: I should first look up the price of AirPods
Action: product_price: AirPods
PAUSE
...
Answer: The total cost of 4 AirPods and 5 iPhone15 is XXXX USD

🛠 Setup

Clone the repo
git clone https://github.com/yourusername/ai-agent.git
cd ai-agent


Install dependencies
pip install openai python-dotenv


Add your OpenAI API Key in a .env file:
OPENAI_API_KEY=your_api_key_here


Run the example
python agent.py



📂 Project Structure
.
├── main.py          # OpenAI client setup
├── agent.py         # Agent class + action handling
├── .env            # API Key storage
├── README.md       # Documentation

🔮 Extending
Want more actions? Just define them in Python and add to known_actions:
def weather(city):
    return f"The weather in {city} is sunny ☀️"

known_actions = {
    "calculate": calculate,
    "product_price": product_price,
    "weather": weather
}

📜 License
MIT License – free to use and modify.