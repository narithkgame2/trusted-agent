"""One-off build step (2026-12-14): add two lessons and their tough calls, from the owner's approved drafts.
- "New projects or resale?" (Foundation, after "How real estate works in Cambodia": pos 2.5)
  + tough call "It's cheaper, so it's safer"
- "Winning back quiet clients" (Growing Your Business, after "Finding leads & first contact": pos 31.5)
  + tough call "Please stop messaging me"

Run once from the repo root:  python3 tools/add_resale_quiet.py
New lessons go at the END of `lessons` (saved progress is stored by lesson index); `pos` places them in their level.
All prices are round story numbers, not market figures. Pictures: tools/pics/make_resale_quiet_pics.py.
"""
import json, sys

P = "index.html"
s = open(P, encoding="utf-8").read()
k = s.index("const TRAINING = ") + len("const TRAINING = ")
T, end = json.JSONDecoder().raw_decode(s[k:])
L = T["lessons"]
if any(l.get("title") == "New projects or resale?" for l in L):
    sys.exit("Already added.")
A = len(L)       # "New projects or resale?"
B = A + 2        # "Winning back quiet clients"

def photo(i, n, alt, credit=None):
    p = {"src": f"img/learn-{i}-{n}.jpg", "alt": alt}
    if credit: p["credit"] = credit
    return p

OFFPLAN_CREDIT = "Construction photo: I G, Wikimedia Commons, CC BY 2.0"

