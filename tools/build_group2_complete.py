import json

# Load base translations from group2_translated.json
try:
    with open("tools/translations/group2_translated.json", "r", encoding="utf-8") as f:
        t2 = json.load(f)
except Exception:
    t2 = {}

extra_t2 = {
    # L18
    "Every professional conversation follows the same five stages. The content changes. The order never does. Risks come before options: that order is what sets a professional apart.":
        "រាល់ការសន្ទនាអាជីពតែងតែអនុវត្តតាម ៥ ដំណាក់កាលដូចគ្នានេះ។ ខ្លឹមសារផ្លាស់ប្តូរ ប៉ុន្តែលំដាប់មិនដែលផ្លាស់ប្តូរឡើយ។ ហានិភ័យមកមុនជម្រើស៖ លំដាប់នោះហើយដែលញែកអ្នកអាជីពឱ្យខុសប្លែកពីគេ។",
    "Build comfort, no selling": "កសាងភាពស្និទ្ធស្នាល មិនលក់ដូរឡើយ",
    "Goal, timeline, budget, risk": "គោលដៅ ពេលវេលា ថវិកា ហានិភ័យ",
    "Risks": "ហានិភ័យ",
    "Name every relevant risk clearly": "បញ្ជាក់រាល់ហានិភ័យដែលពាក់ព័ន្ធឱ្យបានច្បាស់លាស់",
    "Match": "ផ្គូផ្គងជម្រើស",
    "Show 2 or 3 options, with reasons": "បង្ហាញជម្រើស ២ ឬ ៣ ជាមួយហេតុផល",
    "Next step": "ជំហានបន្ទាប់",
    "One clear action, no pressure": "សកម្មភាពច្បាស់លាស់មួយ គ្មានសម្ពាធ",
    "Each stage": "ដំណាក់កាលនីមួយៗ",
    "Know the goal of each stage before you enter it": "ដឹងពីគោលដៅនៃដំណាក់កាលនីមួយៗមុនពេលអ្នកឈានចូល",
    "Each stage has one job. Doing two at once breaks the flow.": "ដំណាក់កាលនីមួយៗមានការងារតែមួយប៉ុណ្ណោះ។ ការធ្វើពីរក្នុងពេលតែមួយនឹងធ្វើឱ្យខូចលំហូរនៃការសន្ទនា។",
    "Each stage has one job. Doing two at once, like selling while you open, breaks the whole flow.": "ដំណាក់កាលនីមួយៗមានការងារតែមួយប៉ុណ្ណោះ។ ការធ្វើពីរក្នុងពេលតែមួយ ដូចជាការលក់ខណៈពេលទើបតែបើកការសន្ទនា នឹងធ្វើឱ្យខូចលំហូរទាំងមូល។",
    "Welcome the client and build comfort. Sell nothing yet. Goal: the client feels relaxed and free to talk.": "ស្វាគមន៍អតិថិជន និងកសាងភាពស្និទ្ធស្នាល។ កុំទាន់លក់អ្វីទាំងអស់។ គោលដៅ៖ ឱ្យអតិថិជនមានអារម្មណ៍ធូរស្រាល និងមានសេរីភាពក្នុងការនិយាយ។",
    "If you mention a project in the first 2 minutes, stop and go back to listening.": "ប្រសិនបើអ្នកលើកឡើងពីគម្រោងណាមួយក្នុងរយៈពេល ២ នាទីដំបូង ចូរឈប់ ហើយត្រឡប់ទៅស្តាប់វិញ។",
    "Ask about goal, timeline, budget and risk tolerance. No project talk yet. Goal: you understand the client better than they expected.": "សួរអំពីគោលដៅ ពេលវេលា ថវិកា និងកម្រិតទទួលយកហានិភ័យ។ កុំទាន់និយាយពីគម្រោង។ គោលដៅ៖ អ្នកយល់ពីអតិថិជនបានច្បាស់ជាងអ្វីដែលពួកគេរំពឹងទុក។",
    "Don't move on until you can sum up the client's goal in one sentence.": "កុំទាន់បន្តទៅមុខ រហូតទាល់តែអ្នកអាចសង្ខេបគោលដៅរបស់អតិថិជនជាប្រយោគមួយបាន។",
    "Before any option, name the real risks: how fast they could sell, realistic net yield, the developer's record, and Capital Gains Tax (CGT). Goal: the client feels informed, not sold to.": "មុននឹងបង្ហាញជម្រើសណាមួយ ចូរប្រាប់ពីហានិភ័យពិតប្រាកដ៖ តើអាចលក់ចេញវិញបានលឿនប៉ុណ្ណា ទិន្នផលសុទ្ធដែលប្រាកដនិយម ប្រវត្តិរបស់ក្រុមហ៊ុនអភិវឌ្ឍន៍ និងពន្ធលើចំណេញមូលធន (CGT)។ គោលដៅ៖ ឱ្យអតិថិជនមានអារម្មណ៍ថាទទួលបានព័ត៌មានគ្រប់ជ្រុងជ្រោយ មិនមែនត្រូវគេលក់ឱ្យឡើយ។",
    "Say the risks before the client asks. Don't wait to be questioned.": "និយាយពីហានិភ័យមុនពេលអតិថិជនសួរ។ កុំរង់ចាំឱ្យគេសួរដេញដោល។",
    "Show 2 or 3 options only, each with a clear reason. Never show everything. Goal: you are a filter, not a catalog.": "បង្ហាញជម្រើសត្រឹមតែ ២ ឬ ៣ ប៉ុណ្ណោះ ដោយជម្រើសនីមួយៗមានហេតុផលច្បាស់លាស់។ កុំបង្ហាញអ្វីៗទាំងអស់ឱ្យសោះ។ គោលដៅ៖ អ្នកគឺជាអ្នកចម្រាញ់ មិនមែនជាកាតាឡុកឡើយ។",
    "For each project, say exactly why it fits. Never just \"this is a good one.\"": "សម្រាប់គម្រោងនីមួយៗ ចូរប្រាប់ឱ្យច្បាស់ថាហេតុអ្វីវាសមស្រប។ កុំគ្រាន់តែនិយាយថា «គម្រោងនេះល្អ» ឱ្យសោះ។",
    "Propose one clear action: a site visit, a contract review, a meeting with a specialist. Never end a meeting without one.": "ស្នើឡើងនូវសកម្មភាពច្បាស់លាស់មួយ៖ ការចុះមើលទីតាំង ការពិនិត្យកិច្ចសន្យា ការជួបជាមួយអ្នកឯកទេស។ កុំបញ្ចប់ការប្រជុំដោយគ្មានសកម្មភាពនេះឱ្យសោះ។",
    "Suggest exactly one next step, not a list.": "ស្នើឡើងនូវជំហានបន្ទាប់តែមួយគត់ កុំស្នើជាបញ្ជីវែងអន្លាយ។",
    "What professional agents say, and never say": "អ្វីដែលភ្នាក់ងារអាជីពនិយាយ និងមិនដែលនិយាយ",
    "The words you choose matter as much as the order.": "ពាក្យដែលអ្នកជ្រើសរើសមានសារៈសំខាន់ដូចគ្នានឹងលំដាប់លំដោយដែរ។",
    "Instead of…": "ជំនួសឱ្យ…",
    "Say…": "ត្រូវនិយាយថា…",
    "\"Guaranteed returns\"": "«ធានាផលចំណេញ»",
    "\"Based on current data, net yield is 5 to 7%\"": "«ផ្អែកលើទិន្នន័យបច្ចុប្បន្ន ទិន្នផលសុទ្ធគឺពី ៥ ទៅ ៧%»",
    "\"You should buy now\"": "«លោកអ្នកគួរតែទិញឥឡូវនេះ»",
    "\"Given your timeline, this window may matter\"": "«ផ្អែកលើពេលវេលារបស់លោកអ្នក ឱកាសក្នុងពេលនេះអាចមានសារៈសំខាន់»",
    "\"Only 2 units left\"": "«សល់តែ ២ យូនីតទៀតប៉ុណ្ណោះ»",
    "Never use scarcity tactics": "កុំប្រើវិធីសាស្ត្របំភ័យថានឹងអស់ទំនិញឱ្យសោះ",
    "\"This will definitely go up\"": "«តម្លៃនេះនឹងឡើងថ្លៃពិតប្រាកដ»",
    "\"Past data shows this. The future isn't guaranteed\"": "«ទិន្នន័យអតីតកាលបង្ហាញដូច្នេះ។ អនាគតមិនត្រូវបានធានាឡើយ»",
    "\"Don't worry about CGT\"": "«កុំបារម្ភពីរឿងពន្ធ CGT»",
    "\"CGT applies. Here's what it means for you\"": "«ពន្ធ CGT ត្រូវតែអនុវត្ត។ នេះជាអត្ថន័យរបស់វាសម្រាប់លោកអ្នក»",
    "When do you disclose risks in the advisory flow?": "តើពេលណាដែលអ្នកបង្ហាញហានិភ័យនៅក្នុងលំហូរនៃការប្រឹក្សា?",
    "Risks come before options. Always. It is what sets a professional apart.": "ហានិភ័យមកមុនជម្រើស។ ជានិច្ចកាល។ នោះហើយជាអ្វីដែលញែកអ្នកអាជីពឱ្យខុសពីគេ។",
    "How many options do you show at the Match stage?": "តើអ្នកបង្ហាញជម្រើសប៉ុន្មាននៅដំណាក់កាលផ្គូផ្គង?",
    "A long list says you don't understand the client. A short list with reasons says you do.": "បញ្ជីវែងអន្លាយបង្ហាញថាអ្នកមិនយល់ពីអតិថិជន។ បញ្ជីខ្លីដែលមានហេតុផលច្បាស់លាស់បង្ហាញថាអ្នកយល់ពីពួកគេ។",
    "What replaces \"only 2 units left\"?": "តើអ្វីដែលជំនួសឃ្លា «សល់តែ ២ យូនីតទៀតប៉ុណ្ណោះ»?",
    "There is no acceptable version. The tactic itself is the problem.": "គ្មានទម្រង់ណាដែលអាចទទួលយកបានឡើយ។ ល្បិចកលនោះហើយគឺជាបញ្ហា។",
    "What is the goal of the Open stage?": "តើអ្វីជាគោលដៅនៃដំណាក់កាលបើកការសន្ទនា?",
    "Open is about comfort. Rushing into projects or budget breaks the flow.": "ការបើកការសន្ទនាគឺដើម្បីភាពស្និទ្ធស្នាល និងស្រណុកចិត្ត។ ការប្រញាប់ចូលទៅគម្រោង ឬថវិកានឹងធ្វើឱ្យខូចលំហូរ។",
    "Which of the five stages comes most naturally to you, and which will you need to practice most?": "តើដំណាក់កាលណាក្នុងចំណោម ៥ ដំណាក់កាលដែលអ្នកមានអារម្មណ៍ថាធម្មជាតិបំផុតសម្រាប់អ្នក ហើយតើដំណាក់កាលណាដែលអ្នកត្រូវអនុវត្តច្រើនជាងគេ?",
    "All five stages in one conversation": "គ្រប់ ៥ ដំណាក់កាលក្នុងមួយការសន្ទនា",
    "Move through the stages naturally. The client should never feel processed.": "ឆ្លងកាត់ដំណាក់កាលទាំងឡាយដោយធម្មជាតិ។ កុំឱ្យអតិថិជនមានអារម្មណ៍ថាត្រូវគេរៀបចំឱ្យសោះ។",
    "Did the risks come before any project was shown? That is the professional order.": "តើហានិភ័យត្រូវបានលើកឡើងមុនពេលបង្ហាញគម្រោងដែរឬទេ? នោះគឺជាលំដាប់លំដោយវិជ្ជាជីវៈ។",
    "Risks before options is the biggest difference between a professional agent and everyone else. Master this order.": "ហានិភ័យមុនជម្រើស គឺជាភាពខុសគ្នាដ៏ធំបំផុតរវាងភ្នាក់ងារអាជីព និងអ្នកដទៃ។ ចូរធ្វើជាម្ចាស់លើលំដាប់នេះ។",

    # L19
    "Yield is the number clients care about most, and the number most often used to mislead. The professional rule is absolute: always say net yield.":
        "ទិន្នផលគឺជាតួលេខដែលអតិថិជនយកចិត្តទុកដាក់បំផុត ហើយក៏ជាតួលេខដែលគេច្រើនប្រើដើម្បីបំភ័ន្តបំផុតដែរ។ ច្បាប់វិជ្ជាជីវៈដាច់ខាត៖ ត្រូវនិយាយទិន្នផលសុទ្ធជានិច្ច។",
    "Never promise a return yourself. A developer's \"guaranteed rental return\" is their contract, with conditions: show the terms, and who stands behind them":
        "កុំសន្យាផលចំណេញដោយខ្លួនឯងឱ្យសោះ។ «ការធានាផលចំណេញពីការជួល» របស់ក្រុមហ៊ុនអភិវឌ្ឍន៍គឺជាកិច្ចសន្យារបស់ពួកគេដែលមានលក្ខខណ្ឌ៖ បង្ហាញលក្ខខណ្ឌ និងស្វែងយល់ថាអ្នកណាជាអ្នកធានាពីក្រោយ",
    "Always give a range, like \"5.5 to 6.5% net on current data\", never one exact number":
        "ត្រូវផ្តល់ជាចន្លោះជានិច្ច ដូចជា «៥.៥ ទៅ ៦.៥% សុទ្ធផ្អែកលើទិន្នន័យបច្ចុប្បន្ន» កុំផ្តល់តួលេខចំៗតែមួយឱ្យសោះ",
    "Always mention: management fees, vacancy, and Capital Gains Tax (CGT) when selling":
        "ត្រូវលើកឡើងជានិច្ចនូវ៖ ថ្លៃសេវាគ្រប់គ្រង បន្ទប់ទំនេរ និងពន្ធលើចំណេញមូលធន (CGT) នៅពេលលក់ចេញ",
    "Tone by client type": "ទឹកដមសំឡេងតាមប្រភេទអតិថិជន",
    "Same standards, different tone": "ស្តង់ដារដូចគ្នា ទឹកដមសំឡេងខុសគ្នា",
    "Your standards never change. Your tone fits the person in front of you.":
        "ស្តង់ដាររបស់អ្នកមិនដែលផ្លាស់ប្តូរឡើយ។ ទឹកដមសំឡេងរបស់អ្នកត្រូវសមស្របនឹងមនុស្សដែលនៅចំពោះមុខអ្នក។",
    "Your standards never change. How you deliver them should fit the person in front of you.":
        "ស្តង់ដាររបស់អ្នកមិនដែលផ្លាស់ប្តូរឡើយ។ របៀបដែលអ្នកបង្ហាញត្រូវតែសមស្របនឹងមនុស្សដែលនៅចំពោះមុខអ្នក។",
    "Client type": "ប្រភេទអតិថិជន",
    "Tone": "ទឹកដមសំឡេង",
    "What to emphasize": "អ្វីដែលត្រូវសង្កត់ធ្ងន់",
    "Japanese investors": "វិនិយោគិនជប៉ុន",
    "Formal, structured, unhurried": "ផ្លូវការ មានរចនាសម្ព័ន្ធ មិនប្រញាប់ប្រញាល់",
    "Risk first, verified data, always a written follow-up": "ហានិភ័យមុនគេ ទិន្នន័យដែលបានផ្ទៀងផ្ទាត់ និងការតាមដានជាលាយលក្ខណ៍អក្សរជានិច្ច",
    "German and European": "អាល្លឺម៉ង់ និងអឺរ៉ុប",
    "Logical, precise, no emotional words": "បែបតក្កវិជ្ជា ច្បាស់លាស់ គ្មានពាក្យរំជួលចិត្ត",
    "Return on investment, the downside, legal clarity": "ផលចំណេញលើការវិនិយោគ គុណវិបត្តិ ភាពច្បាស់លាស់ផ្លូវច្បាប់",
    "Warm, clear, family framing": "កក់ក្តៅ ច្បាស់លាស់ ផ្តោតលើគ្រួសារ",
    "Safety, community, developer reputation": "សុវត្ថិភាព សហគមន៍ កេរ្តិ៍ឈ្មោះក្រុមហ៊ុនអភិវឌ្ឍន៍",
    "Local Khmer": "ខ្មែរក្នុងស្រុក",
    "Warm, respectful, community-focused": "កក់ក្តៅ គួរឱ្យគោរព ផ្តោតលើសហគមន៍",
    "Comfort, status, flexible payment": "ផាសុកភាព កិត្យានុភាព ការបង់ប្រាក់បត់បែន",
    "Russian and Eastern European investors": "វិនិយោគិនរុស្ស៊ី និងអឺរ៉ុបខាងកើត",
    "Direct, data first, efficient": "ចំៗ ទិន្នន័យជាចម្បង មានប្រសិទ្ធភាព",
    "Yield data, management quality, how to sell later": "ទិន្នន័យទិន្នផល គុណភាពគ្រប់គ្រង របៀបលក់ចេញពេលក្រោយ",
    "The absolute rule": "ច្បាប់ដាច់ខាត",
    "Never pass on a gross yield as if it were net": "កុំបញ្ជូនបន្តទិន្នផលដុលហាក់ដូចជាវាជាទិន្នផលសុទ្ធឱ្យសោះ",
    "Short, because it must be remembered exactly.": "ខ្លី ពីព្រោះវាត្រូវតែចងចាំឱ្យបានច្បាស់លាស់។",
    "This is short because it must be remembered exactly.": "ខ្លឹមសារនេះខ្លី ពីព្រោះវាត្រូវតែចងចាំឱ្យបានច្បាស់លាស់។",
    "A developer says a project yields 9.5%. How do you present this to an investor?":
        "ក្រុមហ៊ុនអភិវឌ្ឍន៍ប្រាប់ថាគម្រោងមួយផ្តល់ទិន្នផល ៩.៥%។ តើអ្នកបង្ហាញចំណុចនេះទៅកាន់វិនិយោគិនដូចម្តេច?",
    "Always state that 9.5% is the developer's gross claim, and calculate the net yield with actual costs.":
        "ត្រូវបញ្ជាក់ជានិច្ចថា ៩.៥% គឺជាការអះអាងដុលរបស់ក្រុមហ៊ុនអភិវឌ្ឍន៍ ហើយគណនាទិន្នផលសុទ្ធជាមួយការចំណាយជាក់ស្តែង។",
    "Which phrase is professional to use with an investor?":
        "តើឃ្លាណាដែលមានលក្ខណៈវិជ្ជាជីវៈក្នុងការប្រើប្រាស់ជាមួយវិនិយោគិន?",
    "\"Based on current data, net yield is 5 to 7%\" is accurate, grounded and honest.":
        "«ផ្អែកលើទិន្នន័យបច្ចុប្បន្ន ទិន្នផលសុទ្ធគឺពី ៥ ទៅ ៧%» គឺត្រឹមត្រូវ មានមូលដ្ឋានច្បាស់លាស់ និងស្មោះត្រង់។",
    "A client asks: \"Is this property guaranteed to rise in value?\" What do you answer?":
        "អតិថិជនសួរថា៖ «តើអចលនទ្រព្យនេះត្រូវបានធានាថានឹងឡើងថ្លៃដែរឬទេ?» តើអ្នកឆ្លើយដូចម្តេច?",
    "No one can guarantee capital growth. Point to past data and current drivers instead.":
        "គ្មាននរណាម្នាក់អាចធានាកំណើនមូលធនបានឡើយ។ សូមចង្អុលបង្ហាញពីទិន្នន័យអតីតកាល និងកត្តាជំរុញបច្ចុប្បន្នជំនួសវិញ។",
    "How does your tone change between a Japanese and a German client?":
        "តើទឹកដមសំឡេងរបស់អ្នកផ្លាស់ប្តូរដូចម្តេចរវាងអតិថិជនជប៉ុន និងអាល្លឺម៉ង់?",
    "Both want data, but Japanese clients value formal ritual and patience; German clients value analytical precision.":
        "ទាំងពីរត្រូវការទិន្នន័យ ប៉ុន្តែអតិថិជនជប៉ុនឱ្យតម្លៃលើពិធីការផ្លូវការ និងការអត់ធ្មត់ ចំណែកអតិថិជនអាល្លឺម៉ង់ឱ្យតម្លៃលើភាពជាក់លាក់បែបវិភាគ។",
    "Write out the exact sentence you will use the next time a client asks \"what's the return?\"":
        "សរសេរប្រយោគពិតប្រាកដដែលអ្នកនឹងប្រើនៅពេលក្រោយដែលអតិថិជនសួរថា «តើផលចំណេញប៉ុន្មាន?»",
    "Explaining yield to a client who was promised 10%":
        "ការពន្យល់ពីទិន្នផលដល់អតិថិជនដែលធ្លាប់ត្រូវបានគេសន្យា ១០%",
    "Be direct about the difference between gross and net. Do not defend the other agent's claim.":
        "និយាយចំៗពីភាពខុសគ្នារវាងដុល និងសុទ្ធ។ កុំការពារការអះអាងរបស់ភ្នាក់ងារផ្សេងឡើយ។",
    "Did the agent use \"net\" every time? Did they explain the difference without attacking anyone?":
        "តើភ្នាក់ងារបានប្រើពាក្យ «សុទ្ធ» គ្រប់ពេលដែរឬទេ? តើពួកគេបានពន្យល់ពីភាពខុសគ្នាដោយមិនវាយប្រហារនរណាម្នាក់ដែរឬទេ?",
    "Never defend an unrealistic number. Give the real net range, explain why, and let the facts speak.":
        "កុំការពារតួលេខដែលមិនប្រាកដនិយមឱ្យសោះ។ ផ្តល់ចន្លោះសុទ្ធពិតប្រាកដ ពន្យល់ពីមូលហេតុ និងទុកឱ្យការពិតជាអ្នកនិយាយ។",

    # L20
    "Clients rarely say \"I'm ready.\" They show it in small signals. Learn to spot them.":
        "អតិថិជនកម្រនឹងនិយាយថា «ខ្ញុំត្រៀមខ្លួនរួចរាល់ហើយ» ណាស់។ ពួកគេបង្ហាញវាតាមរយៈសញ្ញាតូចៗ។ ចូររៀនកត់សម្គាល់វា។",
    "A hesitation is information. A rush to close through hesitation will lose them.":
        "ការស្ទាក់ស្ទើរគឺជាព័ត៌មាន។ ការប្រញាប់បិទការលក់រំលងការស្ទាក់ស្ទើរនឹងធ្វើឱ្យអ្នកបាត់បង់ពួកគេ។",
    "\"I need to think about it\"": "«ខ្ញុំត្រូវគិតមើលសិន»",
    "This is information, not failure. Ask: \"Of course. Is there a part you'd like to think through more? I want you to have everything you need.\"":
        "នេះជាព័ត៌មាន មិនមែនជាការបរាជ័យទេ។ សួរថា៖ «ពិតប្រាកដណាស់។ តើមានផ្នែកណាដែលលោកអ្នកចង់ពិចារណាបន្ថែមដែរឬទេ? ខ្ញុំចង់ឱ្យលោកអ្នកទទួលបានព័ត៌មានគ្រប់យ៉ាងដែលលោកអ្នកត្រូវការ។»",
    "Ask what exactly needs more thought. Don't accept the vague answer.":
        "សួរថាតើចំណុចណាឱ្យពិតប្រាកដដែលត្រូវការការគិតបន្ថែម។ កុំទទួលយកចម្លើយស្រពេចស្រពិលឱ្យសោះ។",
    "\"I'm looking at other options too\"": "«ខ្ញុំក៏កំពុងមើលជម្រើសផ្សេងទៀតដែរ»",
    "Normal. Ask: \"What are you comparing us with? It helps me give you an honest comparison.\"":
        "ជារឿងធម្មតា។ សួរថា៖ «តើលោកអ្នកកំពុងប្រៀបធៀបជាមួយគម្រោងណាខ្លះដែរ? វាជួយឱ្យខ្ញុំអាចផ្តល់ការប្រៀបធៀបដ៏ស្មោះត្រង់មួយជូនលោកអ្នក។»",
    "Never speak badly about another agency or project.":
        "កុំនិយាយអាក្រក់ពីក្រុមហ៊ុន ឬគម្រោងផ្សេងឱ្យសោះ។",
    "\"My accountant needs to review it\"": "«គណនេយ្យកររបស់ខ្ញុំត្រូវពិនិត្យមើលវាសិន»",
    "A strong buying signal from a careful investor. Send the legal documents right away and make the review easy.":
        "ជាសញ្ញាចង់ទិញដ៏ខ្លាំងក្លាពីវិនិយោគិនដែលមានការប្រុងប្រយ័ត្ន។ ផ្ញើឯកសារផ្លូវច្បាប់ភ្លាមៗ និងសម្រួលឱ្យការពិនិត្យមានភាពងាយស្រួល។",
    "Send the documents the same day. Don't make them ask twice.":
        "ផ្ញើឯកសារក្នុងថ្ងៃដដែល។ កុំឱ្យគេត្រូវសួរពីរដងឱ្យសោះ។",
    "Silence for more than 7 days": "ភាពស្ងាត់លើសពី ៧ ថ្ងៃ",
    "Re-qualify gently with a message that brings new information, not pressure: \"I wanted to share an update on the project. Let me know if it's still relevant for you.\"":
        "វាយតម្លៃឡើងវិញដោយសុភាព តាមរយៈសារដែលនាំយកព័ត៌មានថ្មី មិនមែនសម្ពាធ៖ «ខ្ញុំចង់ចែករំលែកបច្ចុប្បន្នភាពអំពីគម្រោង។ សូមប្រាប់ខ្ញុំប្រសិនបើវានៅតែពាក់ព័ន្ធសម្រាប់លោកអ្នក។»",
    "Always add something new. Never just \"following up.\"":
        "ត្រូវបន្ថែមអ្វីដែលថ្មីជានិច្ច។ កុំគ្រាន់តែនិយាយថា «តាមដានសួរសុខទុក្ខ» ឱ្យសោះ។",
    "A client asks \"which floor do you recommend?\" This is:":
        "អតិថិជនសួរថា «តើអ្នកណែនាំជាន់ណាដែរ?» នេះគឺជា៖",
    "Questions about a specific floor or unit are among the clearest buying signals.":
        "សំណួរអំពីជាន់ ឬយូនីតជាក់លាក់ គឺជាសញ្ញាចង់ទិញដ៏ច្បាស់លាស់បំផុតមួយ។",
    "A client has been silent for 10 days after a strong meeting. You send:":
        "អតិថិជនបានស្ងាត់ស្ងៀមរយៈពេល ១០ ថ្ងៃបន្ទាប់ពីការប្រជុំដ៏ល្អមួយ។ អ្នកផ្ញើ៖",
    "New information, like a market update or project milestone, reopens the conversation naturally. \"Just checking in\" feels like pressure.":
        "ព័ត៌មានថ្មី ដូចជាបច្ចុប្បន្នភាពទីផ្សារ ឬវឌ្ឍនភាពគម្រោង បើកការសន្ទនាឡើងវិញដោយធម្មជាតិ។ ការគ្រាន់តែនិយាយថា «សួរសុខទុក្ខ» ហាក់ដូចជាការដាក់សម្ពាធ។",
    "\"My accountant needs to review this first\" means:":
        "«គណនេយ្យកររបស់ខ្ញុំត្រូវពិនិត្យមើលរឿងនេះសិន» មានន័យថា៖",
    "Send the legal documents at once and make the review easy.":
        "ផ្ញើឯកសារផ្លូវច្បាប់ភ្លាមៗ និងសម្រួលឱ្យការពិនិត្យមានភាពងាយស្រួល។",
    "\"I'm also looking at other options.\" You:":
        "«ខ្ញុំក៏កំពុងមើលជម្រើសផ្សេងទៀតដែរ។» អ្នក៖",
    "Never criticize a competitor. It hurts your credibility more than theirs.":
        "កុំរិះគន់ដៃគូប្រកួតប្រជែងឱ្យសោះ។ វាធ្វើឱ្យប៉ះពាល់ដល់ភាពគួរឱ្យទុកចិត្តរបស់អ្នកច្រើនជាងពួកគេទៅទៀត។",
    "Think of a client who went cold. What signal were they giving, and what could you have done differently?":
        "គិតពីអតិថិជនម្នាក់ដែលបានបាត់ដំណឹងសូន្យឈឹង។ តើសញ្ញាអ្វីដែលពួកគេបានបង្ហាញ ហើយតើអ្នកអាចធ្វើអ្វីខុសពីមុនបានខ្លះ?",
    "A client hesitates after a strong first meeting":
        "អតិថិជនស្ទាក់ស្ទើរបន្ទាប់ពីការប្រជុំដំបូងដ៏រលូន",
    "Respond with curiosity, not pressure.":
        "ឆ្លើយតបដោយការចង់ដឹងចង់យល់ មិនមែនសម្ពាធឡើយ។",
    "Did the agent answer the hesitation with curiosity, not a defense or a push?":
        "តើភ្នាក់ងារបានឆ្លើយតបនឹងការស្ទាក់ស្ទើរដោយការចង់ដឹងចង់យល់ មិនមែនការការពារខ្លួន ឬការរុញច្រានដែរឬទេ?",
    "Every hesitation carries information. Find it, and answer the real concern, not the surface words.":
        "រាល់ការស្ទាក់ស្ទើរតែងតែបង្កប់ព័ត៌មាន។ ស្វែងរកវា ហើយឆ្លើយតបនឹងការព្រួយបារម្ភពិតប្រាកដ មិនមែនពាក្យសម្ដីលើផ្ទៃក្រៅឡើយ។",

    # L21
    "Most developers advertise gross yield. Gross is not what reaches the client's bank account. Net is. Here is the gap on one unit.":
        "ក្រុមហ៊ុនអភិវឌ្ឍន៍ភាគច្រើនផ្សាយពាណិជ្ជកម្មទិន្នផលដុល។ ទិន្នផលដុលមិនមែនជាអ្វីដែលចូលដល់គណនីធនាគាររបស់អតិថិជននោះទេ។ ទិន្នផលសុទ្ធទើបជាចំនួនពិត។ នេះជាគម្លាតលើមួយយូនីត។",
    "Net yield = yearly rent, minus management, vacancy and rental tax, divided by the price":
        "ទិន្នផលសុទ្ធ = ថ្លៃជួលប្រចាំឆ្នាំ ដកថ្លៃគ្រប់គ្រង បន្ទប់ទំនេរ និងពន្ធជួល ចែកនឹងតម្លៃទិញ",
    "Typical costs: management about $1.8 per sqm a month, about 10% vacancy, and rental tax: 14% for owners living abroad, 10% for residents":
        "ការចំណាយទូទៅ៖ ថ្លៃគ្រប់គ្រងប្រហែល ១.៨ ដុល្លារក្នុងមួយម៉ែត្រការ៉េក្នុងមួយខែ បន្ទប់ទំនេរប្រហែល ១០% និងពន្ធជួល៖ ១៤% សម្រាប់ម្ចាស់នៅបរទេស ១០% សម្រាប់និវាសនជន",
    "Gross and net are usually 1.5 to 2.5 points apart, more once vacancy is counted":
        "ទិន្នផលដុល និងសុទ្ធជាទូទៅខុសគ្នាពី ១.៥ ទៅ ២.៥ ភាគរយ ហើយខុសគ្នាកាន់តែច្រើននៅពេលគិតបញ្ចូលបន្ទប់ទំនេរ",
    "The full cost": "ថ្លៃដើមពេញលេញ",
    "What a client pays on top of the price": "អ្វីដែលអតិថិជនត្រូវបង់បន្ថែមលើតម្លៃទិញ",
    "The price is only part of the cost. Know the full picture before the client asks.":
        "តម្លៃទិញគឺត្រឹមតែជាផ្នែកមួយនៃការចំណាយប៉ុណ្ណោះ។ ចូរដឹងពីទិដ្ឋភាពទាំងមូលមុនពេលអតិថិជនសួរ។",
    "The booking fee and the down payment are part of the price, not extra costs. On top of the price come the costs below. A serious investor will ask for the full picture. Know it before they ask.":
        "ប្រាក់កក់ទុក និងប្រាក់បង់ដំបូងគឺជាផ្នែកនៃតម្លៃទិញ មិនមែនជាការចំណាយបន្ថែមទេ។ បន្ថែមលើតម្លៃទិញ គឺមានការចំណាយខាងក្រោម។ វិនិយោគិនពិតប្រាកដនឹងសួររកទិដ្ឋភាពទាំងមូល។ ចូរដឹងវាមុនពេលពួកគេសួរ។",
    "Cost": "ប្រភេទចំណាយ",
    "Rate": "អត្រា",
    "On a $150K unit": "លើយូនីតតម្លៃ $150K",
    "Transfer tax (stamp duty)": "ពន្ធប្រថាប់ត្រា",
    "4% of value": "៤% នៃតម្លៃ",
    "$6,000 (exemptions may apply)": "$6,000 (អាចមានការលើកលែង)",
    "Legal and contract review": "ការពិនិត្យផ្លូវច្បាប់ និងកិច្ចសន្យា",
    "About $500 in Cambodia": "ប្រហែល $500 នៅកម្ពុជា",
    "More with a Japanese lawyer": "ច្រើនជាងនេះជាមួយមេធាវីជប៉ុន",
    "Furniture and fit-out": "គ្រឿងសង្ហារិម និងការតុបតែង",
    "Optional, depends on the project": "ជម្រើសបន្ថែម អាស្រ័យលើគម្រោង",
    "Some units come furnished": "យូនីតខ្លះមានបំពាក់គ្រឿងសង្ហារិមស្រាប់",
    "Yearly property tax": "ពន្ធលើអចលនទ្រព្យប្រចាំឆ្នាំ",
    "0.1% of 80% of the value, above $25K": "០.១% នៃ ៨០% នៃតម្លៃ លើសពី $25K",
    "About $95 a year": "ប្រហែល $95 ក្នុងមួយឆ្នាំ",
    "Building management": "សេវាគ្រប់គ្រងអគារ",
    "$1 to $2 per sqm a month": "$1 ទៅ $2 ក្នុងមួយម៉ែត្រការ៉េក្នុងមួយខែ",
    "$53 to $106 a month (53 sqm)": "$53 ទៅ $106 ក្នុងមួយខែ (៥៣ ម២)",
    "Rental income tax": "ពន្ធលើប្រាក់ចំណូលពីការជួល",
    "14% abroad, 10% resident": "១៤% នៅបរទេស, ១០% និវាសនជន",
    "Of the rent received": "នៃប្រាក់ឈ្នួលជួលដែលទទួលបាន",
    "Agent commission when selling": "កម្រៃជើងសារភ្នាក់ងារពេលលក់ចេញ",
    "3 to 5% of the sale price": "៣ ទៅ ៥% នៃតម្លៃលក់",
    "Paid by the seller": "បង់ដោយអ្នកលក់",
    "A full worked example": "ឧទាហរណ៍ជាក់ស្តែងពេញលេញ",
    "Walk through this example with any client": "ពន្យល់តាមរយៈឧទាហរណ៍នេះជាមួយអតិថិជនគ្រប់រូប",
    "Seven years of owning one unit, from purchase to sale.": "រយៈពេល ៧ ឆ្នាំនៃការកាន់កាប់មួយយូនីត ចាប់ពីពេលទិញរហូតដល់លក់ចេញ។",
    "This is how to take a client through seven years of owning a unit, from purchase to sale.":
        "នេះជារបៀបណែនាំអតិថិជនតាមរយៈរយៈពេល ៧ ឆ្នាំនៃការកាន់កាប់យូនីត ចាប់ពីពេលទិញរហូតដល់លក់ចេញ។",
    "$150,000 unit, 53 sqm, $800 a month rent, held 7 years":
        "យូនីតតម្លៃ $150,000 ទំហំ ៥៣ ម២ ជួលបាន $800 ក្នុងមួយខែ កាន់កាប់ ៧ ឆ្នាំ",
    "A developer advertises 9% yield. Before quoting it, you:":
        "ក្រុមហ៊ុនអភិវឌ្ឍន៍ផ្សាយពាណិជ្ជកម្មទិន្នផល ៩%។ មុននឹងដកស្រង់តួលេខនោះ អ្នក៖",
    "The same standard as in the language lesson: net, a range, and the source.":
        "ស្តង់ដារដូចគ្នានឹងមេរៀនភាសា៖ សុទ្ធ ចន្លោះ និងប្រភព។",
    "On a $150,000 purchase, what is the transfer tax?":
        "លើការទិញតម្លៃ $150,000 តើពន្ធប្រថាប់ត្រាមានចំនួនប៉ុន្មាន?",
    "Transfer tax is 4% of the value: $6,000 on $150,000.":
        "ពន្ធប្រថាប់ត្រាគឺ ៤% នៃតម្លៃ៖ $6,000 លើ $150,000។",
    "What makes net yield lower than gross?":
        "តើអ្វីដែលធ្វើឱ្យទិន្នផលសុទ្ធទាបជាងទិន្នផលដុល?",
    "Management, vacancy and rental tax together take a real share of the rent.":
        "ថ្លៃគ្រប់គ្រង បន្ទប់ទំនេរ និងពន្ធជួល រួមគ្នាដកហូតចំណែកពិតប្រាកដនៃថ្លៃជួល។",
    "In the 7-year example, when is Capital Gains Tax (CGT) paid?":
        "នៅក្នុងឧទាហរណ៍ ៧ ឆ្នាំ តើពន្ធលើចំណេញមូលធន (CGT) ត្រូវបង់នៅពេលណា?",
    "CGT is paid once, when you sell, and only on the gain.":
        "CGT ត្រូវបង់តែម្តងគត់នៅពេលអ្នកលក់ចេញ ហើយបង់តែលើប្រាក់ចំណេញប៉ុណ្ណោះ។",
    "Walk through the full cost of owning a BKK1 unit priced at $150,000, from reservation to sale. What is the total paid, and what is the realistic net return over 7 years?":
        "ពន្យល់ពីថ្លៃដើមពេញលេញនៃការកាន់កាប់យូនីតនៅបឹងកេងកង ១ តម្លៃ $150,000 ចាប់ពីការកក់ទុករហូតដល់ការលក់ចេញ។ តើការចំណាយសរុបមានចំនួនប៉ុន្មាន ហើយតើផលចំណេញសុទ្ធពិតប្រាកដក្នុងរយៈពេល ៧ ឆ្នាំមានចំនួនប៉ុន្មាន?",
    "Walking a client through the full cost picture":
        "ការណែនាំអតិថិជនតាមរយៈទិដ្ឋភាពចំណាយពេញលេញ",
    "Start with costs, not the exciting number.":
        "ចាប់ផ្តើមដោយការចំណាយ មិនមែនតួលេខដែលគួរឱ្យរំភើបនោះឡើយ។",
    "Did the agent lead with costs? Did they explain the gross and net gap before being asked?":
        "តើភ្នាក់ងារបានចាប់ផ្តើមដោយការចំណាយដែរឬទេ? តើពួកគេបានពន្យល់ពីគម្លាតរវាងដុល និងសុទ្ធ មុនពេលត្រូវបានសួរដែរឬទេ?",
    "Leading with costs, not yield, is what separates a professional agent from a sales pitch. The client trusts the honest, lower number.":
        "ការចាប់ផ្តើមដោយការចំណាយ មិនមែនទិន្នផល គឺជាអ្វីដែលញែកភ្នាក់ងារអាជីពចេញពីការលក់ដូរធម្មតា។ អតិថិជនទុកចិត្តលើតួលេខទាបដែលស្មោះត្រង់។"
}

