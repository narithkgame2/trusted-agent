# Trusted Agent

Professional training for real estate agents in Cambodia, for any agency. Free and public. Style: premium, pictures over
text, one idea per card, natural voices, a journey home screen (a tower: each level is a band of floors, the rooftop is
"Certified Agent"). Private context: `CLAUDE.local.md` (git-ignored).

## Principles
- Neutral: no company, person, project or developer is promoted. "Your manager" and "an independent lawyer" stand for
  the people an agent should ask; projects are described ("a completed, managed BKK1 condo").
- English first, then Khmer (reviewed by a native speaker before shipping).

## How we work
- Every change is made on a branch.
- The owner sees a preview (local or a preview link) and approves it before it is merged into main and goes live.
- Before anything is published, the neutrality check in `CLAUDE.local.md` (private, not in git) must find nothing.
  Never write the names it checks for in any file that is in git.

## What's here
- `index.html`: the whole app (HTML + CSS + JS). Content in `const TRAINING = {...}` (JSON): `weeks` (level names) and
  `lessons`. Lesson shape, cards, decisions, pictures: .
- Levels now: Foundation (the professional agent, the Phnom Penh market with the REAKH 2026 case study, property law,
  client types), Professional Presence (6), Tough Calls (6 decisions), Client & Advisory Skills (5), Advanced Advisory (5),
  Performance (5, ends with Graduation). 31 steps. `RANKS` 7 (… Certified Agent), `ALTS` floors per level.
- Market facts: Realestate.com.kh "Cambodia Condo Investment Guide 2026" (credited as public data in the lessons).
  Foreign ownership: not in a foreigner's own name for ground floor/land; legal routes exist (licensed trust, company at
  least 51% Cambodian, with a lawyer); never a nominee.
- `audio/` + `audio/manifest.js`: Kokoro clips (coach af_heart, client am_fenrir, model am_michael 0.92, manager
  bm_george for `who:"Manager"` turns). `"~/Desktop/Speak Like A Leader/tools/.venv/bin/python" tools/make_voice.py`
  (only changed lines regenerate; `speakable()` reads money/percent/years naturally).
- `sw.js`: offline copy, caches `ta-*`. Storage: localStorage `trusted-agent-v1`, IndexedDB `trusted-agent`.
- Logo (2026-12-11, owner chose "B"): a brass shield with a white check on deep ink. Source `icons/logo.svg`; app icons
  `icons/icon-{180,192,512}.png` are rendered from it; the same mark is inline in the top bar (`#topMark`, home screens
  only) and the computer sidebar (`.nav-logo`).

## Steps, voice and look (2026-10-02, approved)
- Steps (`flow`) are taught page by page: card `sec` shows the section and all steps (the coach names each,
  clip `c-at{i}-s{k}-f{j}t`); then one card `step` per step: the whole list stays, that step is bright (`.at-steps li.on`,
  a soft tinted card `.st-c`, the number glows), earlier steps ticked, later ones dimmed; the coach reads
  `c-at{i}-s{k}-f{j}`. Anything else in that section (calc, source) follows on card `secx` (`atExtras(x,'rest')`).
- Every readable part of a card has `data-rd` (its clip suffix, `atExtras` numbers them x0.., same order as
  `extra_units()` in make_voice.py). `readParts` reads them in turn with a highlight (`rd-now`), unread parts faded
  (`rd-seq`); tap a part to hear it again (`ls-rd`).
- Picture questions: the coach reads the prompt, then each option lit up (`.reading`). Captions are split by
  `capParts()` / `cap_parts()`: quoted words are said by the person in the picture (client voice for `sig-*`, else the
  agent voice), the rest by the coach. Clips `c-at{i}-pq{k}-o{n}-p{m}`.
- Pictures are in colour (`.il` tokens: agent navy `suit`, client terracotta `.cl .suit`, `skin`, `wood`, a `room`
  behind each, faces with a `mouth`). On phones the options stack, picture beside its words.
- Look: each card has a kind (Learn blue, Practice green, Quiz amber, Decide purple, Your words teal: `KIND_OF`), shown
  as a pill on the same line as the topic, a soft wash in that colour at the top (`.ls-card`), a big bold heading and
  lighter body text. Continue is full width and centred on phones and tablets, bottom right on a computer.
  Base font 17px, `--mute` #646B75 (4.9:1), no tiny capitals.
- Tables fit a phone (<=560px): number tables (`.at-table.num`) stay a table, tighter, numbers never break; word tables
  (`.at-table.words`) become one card per row, each value under its column name (`td[data-h]`). The summit label moves
  right of the spire when there is no room on the left (`.msummit.r`). Overflow check: every card at 320/375/768/1280, and every word drawn in a picture or the tower must sit inside its box with 2 units to spare (bubbles, documents, signs).
- People pictures (2026-10-09, approved): one Pixar-style 3D cast made in Gemini (art/, git-ignored; prompts in art/PROMPTS.md):
  the agent, Sophea, Mr. Tanaka, Anna, David, Mark, the manager. Real Gemini scenes where they exist; otherwise portraits in a
  conversation layout with sharp speech bubbles and action labels. Text is never baked into a Gemini image.
- Pictures standard (2026-10-05, approved: "clean and pleasant", "easy to understand"): every explanatory
  picture is realistic. Photo-style renders in `img/` (title certificates on a desk with the public-domain royal arms, real
  Khmer headings and a SAMPLE mark, never real names or numbers; furnished floor plans), made from HTML scenes in headless
  Chrome; or free-licence real photos (Wikimedia Commons) credited under the picture (`atPhoto`, `photo:{src,alt,credit}` on
  a section or a flow step). Quiz/decision pictures use `pic('img/…')` in `AT_ILL`. Source documents (REAKH PDFs etc.) stay
  out of git (.gitignore) and are drawn from, never copied. People scenes: polished illustrations (to do).