resale = {
 "id": 30, "week": 1, "pos": 2.5,
 "title": "New projects or resale?", "short": "New or Resale",
 "objectives": [
  "Explain the real difference between a new project and a resale unit",
  "Know what to check before any deposit",
  "Show both options before you recommend one"],
 "sections": [
  {"label": "Why it matters", "heading": "Two different purchases, not two prices",
   "body": "Many clients ask only “Which is cheaper?” A professional answers the real question: what am I buying, when do I get it, and what could go wrong? A new project and a resale unit carry different risks, and your client deserves to see both.",
   "short": "A new project and a resale unit carry different risks. Your client deserves to see both.",
   "photo": photo(A, 0, "A building under construction, and a finished condo ready now", OFFPLAN_CREDIT)},
  {"label": "Side by side", "heading": "New project or resale, side by side",
   "body": "Sophea can buy a one bedroom in a new project for $100,000, paid in instalments while it is built, with the keys in two years. Or a finished resale one bedroom nearby for $120,000, ready now. Neither is better. Each suits a different client.",
   "short": "Neither is better. Each suits a different client.",
   "table": {"headers": ["", "New project", "Resale"], "rows": [
    ["What you see", "Plans, a show unit, a building site", "The real unit, the real view"],
    ["How you pay", "A deposit, then instalments while it is built", "Usually most or all of it at the transfer"],
    ["When you get the keys", "When the building is finished", "Soon after the sale"],
    ["The main risk", "Delay, or a project that is never finished", "The title, unpaid debts, the condition"],
    ["Rental income", "Only after handover", "Can start right away"]]},
   "before": {"text": "New projects are always the better deal. They are cheaper."},
   "now": {"text": "The new project is $100,000, paid while it is built, with keys in two years. The resale unit is $120,000 and ready now. Which matters more to you: the lower price, or moving in sooner?"},
   "pairWhy": "The better reply gives both facts and lets the client choose. Nothing is promised.",
   "photo": photo(A, 1, "New project and resale side by side: what you see, how you pay, the keys, the main risk")},
  {"label": "Checking a new project", "heading": "Before a deposit on a new project",
   "body": "Three checks protect your client before any money is paid on a project that is not built yet.",
   "short": "Three checks before any money is paid on a project that is not built yet.",
   "flow": [
    {"title": "The developer's finished buildings", "sub": "Visit or ask about projects they have already completed and handed over"},
    {"title": "The licence and the land title", "sub": "Ask for the construction permit and the land title, and check them with an independent lawyer"},
    {"title": "The payment plan in the contract", "sub": "What happens to the money if the building is late? Read it before the deposit"}],
   "photo": photo(A, 2, "Three checks before a deposit on a new project")},
  {"label": "Checking a resale unit", "heading": "Before a deposit on a resale unit",
   "body": "A finished unit has different risks. Three checks, before any deposit.",
   "short": "A finished unit has different risks. Three checks, before any deposit.",
   "flow": [
    {"title": "The title", "sub": "A strata title in the seller's name, checked with the land office and an independent lawyer"},
    {"title": "Debts and fees", "sub": "No loan on the unit, and the management fees paid up to date"},
    {"title": "The unit itself", "sub": "Water, power, air conditioning and the building's upkeep, seen on a viewing"}],
   "rules": [
    {"title": "Never promise a handover date",
     "detail": "Only the developer can promise a date, in the contract. Your job is to show the client the contract's date and what happens if it is late.",
     "action": "Say: “The contract says the keys are due in two years. Let's read together what happens if it is late.”"}],
   "photo": photo(A, 3, "Three checks before a deposit on a resale unit: the title, debts and fees, the unit itself")},
  {"label": "Matching the client", "heading": "Who each one suits",
   "body": "Match the choice to the client's goal, not to your preference. A new project often suits a client who can wait and prefers to pay over time. Resale often suits a client who needs a home or rental income now.",
   "short": "Match the choice to the client's goal, not to your preference.",
   "table": {"headers": ["A new project often suits", "Resale often suits"], "rows": [
    ["A client who can wait two years", "A client who needs a home or rent now"],
    ["A client who prefers to pay over time", "A client with the full amount ready"],
    ["A client who can accept some delay risk", "A client who wants to see exactly what they buy"]]},
   "before": {"text": "Buy the new project now, prices will be much higher when it is finished."},
   "now": {"text": "If you want rental income next month, the resale unit fits better. If you can wait two years and prefer to pay over time, the new project may suit you. Shall I arrange to see both?"},
   "pairWhy": "The better message matches the choice to her goal, with no promise about future prices.",
   "rules": [
    {"title": "Show both before you recommend one",
     "detail": "A client who only hears about one option cannot judge your advice. Showing both builds trust, even when you recommend one.",
     "action": "Before any recommendation, put the two options side by side in one short message."}],
   "photo": photo(A, 4, "Who each one suits: a client who can wait, a client who needs it now", OFFPLAN_CREDIT)}],
 "roleplay": {
  "scenario": "Sophea can't decide",
  "instructions": "Give both facts, answer worries with the contract, and let her choose.",
  "turns": [
   {"who": "Sophea", "client": ["The new project is cheaper. Isn't that better?"],
    "agent": "It is *twenty* thousand dollars less, ‧‧‧ and you pay over *two* years. ‧‧‧ The trade is that you *wait* two years for the keys. ‧‧‧ Is waiting *fine* for you?"},
   {"who": "Sophea", "client": ["Two years is long. What if it's late?"],
    "agent": "That's the *right* question. ‧‧‧ Let's read the *contract* together, ‧‧‧ so you can see what happens if it is *late*."},
   {"who": "Sophea", "client": ["And the resale one?"],
    "agent": "You can *see* it this week, ‧‧‧ and rent it out right *away*. ‧‧‧ Before any deposit, ‧‧‧ an independent *lawyer* checks the title and any *debts*."},
   {"who": "Sophea", "client": ["Can I see both?"],
    "agent": "*Yes*. ‧‧‧ Would *Saturday* suit you? ‧‧‧ We can see *both* in one morning. ↘"}],
  "note": "Did you give both facts, and let her choose?",
  "debrief": "You gave both facts, answered her worry with the contract instead of a promise, and let her choose."},
 "quiz": [
  {"q": "A client asks: “Will the new project be finished on time?” What do you say?",
   "opts": ["“Yes, definitely.”", "“The contract says two years. Let's read together what happens if it is late.”",
            "“Probably, most projects are.”", "“Don't worry about that.”"],
   "correct": 1, "explain": "Only the developer can promise a date, in the contract. Show it, and what happens if it is late."},
  {"q": "What is the main risk of a resale unit?",
   "opts": ["A late handover", "The title, unpaid debts and the unit's condition", "The show unit looks different", "There is no risk"],
   "correct": 1, "explain": "A finished unit can still have a title problem, a loan on it, unpaid fees, or repairs to make."},
  {"q": "A client needs rental income next month. Which usually fits better?",
   "opts": ["A new project, because it is cheaper", "A resale unit that is ready now", "Either, it makes no difference", "Wait a year and decide then"],
   "correct": 1, "explain": "A new project earns rent only after handover. A finished unit can be rented right away."},
  {"q": "Before a deposit on a new project, what do you check?",
   "opts": ["Only the price", "The show unit and the brochure",
            "The developer's finished buildings, the licence and land title, and the payment plan", "What other buyers think"],
   "correct": 2, "explain": "Track record, the licence and land title, and what the contract says if the building is late."}],
 "reflection": "Think of the last client who asked about a new project. Did you show them a resale option too? Write the side by side message you would send next time."
}

