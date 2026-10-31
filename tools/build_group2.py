import json

translations = {
    # L16: The advisor mindset
    "Understand what separates a trusted advisor from a salesperson":
        "យល់ដឹងពីអ្វីដែលបែងចែកទីប្រឹក្សាដែលគួរឱ្យទុកចិត្តពីអ្នកលក់",
    "Know the trust-building order for a first meeting":
        "ដឹងពីលំដាប់លំដោយនៃការកសាងការទុកចិត្តសម្រាប់ការប្រជុំដំបូង",
    "Avoid the 5 most common mistakes new agents make":
        "ជៀសវាងកំហុសទូទៅទាំង ៥ ដែលភ្នាក់ងារថ្មីតែងតែប្រព្រឹត្ត",
    "The mindset shift": "ការផ្លាស់ប្តូរផ្នត់គំនិត",
    "Calm questions build more trust than talking":
        "សំណួរដែលស្ងប់ស្ងាត់កសាងការទុកចិត្តបានច្រើនជាងការនិយាយ",
    "Ask more than you tell. Explain risk before return. That calm approach builds trust.":
        "សួរឱ្យច្រើនជាងប្រាប់។ ពន្យល់ពីហានិភ័យមុនផលចំណេញ។ វិធីសាស្ត្រស្ងប់ស្ងាត់នោះកសាងការទុកចិត្ត។",
    "Most agents try to impress a client by showing what they know. Professional agents do the opposite. They ask more than they tell. They explain risk before return. They say \"this project might not be right for you\" and mean it. That calm, patient approach is what builds trust.":
        "ភ្នាក់ងារភាគច្រើនព្យាយាមធ្វើឱ្យអតិថិជនចាប់អារម្មណ៍ដោយការបង្ហាញអ្វីដែលពួកគេដឹង។ ភ្នាក់ងារអាជីពធ្វើផ្ទុយពីនេះ។ ពួកគេសួរច្រើនជាងប្រាប់។ ពួកគេពន្យល់ពីហានិភ័យមុនផលចំណេញ។ ពួកគេនិយាយថា «គម្រោងនេះប្រហែលជាមិនសមស្របនឹងលោកអ្នកទេ» ហើយមានន័យពិតចេញពីចិត្ត។ វិធីសាស្ត្រស្ងប់ស្ងាត់ និងអត់ធ្មត់នោះហើយជាអ្វីដែលកសាងការទុកចិត្ត។",
    "Listen first": "ស្តាប់ជាមុនសិន",
    "Understand the client before showing anything":
        "យល់ពីអតិថិជនជាមុនសិន មុនពេលបង្ហាញអ្វីៗទាំងអស់",
    "Risk before return": "ហានិភ័យមុនផលចំណេញ",
    "Name the downside before the upside":
        "ប្រាប់ពីគុណវិបត្តិមុនគុណសម្បត្តិ",
    "Show 2 or 3 options": "បង្ហាញជម្រើស ២ ឬ ៣",
    "With a reason for each one": "ជាមួយហេតុផលសម្រាប់ជម្រើសនីមួយៗ",
    "No pressure": "មិនដាក់សម្ពាធ",
    "Never force a decision in the first meeting":
        "កុំបង្ខំការសម្រេចចិត្តក្នុងការប្រជុំដំបូងឱ្យសោះ",
    "Written follow-up": "ការតាមដានជាលាយលក្ខណ៍អក្សរ",
    "A same-day summary, always": "សេចក្តីសង្ខេបក្នុងថ្ងៃដដែល ជានិច្ចកាល",
    "The 5 mistakes": "កំហុសទាំង ៥",
    "What destroys trust instantly": "អ្វីដែលបំផ្លាញការទុកចិត្តភ្លាមៗ",
    "Five common habits that damage your credibility. None is acceptable.":
        "ទម្លាប់ទូទៅ ៥ ដែលបំផ្លាញភាពគួរឱ្យទុកចិត្តរបស់អ្នក។ គ្មានទម្លាប់ណាមួយអាចទទួលយកបានឡើយ។",
    "These five habits damage your credibility with a client. Each one is common. None of them is acceptable for a professional.":
        "ទម្លាប់ទាំង ៥ នេះបំផ្លាញភាពគួរឱ្យទុកចិត្តរបស់អ្នកជាមួយអតិថិជន។ នីមួយៗសុទ្ធតែជារឿងទូទៅ ប៉ុន្តែគ្មានមួយណាអាចទទួលយកបានសម្រាប់អ្នកអាជីពឡើយ។",
    "Calling gross yield net yield": "ការហៅទិន្នផលដុលថាជាទិន្នផលសុទ្ធ",
    "Always show the net figure. Gross yield leaves out the real costs the client will pay.":
        "បង្ហាញតួលេខសុទ្ធជានិច្ច។ ទិន្នផលដុលមិនបានរាប់បញ្ចូលការចំណាយពិតប្រាកដដែលអតិថិជនត្រូវបង់នោះទេ។",
    "Say the word \"net\" every time you say a yield number.":
        "និយាយពាក្យ «សុទ្ធ» គ្រប់ពេលដែលអ្នកនិយាយតួលេខទិន្នផល។",
    "Promising future prices": "ការសន្យាតម្លៃនាពេលអនាគត",
    "\"This will definitely go up\" or \"guaranteed rental income\" damage your credibility. No one can promise what a market will do.":
        "«តម្លៃនេះនឹងឡើងថ្លៃពិតប្រាកដ» ឬ «ធានាប្រាក់ចំណូលពីការជួល» បំផ្លាញភាពគួរឱ្យទុកចិត្តរបស់អ្នក។ គ្មាននរណាម្នាក់អាចសន្យាពីអ្វីដែលទីផ្សារនឹងធ្វើនោះឡើយ។",
    "Replace any guarantee with: \"Here is what the data shows.\"":
        "ជំនួសរាល់ការធានាដោយឃ្លា៖ «នេះជាអ្វីដែលទិន្នន័យបង្ហាញ។»",
    "Creating false urgency": "ការបង្កើតភាពបន្ទាន់មិនពិត",
    "\"Only 2 units left\" or \"the price goes up tomorrow\" works once, then destroys trust for good. Professionals never use these tactics.":
        "«សល់តែ ២ យូនីតទៀតប៉ុណ្ណោះ» ឬ «តម្លៃនឹងឡើងនៅថ្ងៃស្អែក» អាចដំណើរការបានតែម្តងប៉ុណ្ណោះ បន្ទាប់មកវានឹងបំផ្លាញការទុកចិត្តរហូត។ អ្នកអាជីពមិនដែលប្រើវិធីសាស្ត្រទាំងនេះឡើយ។",
    "If you feel the urge to create urgency, don't. Let the facts speak.":
        "ប្រសិនបើអ្នកចង់បង្កើតភាពបន្ទាន់ សូមកុំធ្វើវា។ ទុកឱ្យការពិតជាអ្នកនិយាយ។",
    "Showing projects too early": "ការបង្ហាញគម្រោងលឿនពេក",
    "Leading with a project before you understand the client is what a volume salesperson does, not an advisor.":
        "ការផ្តោតលើគម្រោងមុនពេលអ្នកយល់ពីអតិថិជន គឺជាអ្វីដែលអ្នកលក់សម្រុកបរិមាណធ្វើ មិនមែនជាទីប្រឹក្សាឡើយ។",
    "Ask at least 2 qualifying questions before you show any project.":
        "សួរសំណួរវាយតម្លៃយ៉ាងហោចណាស់ ២ សំណួរ មុនពេលអ្នកបង្ហាញគម្រោងណាមួយ។",
    "Skipping the written follow-up": "ការរំលងការតាមដានជាលាយលក្ខណ៍អក្សរ",
    "A conversation is forgotten. A written summary shows professionalism and gives the client something to check later.":
        "ការសន្ទនានឹងត្រូវភ្លេច។ សេចក្តីសង្ខេបជាលាយលក្ខណ៍អក្សរបង្ហាញពីវិជ្ជាជីវៈ និងផ្តល់អ្វីមួយឱ្យអតិថិជនពិនិត្យមើលនៅពេលក្រោយ។",
    "Send it the same day. Every time.": "ផ្ញើវាក្នុងថ្ងៃដដែល។ គ្រប់ពេលវេលា។",
    "What is the professional approach to a first meeting?":
        "តើអ្វីជាវិធីសាស្ត្រវិជ្ជាជីវៈសម្រាប់ការប្រជុំលើកដំបូង?",
    "Listen, assess, match. This order never changes.":
        "ស្តាប់, វាយតម្លៃ, ផ្គូផ្គង។ លំដាប់នេះមិនដែលផ្លាស់ប្តូរឡើយ។",
    "A client asks you to guarantee an 8% return. What do you do?":
        "អតិថិជនសុំឱ្យអ្នកធានាផលចំណេញ ៨%។ តើអ្នកធ្វើដូចម្តេច?",
    "Never guarantee a return. Explaining why honestly builds trust, not resistance.":
        "កុំធានាផលចំណេញឱ្យសោះ។ ការពន្យល់ពីហេតុផលដោយស្មោះត្រង់កសាងការទុកចិត្ត មិនមែនការរារែកឡើយ។",
    "Why is a same-day written follow-up required?":
        "ហេតុអ្វីបានជាតម្រូវឱ្យមានការតាមដានជាលាយលក្ខណ៍អក្សរក្នុងថ្ងៃដដែល?",
    "It confirms what you discussed and the risks you disclosed, and gives the client something to check later.":
        "វាបញ្ជាក់ពីអ្វីដែលអ្នកបានពិភាក្សា និងហានិភ័យដែលអ្នកបានបង្ហាញ ហើយផ្តល់ឱ្យអតិថិជននូវអ្វីមួយដើម្បីផ្ទៀងផ្ទាត់នៅពេលក្រោយ។",
    "Which mistake is most likely to lose a serious investor for good?":
        "តើកំហុសមួយណាដែលងាយនឹងបាត់បង់វិនិយោគិនពិតប្រាកដជារៀងរហូត?",
    "False urgency works once, then destroys trust. A serious investor sees the tactic immediately.":
        "ភាពបន្ទាន់មិនពិតដំណើរការបានតែម្តង រួចបំផ្លាញការទុកចិត្ត។ វិនិយោគិនពិតប្រាកដមើលធ្លុះនូវល្បិចនេះភ្លាមៗ។",
    "Think of a time you felt respected and not sold to. What did that person do differently, and how can you do the same?":
        "គិតពីគ្រាមួយដែលអ្នកមានអារម្មណ៍ថាទទួលបានការគោរព និងមិនមែនត្រូវគេលក់ឱ្យ។ តើម្នាក់នោះបានធ្វើអ្វីខុសប្លែក ហើយតើអ្នកអាចធ្វើដូចគ្នាដោយរបៀបណា?",
    "Starting a first meeting with a new client":
        "ការចាប់ផ្តើមការប្រជុំដំបូងជាមួយអតិថិជនថ្មី",
    "Build trust with questions, not by talking.":
        "កសាងការទុកចិត្តតាមរយៈសំណួរ មិនមែនតាមរយៈការនិយាយនោះឡើយ។",
    "The agent asked four questions before naming a single project. Did it feel natural, or slow?":
        "ភ្នាក់ងារបានសួរសំណួរចំនួន ៤ មុនពេលលើកឡើងពីគម្រោងណាមួយ។ តើវាមានអារម្មណ៍ធម្មជាតិ ឬយឺត?",
    "A good advisor asks more questions than a salesperson would think of. Every question delays the pitch, and that delay is what builds trust.":
        "ទីប្រឹក្សាដ៏ល្អសួរសំណួរច្រើនជាងអ្វីដែលអ្នកលក់អាចគិតដល់។ រាល់សំណួរពន្យារពេលការលក់ ហើយការពន្យារពេលនោះហើយដែលកសាងការទុកចិត្ត។",

    # L17: Qualifying clients correctly
    "Know the 4 things you must find out about every client":
        "ដឹងពី ៤ យ៉ាងដែលអ្នកត្រូវស្វែងយល់អំពីអតិថិជនគ្រប់រូប",
    "Qualify a client in under 10 minutes without it feeling like an interview":
        "វាយតម្លៃអតិថិជនក្នុងរយៈពេលក្រោម ១០ នាទីដោយមិនឱ្យមានអារម្មណ៍ដូចជាការសម្ភាសន៍",
    "Know which questions reveal the most, and why":
        "ដឹងថាសំណួរណាដែលបង្ហាញព័ត៌មានច្រើនបំផុត និងហេតុផល",
    "Why qualifying matters": "ហេតុអ្វីការវាយតម្លៃអតិថិជនមានសារៈសំខាន់",
    "Showing the wrong project is worse than showing nothing":
        "ការបង្ហាញគម្រោងខុសគឺអាក្រក់ជាងការមិនបង្ហាញអ្វីសោះ",
    "The wrong project is a failure, even if the client buys it. Find out four things first.":
        "គម្រោងខុសគឺជាការបរាជ័យ ទោះបីជាអតិថិជនទិញវាក៏ដោយ។ ត្រូវស្វែងយល់ ៤ យ៉ាងជាមុនសិន។",
    "Recommending the wrong project is a failure, even if the client buys it. It creates an unhappy client, a bad review and no referrals. Qualifying protects the client and your reputation. Find out four things.":
        "ការណែនាំគម្រោងខុសគឺជាការបរាជ័យ ទោះបីជាអតិថិជនទិញវាក៏ដោយ។ វានឹងបង្កើតអតិថិជនមិនសប្បាយចិត្ត ការវាយតម្លៃអាក្រក់ និងគ្មានការណែនាំបន្ត។ ការវាយតម្លៃការពារអតិថិជន និងកេរ្តិ៍ឈ្មោះរបស់អ្នក។ ស្វែងយល់ ៤ យ៉ាងជាមុនសិន។",
    "The questions": "សំណួរ",
    "Open questions, not closed ones": "សំណួរបើក មិនមែនសំណួរបិទទេ",
    "Ask open questions. They sound like curiosity, not an interrogation.":
        "សួរសំណួរបើក។ វាស្តាប់ទៅដូចជាការចង់ដឹងចង់យល់ មិនមែនជាការសួរចម្លើយឡើយ។",
    "Good qualifying questions sound like curiosity, not an interrogation. How you ask matters as much as what you ask.":
        "សំណួរវាយតម្លៃដ៏ល្អស្តាប់ទៅដូចជាការចង់ដឹងចង់យល់ មិនមែនជាការសួរចម្លើយឡើយ។ របៀបដែលអ្នកសួរគឺសំខាន់ដូចគ្នានឹងអ្វីដែលអ្នកសួរដែរ។",
    "About their goal": "អំពីគោលដៅរបស់ពួកគេ",
    "\"What do you hope this investment gives you, over 3 years and over 10 years?\" The gap between the two answers tells you a lot.":
        "«តើលោកអ្នកសង្ឃឹមថានឹងទទួលបានអ្វីពីការវិនិយោគនេះ ក្នុងរយៈពេល ៣ ឆ្នាំ និង ១០ ឆ្នាំ?» គម្លាតរវាងចម្លើយទាំងពីរប្រាប់អ្នកបានយ៉ាងច្រើន។",
    "Ask about both time frames, not just one.":
        "សួរអំពីពេលវេលាទាំងពីរ មិនមែនត្រឹមតែមួយនោះឡើយ។",
    "About timeline": "អំពីពេលវេលាកំណត់",
    "\"If you found the right option today, what would need to happen before you could go ahead?\" This reveals hidden obstacles: a visa, money, family, other plans.":
        "«ប្រសិនបើលោកអ្នករកឃើញជម្រើសត្រឹមត្រូវថ្ងៃនេះ តើត្រូវការអ្វីខ្លះកើតឡើង មុនពេលលោកអ្នកអាចបន្តទៅមុខបាន?» សំណួរនេះបង្ហាញពីឧបសគ្គលាក់កំបាំង៖ ទិដ្ឋាការ ប្រាក់កាស គ្រួសារ ឬគម្រោងផ្សេងទៀត។",
    "Listen for anything that sounds like a real blocker, and deal with it early.":
        "ស្តាប់រាល់ចំណុចណាដែលស្តាប់ទៅដូចជាឧបសគ្គពិតប្រាកដ ហើយដោះស្រាយវាឱ្យបានឆាប់។",
    "About budget": "អំពីថវិកា",
    "\"What range are you working with, and is there room if the right option comes up?\"":
        "«តើលោកអ្នកកំពុងសម្លឹងមើលកម្រិតថវិកាប្រហែលប៉ុន្មាន ហើយតើអាចបត់បែនបានទេ ប្រសិនបើជួបជម្រើសដែលស័ក្តិសមបំផុត?»",
    "Ask about flexibility. Don't assume the first number is final.":
        "សួរអំពីភាពបត់បែន។ កុំសន្មតថាតួលេខដំបូងគឺជាតួលេខចុងក្រោយឱ្យសោះ។",
    "About risk": "អំពីហានិភ័យ",
    "\"What would make this investment a mistake for you?\" It is the most honest question you can ask, and it shows real risk tolerance at once.":
        "«តើអ្វីដែលធ្វើឱ្យការវិនិយោគនេះក្លាយជាកំហុសឆ្គងសម្រាប់លោកអ្នក?» វាជាសំណួរស្មោះត្រង់បំផុតដែលអ្នកអាចសួរបាន ហើយវាបង្ហាញពីកម្រិតទទួលយកហានិភ័យពិតប្រាកដភ្លាមៗ។",
    "Ask it word for word. Don't soften it.":
        "សួរវាពាក្យមួយៗឱ្យចំ។ កុំបន្ទន់សំណួរនេះឡើយ។",
    "Warning signs": "សញ្ញាព្រមាន",
    "Know when to slow down, or step back":
        "ដឹងថាពេលណាត្រូវបន្ថយល្បឿន ឬដកថយ",
    "Not every client is right for you. Spot these signs early.":
        "មិនមែនអតិថិជនគ្រប់រូបសុទ្ធតែសមស្របនឹងអ្នកនោះទេ។ ចូរកត់សម្គាល់សញ្ញាទាំងនេះឱ្យបានឆាប់។",
    "Not every client is right for you. Seeing this quickly protects everyone's time.":
        "មិនមែនអតិថិជនគ្រប់រូបសុទ្ធតែសមស្របនឹងអ្នកនោះទេ។ ការដឹងរឿងនេះឆាប់រហ័សជួយការពារពេលវេលារបស់មនុស្សគ្រប់គ្នា។",
    "Unrealistic returns": "ការរំពឹងផលចំណេញដែលមិនប្រាកដនិយម",
    "\"I need a 15% net yield.\" If expectations don't match the market, realign them with data. If they won't adjust, they are not your client.":
        "«ខ្ញុំត្រូវការទិន្នផលសុទ្ធ ១៥%។» ប្រសិនបើការរំពឹងទុកមិនត្រូវគ្នានឹងទីផ្សារ សូមកែតម្រូវពួកគេដោយទិន្នន័យ។ ប្រសិនបើពួកគេមិនព្រមកែតម្រូវទេ ពួកគេមិនមែនជាអតិថិជនរបស់អ្នកឡើយ។",
    "Show real market data before you go any further.":
        "បង្ហាញទិន្នន័យទីផ្សារពិតប្រាកដ មុនពេលអ្នកបន្តទៅមុខទៀត។",
    "Rushed urgency": "ភាពបន្ទាន់ប្រញាប់ប្រញាល់",
    "\"I must buy this week.\" Urgency without information points to a poor decision, not a buying signal.":
        "«ខ្ញុំត្រូវតែទិញក្នុងសប្តាហ៍នេះ។» ភាពបន្ទាន់ដោយគ្មានព័ត៌មានគ្រប់គ្រាន់បង្ហាញពីការសម្រេចចិត្តខ្សោយ មិនមែនជាសញ្ញាទិញនោះឡើយ។",
    "Slow the pace down. Ask what is driving the rush.":
        "បន្ថយល្បឿន។ សួរថាតើអ្វីជាមូលហេតុជំរុញឱ្យប្រញាប់បែបនេះ។",
    "Nominee requests": "ការស្នើសុំអ្នកឈរឈ្មោះជំនួស",
    "A client who wants to hold property in a Cambodian national's name must be stopped. It is a legal risk no professional agent supports.":
        "អតិថិជនដែលចង់កាន់កាប់អចលនទ្រព្យជាឈ្មោះជនជាតិខ្មែរត្រូវតែបញ្ឈប់។ វាជាហានិភ័យផ្លូវច្បាប់ដែលគ្មានភ្នាក់ងារអាជីពណាគាំទ្រឡើយ។",
    "Explain the risk clearly, then the legal routes: a licensed trust, or a company at least 51% Cambodian-owned, set up with an independent lawyer.":
        "ពន្យល់ពីហានិភ័យឱ្យច្បាស់ រួចបង្ហាញផ្លូវច្បាប់៖ ក្រុមហ៊ុនបរធនបាលកិច្ចដែលមានអាជ្ញាប័ណ្ណ ឬក្រុមហ៊ុនដែលមានភាគហ៊ុនខ្មែរយ៉ាងតិច ៥១% ដែលរៀបចំឡើងជាមួយមេធាវីឯករាជ្យ។",
    "A client says \"I need a 15% net yield.\" What do you do?":
        "អតិថិជនម្នាក់និយាយថា «ខ្ញុំត្រូវការទិន្នផលសុទ្ធ ១៥%។» តើអ្នកធ្វើដូចម្តេច?",
    "Realign calmly, with data: 15% net is not realistic in Phnom Penh today. If they won't adjust, they are not a fit.":
        "កែតម្រូវដោយស្ងប់ស្ងាត់ជាមួយទិន្នន័យ៖ ទិន្នផលសុទ្ធ ១៥% គឺមិនប្រាកដនិយមនៅភ្នំពេញសព្វថ្ងៃនេះទេ។ ប្រសិនបើពួកគេមិនព្រមកែតម្រូវទេ ពួកគេមិនសមស្របឡើយ។",
    "Which question shows a client's real risk tolerance best?":
        "តើសំណួរមួយណាដែលបង្ហាញពីកម្រិតទទួលយកហានិភ័យពិតប្រាកដរបស់អតិថិជនបានល្អបំផុត?",
    "It is open and personal. It brings out fears and deal-breakers that no closed question can.":
        "វាជាសំណួរបើក និងជាក់លាក់។ វាទាញចេញនូវការភ័យខ្លាច និងចំណុចមិនអាចទទួលយកបាន ដែលគ្មានសំណួរបិទណាអាចធ្វើបានឡើយ។",
    "A client asks you to set up a Cambodian nominee to hold a villa for them. What do you do?":
        "អតិថិជនសុំឱ្យអ្នករៀបចំអ្នកឈរឈ្មោះជំនួសជនជាតិខ្មែរដើម្បីកាន់កាប់វីឡាឱ្យពួកគេ។ តើអ្នកធ្វើដូចម្តេច?",
    "A professional never supports nominee structures. Explain the risk, then the legal routes: a licensed trust or a majority-Cambodian company, with a lawyer.":
        "អ្នកអាជីពមិនដែលគាំទ្ររចនាសម្ព័ន្ធអ្នកឈរឈ្មោះជំនួសឡើយ។ ពន្យល់ពីហានិភ័យ រួចបង្ហាញផ្លូវច្បាប់៖ ក្រុមហ៊ុនបរធនបាលកិច្ច ឬក្រុមហ៊ុនដែលមានភាគហ៊ុនខ្មែរភាគច្រើន ជាមួយមេធាវី។",
    "What does asking about a 3-year and a 10-year goal show you?":
        "តើការសួរអំពីគោលដៅ ៣ ឆ្នាំ និង ១០ ឆ្នាំបង្ហាញអ្វីខ្លះដល់អ្នក?",
    "Income now or security later: the gap shows what the client really cares about.":
        "ចំណូលឥឡូវ ឬសុវត្ថិភាពពេលក្រោយ៖ គម្លាតនោះបង្ហាញពីអ្វីដែលអតិថិជនយកចិត្តទុកដាក់ពិតប្រាកដ។",
    "Think of a conversation where you didn't understand what the client really wanted. Which questions would you ask differently now?":
        "គិតពីការសន្ទនាមួយដែលអ្នកមិនបានយល់ពីអ្វីដែលអតិថិជនចង់បានពិតប្រាកដ។ តើសំណួរណាខ្លះដែលអ្នកនឹងសួរខុសពីមុននៅពេលនេះ?",
    "A full qualifying conversation in under 10 minutes":
        "ការសន្ទនាវាយតម្លៃពេញលេញក្នុងរយៈពេលក្រោម ១០ នាទី",
    "Cover all four areas in a natural order, not as a checklist.":
        "គ្របដណ្តប់ទាំង ៤ ផ្នែកតាមលំដាប់ធម្មជាតិ មិនមែនដូចជាបញ្ជីផ្ទៀងផ្ទាត់ឡើយ។",
    "Did the agent correct the yield mix-up calmly, without embarrassing the client? Did it feel like a conversation?":
        "តើភ្នាក់ងារបានកែតម្រូវការយល់ច្រឡំលើទិន្នផលដោយស្ងប់ស្ងាត់ ដោយមិនធ្វើឱ្យអតិថិជនខ្មាសគេដែរឬទេ? តើវាមានអារម្មណ៍ដូចជាការសន្ទនាដែរឬទេ?",
    "Correct a wrong number at once, gently, with data. Never let a wrong number pass.":
        "កែតម្រូវតួលេខខុសភ្លាមៗ ដោយសុភាព និងជាមួយទិន្នន័យ។ កុំបណ្តោយឱ្យតួលេខខុសកន្លងផុតទៅឱ្យសោះ។",

    # L18: The advisory conversation flow
    "Know the 5-stage advisory conversation":
        "ដឹងពីដំណាក់កាលទាំង ៥ នៃការសន្ទនាប្រឹក្សា",
    "Know what to say at each stage, and what never to say":
        "ដឹងពីអ្វីដែលត្រូវនិយាយនៅដំណាក់កាលនីមួយៗ និងអ្វីដែលមិនត្រូវនិយាយដាច់ខាត",
    "Move through the stages naturally, without sounding scripted":
        "ឆ្លងកាត់ដំណាក់កាលទាំងឡាយដោយធម្មជាតិ ដោយមិនឱ្យស្តាប់ទៅដូចជាអានតាមអត្ថបទ",
    "The framework": "ក្របខ័ណ្ឌការងារ",
    "Five stages, every client, every time":
        "ប្រាំដំណាក់កាល គ្រប់អតិថិជន គ្រប់ពេលវេលា",
    "Five stages, always in this order. Risks come before options.":
        "ប្រាំដំណាក់កាល ជានិច្ចកាលតាមលំដាប់នេះ។ ហានិភ័យមកមុនជម្រើស។",
    "Every professional conversation follows the same five stages. The content changes, but the order does not.":
        "រាល់ការសន្ទនាអាជីពតែងតែអនុវត្តតាម ៥ ដំណាក់កាលដូចគ្នានេះ។ ខ្លឹមសារផ្លាស់ប្តូរ ប៉ុន្តែលំដាប់មិនផ្លាស់ប្តូរឡើយ។",
    "Open": "បើកការសន្ទនា",
    "Establish calm, state your name and role, and agree the focus":
        "បង្កើតភាពស្ងប់ស្ងាត់ ប្រាប់ឈ្មោះ និងតួនាទីរបស់អ្នក រួចឯកភាពលើចំណុចផ្តោត",
    "Qualify": "វាយតម្លៃ",
    "Four areas: goal, timeline, budget and risk. Do not skip risk.":
        "បួនផ្នែក៖ គោលដៅ ពេលវេលា ថវិកា និងហានិភ័យ។ កុំរំលងហានិភ័យឱ្យសោះ។",
    "Present": "បង្ហាញជម្រើស",
    "Two or three options, matched to the client, with a clear reason for each":
        "ជម្រើសពីរ ឬបី ដែលសមស្របនឹងអតិថិជន ជាមួយហេតុផលច្បាស់លាស់សម្រាប់ជម្រើសនីមួយៗ",
    "Check": "ត្រួតពិនិត្យ",
    "Test how the client feels: \"How does that compare with what you were thinking?\"":
        "ស្ទង់មើលអារម្មណ៍អតិថិជន៖ «តើចំណុចនោះយ៉ាងណាដែរ បើប្រៀបធៀបនឹងអ្វីដែលលោកអ្នកកំពុងគិត?»",
    "Next Step": "ជំហានបន្ទាប់",
    "One clear, agreed action: a site visit, a call or documents sent":
        "សកម្មភាពច្បាស់លាស់មួយដែលបានព្រមព្រៀងគ្នា៖ ការចុះមើលទីតាំង ការហៅទូរសព្ទ ឬការផ្ញើឯកសារ",
    "Stage by stage": "ដំណាក់កាលម្តងមួយៗ",
    "What to say, and what not to say": "អ្វីដែលត្រូវនិយាយ និងអ្វីដែលមិនត្រូវនិយាយ",
    "Stage 1: Open": "ដំណាក់កាលទី ១៖ បើកការសន្ទនា",
    "\"Thank you for making time today. My goal is to understand what you're looking for and give you an honest view of the market. How does that sound?\"":
        "«អរគុណសម្រាប់ពេលវេលារបស់លោកអ្នកថ្ងៃនេះ។ គោលដៅរបស់ខ្ញុំគឺស្វែងយល់ពីអ្វីដែលលោកអ្នកកំពុងស្វែងរក និងផ្តល់នូវទិដ្ឋភាពទីផ្សារដ៏ស្មោះត្រង់មួយ។ តើលោកអ្នកយល់យ៉ាងណាដែរ?»",
    "Never open with a brochure or project pitch":
        "កុំបើកការសន្ទនាជាមួយខិត្តប័ណ្ណ ឬការលក់គម្រោងឱ្យសោះ",
    "Stage 2: Qualify": "ដំណាក់កាលទី ២៖ វាយតម្លៃ",
    "\"What would make this investment a mistake for you?\"":
        "«តើអ្វីដែលធ្វើឱ្យការវិនិយោគនេះក្លាយជាកំហុសឆ្គងសម្រាប់លោកអ្នក?»",
    "Never guess what a client wants. Ask until you know.":
        "កុំទាយអ្វីដែលអតិថិជនចង់បានឱ្យសោះ។ សួរសំណួររហូតដល់អ្នកដឹងច្បាស់។",
    "Stage 3: Present": "ដំណាក់កាលទី ៣៖ បង្ហាញជម្រើស",
    "\"Based on what you've told me, there are two projects worth considering. Here is the first, and here is the trade-off.\"":
        "«ផ្អែកលើអ្វីដែលលោកអ្នកបានប្រាប់ខ្ញុំ មានគម្រោងពីរដែលគួរពិចារណា។ នេះជាគម្រោងទីមួយ ហើយនេះជាចំណុចដែលត្រូវថ្លឹងថ្លែង។»",
    "Always name a trade-off. No property is perfect.":
        "ត្រូវលើកឡើងពីចំណុចថ្លឹងថ្លែងជានិច្ច។ គ្មានអចលនទ្រព្យណាដែលល្អឥតខ្ចោះនោះទេ។",
    "Stage 4: Check": "ដំណាក់កាលទី ៤៖ ត្រួតពិនិត្យ",
    "\"How does that compare with what you were thinking?\"":
        "«តើចំណុចនោះយ៉ាងណាដែរ បើប្រៀបធៀបនឹងអ្វីដែលលោកអ្នកកំពុងគិត?»",
    "Never assume agreement. Check before you move on.":
        "កុំសន្មតថាគេយល់ព្រមឱ្យសោះ។ ត្រួតពិនិត្យមើលសិន មុនពេលអ្នកបន្តទៅមុខ។",
    "Stage 5: Next Step": "ដំណាក់កាលទី ៥៖ ជំហានបន្ទាប់",
    "\"I will send you a summary of these two options today, with full cost sheets. Can we speak on Thursday at 2pm?\"":
        "«ខ្ញុំនឹងផ្ញើសេចក្តីសង្ខេបនៃជម្រើសទាំងពីរនេះជូនលោកអ្នកនៅថ្ងៃនេះ ជាមួយនឹងតារាងចំណាយពេញលេញ។ តើយើងអាចជជែកគ្នានៅថ្ងៃព្រហស្បតិ៍ វេលាម៉ោង ២ រសៀលបានទេ?»",
    "Specific time, specific action. Same day.":
        "ពេលវេលាជាក់លាក់ សកម្មភាពជាក់លាក់។ ក្នុងថ្ងៃដដែល។",
    "Transitions": "ការផ្លាស់ប្តូរដំណាក់កាល",
    "Moving smoothly between stages": "ការផ្លាស់ប្តូរដោយរលូនរវាងដំណាក់កាលនីមួយៗ",
    "Moving between stages smoothly": "ការផ្លាស់ប្តូររវាងដំណាក់កាលនីមួយៗដោយរលូន",
    "From Qualify to Present": "ពីការវាយតម្លៃ ទៅកាន់ការបង្ហាញជម្រើស",
    "\"Thank you. That gives me a clear picture. There are two options that fit what you've described. Can I walk you through the first one?\"":
        "«អរគុណច្រើន។ ព័ត៌មាននេះផ្តល់ឱ្យខ្ញុំនូវរូបភាពយ៉ាងច្បាស់។ មានជម្រើសពីរដែលសមស្របនឹងអ្វីដែលលោកអ្នកបានរៀបរាប់។ តើខ្ញុំអាចបង្ហាញលោកអ្នកពីជម្រើសទីមួយបានទេ?»",
    "From Present to Check": "ពីការបង្ហាញជម្រើស ទៅកាន់ការត្រួតពិនិត្យ",
    "\"Before I show the second option, what is your initial reaction to this one?\"":
        "«មុនពេលខ្ញុំបង្ហាញជម្រើសទីពីរ តើលោកអ្នកមានចំណាប់អារម្មណ៍ដំបូងយ៉ាងណាដែរចំពោះជម្រើសមួយនេះ?»",
    "From Check to Next Step": "ពីការត្រួតពិនិត្យ ទៅកាន់ជំហានបន្ទាប់",
    "\"It sounds like Option A is the stronger fit. The right next step is to visit the site together. What does your schedule look like this week?\"":
        "«ស្តាប់ទៅហាក់ដូចជាជម្រើស A សមស្របជាង។ ជំហានបន្ទាប់ដ៏ត្រឹមត្រូវ គឺការចុះទៅមើលទីតាំងផ្ទាល់ជាមួយគ្នា។ តើកាលវិភាគរបស់លោកអ្នកយ៉ាងណាដែរក្នុងសប្តាហ៍នេះ?»",
    "What comes after Presenting in the 5-stage conversation?":
        "តើអ្វីដែលមកបន្ទាប់ពីការបង្ហាញជម្រើសនៅក្នុងការសន្ទនា ៥ ដំណាក់កាល?",
    "Check comes immediately after Presenting: you test their reaction before doing anything else.":
        "ការត្រួតពិនិត្យមកភ្លាមៗបន្ទាប់ពីការបង្ហាញ៖ អ្នកស្ទង់មើលប្រតិកម្មរបស់ពួកគេ មុនពេលធ្វើអ្វីផ្សេងទៀត។",
    "Why must you name a trade-off when presenting an option?":
        "ហេតុអ្វីបានជាអ្នកត្រូវតែលើកឡើងពីចំណុចថ្លឹងថ្លែងនៅពេលបង្ហាញជម្រើសមួយ?",
    "Every property has a downside. Naming it shows you are advising, not selling.":
        "រាល់អចលនទ្រព្យសុទ្ធតែមានគុណវិបត្តិ។ ការប្រាប់វាបង្ហាញថាអ្នកកំពុងផ្តល់ដំបូន្មាន មិនមែនកំពុងលក់ឡើយ។",
    "What is the wrong way to end an advisory conversation?":
        "តើអ្វីជាវិធីខុសក្នុងការបញ្ចប់ការសន្ទនាប្រឹក្សា?",
    "\"Let me know what you think\" gives no next step and breaks your momentum.":
        "«ចាំលោកអ្នកគិតមើលសិនចុះ» មិនផ្តល់ជំហានបន្ទាប់អ្វីសោះ ហើយធ្វើឱ្យបាត់បង់សន្ទុះ។",
    "When moving from Qualify to Present, what must you do first?":
        "នៅពេលផ្លាស់ប្តូរពីការវាយតម្លៃទៅការបង្ហាញ តើអ្នកត្រូវធ្វើអ្វីមុនគេ?",
    "Summarizing what they said proves you listened, before you show anything.":
        "ការសង្ខេបអ្វីដែលពួកគេបាននិយាយបញ្ជាក់ថាអ្នកបានស្តាប់យ៉ាងយកចិត្តទុកដាក់ មុនពេលអ្នកបង្ហាញអ្វីៗទាំងអស់។",
    "Think of a conversation that drifted and had no clear next step. Which stage broke down, and how would you handle it today?":
        "គិតពីការសន្ទនាមួយដែលរសាត់អណ្តែត និងគ្មានជំហានបន្ទាប់ច្បាស់លាស់។ តើដំណាក់កាលណាដែលខូចខាត ហើយតើអ្នកនឹងដោះស្រាយវាយ៉ាងដូចម្តេចនៅថ្ងៃនេះ?",
    "Running a full 5-stage advisory conversation":
        "ការដំណើរការការសន្ទនាប្រឹក្សាពេញលេញទាំង ៥ ដំណាក់កាល",
    "Focus on clear transitions between each stage.":
        "ផ្តោតលើការផ្លាស់ប្តូរដំណាក់កាលឱ្យបានច្បាស់លាស់រវាងដំណាក់កាលនីមួយៗ។",
    "Did the agent check reactions after presenting, or push ahead to a close?":
        "តើភ្នាក់ងារបានត្រួតពិនិត្យប្រតិកម្មបន្ទាប់ពីការបង្ហាញ ឬព្យាយាមរុញទៅមុខដើម្បីបិទការលក់?",
    "Present, then check. Always in that order. Never present and push.":
        "បង្ហាញ រួចត្រួតពិនិត្យ។ ជានិច្ចកាលតាមលំដាប់នេះ។ កុំបង្ហាញហើយរុញច្រានឱ្យសោះ។",

    # L19: Language & communication standards
    "Know the exact language rules for yield, guarantees and risk":
        "ដឹងពីច្បាប់ភាសាជាក់លាក់សម្រាប់ទិន្នផល ការធានា និងហានិភ័យ",
    "Understand how your tone changes by client type":
        "យល់ដឹងពីរបៀបដែលទឹកដមសំឡេងរបស់អ្នកផ្លាស់ប្តូរតាមប្រភេទអតិថិជន",
    "Adjust your style without changing your standards":
        "កែសម្រួលរបៀបនិយាយរបស់អ្នកដោយមិនផ្លាស់ប្តូរស្តង់ដាររបស់អ្នកឡើយ",
    "Yield language": "ភាសាសម្រាប់ទិន្នផល",
    "Gross or net: say it clearly, every time":
        "ដុល ឬសុទ្ធ៖ និយាយឱ្យច្បាស់ គ្រប់ពេលវេលា",
    "Yield is the number most often used to mislead. Always say net yield.":
        "ទិន្នផលគឺជាតួលេខដែលគេច្រើនប្រើដើម្បីបំភ័ន្តបំផុត។ ត្រូវនិយាយទិន្នផលសុទ្ធជានិច្ច។",
    "Yield is the number clients care about most, and the number most often used to mislead. Every professional agent follows three rules with yield language.":
        "ទិន្នផលគឺជាតួលេខដែលអតិថិជនយកចិត្តទុកដាក់បំផុត ហើយក៏ជាតួលេខដែលគេច្រើនប្រើដើម្បីបំភ័ន្តបំផុតដែរ។ ភ្នាក់ងារអាជីពគ្រប់រូបអនុវត្តតាមច្បាប់ ៣ យ៉ាងក្នុងការប្រើប្រាស់ភាសាទិន្នផល។",
    "Always say: \"net yield, after management fees and vacancy\"":
        "ត្រូវនិយាយជានិច្ចថា៖ «ទិន្នផលសុទ្ធ បន្ទាប់ពីកាត់ថ្លៃគ្រប់គ្រង និងអត្រាបន្ទប់ទំនេរ»",
    "Never say: \"guaranteed return\" or \"you will get 8%\"":
        "កុំនិយាយឱ្យសោះថា៖ «ការធានាផលចំណេញ» ឬ «លោកអ្នកនឹងទទួលបាន ៨%»",
    "Always explain: gross yield minus costs equals net yield":
        "ត្រូវពន្យល់ជានិច្ចថា៖ ទិន្នផលដុល ដកការចំណាយ ស្មើនឹងទិន្នផលសុទ្ធ",
    "Banned words and phrases": "ពាក្យ និងឃ្លាដែលត្រូវបានហាមឃាត់",
    "Replace these immediately": "ជំនួសពាក្យទាំងនេះជាបន្ទាន់",
    "These phrases damage your credibility and create legal risk. Replace them today.":
        "ឃ្លាទាំងនេះបំផ្លាញភាពគួរឱ្យទុកចិត្តរបស់អ្នក និងបង្កើតហានិភ័យផ្លូវច្បាប់។ ត្រូវផ្លាស់ប្តូរវាចេញនៅថ្ងៃនេះ។",
    "\"Guaranteed\"": "«ធានា»",
    "Use instead: \"historically, similar units have achieved...\"":
        "ប្រើជំនួសវិញ៖ «ជាប្រវត្តិសាស្ត្រ យូនីតស្រដៀងគ្នានេះសម្រេចបាន…»",
    "\"Zero risk\"": "«គ្មានហានិភ័យទាល់តែសោះ»",
    "Use instead: \"the main risks to consider are...\"":
        "ប្រើជំនួសវិញ៖ «ហានិភ័យចម្បងដែលត្រូវពិចារណារួមមាន…»",
    "\"This price will definitely go up\"": "«តម្លៃនេះនឹងឡើងថ្លៃពិតប្រាកដ»",
    "Use instead: \"capital growth depends on market supply and infrastructure delivery\"":
        "ប្រើជំនួសវិញ៖ «កំណើនមូលធនអាស្រ័យលើការផ្គត់ផ្គង់ទីផ្សារ និងការអភិវឌ្ឍហេដ្ឋារចនាសម្ព័ន្ធ»",
    "\"Don't worry about the title\"": "«កុំបារម្ភពីរឿងប្លង់»",
    "Use instead: \"let me explain the title type and what it allows you to do\"":
        "ប្រើជំនួសវិញ៖ «ខ្ញុំសូមពន្យល់ពីប្រភេទប្លង់ និងសិទ្ធិដែលលោកអ្នកទទួលបាន»",
    "Adapting your tone": "ការកែសម្រួលទឹកដមសំឡេង",
    "Different clients, same standards": "អតិថិជនខុសគ្នា ស្តង់ដារដូចគ្នា",
    "Adjust your pace, evidence and formality to fit the client. Standards never change.":
        "កែសម្រួលល្បឿននិយាយ ភស្តុតាង និងកម្រិតផ្លូវការឱ្យសមស្របនឹងអតិថិជន។ ស្តង់ដារមិនដែលផ្លាស់ប្តូរឡើយ។",
    "Japanese clients": "អតិថិជនជប៉ុន",
    "Formal, calm, structured. Use printed numbers, avoid informal language, follow every protocol.":
        "ផ្លូវការ ស្ងប់ស្ងាត់ មានរចនាសម្ព័ន្ធ។ ប្រើប្រាស់តួលេខបោះពុម្ព ជៀសវាងភាសាមិនផ្លូវការ និងអនុវត្តតាមគ្រប់ពិធីការ។",
    "European clients": "អតិថិជនអឺរ៉ុប",
    "Direct, analytical, skeptical. Lead with data, admit the downsides, do not use sales language.":
        "ចំៗ បែបវិភាគ មានការសង្ស័យខ្ពស់។ ផ្តោតលើទិន្នន័យ ទទួលស្គាល់គុណវិបត្តិ និងកុំប្រើភាសាបញ្ចុះបញ្ចូលលក់។",
    "Local Khmer clients": "អតិថិជនខ្មែរក្នុងស្រុក",
    "Respectful, patient, relationship-focused. Involve the family, allow time, do not rush.":
        "គោរព អត់ធ្មត់ ផ្តោតលើទំនាក់ទំនង។ ចូលរួមជាមួយក្រុមគ្រួសារ ទុកពេលវេលាឱ្យ និងកុំប្រញាប់ប្រញាល់។",
    "Overseas Cambodians": "ខ្មែរនៅបរទេស",
    "Fast, clear, responsive. Provide remote documentation, video updates and fast replies.":
        "រហ័ស ច្បាស់លាស់ ឆ្លើយតបទាន់ចិត្ត។ ផ្តល់ឯកសារពីចម្ងាយ វីដេអូបច្ចុប្បន្នភាព និងការឆ្លើយតបរហ័ស។",
    "Which phrase is acceptable for a professional agent to use?":
        "តើឃ្លាណាដែលអាចទទួលយកបានសម្រាប់ភ្នាក់ងារអាជីពក្នុងការប្រើប្រាស់?",
    "\"Historically, similar units have achieved\" uses past data honestly, without promising the future.":
        "«ជាប្រវត្តិសាស្ត្រ យូនីតស្រដៀងគ្នានេះសម្រេចបាន» ប្រើប្រាស់ទិន្នន័យអតីតកាលដោយស្មោះត្រង់ ដោយមិនសន្យាពីអនាគតឡើយ។",
    "When talking to a European investor, what is the best approach?":
        "នៅពេលនិយាយជាមួយវិនិយោគិនអឺរ៉ុប តើវិធីសាស្ត្រណាដែលល្អបំផុត?",
    "European investors are analytical and skeptical of sales language. Data and trade-offs build trust.":
        "វិនិយោគិនអឺរ៉ុបចូលចិត្តការវិភាគ និងមានការសង្ស័យលើភាសាលក់។ ទិន្នន័យ និងចំណុចថ្លឹងថ្លែងជួយកសាងការទុកចិត្ត។",
    "What is the rule when you quote a yield figure?":
        "តើអ្វីជាច្បាប់នៅពេលអ្នកប្រាប់តួលេខទិន្នផល?",
    "Always state net yield and explain the costs that separate it from gross.":
        "ត្រូវបញ្ជាក់ទិន្នផលសុទ្ធជានិច្ច និងពន្យល់ពីការចំណាយដែលកាត់ចេញពីទិន្នផលដុល។",
    "How does your standard change when you adapt your tone for different clients?":
        "តើស្តង់ដាររបស់អ្នកផ្លាស់ប្តូរដូចម្តេច នៅពេលអ្នកកែសម្រួលទឹកដមសំឡេងសម្រាប់អតិថិជនខុសៗគ្នា?",
    "Your communication style changes to fit the client; your standards of honesty and care never do.":
        "របៀបនៃការប្រាស្រ័យទាក់ទងរបស់អ្នកផ្លាស់ប្តូរឱ្យសមស្របនឹងអតិថិជន ប៉ុន្តែស្តង់ដារនៃភាពស្មោះត្រង់ និងការយកចិត្តទុកដាក់មិនដែលផ្លាស់ប្តូរឡើយ។",
    "Look at the banned phrases. Which one have you used most often, and what will you say instead?":
        "ក្រឡេកមើលឃ្លាដែលត្រូវបានហាមឃាត់។ តើឃ្លាមួយណាដែលអ្នកធ្លាប់ប្រើញឹកញាប់បំផុត ហើយតើអ្នកនឹងនិយាយអ្វីជំនួសវិញ?",
    "Presenting yield and risk to a skeptical investor":
        "ការបង្ហាញទិន្នផល និងហានិភ័យដល់វិនិយោគិនដែលមានការសង្ស័យ",
    "Use exact, defensible language. Never say \"guaranteed\" or \"zero risk\".":
        "ប្រើភាសាជាក់លាក់ និងអាចការពារបាន។ កុំនិយាយថា «ធានា» ឬ «គ្មានហានិភ័យ» ឱ្យសោះ។",
    "Did the agent use any banned phrases? Did they say \"net\" every time they mentioned yield?":
        "តើភ្នាក់ងារបានប្រើឃ្លាហាមឃាត់ណាមួយដែរឬទេ? តើពួកគេបាននិយាយពាក្យ «សុទ្ធ» គ្រប់ពេលដែលលើកឡើងពីទិន្នផលដែរឬទេ?",
    "Banned words cost you trust immediately. Clean language protects your reputation.":
        "ពាក្យហាមឃាត់បំផ្លាញការទុកចិត្តរបស់អ្នកភ្លាមៗ។ ភាសាត្រឹមត្រូវការពារកេរ្តិ៍ឈ្មោះរបស់អ្នក។",

    # L20: Reading client signals
    "Tell a buying signal from a stall signal":
        "បែងចែកសញ្ញាចង់ទិញ ចេញពីសញ្ញាពន្យារពេល",
    "Respond to hesitation without pressure":
        "ឆ្លើយតបចំពោះការស្ទាក់ស្ទើរដោយមិនដាក់សម្ពាធ",
    "Know when to re-qualify a client who has gone quiet":
        "ដឹងថាពេលណាត្រូវវាយតម្លៃឡើងវិញចំពោះអតិថិជនដែលស្ងាត់ស្ងៀម",
    "Buying or stalling": "ចង់ទិញ ឬពន្យារពេល",
    "Read what a client is really saying":
        "អាននូវអ្វីដែលអតិថិជនចង់មានន័យពិតប្រាកដ",
    "Clients rarely say “I'm ready.” They show it. Learn to read the signals.":
        "អតិថិជនកម្រនឹងនិយាយថា «ខ្ញុំត្រៀមខ្លួនទិញហើយ» ណាស់។ ពួកគេបង្ហាញវា។ ចូររៀនអានសញ្ញាទាំងនោះ។",
    "Clients rarely say \"I'm ready to buy.\" They show it. Reading these signals correctly prevents you pushing too early or missing the moment to close.":
        "អតិថិជនកម្រនិយាយថា «ខ្ញុំរួចរាល់ដើម្បីទិញហើយ» ណាស់។ ពួកគេបង្ហាញវា។ ការអានសញ្ញាទាំងនេះបានត្រឹមត្រូវជួយការពារអ្នកកុំឱ្យរុញច្រានលឿនពេក ឬខកខានឱកាសបិទការលក់។",
    "Buying signals": "សញ្ញាចង់ទិញ",
    "Asking about details: payment plans, furniture packages, management contracts":
        "សួរអំពីព័ត៌មានលម្អិត៖ គម្រោងបង់ប្រាក់ កញ្ចប់គ្រឿងសង្ហារិម កិច្ចសន្យាគ្រប់គ្រង",
    "Involving others: bringing family, a lawyer or a business partner to the visit":
        "ការនាំអ្នកដទៃចូលរួម៖ នាំក្រុមគ្រួសារ មេធាវី ឬដៃគូអាជីវកម្មមកទស្សនាទីតាំង",
    "Forward-looking language: \"Where would the desk go?\" or \"When is handover?\"":
        "ភាសាសម្លឹងទៅអនាគត៖ «តើតុធ្វើការគួរដាក់នៅឯណា?» ឬ «តើប្រគល់ផ្ទះនៅពេលណា?»",
    "Handling objections directly: working through solutions rather than walking away":
        "ការដោះស្រាយការជំទាស់ដោយផ្ទាល់៖ ព្យាយាមរកដំណោះស្រាយ ជាជាងការដើរចេញ",
    "Stall signals": "សញ្ញាពន្យារពេល",
    "\"Send me everything by email\": often a polite way to end the conversation":
        "«ផ្ញើព័ត៌មានទាំងអស់តាមអ៊ីមែលមកខ្ញុំ»៖ ជាញឹកញាប់ជាវិធីគួរសមដើម្បីបញ្ចប់ការសន្ទនា",
    "Going quiet after prices: hesitation that hasn't been brought out into the open":
        "នៅស្ងៀមបន្ទាប់ពីដឹងតម្លៃ៖ ការស្ទាក់ស្ទើរដែលមិនទាន់ត្រូវបានបញ្ចេញមកក្រៅ",
    "Vague timeline: \"I'm just looking around, maybe next year\"":
        "ពេលវេលាមិនច្បាស់លាស់៖ «ខ្ញុំគ្រាន់តែមើលលេងៗសិន ប្រហែលជាឆ្នាំក្រោយ»",
    "Repeated cancellations or rescheduling":
        "ការលុបចោល ឬពន្យារពេលការជួបម្តងហើយម្តងទៀត",
    "Responding to hesitation": "ការឆ្លើយតបចំពោះការស្ទាក់ស្ទើរ",
    "Name the hesitation, never push through it":
        "បញ្ជាក់ពីការស្ទាក់ស្ទើរនោះ កុំព្យាយាមរុញច្រានរំលងវាឱ្យសោះ",
    "When a client hesitates, pushing creates resistance. Naming the hesitation builds trust.":
        "នៅពេលអតិថិជនស្ទាក់ស្ទើរ ការរុញច្រាននឹងបង្កើតការប្រឆាំង។ ការនិយាយចំៗពីការស្ទាក់ស្ទើរនោះជួយកសាងការទុកចិត្ត។",
    "Hesitation: goes quiet after you quote the price":
        "ការស្ទាក់ស្ទើរ៖ នៅស្ងៀមបន្ទាប់ពីអ្នកប្រាប់តម្លៃ",
    "\"Take your time. Most clients want to think about the cash flow before deciding. What is your initial reaction to that number?\"":
        "«សូមពិចារណាតាមសម្រួល។ អតិថិជនភាគច្រើនចង់គិតពីលំហូរសាច់ប្រាក់មុនពេលសម្រេចចិត្ត។ តើលោកអ្នកមានចំណាប់អារម្មណ៍ដំបូងយ៉ាងណាដែរចំពោះតួលេខនោះ?»",
    "Hesitation: \"I need to check with my wife/husband/partner\"":
        "ការស្ទាក់ស្ទើរ៖ «ខ្ញុំត្រូវពិភាក្សាជាមួយប្រពន្ធ/ប្តី/ដៃគូរបស់ខ្ញុំសិន»",
    "\"Of course. It's a significant decision. Would it help if I put together a one-page summary for you both, and we set up a call tomorrow?\"":
        "«ពិតប្រាកដណាស់។ នេះជាការសម្រេចចិត្តដ៏សំខាន់។ តើវាជាការប្រសើរទេ ប្រសិនបើខ្ញុំរៀបចំសេចក្តីសង្ខេបមួយទំព័រសម្រាប់លោកអ្នកទាំងពីរ ហើយយើងជជែកគ្នាតាមទូរសព្ទនៅថ្ងៃស្អែក?»",
    "Hesitation: \"I've heard the market is oversupplied\"":
        "ការស្ទាក់ស្ទើរ៖ «ខ្ញុំធ្លាប់ឮថាទីផ្សារមានការផ្គត់ផ្គង់លើសតម្រូវការ»",
    "\"That is a valid concern. Let's look at the data: supply is high in mid-tier, but well-managed units in prime locations still achieve 7%. Here are the numbers.\"":
        "«នោះជាការព្រួយបារម្ភដ៏ត្រឹមត្រូវមួយ។ ចូរយើងពិនិត្យមើលទិន្នន័យ៖ ការផ្គត់ផ្គង់គឺខ្ពស់ក្នុងកម្រិតមធ្យម ប៉ុន្តែយូនីតដែលមានការគ្រប់គ្រងល្អនៅទីតាំងល្អដាច់គេនៅតែទទួលបាន ៧%។ នេះជាតួលេខជាក់ស្តែង។»",
    "Re-qualifying a quiet client": "ការវាយតម្លៃឡើងវិញលើអតិថិជនដែលស្ងាត់",
    "When a client stops responding": "នៅពេលអតិថិជនឈប់ឆ្លើយតប",
    "Do not chase. Re-qualify with value.":
        "កុំដេញតាម។ វាយតម្លៃឡើងវិញដោយផ្តល់តម្លៃបន្ថែម។",
    "Step 1: wait 48 hours": "ជំហានទី ១៖ រង់ចាំ ៤៨ ម៉ោង",
    "Give the client space. Daily follow-ups look desperate.":
        "ទុកពេលវេលាឱ្យអតិថិជន។ ការតាមដានរាល់ថ្ងៃមើលទៅដូចជាអស់សង្ឃឹមខ្លាំងពេក។",
    "Step 2: send one valuable piece of data": "ជំហានទី ២៖ ផ្ញើទិន្នន័យដែលមានតម្លៃមួយ",
    "\"I thought of your concern about rental demand: here is the occupancy report for this building last quarter.\"":
        "«ខ្ញុំនឹកឃើញពីការព្រួយបារម្ភរបស់លោកអ្នកអំពីតម្រូវការជួល៖ នេះជារបាយការណ៍អត្រាជួលពេញសម្រាប់អគារនេះក្នុងត្រីមាសមុន។»",
    "Step 3: close the file if there is no response": "ជំហានទី ៣៖ បិទសំណុំរឿងប្រសិនបើគ្មានការឆ្លើយតប",
    "\"I don't want to keep following up if this is no longer the right time. Shall I pause our conversation for now?\"":
        "«ខ្ញុំមិនចង់រំខានតាមដានលោកអ្នកទៀតទេ ប្រសិនបើពេលនេះមិនទាន់ជាពេលវេលាសមស្រប។ តើខ្ញុំគួរផ្អាកការសន្ទនារបស់យើងសិនដែរឬទេ?»",
    "Which is a genuine buying signal?": "តើមួយណាជាសញ្ញាចង់ទិញពិតប្រាកដ?",
    "Specific questions about legal or financial details show the client is imagining owning it.":
        "សំណួរជាក់លាក់អំពីព័ត៌មានលម្អិតផ្លូវច្បាប់ ឬហិរញ្ញវត្ថុ បង្ហាញថាអតិថិជនកំពុងស្រមៃពីភាពជាម្ចាស់លើវា។",
    "A client goes quiet after you send the proposal. What do you do?":
        "អតិថិជនស្ងាត់ស្ងៀមបន្ទាប់ពីអ្នកផ្ញើសំណើ។ តើអ្នកធ្វើដូចម្តេច?",
    "Wait, then send one useful piece of data that addresses a known concern. Do not chase.":
        "រង់ចាំ រួចផ្ញើទិន្នន័យមានប្រយោជន៍មួយដែលឆ្លើយតបនឹងការព្រួយបារម្ភជាក់លាក់។ កុំដេញតាម។",
    "A client says \"I need to talk to my business partner.\" What is the professional response?":
        "អតិថិជននិយាយថា «ខ្ញុំត្រូវពិភាក្សាជាមួយដៃគូអាជីវកម្មរបស់ខ្ញុំសិន»។ តើអ្វីជាការឆ្លើយតបបែបវិជ្ជាជីវៈ?",
    "Respect the process, offer useful materials to share, and agree a specific follow-up time.":
        "គោរពដំណើរការសម្រេចចិត្ត ផ្តល់ឯកសារមានប្រយោជន៍ដើម្បីចែករំលែក និងកំណត់ពេលវេលាតាមដានជាក់លាក់។",
    "What is the best way to handle a client who has gone completely silent?":
        "តើអ្វីជាវិធីល្អបំផុតដើម្បីដោះស្រាយជាមួយអតិថិជនដែលស្ងាត់ឈឹង?",
    "Offering to pause gives the client an easy exit, and often prompts a direct, honest reply.":
        "ការស្នើសុំផ្អាកផ្តល់ឱ្យអតិថិជននូវផ្លូវចេញដ៏ងាយស្រួល ហើយជារឿយៗជួយជំរុញឱ្យមានចម្លើយតបត្រង់ៗ និងស្មោះត្រង់។",
    "Think of a client who went quiet on you. Looking back, what stall signal did you miss earlier in the conversation?":
        "គិតពីអតិថិជនម្នាក់ដែលបានស្ងាត់ពីអ្នក។ ពេលក្រឡេកមើលទៅក្រោយ តើសញ្ញាពន្យារពេលណាខ្លះដែលអ្នកបានមើលរំលងកាលពីដើមការសន្ទនា?",
    "Responding to a client who hesitates on price":
        "ការឆ្លើយតបចំពោះអតិថិជនដែលស្ទាក់ស្ទើរលើតម្លៃ",
    "Acknowledge the hesitation, give space, and use data. Do not discount or push.":
        "ទទួលស្គាល់ការស្ទាក់ស្ទើរ ទុកពេលវេលាឱ្យ និងប្រើប្រាស់ទិន្នន័យ។ កុំបញ្ចុះតម្លៃ ឬរុញច្រានឱ្យសោះ។",
    "Did the agent rush to offer a discount, or did they hold the value and address the concern?":
        "តើភ្នាក់ងារប្រញាប់ផ្តល់ការបញ្ចុះតម្លៃ ឬពួកគេរក្សាតម្លៃនៃអចលនទ្រព្យ និងដោះស្រាយការព្រួយបារម្ភ?",
    "Discounts look weak. Solid data and patience look professional.":
        "ការបញ្ចុះតម្លៃមើលទៅទន់ខ្សោយ។ ទិន្នន័យរឹងមាំ និងការអត់ធ្មត់ទើបមើលទៅជាអ្នកអាជីព។",

    # L21: Yield, ROI & cost of ownership
    "Work out gross and net yield correctly for any unit":
        "គណនាទិន្នផលដុល និងទិន្នផលសុទ្ធឱ្យបានត្រឹមត្រូវសម្រាប់គ្រប់យូនីត",
    "Explain the full cost of owning: buying, holding and selling":
        "ពន្យល់ពីថ្លៃដើមពេញលេញនៃការកាន់កាប់៖ ការទិញ ការកាន់កាប់ និងការលក់",
    "Walk a client through a realistic return, step by step":
        "ណែនាំអតិថិជនតាមរយៈការគណនាផលចំណេញជាក់ស្តែង ជំហានម្តងៗ",
    "Gross or net yield": "ទិន្នផលដុល ឬទិន្នផលសុទ្ធ",
    "The number that matters is net": "តួលេខដែលសំខាន់គឺតួលេខសុទ្ធ",
    "Developers advertise gross yield. Net is what reaches the client's bank account.":
        "ក្រុមហ៊ុនអភិវឌ្ឍន៍ផ្សាយពាណិជ្ជកម្មទិន្នផលដុល។ ទិន្នផលសុទ្ធគឺជាអ្វីដែលចូលដល់គណនីធនាគាររបស់អតិថិជន។",
    "Most developers advertise gross yield. Gross is not what reaches the client's bank account. Always show both numbers, and explain the difference.":
        "ក្រុមហ៊ុនអភិវឌ្ឍន៍ភាគច្រើនផ្សាយពាណិជ្ជកម្មទិន្នផលដុល។ ទិន្នផលដុលមិនមែនជាអ្វីដែលចូលដល់គណនីធនាគាររបស់អតិថិជននោះទេ។ ត្រូវបង្ហាញតួលេខទាំងពីរជានិច្ច និងពន្យល់ពីភាពខុសគ្នា។",
    "Gross yield formula": "រូបមន្តទិន្នផលដុល",
    "Gross yield = yearly rent divided by purchase price × 100":
        "ទិន្នផលដុល = ថ្លៃជួលប្រចាំឆ្នាំ ចែកនឹង តម្លៃទិញ × ១០០",
    "Example: $800/month rent = $9,600/year. Purchase price $120,000. Gross yield = 8.0%.":
        "ឧទាហរណ៍៖ ថ្លៃជួល $800/ខែ = $9,600/ឆ្នាំ។ តម្លៃទិញ $120,000។ ទិន្នផលដុល = 8.0%។",
    "Net yield formula": "រូបមន្តទិន្នផលសុទ្ធ",
    "Net yield = (yearly rent − all holding costs) divided by total invested × 100":
        "ទិន្នផលសុទ្ធ = (ថ្លៃជួលប្រចាំឆ្នាំ − រាល់ការចំណាយកាន់កាប់ទាំងអស់) ចែកនឹង ប្រាក់វិនិយោគសរុប × ១០០",
    "Example: $9,600 rent − $1,800 management − $800 maintenance − $800 vacancy = $6,200 net income. On $120,000: net yield = 5.17%.":
        "ឧទាហរណ៍៖ ថ្លៃជួល $9,600 − ថ្លៃគ្រប់គ្រង $1,800 − ថ្លៃថែទាំ $800 − បន្ទប់ទំនេរ $800 = ប្រាក់ចំណូលសុទ្ធ $6,200។ លើទុន $120,000៖ ទិន្នផលសុទ្ធ = 5.17%។",
    "The full cost of ownership": "ថ្លៃដើមពេញលេញនៃការកាន់កាប់",
    "Three stages of cost, not just the purchase price":
        "ការចំណាយ ៣ ដំណាក់កាល មិនមែនត្រឹមតែតម្លៃទិញនោះទេ",
    "Every investor needs to see all three stages before committing.":
        "វិនិយោគិនគ្រប់រូបត្រូវតែឃើញដំណាក់កាលទាំងបី មុនពេលសម្រេចចិត្តប្តេជ្ញាចិត្ត។",
    "Buying costs (one-off)": "ចំណាយពេលទិញ (តែម្តងគត់)",
    "Transfer tax (stamp duty): 4% of the property value, due at title registration":
        "ពន្ធប្រថាប់ត្រា៖ ៤% នៃតម្លៃអចលនទ្រព្យ ត្រូវបង់ពេលចុះបញ្ជីផ្ទេរប្លង់",
    "Legal review fees: $500–$1,500 for an independent lawyer":
        "ថ្លៃពិនិត្យផ្លូវច្បាប់៖ ៥០០ ទៅ ១,៥០០ ដុល្លារសម្រាប់មេធាវីឯករាជ្យ",
    "Sinking fund: $500–$1,500 one-off developer fee for future major repairs":
        "មូលនិធិបម្រុង (Sinking fund)៖ ៥០០ ទៅ ១,៥០០ ដុល្លារជាការបង់តែម្តងទៅក្រុមហ៊ុនអភិវឌ្ឍន៍សម្រាប់ការជួសជុលធំៗនាពេលអនាគត",
    "Holding costs (yearly)": "ចំណាយពេលកាន់កាប់ (ប្រចាំឆ្នាំ)",
    "Management fee: usually $1.00–$2.50 per sqm per month":
        "ថ្លៃសេវាគ្រប់គ្រង៖ ជាទូទៅ ១.០០ ទៅ ២.៥០ ដុល្លារក្នុងមួយម៉ែត្រការ៉េ ក្នុងមួយខែ",
    "Rental income tax: 10% for residents, 14% for non-residents (withheld by tenant if a company)":
        "ពន្ធលើប្រាក់ចំណូលពីការជួល៖ ១០% សម្រាប់និវាសនជន ១៤% សម្រាប់អនិវាសនជន (កាត់ទុកដោយអ្នកជួលបើជាក្រុមហ៊ុន)",
    "Vacancy allowance: budget 1 month per year (about 8.3% of rent)":
        "កញ្ចប់បម្រុងបន្ទប់ទំនេរ៖ គិតទុក ១ ខែក្នុងមួយឆ្នាំ (ប្រហែល ៨.៣% នៃថ្លៃជួល)",
    "Routine maintenance: budget 0.5%–1% of property value per year":
        "ការថែទាំជាប្រចាំ៖ គិតទុក ០.៥% ទៅ ១% នៃតម្លៃអចលនទ្រព្យក្នុងមួយឆ្នាំ",
    "Selling costs (when exiting)": "ចំណាយពេលលក់ចេញ (ពេលចាកចេញ)",
    "Capital Gains Tax: 20% on the net profit (sale price minus purchase price and documented costs)":
        "ពន្ធលើចំណេញមូលធន៖ ២០% លើប្រាក់ចំណេញសុទ្ធ (តម្លៃលក់ ដកតម្លៃទិញ និងដកចំណាយមានឯកសារ)",
    "Agency commission: typically 3%–5% of the sale price":
        "កម្រៃជើងសារភ្នាក់ងារ៖ ជាទូទៅ ៣% ទៅ ៥% នៃតម្លៃលក់",
    "Worked example: 1-bedroom condo in BKK1":
        "ឧទាហរណ៍ជាក់ស្តែង៖ ខុនដូបន្ទប់គេង ១ នៅបឹងកេងកង ១",
    "Real numbers, no optimistic rounding":
        "តួលេខពិតប្រាកដ គ្មានការបង្គត់ឡើងបែបសុទិដ្ឋិនិយមឡើយ",
    "Step 1: Purchase price": "ជំហានទី ១៖ តម្លៃទិញ",
    "$105,000 (56 sqm gross, $1,875/sqm)": "$105,000 (ផ្ទៃក្រឡាសរុប ៥៦ ម៉ែត្រការ៉េ, $1,875/ម២)",
    "Step 2: Buying costs": "ជំហានទី ២៖ ចំណាយពេលទិញ",
    "4% stamp duty ($4,200) + sinking fund ($1,000) + legal ($1,000) = $6,200":
        "ពន្ធប្រថាប់ត្រា ៤% ($4,200) + មូលនិធិបម្រុង ($1,000) + ថ្លៃច្បាប់ ($1,000) = $6,200",
    "Total invested: $111,200": "ទុនវិនិយោគសរុប៖ $111,200",
    "Step 3: Rental income": "ជំហានទី ៣៖ ប្រាក់ចំណូលពីការជួល",
    "$700/month = $8,400/year gross": "$700/ខែ = $8,400/ឆ្នាំដុល",
    "Step 4: Holding costs (yearly)": "ជំហានទី ៤៖ ចំណាយពេលកាន់កាប់ (ប្រចាំឆ្នាំ)",
    "Management fee: 56 sqm × $1.50 × 12 = $1,008":
        "ថ្លៃគ្រប់គ្រង៖ ៥៦ ម២ × $1.50 × ១២ = $1,008",
    "Vacancy allowance (1 month): $700": "កញ្ចប់បន្ទប់ទំនេរ (១ ខែ)៖ $700",
    "Maintenance allowance: $500": "កញ្ចប់ថែទាំ៖ $500",
    "Rental income tax (10%): $840": "ពន្ធលើប្រាក់ចំណូលពីការជួល (១០%)៖ $840",
    "Total yearly costs: $3,048": "ចំណាយសរុបប្រចាំឆ្នាំ៖ $3,048",
    "Step 5: Net income": "ជំហានទី ៥៖ ប្រាក់ចំណូលសុទ្ធ",
    "$8,400 − $3,048 = $5,352/year": "$8,400 − $3,048 = $5,352/ឆ្នាំ",
    "Step 6: Yields": "ជំហានទី ៦៖ ទិន្នផល",
    "Gross yield: $8,400 ÷ $105,000 = 8.00%": "ទិន្នផលដុល៖ $8,400 ÷ $105,000 = 8.00%",
    "Net yield: $5,352 ÷ $111,200 = 4.81%": "ទិន្នផលសុទ្ធ៖ $5,352 ÷ $111,200 = 4.81%",
    "A developer advertises an \"8% yield\" on a $100,000 unit. What should you explain?":
        "ក្រុមហ៊ុនអភិវឌ្ឍន៍ផ្សាយពាណិជ្ជកម្ម «ទិន្នផល ៨%» លើកយូនីតតម្លៃ ១០០,០០០ ដុល្លារ។ តើអ្នកគួរពន្យល់ដូចម្តេច?",
    "8% is the gross yield; after management, vacancy, tax and buying costs, the net yield is closer to 4.5%–5.5%.":
        "៨% គឺជាទិន្នផលដុល បន្ទាប់ពីកាត់ថ្លៃគ្រប់គ្រង បន្ទប់ទំនេរ ពន្ធ និងចំណាយពេលទិញ ទិន្នផលសុទ្ធគឺប្រហែល ៤.៥% ទៅ ៥.៥%។",
    "What is the transfer tax (stamp duty) rate in Cambodia, and when is it paid?":
        "តើអត្រាពន្ធប្រថាប់ត្រានៅកម្ពុជាមានចំនួនប៉ុន្មាន ហើយត្រូវបង់នៅពេលណា?",
    "4%, paid to the General Department of Taxation at title transfer.":
        "៤% ត្រូវបង់ជូនអគ្គនាយកដ្ឋានពន្ធដារនៅពេលផ្ទេរប្លង់កម្មសិទ្ធិ។",
    "Why must buying costs be included in the net yield calculation?":
        "ហេតុអ្វីបានជាត្រូវរាប់បញ្ចូលចំណាយពេលទិញក្នុងការគណនាទិន្នផលសុទ្ធ?",
    "True yield divides net income by the total money out of pocket, not just the purchase price.":
        "ទិន្នផលពិតប្រាកដត្រូវយកប្រាក់ចំណូលសុទ្ធចែកនឹងប្រាក់ចំណាយសរុបចេញពីហោប៉ៅ មិនមែនត្រឹមតែតម្លៃទិញនោះឡើយ។",
    "What is a reasonable vacancy allowance to include in a yield calculation?":
        "តើកញ្ចប់បម្រុងបន្ទប់ទំនេរប៉ុន្មានដែលសមហេតុផលក្នុងការរាប់បញ្ចូលក្នុងការគណនាទិន្នផល?",
    "One month per year (about 8.3%) is the standard professional assumption in Phnom Penh.":
        "មួយខែក្នុងមួយឆ្នាំ (ប្រហែល ៨.៣%) គឺជាការសន្មតតាមស្តង់ដារវិជ្ជាជីវៈនៅភ្នំពេញ។",
    "A client asks you: \"Can I get a guaranteed 7% net?\" How do you answer, using the numbers you just learned?":
        "អតិថិជនសួរអ្នកថា៖ «តើខ្ញុំអាចទទួលបានការធានា ៧% សុទ្ធបានទេ?» តើអ្នកឆ្លើយដូចម្តេច ដោយប្រើប្រាស់តួលេខដែលអ្នកទើបតែបានរៀន?",
    "Explaining net yield to a client comparing two condos":
        "ការពន្យល់ពីទិន្នផលសុទ្ធដល់អតិថិជនដែលកំពុងប្រៀបធៀបខុនដូពីរ",
    "Walk through the full calculation: gross to net, step by step.":
        "ពន្យល់តាមរយៈការគណនាពេញលេញ៖ ពីដុលទៅសុទ្ធ ជំហានម្តងៗ។",
    "Did the agent use realistic holding costs, or did they gloss over them? Did they state net yield clearly?":
        "តើភ្នាក់ងារបានប្រើប្រាស់ថ្លៃកាន់កាប់ដែលប្រាកដនិយម ឬពួកគេមើលរំលងវា? តើពួកគេបានបញ្ជាក់ទិន្នផលសុទ្ធច្បាស់លាស់ដែរឬទេ?",
    "Real numbers build credibility. Glossing over costs destroys it.":
        "តួលេខពិតប្រាកដកសាងភាពគួរឱ្យទុកចិត្ត។ ការមើលរំលងការចំណាយបំផ្លាញវា។"
}

with open("tools/translations/group2_translated.json", "w", encoding="utf-8") as f:
    json.dump(translations, f, ensure_ascii=False, indent=2)

print(f"Saved Group 2 translations: {len(translations)} entries")
