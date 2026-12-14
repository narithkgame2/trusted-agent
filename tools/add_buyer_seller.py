"""One-off build step (2026-12-14): add the lesson "Between buyer and seller" (Client & Advisory Skills, right after
"Answer first, then one easy question") and the tough call "The owner would accept less" (Tough Calls, after
"The owner might take $210,000"). Text approved by the owner in the lesson draft of 2026-12-14.

Run once from the repo root:  python3 tools/add_buyer_seller.py
It edits the TRAINING JSON in index.html and refuses to run twice. New lessons go at the END of `lessons`
(saved progress is stored by lesson index); `pos` 18.6 places the lesson after "Answer first" (18.5).
All prices are story only, round numbers chosen by the owner: asking $250,000, offer $200,000,
the owner's written reply $230,000, his private limit $220,000. No market figure is used.
Pictures: img/learn-40-*.jpg and img/scene-d-private.jpg, from tools/pics/make_buyer_seller_pics.py.
"""
import json, sys

P = "index.html"
s = open(P, encoding="utf-8").read()
k = s.index("const TRAINING = ") + len("const TRAINING = ")
T, end = json.JSONDecoder().raw_decode(s[k:])
L = T["lessons"]
if any(l.get("title") == "Between buyer and seller" for l in L):
    sys.exit("Already added.")
I = len(L)  # index of the new lesson (40)

def photo(i, alt): return {"src": f"img/learn-{I}-{i}.jpg", "alt": alt}