tough_cheap = {
 "id": "d9", "week": "1.7", "title": "“It's cheaper, so it's safer”", "short": "It's cheaper, so it's safer", "review": True,
 "decision": {
  "situation": "Anna wants a new project for $90,000 from a developer who has never finished a building. A resale unit nearby costs $110,000 and is ready now. Anna says: “It's cheaper, so it's safer. Let's pay the deposit today.”",
  "svg": "d-cheap",
  "steps": [{"prompt": "What do you do?", "options": [
   {"t": "Tell Anna, calmly, that this developer has not finished a building yet, show her the resale option, and suggest an independent lawyer checks the contract before any deposit.", "v": "best",
    "result": "She decides with the facts, and the choice stays hers."},
   {"t": "Take the deposit today. It is her money and her choice.", "v": "risky",
    "result": "She does not know the main risk, and you did."},
   {"t": "Tell her: “Don't worry, they always finish in the end.”", "v": "wrong",
    "result": "You promised something nobody can promise."}]}],
  "principle": "A lower price is not lower risk. Your job is to make sure the client knows the risk before she pays, not to decide for her."}
}

quiet = {
 "id": 31, "week": "3.5", "pos": 31.5,
 "title": "Winning back quiet clients", "short": "Quiet Clients",
 "objectives": [
  "Understand why clients go quiet",
  "Write a follow up worth opening: new, useful, one easy question",
  "Know when to stop, and respect a no"],
 "sections": [
  {"label": "Why it matters", "heading": "Quiet is not no",
   "body": "Clients go quiet for ordinary reasons: work, family, travel, or simply timing. Many agents give up, or keep sending “just checking in”. A professional waits, then comes back with something new. Three months ago Mr. Tanaka asked about a managed one bedroom for rental income, around $100,000. He stopped replying after your third message.",
   "short": "Most quiet clients have not said no. A kind, useful message months later often brings them back.",
   "photo": photo(B, 0, "A short, friendly message three months later")},
  {"label": "Why clients go quiet", "heading": "Why clients go quiet, and what helps",
   "body": "Before you write, think about why they went quiet. The reason tells you what will help.",
   "short": "The reason a client went quiet tells you what will help.",
   "table": {"headers": ["What it may be", "What helps"], "rows": [
    ["Busy with work or family", "A short message, no pressure"],
    ["Not ready to buy yet", "Something useful for later"],
    ["Found nothing that fits", "One new option that matches what they asked for"],
    ["Felt pushed", "A calm message that leaves room for no"]]},
   "before": {"text": "Hi Mr. Tanaka, just checking in. Are you still interested?"},
   "now": {"text": "Good morning, Mr. Tanaka. A managed one bedroom has just come up, completed, around $100,000, close to what you described. Would you like the details?"},
   "pairWhy": "The better message brings something new and useful, then asks one easy question.",
   "photo": photo(B, 1, "Why clients go quiet, and what helps")},
  {"label": "A message worth opening", "heading": "Three steps back",
   "body": "Read your notes first. Bring one new, useful thing. Ask one easy question.",
   "short": "Read your notes. Bring something new. Ask one easy question.",
   "flow": [
    {"title": "Read your notes first", "sub": "What did they want, and why did they stop? Never ask again what they already told you"},
    {"title": "Bring one new, useful thing", "sub": "A new listing that fits, a real change in the market, or an answer to their last question"},
    {"title": "Ask one easy question", "sub": "Yes or no, and “not now” is fine"}],
   "rules": [
    {"title": "Value, not guilt",
     "detail": "“You didn't reply” or “Are you still there?” makes a client feel guilty. A useful message makes them glad they heard from you.",
     "action": "Before you send, ask yourself: would this message be useful even if they never buy?"},
    {"title": "Give it time, and know when to stop",
     "detail": "A useful message every few weeks is plenty. After three messages with no reply, send one last friendly note and stop.",
     "action": "Send: “I won't keep messaging. If anything changes, I'm happy to help.”"}],
   "photo": photo(B, 2, "Three steps back: read your notes, bring something new, ask one easy question")},
  {"label": "Respecting a no", "heading": "When a client says no",
   "body": "A clear no is an answer, not a challenge. Thank them, stop, and note it so nobody on your team messages them again. Clients remember how you handled their no. Many come back a year later, or send a friend, because you respected it. Sophea writes: “Thank you, but we've decided to wait until next year.”",
   "short": "A clear no is an answer, not a challenge. Thank them, stop, and note it.",
   "before": {"text": "Prices will be higher next year. Are you sure?"},
   "now": {"text": "Thank you for letting me know, Sophea. I'll leave it with you. If anything changes, I'm happy to help."},
   "pairWhy": "The better reply respects her decision and leaves the door open.",
   "photo": photo(B, 3, "Sophea says she will wait, and the agent thanks her")}],
 "roleplay": {
  "scenario": "Mr. Tanaka calls back after three months",
  "instructions": "Bring something new, confirm instead of guessing, and offer easy choices.",
  "turns": [
   {"who": "Mr. Tanaka", "client": ["I saw your message about the one bedroom."],
    "agent": "Thank you for *calling*, Mr. Tanaka. ‧‧‧ It is *completed*, ‧‧‧ *managed*, ‧‧‧ and around *one hundred* thousand dollars, ‧‧‧ as you described. ‧‧‧ Would you like the *rental* figures?"},
   {"who": "Mr. Tanaka", "client": ["Yes. Sorry I went quiet, work was busy."],
    "agent": "No need to *apologise* at all. ‧‧‧ I'll send the figures *today*, ‧‧‧ and you take your *time*."},
   {"who": "Mr. Tanaka", "client": ["Is it still available?"],
    "agent": "I'll *confirm* with the owner this morning, ‧‧‧ and come back to you by *noon*."},
   {"who": "Mr. Tanaka", "client": ["Good. Maybe I can see it next week."],
    "agent": "Of *course*. ‧‧‧ Would *Tuesday* ‧‧‧ or *Thursday* suit you better? ↘"}],
  "note": "Did you bring something new, without any guilt?",
  "debrief": "You brought something new, never made him feel guilty, confirmed instead of guessing, and offered two easy choices."},
 "quiz": [
  {"q": "A client has not replied for two months. What is the best next message?",
   "opts": ["“Just checking in. Still interested?”", "“Are you there?”",
            "One new, useful thing that fits what they asked for, and one easy question", "Three messages in one day"],
   "correct": 2, "explain": "Something new and useful, then one easy question. Never guilt or pressure."},
  {"q": "Why read your notes before you message a quiet client?",
   "opts": ["To find their budget", "So you never ask again what they already told you", "To copy your last message", "There is no need"],
   "correct": 1, "explain": "Asking again shows you were not listening. Your notes tell you what will be useful."},
  {"q": "After three messages with no reply, what do you do?",
   "opts": ["Message every day until they answer", "Ask a colleague to try", "Send one last friendly note, and stop", "Call them late at night"],
   "correct": 2, "explain": "A friendly last note leaves the door open, and stopping shows respect."},
  {"q": "A client says “we've decided to wait until next year”. What do you do?",
   "opts": ["Tell them prices will rise", "Thank them, leave the door open, and stop messaging", "Offer a discount", "Ask why, and push once more"],
   "correct": 1, "explain": "Respect the decision. It is how clients come back, and send their friends."}],
 "reflection": "Think of one client who went quiet. Write the message you could send this week: something new and useful, and one easy question."
}