t2.update(extra_t2)

with open("tools/translations/group2_translated.json", "w", encoding="utf-8") as f:
    json.dump(t2, f, ensure_ascii=False, indent=2)

print(f"Updated Group 2 translations: {len(t2)} entries")

t2.update({
    "A developer says a project yields 9.5%. Before telling a client, you:":
        "ក្រុមហ៊ុនអភិវឌ្ឍន៍និយាយថាគម្រោងមួយផ្តល់ទិន្នផល ៩.៥%។ មុននឹងប្រាប់អតិថិជន អ្នក៖",
    "Convert to net, give a range, and name the source. That is the professional standard for any yield claim.":
        "បំប្លែងទៅជាទិន្នផលសុទ្ធ ផ្តល់ជាចន្លោះ និងបញ្ជាក់ប្រភព។ នោះគឺជាស្តង់ដារវិជ្ជាជីវៈសម្រាប់ការអះអាងទិន្នផលណាមួយ។",
    "A Japanese investor asks about yield. You:":
        "វិនិយោគិនជប៉ុនម្នាក់សួរអំពីទិន្នផល។ អ្នក៖",
    "Japanese clients need to feel safe before they hear numbers. Risk first, then evidence.":
        "អតិថិជនជប៉ុនត្រូវការមានអារម្មណ៍សុវត្ថិភាពមុនពេលពួកគេស្តាប់តួលេខ។ ហានិភ័យមុនគេ រួចចាំភស្តុតាង។",
    "\"This will definitely go up in value\" is:":
        "«តម្លៃនេះនឹងឡើងថ្លៃពិតប្រាកដ» គឺជា៖",
    "Future prices are never guaranteed. This applies to every client.":
        "តម្លៃនាពេលអនាគតមិនដែលត្រូវបានធានាឡើយ។ ចំណុចនេះអនុវត្តចំពោះអតិថិជនគ្រប់រូប។",
    "With a German or European client, you emphasize:":
        "ជាមួយអតិថិជនអាល្លឺម៉ង់ ឬអឺរ៉ុប អ្នកសង្កត់ធ្ងន់លើ៖",
    "They respond to logic and precision, not lifestyle words.":
        "ពួកគេឆ្លើយតបនឹងតក្កវិជ្ជា និងភាពជាក់លាក់ មិនមែនពាក្យអួតអាងបែបរបៀបរស់នៅឡើយ។",
    "Write the exact words you would use to explain net yield to a Japanese investor who has never owned property outside Japan.":
        "សរសេរពាក្យពិតប្រាកដដែលអ្នកនឹងប្រើដើម្បីពន្យល់ពីទិន្នផលសុទ្ធដល់វិនិយោគិនជប៉ុនដែលមិនធ្លាប់កាន់កាប់អចលនទ្រព្យនៅក្រៅប្រទេសជប៉ុនពីមុនមក។",
    "The same facts in two tones":
        "ការពិតដដែលក្នុងទឹកដមសំឡេងពីរ",
    "Say the same facts to a Japanese investor, then to a German investor. The tone changes. The facts don't.":
        "ប្រាប់ការពិតដដែលទៅកាន់វិនិយោគិនជប៉ុន រួចទៅកាន់វិនិយោគិនអាល្លឺម៉ង់។ ទឹកដមសំឡេងផ្លាស់ប្តូរ ប៉ុន្តែការពិតមិនផ្លាស់ប្តូរឡើយ។",
    "Same standard, different tone. What changed, and what stayed exactly the same?":
        "ស្តង់ដារដូចគ្នា ទឹកដមសំឡេងខុសគ្នា។ តើអ្វីដែលបានផ្លាស់ប្តូរ ហើយអ្វីដែលនៅរក្សាដដែលឥតប្រែប្រួល?",
    "The Japanese client needed safety first. The German client wanted the complete numbers at once. Neither got a sales pitch. Both got the same honest standard, delivered differently.":
        "អតិថិជនជប៉ុនត្រូវការសុវត្ថិភាពជាចម្បង។ អតិថិជនអាល្លឺម៉ង់ចង់បានតួលេខពេញលេញភ្លាមៗ។ គ្មានអ្នកណាទទួលបានការលក់បញ្ចុះបញ្ចូលឡើយ។ អ្នកទាំងពីរទទួលបានស្តង់ដារស្មោះត្រង់ដូចគ្នា គ្រាន់តែបង្ហាញតាមរបៀបខុសគ្នាប៉ុណ្ណោះ។",
    "Clients rarely say \"I'm ready to buy.\" They show it. Reading these signals correctly is one of the most valuable advisory skills.":
        "អតិថិជនកម្រនិយាយថា «ខ្ញុំរួចរាល់ដើម្បីទិញហើយ» ណាស់។ ពួកគេបង្ហាញវា។ ការអានសញ្ញាទាំងនេះបានត្រឹមត្រូវ គឺជាជំនាញប្រឹក្សាដ៏មានតម្លៃបំផុតមួយ។",
    "Curiosity beats pressure, every time":
        "ការចង់ដឹងចង់យល់ឈ្នះការដាក់សម្ពាធ គ្រប់ពេលវេលា",
    "An unsure client is not a lost client. Pushing will lose them; curiosity won't.":
        "អតិថិជនដែលមិនច្បាស់លាស់ មិនមែនជាអតិថិជនដែលបាត់បង់នោះទេ។ ការរុញច្រាននឹងធ្វើឱ្យបាត់បង់ពួកគេ ប៉ុន្តែការចង់ដឹងចង់យល់ដោយស្មោះត្រង់នឹងមិនធ្វើឱ្យបាត់បង់ពួកគេឡើយ។",
    "A client who is unsure is not a lost client. Pushing past the hesitation will lose them.":
        "អតិថិជនដែលមិនទាន់ច្បាស់ មិនមែនជាអតិថិជនដែលបាត់បង់នោះទេ។ ការរុញច្រានរំលងការស្ទាក់ស្ទើរទើបធ្វើឱ្យបាត់បង់ពួកគេ។"
})

with open("tools/translations/group2_translated.json", "w", encoding="utf-8") as f:
    json.dump(t2, f, ensure_ascii=False, indent=2)

print(f"Final Group 2 translations: {len(t2)} entries")
