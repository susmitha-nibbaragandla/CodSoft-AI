import re
import random
from datetime import datetime
class Context:
    def __init__(self):
        self.user_name = None
        self.last_topic = None
        self.last_reply_per_rule = {}  

    def pick(self, rule_name, options):
        """Pick a random reply, but never the same one twice in a row for this rule."""
        last = self.last_reply_per_rule.get(rule_name)
        choices = [o for o in options if o != last] or options
        choice = random.choice(choices)
        self.last_reply_per_rule[rule_name] = choice
        return choice
ctx = Context()
FAST_KEYWORDS = {
    "hi": lambda m: ctx.pick("greet", GREETINGS),
    "hii": lambda m: ctx.pick("greet", GREETINGS),
    "hello": lambda m: ctx.pick("greet", GREETINGS),
    "hey": lambda m: ctx.pick("greet", GREETINGS),
    "bye": lambda m: ctx.pick("bye", FAREWELLS),
    "thank you": lambda m: ctx.pick("thanks", THANKS_REPLIES),
}
GREETINGS = [
    "Hey there! What's on your mind?",
    "Hello! Good to see you.",
    "Hi! Ask me anything.",
    "Hey! How can I help today?"
    "Hii! How can I help you?",
]

FAREWELLS = [
    "Catch you later!",
    "Goodbye — take care!",
    "See you soon!",
]

THANKS_REPLIES = [
    "Anytime!",
    "You're very welcome.",
    "My Pleasure!",
]

JOKES = [
    "Why do programmers prefer dark mode? Because light attracts bugs.",
    "I told my computer I needed a break — now it won't stop sending me KitKats.",
    "There are 10 kinds of people: those who understand binary, and those who don't.",
    "Why did the function break up with the loop? It needed space.",
]

COMPLIMENT_TEMPLATES = [
    "That's a great point about {topic}!",
    "I like how you think about {topic}.",
    "{topic} is genuinely interesting to talk about.",
]

MOOD_GOOD_REPLIES = [
    "That's great to hear, {name}!",
    "Love that energy!",
    "Glad things are going well!",
]

MOOD_BAD_REPLIES = [
    "Sorry to hear that, {name}. Want to talk about it?",
    "That sounds tough. I'm here if you want to vent.",
    "Hang in there — what's been going on?",
]


def handle_name_intro(m):
    name = m.group(1).strip().capitalize()
    ctx.user_name = name
    return f"Nice to meet you, {name}! I'll remember that."

def handle_ask_bot_name(m):
    return "I'm RuleBot — built from pattern-matching rules, not a learned model."

def handle_ask_time(m):
    return f"Right now it's {datetime.now().strftime('%H:%M:%S')}."

def handle_ask_date(m):
    return f"Today is {datetime.now().strftime('%A, %B %d, %Y')}."

def handle_math(m):
    a, op, b = float(m.group(1)), m.group(2), float(m.group(3))
    ops = {
        "+": a + b,
        "-": a - b,
        "*": a * b,
        "/": (a / b if b != 0 else "undefined (division by zero)"),
    }
    result = ops[op]
    if isinstance(result, float) and result.is_integer():
        result = int(result)
    return f"{m.group(1)} {op} {m.group(3)} = {result}"

def handle_joke(m):
    return ctx.pick("joke", JOKES)

def handle_feeling_good(m):
    name = ctx.user_name or "friend"
    return ctx.pick("mood_good", MOOD_GOOD_REPLIES).format(name=name)

def handle_feeling_bad(m):
    name = ctx.user_name or "friend"
    return ctx.pick("mood_bad", MOOD_BAD_REPLIES).format(name=name)

def handle_opinion_topic(m):
    topic = m.group(2).strip()  
    ctx.last_topic = topic
    return ctx.pick("compliment", COMPLIMENT_TEMPLATES).format(topic=topic)

def handle_recall_topic(m):
    if ctx.last_topic:
        return f"We were just talking about {ctx.last_topic} — want to continue with that?"
    return "We haven't talked about anything specific yet — bring something up!"

def handle_capabilities(m):
    return ("I can chat about greetings, feelings, jokes, math (try '7 * 6'), "
            "the time/date, and I remember your name and last topic during our chat.")

RULES = [
    (re.compile(r"\bmy name is (\w+)", re.I), handle_name_intro),
    (re.compile(r"\bwhat('?s| is) your name|who are you\b", re.I), handle_ask_bot_name),
    (re.compile(r"\bwhat time\b", re.I), handle_ask_time),
    (re.compile(r"\bwhat('?s| is) the date|today's date\b", re.I), handle_ask_date),
    (re.compile(r"(-?\d+(?:\.\d+)?)\s*([+\-*/])\s*(-?\d+(?:\.\d+)?)"), handle_math),
    (re.compile(r"\b(joke|funny|make me laugh)\b", re.I), handle_joke),
    (re.compile(r"\bi('?m| am) (feeling )?(good|great|awesome|happy|fine)\b", re.I), handle_feeling_good),
    (re.compile(r"\bi('?m| am) (feeling )?(sad|bad|tired|down|stressed)\b", re.I), handle_feeling_bad),
    (re.compile(r"\bwhat do you think (about|of) (.+)", re.I), handle_opinion_topic),
    (re.compile(r"\bwhat were we talking about\b", re.I), handle_recall_topic),
    (re.compile(r"\bwhat can you do|help me\b", re.I), handle_capabilities),
]

FALLBACKS = [
    "I don't have a rule for that yet — try asking what I can do.",
    "Hmm, that's outside my pattern list. Ask me about the time, math, or say hello!",
    "Not sure how to respond to that one. Type 'help me' to see my tricks.",
]

def get_response(text: str) -> str:
    stripped = text.strip().lower().rstrip("!.?")

    
    if stripped in FAST_KEYWORDS:
        return FAST_KEYWORDS[stripped](None)

    for pattern, handler in RULES:
        match = pattern.search(text)
        if match:
            return handler(match)

    return ctx.pick("fallback", FALLBACKS)

def main():
    print("RuleBot: Hi! Try greetings, math like '7*6', feelings, or 'tell me a joke'. Type 'quit' to exit.")
    while True:
        try:
            user_input = input("You: ")
        except (EOFError, KeyboardInterrupt):
            print("\nRuleBot: Goodbye!")
            break
        if user_input.strip().lower() in ("quit", "exit"):
            print("RuleBot: Goodbye!")
            break
        print("RuleBot:", get_response(user_input))


if __name__ == "__main__":
    main()