"""One-off build step (2026-12-11): add the lesson "Answer first, then one easy question" (Client & Advisory Skills),
the tough call "The owner might take $210,000", and align lessons 18, 19 and 28 with the budget ladder.

Run once from the repo root:  python3 tools/add_answer_first.py
It edits the TRAINING JSON in index.html and refuses to run twice. New lessons go at the END of `lessons`
(saved progress is stored by lesson index), and `pos` places the new lesson after lesson 19 in its level.
After running it, the new lesson's straight quotes were turned into curly quotes (“ ”) to match the app.
Source of the $105,000 / 56 sqm figure: Realestate.com.kh Cambodia Condo Investment Guide 2026 (already used in lesson 2).
"""
import json, sys

P = "index.html"
s = open(P, encoding="utf-8").read()
k = s.index("const TRAINING = ") + len("const TRAINING = ")
T, end = json.JSONDecoder().raw_decode(s[k:])
L = T["lessons"]
if any(l.get("title") == "Answer first, then one easy question" for l in L):
    sys.exit("Already added.")

def photo(i, alt): return {"src": f"img/learn-38-{i}.jpg", "alt": alt}

answer_first = {
 "id": 28, "week": 2, "pos": 18.5,
 "title": "Answer first, then one easy question", "short": "Answer First",
 "objectives": [
  "Give something useful before you ask anything",
  "Ask one easy question that is simple to answer, or to decline",
  "Learn a client's budget without asking \"What's your budget?\""],
 "sections": [
  {"label": "Why it matters", "heading": "Clients come to you for answers, not questions",
   "body": "Picture a client who sends you one line: \"Hi, I'm interested in a condo.\" Many agents reply with a list: budget, area, bedrooms, timing. Every question is fair. Together, they feel like a form to fill in. The client goes quiet and contacts the next agent. A professional replies differently: first something useful, then one easy question.",
   "short": "Five questions feel like a test. One useful answer feels like help.",
   "before": {"text": "Hello! What is your budget? Which area? How many bedrooms? When do you plan to buy?"},
   "now": {"text": "Welcome, Anna. A completed condo in a central area is a good first step, because you can see the real unit. Is it for rental income, or to live in?"},
   "pairWhy": "Something useful first, then one question she can answer in a word.",
   "photo": photo(0, "A list of questions feels like a test; a useful answer feels like help")},
  {"label": "The method", "heading": "Answer first, then one easy question",
   "body": "Three steps, in every message and every conversation. They work in a chat, on the phone and across the table.",
   "short": "Three steps, in every message and every conversation.",
   "flow": [
    {"title": "Give something useful", "sub": "An answer, a fact, a real price range, or two suitable options"},
    {"title": "Ask one easy question", "sub": "Yes or no, or a choice between two good options"},
    {"title": "Leave room for no", "sub": "\"Or neither\" and \"not yet\" are always fine"}],
   "rules": [
    {"title": "Useful means true", "detail": "Use only facts you have checked. If you do not know, say \"Let me confirm that for you\" and come back with the answer.",
     "action": "Never invent a price, a deadline, a discount or another buyer to make a message stronger."},
    {"title": "Never ask twice", "detail": "If the client already said \"completed only\" or \"for rental income\", do not ask again. A repeated question tells them you were not listening.",
     "action": "Read the whole conversation before you reply."}],
   "photo": photo(1, "Three steps: give something useful, ask one easy question, leave room for no")},
  {"label": "Reading messages", "heading": "Every message tells you something",
   "body": "A junior agent reads a message and thinks about the reply. A professional reads it and thinks about what it says about the client. Here is Mr. Tanaka over one week. He never fills in a form, yet each answer tells you more.",
   "short": "Read each message for what it tells you about the client.",
   "flow": [
    {"title": "\"This one may be above my limit.\"", "sub": "His goal is investment, and price is a worry. He has not said no to you."},
    {"title": "\"I already own a managed condo here.\"", "sub": "He is experienced, and wants managed rental income with little effort."},
    {"title": "\"I'd rather not put everything with one developer.\"", "sub": "He wants to spread his risk, and clear fees matter."}],
   "box": {"title": "What you know now", "lines": [
    "Goal: rental income", "Experience: owns one condo", "Wants: little effort, clear fees, a different developer", "Still unknown: exact budget and area"]},
   "photo": photo(2, "The agent and Mr. Tanaka at a desk: little effort, clear fees")},
  {"label": "The next step", "heading": "Match your next step to what the client just did",
   "body": "Never send the same follow up to every client. Your next step always follows from their last message.",
   "short": "Your next step always follows from the client's last message.",
   "table": {"headers": ["The client", "Your next step"], "rows": [
    ["Asks the price", "Give the real price, size and payment terms"],
    ["Says it is too expensive", "Offer a suitable, lower option"],
    ["Asks about rental income", "Show realistic net income after costs"],
    ["Worries about the developer", "Compare checked track records of different developers"],
    ["Likes a property", "Offer a viewing"],
    ["Makes an offer", "Take it to the other side, and come back with their real answer"]]},
   "photo": photo(3, "The client's action, then your next step")},
  {"label": "The budget", "heading": "Learn the budget without asking \"What's your budget?\"",
   "body": "Your aim is the same: a real range. Only the order changes. Offer a real figure first, and the client tells you more. A typical one bedroom in Phnom Penh is about 56 sqm and around $105,000, according to the Realestate.com.kh Cambodia Condo Investment Guide 2026.",
   "short": "Same aim, a real range. Give a figure first, and the client tells you more.",
   "flow": [
    {"title": "Offer a real range", "sub": "\"A typical one bedroom here is around $105,000. Is that comfortable, or would you like something lower?\""},
    {"title": "If that does not work, ask gently", "sub": "\"So I only show you what fits, roughly what range are you thinking?\""},
    {"title": "Never open with it", "sub": "A money question in the first message feels rude to many clients."}],
   "before": {"text": "What's your budget?"},
   "now": {"text": "A typical one bedroom here is around $105,000. Is that comfortable, or would you like something lower?"},
   "pairWhy": "The figure is useful on its own, and the answer tells you the client's range.",
   "photo": photo(4, "Learning the budget: offer a range, ask gently, never open with it")},
  {"label": "Before you send", "heading": "The message check",
   "body": "Before you press send, check four things. Is it useful before it asks anything? Is there only one question? Is every fact checked, with nothing invented? Is it easy for the client to say no?",
   "short": "Four questions before you press send.",
   "box": {"title": "The message check", "lines": [
    "Useful before it asks anything", "Only one question", "Every fact checked, nothing invented", "Easy for the client to say no"]},
   "rules": [
    {"title": "Follow up with value", "detail": "After days of silence, send something new and useful. Never \"just checking in.\"",
     "action": "New information, no pressure."},
    {"title": "Respect a no", "detail": "\"Thank you for letting me know. If anything changes, I'm happy to help.\" That is how clients come back next year.",
     "action": "Thank them and leave the door open."}],
   "photo": photo(5, "A reply on a phone and the four point message check")}],
 "roleplay": {
  "scenario": "A first phone call with a new client",
  "instructions": "Answer each question first, then ask one easy question.",
  "turns": [
   {"client": [], "agent": "Good afternoon, ‧‧‧ thank you for calling. ‧‧‧ How can I *help* you today?"},
   {"client": ["I saw a one bedroom online. How much is it?"],
    "agent": "That unit is *one hundred and five* thousand dollars, ‧‧‧ about *fifty six* square metres. ‧‧‧ Would you like the *payment terms*?"},
   {"client": ["Hmm. That is more than I wanted to spend."],
    "agent": "I *understand*. ‧‧‧ Similar *completed* units one area further out ‧‧‧ cost *less*. ‧‧‧ Would you like *two* to compare?"},
   {"client": ["Yes, please. But I'm not in a hurry."],
    "agent": "That's *fine*. ‧‧‧ I'll send them *today*, ‧‧‧ and you take your *time*. ↘"}],
  "note": "Did every reply give something before it asked something?",
  "debrief": "Answer first, one easy question, and no pressure. The client stays in control, and keeps talking to you."},
 "quiz": [
  {"q": "A client asks the price of a unit. What do you do first?",
   "opts": ["Ask about their budget first", "State the price, size and payment terms", "Ask why they want to know", "Send the brochure without a message"],
   "correct": 1, "explain": "They asked a fact. Answer it first, completely, then ask one easy question if it helps."},
  {"q": "How many questions should one chat message ask?",
   "opts": ["As many as you need", "Two or three", "One", "None"],
   "correct": 2, "explain": "One question is easy to answer on a phone. A list often gets no answer at all."},
  {"q": "A client says \"That is more than I wanted to spend.\" What is the professional reply?",
   "opts": ["\"Prices are going up, so buy now.\"", "\"I can get you 10% off if you sign this week.\"",
            "\"Similar condos one area further out cost less. Would you like to compare two?\"", "\"What is your real budget?\""],
   "correct": 2, "explain": "Offer a real, lower option. No pressure, and no invented discount or deadline."},
  {"q": "A client writes: \"Thank you, but I've decided not to buy this year.\" What next?",
   "opts": ["Ask why, and push once more", "Thank them and leave the door open", "Stop replying", "Offer a discount"],
   "correct": 1, "explain": "Respect the no. It is how clients come back, and send their friends."},
  {"q": "Which follow up is best after ten days of silence?",
   "opts": ["\"Just checking in. Still interested?\"", "\"Are you there?\"", "A short message with new, useful information", "Three messages in one day"],
   "correct": 2, "explain": "Follow up with something new and useful, never with guilt or pressure."}],
 "reflection": "Look at the last three messages you sent to clients. Which one asked before it helped? Rewrite it here."
}