tough_stop = {
 "id": "d10", "week": "1.7", "title": "“Please stop messaging me”", "short": "Please stop messaging me", "review": True,
 "decision": {
  "situation": "You have sent Sophea four follow ups. Today she replies: “Please stop messaging me.” Your manager says the team needs more viewings this month.",
  "svg": "d-stop",
  "steps": [{"prompt": "What do you do?", "options": [
   {"t": "Reply once: “Of course, I'm sorry for the messages. I won't contact you again. If you ever need help, you know where to find me.” Then note it so nobody on your team messages her.", "v": "best",
    "result": "You respected her wish, and you protected your name and your team's."},
   {"t": "Wait a month, then message again with a new listing.", "v": "risky",
    "result": "She asked you to stop. A new message breaks that trust."},
   {"t": "Ask a colleague to message her instead.", "v": "wrong",
    "result": "It ignores her clear answer, and it can damage the whole team's name."}]}],
  "principle": "“Stop” means stop, for you and your whole team. A respectful goodbye is the only follow up left."}
}

L += [resale, tough_cheap, quiet, tough_stop]
s = s[:k] + json.dumps(T, ensure_ascii=False, indent=1) + s[k + end:]
open(P, "w", encoding="utf-8").write(s)
print("Added lessons", A, A + 1, B, B + 1)