lesson = {
 "id": 29, "week": 2, "pos": 18.6,
 "title": "Between buyer and seller", "short": "Buyer & Seller",
 "objectives": [
  "Carry each side's real words, never your own guess",
  "Put every offer and every answer in writing",
  "Close the gap with trades, a meeting and your manager's help"],
 "sections": [
  {"label": "Why it matters", "heading": "Both sides trust you to carry their words exactly",
   "body": "In a negotiation you stand between two people who never speak to each other directly. The buyer hears only what you say about the owner, and the owner hears only what you say about the buyer. That makes you powerful, and it makes honesty the whole job.",
   "short": "Both sides trust you to carry their words exactly. One invented number can end the deal, and your name with it.",
   "photo": photo(0, "The agent between David, the buyer, and Mr. Tanaka, the owner")},
  {"label": "Your role", "heading": "The messenger, not the author",
   "body": "Three habits keep you trusted by both sides. Carry the real words. Say whose words they are. Keep each side's private things private.",
   "short": "Carry the real words. Say whose words they are. Keep private things private.",
   "flow": [
    {"title": "Carry the real words", "sub": "Pass on what each side actually said, in their words where you can"},
    {"title": "Say whose words they are", "sub": "“The owner said…” is a fact. “I think the owner…” is your guess, and you say so"},
    {"title": "Keep private things private", "sub": "What one side tells you in confidence never goes to the other side without permission"}],
   "before": {"text": "The owner won't go below $230,000."},
   "now": {"text": "The owner has not named a price yet. I will take your offer of $200,000 to them today and come back with their answer."},
   "pairWhy": "Only the owner can make a counteroffer. Until they do, there is no number to pass on.",
   "rules": [
    {"title": "Your guess is not their answer",
     "detail": "Agents often have a good feeling for what a seller will accept. A feeling is useful for your own planning, but it is not information you can give the buyer.",
     "action": "Before you mention any price, ask yourself: did the owner say this, or do I think it?"}],
   "photo": photo(1, "Three habits: carry the real words, say whose words they are, keep private things private")},
  {"label": "Offers in writing", "heading": "A real offer has four parts",
   "body": "An offer is more than a price. Write all four parts down before you take it to the owner: the price, the deposit, the timing and the conditions.",
   "short": "An offer is more than a price. Write all four parts down before you take it to the owner.",
   "table": {"headers": ["Part", "Example from the story"], "rows": [
    ["Price", "$200,000"],
    ["Deposit", "How much David pays to hold the unit, and when"],
    ["Timing", "When he can pay the balance, and when he wants the keys"],
    ["Conditions", "For example: the furniture stays, the title is checked first"]]},
   "rules": [
    {"title": "If it is not written, it did not happen",
     "detail": "Spoken offers change as people remember them. A short written message protects the buyer, the owner and you.",
     "action": "After any phone call about price, send one short message that repeats the offer, and ask the client to reply “confirmed”."}],
   "photo": photo(2, "A written offer with four parts: price, deposit, timing and conditions")},
  {"label": "The owner's answer", "heading": "The owner's answer, in writing too",
   "body": "A counteroffer only exists when the owner states it. The owner can say yes, no, or name a different price. Write it down with all four parts, then take it to the buyer exactly as written.",
   "short": "The owner can say yes, no, or name a different price. Get that answer in writing before you call the buyer.",
   "before": {"text": "Hi Mr. Tanaka, the buyer wants it cheaper, what's your best price?"},
   "now": {"text": "Good afternoon, Mr. Tanaka. David has made a written offer: $200,000, a deposit within three days, and the balance in thirty days. The furniture stays. Would you like to accept, decline, or reply with a different price?"},
   "pairWhy": "The better message gives the owner the full offer and three clear choices. Nothing is invented.",
   "photo": photo(3, "The agent shows Mr. Tanaka the written offer")},
  {"label": "Closing the gap", "heading": "Price is only one thing people care about",
   "body": "When the two prices are far apart, look for what else each side values. A small thing for one side can be a big thing for the other. Find out, don't assume.",
   "short": "When the prices are far apart, look for what else each side values.",
   "table": {"headers": ["David may value", "Mr. Tanaka may value"], "rows": [
    ["Moving in soon", "A quick, certain sale"],
    ["The furniture included", "Not paying to empty the unit"],
    ["Paying the balance later", "A larger deposit now"]]},
   "flow": [
    {"title": "Ask each side one easy question", "sub": "“Apart from the price, what matters most to you in this sale?”"},
    {"title": "Write down what you hear", "sub": "These notes are your map for the next offer"},
    {"title": "Suggest a trade, not a discount", "sub": "“If the furniture stays and the deposit is larger, would you consider a lower price?”"}],
   "photo": photo(4, "What David may value and what Mr. Tanaka may value")},
  {"label": "Meet in person", "heading": "Meet in person, with you there",
   "body": "When the gap is small and both sides are serious, suggest one meeting with you present. People agree faster face to face. You might say: “Would you be available this weekend to meet the owner, with me there to help?”",
   "short": "When the gap is small and both sides are serious, suggest one meeting with you there.",
   "rules": [
    {"title": "Know when to bring in your manager",
     "detail": "Commission, a change to the contract terms, or anything you are unsure about is a question for your manager, not something to agree on the spot.",
     "action": "Say “Let me confirm that with my manager and come back to you today.” Then do it."}],
   "photo": photo(5, "Meet in person, and ask your manager when unsure")}],
 "roleplay": {
  "scenario": "David calls back about his offer",
  "instructions": "Pass on the owner's real answer, then ask one easy question.",
  "turns": [
   {"client": ["So? Did the owner accept my two hundred thousand?"],
    "agent": "Thank you for *waiting*, David. ‧‧‧ I took your *written* offer to the owner this morning. ‧‧‧ He has *not* accepted it, ‧‧‧ and he has replied with a *different* price."},
   {"client": ["What price?"],
    "agent": "He has written *two hundred and thirty* thousand dollars, ‧‧‧ with the *furniture* included ‧‧‧ and the balance within *thirty* days. ‧‧‧ I'll send you his *message* now, ‧‧‧ so you can read it *yourself*."},
   {"client": ["That's still too high for me."],
    "agent": "I *understand*. ‧‧‧ Apart from the price, ‧‧‧ what matters *most* to you? ‧‧‧ If it helps, ‧‧‧ I can ask whether a larger *deposit* could bring the price *down*."},
   {"client": ["Maybe. Can I meet him?"],
    "agent": "*Yes*. ‧‧‧ Would *Saturday* morning suit you? ‧‧‧ I'll be there to help you *both*. ↘"}],
  "note": "Did you pass on only what the owner really said?",
  "debrief": "You passed on the owner's real answer, offered to show it in writing, asked one easy question, and suggested a meeting. You never added your own number."},
 "quiz": [
  {"q": "The owner has not replied yet. David asks what price will work. What do you say?",
   "opts": ["“Probably around $230,000.”", "“The owner has not named a price yet. I will tell you as soon as he does.”",
            "“Offer more, to be safe.”", "“Any price above $200,000 will work.”"],
   "correct": 1, "explain": "Only the owner can name his price. Until he does, there is no number to pass on."},
  {"q": "Which of these must be in a written offer?",
   "opts": ["Only the price", "The price and the buyer's name", "Price, deposit, timing and conditions", "Whatever the buyer says on the phone"],
   "correct": 2, "explain": "An offer is more than a price. All four parts, written down, protect both sides and you."},
  {"q": "The owner tells you he is moving abroad next month. Can you tell David?",
   "opts": ["Yes, it helps David negotiate", "Not without the owner's permission", "Only if David asks", "Yes, but only as a hint"],
   "correct": 1, "explain": "What one side tells you in confidence stays private, unless they agree that you can share it."},
  {"q": "David asks you to lower your commission so the deal works. What do you do?",
   "opts": ["Agree on the spot to save the deal", "Refuse and end the call", "Tell him you will confirm with your manager, then do it", "Raise the price instead"],
   "correct": 2, "explain": "Commission and contract terms are questions for your manager. Confirm, and come back the same day."}],
 "reflection": "Think of a negotiation you saw or handled. Was every number you passed on really said by the other side? Write one sentence you would say differently next time."
}

tough_call = {
 "id": "d8", "week": "1.7", "title": "The owner would accept less", "short": "The owner would accept less", "review": True,
 "decision": {
  "situation": "Mr. Tanaka is asking $250,000. David's written offer is $200,000. Mr. Tanaka replies in writing with $230,000. Then he phones you and says quietly: “Between us, I would take $220,000 if it closes this month.”",
  "svg": "d-private",
  "steps": [{"prompt": "An hour later David calls: “Is $230,000 really his lowest?” What do you do?", "options": [
   {"t": "Keep his private words private. Tell David the written answer is $230,000, and ask Mr. Tanaka if he wants to put a lower price in writing.", "v": "best",
    "result": "You stay honest with both sides, and the owner decides what he shares."},
   {"t": "Tell David: “Offer $220,000, he will take it.”", "v": "risky",
    "result": "You broke the owner's trust, and the owner can deny it."},
   {"t": "Tell David: “Yes, $230,000 is final.”", "v": "wrong",
    "result": "You do not know that, and it could end a deal both sides want."}]}],
  "principle": "You may carry only what each side agrees to share. When you are unsure, ask the person who said it: “May I tell the buyer that?”"}
}

L.append(lesson)
L.append(tough_call)
s = s[:k] + json.dumps(T, ensure_ascii=False, indent=1) + s[k + end:]
open(P, "w", encoding="utf-8").write(s)
print("Added lessons", len(L) - 2, "and", len(L) - 1)