- Learn cards (2026-10-05, round 5): every section has `photo` (img/learn-<lesson index>-<section>.jpg, rendered from the
  scene library) and `short` (1 to 2 sentences shown on screen); the coach still reads the full `body`.
- Level 7 "Growing Your Business" (week "3.5"): lessons 21 to 26 (leads, listings, rentals, closing, personal brand, fraud and
  AML red flags), appended at the END of `lessons` so saved progress (by lesson index) never shifts. RANKS 8, CAMPS 7, ALTS 8.
- Final assessment (`assessment:true`, the last step of the tower; found by its flag, not by its index): `examCards` draws 15 choice questions from 15 random lessons
  (cards carry `si`, the source lesson, so the quiz voice clips still match); PASS 12. Pass = done + `state.cert`
  {name,date,score,total} + certificate card (`certHTML`), saved as a PNG via the share sheet or download (`certSave`).
- "Answer first, then one easy question" (2026-12-11, built by Claude, owner's approval pending): the expert-led
  consultative selling method, made neutral. Lesson index 38 (week 2, `pos: 18.5`, so `units()` shows it right after
  "The advisory conversation flow") and tough call index 39 ("The owner might take $210,000", id `d7`, week "1.7", picture
  `scene-d-offer`). `pos` is an optional sort key inside a level; lessons without it keep their index order. The same
  change made lessons 18 and 19 offer a real price range before asking the budget ($105,000 one bedroom, 2026 guide) and
  gave lesson 28 a "Before you press send" check. Script: `tools/add_answer_first.py` (one-off, refuses to run twice).
  Pictures `img/learn-38-*.jpg` are HTML scenes over the Gemini cast with crisp bubbles, rendered in headless Chrome.
  Outside material (agency skills, ChatGPT frameworks) gives ideas only: never its branding, project names or real cases.
- "Between buyer and seller" (2026-12-14, built by Claude from the owner's approved draft): lesson index 40 (week 2,
  `pos: 18.6`, right after "Answer first") and tough call index 41 ("The owner would accept less", id `d8`, week "1.7", picture
  `scene-d-private`). Story prices are round numbers the owner chose: asking $250,000, offer $200,000, written reply $230,000,
  private limit $220,000 (story only, not market figures). Script `tools/add_buyer_seller.py` (one-off); pictures
  `tools/pics/make_buyer_seller_pics.py` (HTML scenes over the Gemini cast). Each before/now card in a lesson has its own
  clips: `qz{i}-a/b` for the first, `qz{i}-p{k}-a/b` for the next (before, every pair in a lesson shared one clip).
- "New projects or resale?" and "Winning back quiet clients" (2026-12-14, built by Claude from the owner's approved drafts):
  lesson index 42 (Foundation, `pos: 2.5`) with tough call 43 ("It's cheaper, so it's safer", `d9`, picture `scene-d-cheap`), and
  lesson index 44 (Growing Your Business, `pos: 31.5`) with tough call 45 ("Please stop messaging me", `d10`, `scene-d-stop`).
  Round story prices only. Script `tools/add_resale_quiet.py` (one-off); pictures `tools/pics/make_resale_quiet_pics.py`.
  Roleplay turns may name the speaker (`who`); Sophea and Anna use a woman's voice (`CLIENT_F`, af_sarah) in make_voice.py.
- Rule card pictures (style A, approved 2026-12-11; Foundation built 2026-12-14): a rule may have `photo` {src, alt},
  shown under its title in English lessons only (the words in the picture are English). `img/rule-<lesson>-<section>-<rule>.jpg`,
  made by `tools/pics/make_rule_pics.py` (a cast scene from art/ with a bubble or label taken from the rule itself). Done:
  Foundation, 19 rules in lessons 0 to 3 and 42. Other levels next, one level at a time, each previewed first.
- Feedback (2026-12-14): "Was this part helpful?" on Part done (`fbHTML`, English lessons only). One answer per part
  (`state.fb`), optional comment after "Not really". Answers wait in `state.fbQ` and go to the owner's Google Form
  (`FEEDBACK` = form id + entry ids; empty = kept on the device) by a no-cors POST; retried at start and when back online.
  Sent: lesson title, part, Yes / Not really / Comment, comment text. Never a name or contact.
- Khmer draft (hidden: the switch shows only with `?km` in the URL; to be redone with Gemini): Settings → Language (`state.lang`). `KM` maps exact English strings to Khmer; `kmWatch` swaps text on screen
  (MutationObserver). So far: interface, level and lesson titles, lesson 1. Voice stays English. Needs a native reviewer.
- The voice never reads markup: `flowing()` in make_voice.py turns pause dots into commas/full stops so each line is one
  natural sentence; `speakable()` says an abbreviation once ("Capital Gains Tax (CGT)" → the name), Realestate.com.kh
  as "Real Estate dot com dot K H", "$1 to $2" as "one to two dollars", "BKK1" as "B K K one".

## Writing rules
No dashes in content; sentence case; abbreviations written out on first use; numbers spoken naturally; nothing
company-specific. Verify any market number against a source before adding it.

## Plan
- Phase 1 (done 2026-10-01): neutral engine + 31 lessons from Agent Training.
- Phase 2: new lessons: leads and first contact, listings and sellers, rentals and landlords, closing and after-sales,
  personal brand and digital channels, fraud and money-laundering red flags; final assessment + shareable certificate.
- Phase 3: Khmer (reviewed by a native speaker).
- Later (needs a server): manager dashboard, paid licences.