tough_call = {
 "id": "d7", "week": "1.7", "title": "The owner might take $210,000", "short": "The owner might take $210,000", "review": True,
 "decision": {
  "situation": "David offers $190,000 for a resale condo. The owner says they are “open to negotiation” but has not named a price. Your own guess is that they hope for $210,000 to $220,000.",
  "svg": "d-offer",
  "steps": [{"prompt": "David asks: “So, will they accept?” What do you say?", "options": [
   {"t": "“Between us, I think they want around $210,000.”", "v": "risky",
    "result": "Your guess now sounds like information. David may raise his offer for no reason, or walk away from a deal that was possible."},
   {"t": "“Thank you, David. I'll present your offer of $190,000 to the owner today and come back to you with their answer.”", "v": "best",
    "result": "David knows exactly what happens next, and nothing you said is a guess. If both sides are open to it, you can also arrange a meeting and help them talk."},
   {"t": "“The owner won't go below $210,000. Can you increase your offer?”", "v": "wrong",
    "result": "You invented a counteroffer. You pushed the buyer against himself, and misrepresented the owner."}]}],
  "principle": "Pass on only what each side has really said. Your estimate is not their answer."}
}

# Lessons 18, 19 and 28: the same budget ladder everywhere.
l18, l19, l28 = L[17], L[18], L[27]
assert l18["title"] == "Qualifying clients correctly" and l19["title"] == "The advisory conversation flow" and l28["title"] == "Writing proposals & follow-ups"
g = l18["sections"][0]["grid"]; assert g[2][0] == "3. Budget"; g[2][1] = "A real range: offer one first, then ask"
r = next(x for x in l18["sections"][1]["rules"] if x["title"] == "About budget")
r["detail"] = "\"A typical one bedroom here is around $105,000. Is that comfortable, or is there room either way?\""
r["action"] = "Offer a range first. Ask directly only if that does not work."
q = next(x for x in l19["sections"][1]["rules"] if x["title"] == "Qualify")
q["detail"] = "Ask about goal, timeline, budget and risk tolerance, giving something useful before each question. Learn the budget by offering a range. No project talk yet. Goal: you understand the client better than they expected."
t = l19["roleplay"]["turns"]
assert "roughly what *budget*" in t[2]["agent"]
t[2]["agent"] = "Understood. ‧‧‧ For *passive income*, ‧‧‧ a typical one bedroom here is around *one hundred and five* thousand dollars. ‧‧‧ Does that sit in your *range*?"
t[3]["client"] = ["A bit higher is fine, up to two hundred thousand. Within three months, ideally."]
l28["sections"][2]["box"] = {"title": "Before you press send", "lines": [
 "Useful before it asks anything", "Only one question", "Every fact checked, nothing invented", "Easy for the client to say no"]}

L.append(answer_first)
L.append(tough_call)
s = s[:k] + json.dumps(T, ensure_ascii=False, indent=1) + s[k + end:]
open(P, "w", encoding="utf-8").write(s)
print("Added lessons", len(L) - 2, "and", len(L) - 1, "; edited 18, 19, 28.")
