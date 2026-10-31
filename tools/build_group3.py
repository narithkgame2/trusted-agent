import json

translations = {
    # L22: The Japanese investor protocol
    "Risk before return": "ហានិភ័យមុនផលចំណេញ",
    "No pressure": "គ្មានសម្ពាធ",
    "\"Don't worry about CGT\"": "«កុំបារម្ភពីរឿងពន្ធ CGT»",
    "Understand how Japanese investors think about risk and decisions":
        "យល់ដឹងពីរបៀបដែលវិនិយោគិនជប៉ុនគិតអំពីហានិភ័យ និងការសម្រេចចិត្ត",
    "Know the protocol for every stage of a Japanese investor conversation":
        "ដឹងពីពិធីការសម្រាប់គ្រប់ដំណាក់កាលនៃការសន្ទនាជាមួយវិនិយោគិនជប៉ុន",
    "Match your tone, evidence and follow-up to Japanese professional standards":
        "កែសម្រួលទឹកដមសំឡេង ភស្តុតាង និងការតាមដានឱ្យត្រូវនឹងស្តង់ដារវិជ្ជាជីវៈជប៉ុន",
    "Understanding the client": "ការយល់ដឹងពីអតិថិជន",
    "Who you're talking to": "តើអ្នកកំពុងនិយាយជាមួយនរណា",
    "Usually 40 to 65, high income, low risk tolerance. Stability over high returns, and evidence before deciding.":
        "ជាទូទៅអាយុពី ៤០ ដល់ ៦៥ ឆ្នាំ ប្រាក់ចំណូលខ្ពស់ កម្រិតទទួលយកហានិភ័យទាប។ ឱ្យតម្លៃលើស្ថិរភាពជាងផលចំណេញខ្ពស់ និងត្រូវការភស្តុតាងមុនពេលសម្រេចចិត្ត។",
    "Japanese investors in Cambodia are usually professionals aged 40 to 65 with a high income and low risk tolerance. They prefer stability over high returns, think long term, distrust urgency, and need evidence they can check before they decide.":
        "វិនិយោគិនជប៉ុននៅកម្ពុជាជាទូទៅគឺជាអ្នកអាជីពអាយុពី ៤០ ដល់ ៦៥ ឆ្នាំ មានប្រាក់ចំណូលខ្ពស់ និងកម្រិតទទួលយកហានិភ័យទាប។ ពួកគេចូលចិត្តស្ថិរភាពជាងផលចំណេញខ្ពស់ គិតគូរវែងឆ្ងាយ មិនទុកចិត្តលើភាពប្រញាប់ប្រញាល់ និងត្រូវការភស្តុតាងដែលអាចផ្ទៀងផ្ទាត់បានមុនពេលពួកគេសម្រេចចិត្ត។",
    "Age: usually 40 to 65. Income: high. Risk tolerance: low":
        "អាយុ៖ ជាទូទៅ ៤០ ដល់ ៦៥ ឆ្នាំ។ ប្រាក់ចំណូល៖ ខ្ពស់។ កម្រិតទទួលយកហានិភ័យ៖ ទាប",
    "Main goal: stable passive income and a safe capital":
        "គោលដៅចម្បង៖ ប្រាក់ចំណូលអសកម្មដែលមានស្ថិរភាព និងសុវត្ថិភាពដើមទុន",
    "Decision style: structured, evidence-based, often with the family":
        "របៀបសម្រេចចិត្ត៖ មានរចនាសម្ព័ន្ធ ផ្អែកលើភស្តុតាង ជាញឹកញាប់ពិភាក្សាជាមួយក្រុមគ្រួសារ",
    "Best fit: completed buildings by a Japanese developer or with Japanese management, and a verified delivery record":
        "ជម្រើសសមស្របបំផុត៖ អគារដែលសាងសង់រួចរាល់ដោយក្រុមហ៊ុនអភិវឌ្ឍន៍ជប៉ុន ឬមានការគ្រប់គ្រងបែបជប៉ុន និងមានកំណត់ត្រាប្រគល់ផ្ទះដែលបានផ្ទៀងផ្ទាត់",
    "The protocol": "ពិធីការ",
    "This exact order, every time": "លំដាប់ពិតប្រាកដនេះ គ្រប់ពេលវេលា",
    "With Japanese investors the order never changes. Yield before risk ends the trust.":
        "ជាមួយវិនិយោគិនជប៉ុន លំដាប់លំដោយមិនដែលផ្លាស់ប្តូរឡើយ។ ការនិយាយពីទិន្នផលមុនហានិភ័យនឹងបញ្ចប់ការទុកចិត្តភ្លាមៗ។",
    "With Japanese investors, the order is not flexible. Showing yield before risk signals inexperience and ends the trust at once.":
        "ជាមួយវិនិយោគិនជប៉ុន លំដាប់មិនអាចបត់បែនបានទេ។ ការបង្ហាញទិន្នផលមុនហានិភ័យបង្ហាញពីកង្វះបទពិសោធន៍ និងបញ្ចប់ការទុកចិត្តភ្លាមៗតែម្តង។",
    "Open with respect, not a product": "បើកការសន្ទនាដោយការគោរព មិនមែនដោយផលិតផលឡើយ",
    "\"Thank you for your time today. Before I share anything about our projects, I'd like to understand your goals and concerns.\"":
        "«អរគុណសម្រាប់ពេលវេលារបស់លោកអ្នកថ្ងៃនេះ។ មុនពេលខ្ញុំចែករំលែកអ្វីមួយអំពីគម្រោងរបស់យើង ខ្ញុំចង់ស្វែងយល់ពីគោលដៅ និងការព្រួយបារម្ភរបស់លោកអ្នកជាមុនសិន។»",
    "Never mention a project in your first sentence.":
        "កុំលើកឡើងពីគម្រោងនៅក្នុងប្រយោគដំបូងរបស់អ្នកឱ្យសោះ។",
    "Never rush a decision": "កុំប្រញាប់ប្រញាល់ទាមទារការសម្រេចចិត្តឱ្យសោះ",
    "\"I need to discuss this with my family\" is normal, not a stall. Respect it and set up a second meeting.":
        "«ខ្ញុំត្រូវពិភាក្សារឿងនេះជាមួយក្រុមគ្រួសាររបស់ខ្ញុំសិន» គឺជារឿងធម្មតា មិនមែនជាការគេចវេះឡើយ។ ត្រូវគោរពវា ហើយកំណត់ការជួបលើកទីពីរ។",
    "Say: \"Of course. Take the time you need. I'll prepare a written summary for that conversation.\"":
        "ត្រូវនិយាយថា៖ «ពិតប្រាកដណាស់។ សូមពិចារណាតាមការគួរ។ ខ្ញុំនឹងរៀបចំសេចក្តីសង្ខេបជាលាយលក្ខណ៍អក្សរសម្រាប់ការពិភាក្សានោះ។»",
    "Respectful open": "ការបើកការសន្ទនាដោយការគោរព",
    "No product talk yet": "មិនទាន់និយាយពីផលិតផលឡើយ",
    "Always, no exceptions": "ជានិច្ចកាល គ្មានការលើកលែង",
    "2 options at most": "យ៉ាងច្រើនបំផុត ២ ជម្រើស",
    "With verified evidence": "ជាមួយភស្តុតាងដែលបានផ្ទៀងផ្ទាត់",
    "Family consultation is normal": "ការពិគ្រោះយោបល់ជាមួយគ្រួសារគឺជារឿងធម្មតា",
    "Same-day written summary": "សេចក្តីសង្ខេបជាលាយលក្ខណ៍អក្សរក្នុងថ្ងៃដដែល",
    "Non-negotiable": "មិនអាចខ្វះបានឡើយ",
    "Language and evidence": "ភាសា និងភស្តុតាង",
    "What to say, and never say": "អ្វីដែលត្រូវនិយាយ និងមិនត្រូវនិយាយ",
    "Precision matters more with this client than with any other.":
        "ភាពជាក់លាក់មានសារៈសំខាន់ចំពោះអតិថិជននេះច្រើនជាងអតិថិជនដទៃទៀត។",
    "Never say": "កុំនិយាយ",
    "Say instead": "ត្រូវនិយាយជំនួសវិញ",
    "\"Guaranteed 8% return\"": "«ធានាផលចំណេញ ៨%»",
    "\"On verified data, net yield is 5 to 7%\"": "«ផ្អែកលើទិន្នន័យដែលបានផ្ទៀងផ្ទាត់ ទិន្នផលសុទ្ធគឺពី ៥ ទៅ ៧%»",
    "\"Buy now, prices are rising\"": "«ទិញឥឡូវនេះទៅ តម្លៃកំពុងឡើងហើយ»",
    "\"Four major projects launched in early 2026. Here is the data on timing\"":
        "«គម្រោងធំៗចំនួន ៤ បានបើកសម្ពោធនៅដើមឆ្នាំ ២០២៦។ នេះជាទិន្នន័យអំពីពេលវេលា»",
    "\"This is a great opportunity\"": "«នេះជាឱកាសដ៏អស្ចារ្យ»",
    "\"This developer has a verified delivery record. Here are the facts\"":
        "«ក្រុមហ៊ុនអភិវឌ្ឍន៍នេះមានប្រវត្តិប្រគល់ផ្ទះដែលបានផ្ទៀងផ្ទាត់។ នេះជាការពិតជាក់ស្តែង»",
    "\"Capital Gains Tax applies when you sell. Here is the calculation for you\"":
        "«ពន្ធលើចំណេញមូលធនត្រូវអនុវត្តនៅពេលលោកអ្នកលក់ចេញ។ នេះជាការគណនាជូនលោកអ្នក»",
    "\"Other Japanese investors are buying\"": "«វិនិយោគិនជប៉ុនផ្សេងទៀតកំពុងតែទិញ»",
    "Never use social pressure. Show data instead":
        "កុំប្រើសម្ពាធសង្គមឱ្យសោះ។ បង្ហាញទិន្នន័យជំនួសវិញ",
    "With a Japanese investor, when do you disclose risk?":
        "ជាមួយវិនិយោគិនជប៉ុន តើពេលណាដែលអ្នកត្រូវបង្ហាញហានិភ័យ?",
    "Risk before return, with no exceptions. It is the most important rule for this client.":
        "ហានិភ័យមុនផលចំណេញ ដោយគ្មានការលើកលែង។ វាជាច្បាប់សំខាន់បំផុតសម្រាប់អតិថិជននេះ។",
    "A Japanese client says \"I need to discuss this with my family.\" This means:":
        "អតិថិជនជប៉ុនម្នាក់និយាយថា «ខ្ញុំត្រូវពិភាក្សារឿងនេះជាមួយគ្រួសារខ្ញុំសិន»។ នេះមានន័យថា៖",
    "Family consultation is normal. Respect it and prepare a written summary they can take home.":
        "ការពិគ្រោះជាមួយគ្រួសារគឺជារឿងធម្មតា។ ត្រូវគោរពវា ហើយរៀបចំសេចក្តីសង្ខេបជាលាយលក្ខណ៍អក្សរដែលពួកគេអាចយកទៅផ្ទះបាន។",
    "Which kind of project fits a cautious Japanese investor best?":
        "តើគម្រោងប្រភេទណាដែលសមស្របបំផុតសម្រាប់វិនិយោគិនជប៉ុនដែលមានការប្រុងប្រយ័ត្ន?",
    "A Japanese developer or Japanese management, plus a verified delivery record, are the strongest trust signals for this client.":
        "ក្រុមហ៊ុនអភិវឌ្ឍន៍ជប៉ុន ឬការគ្រប់គ្រងបែបជប៉ុន បូកនឹងប្រវត្តិប្រគល់ផ្ទះដែលបានផ្ទៀងផ្ទាត់ គឺជាសញ្ញាទុកចិត្តដ៏រឹងមាំបំផុតសម្រាប់អតិថិជននេះ។",
    "What must follow every meeting with a Japanese investor?":
        "តើអ្វីដែលត្រូវតែធ្វើតាមបន្ទាប់ពីរាល់ការប្រជុំជាមួយវិនិយោគិនជប៉ុន?",
    "A same-day written summary is required. It is the professionalism this client expects.":
        "សេចក្តីសង្ខេបជាលាយលក្ខណ៍អក្សរក្នុងថ្ងៃដដែលត្រូវបានទាមទារ។ វាជាវិជ្ជាជីវៈដែលអតិថិជននេះរំពឹងទុក។",
    "Write the first 3 sentences you would say to open a meeting with a 55-year-old Japanese investor, building trust before any product is mentioned.":
        "សរសេរ ៣ ប្រយោគដំបូងដែលអ្នកនឹងនិយាយដើម្បីបើកការប្រជុំជាមួយវិនិយោគិនជប៉ុនអាយុ ៥៥ ឆ្នាំ ដោយកសាងការទុកចិត្តមុនពេលលើកឡើងពីផលិតផលណាមួយ។",
    "Opening a first meeting with a Japanese investor":
        "ការបើកការប្រជុំដំបូងជាមួយវិនិយោគិនជប៉ុន",
    "Risk before return, never the reverse.":
        "ហានិភ័យមុនផលចំណេញ មិនត្រូវធ្វើបញ្ច្រាសទិសដៅឡើយ។",
    "Was risk mentioned before any return figure? Did the agent use verified data instead of enthusiasm?":
        "តើហានិភ័យត្រូវបានលើកឡើងមុនតួលេខផលចំណេញដែរឬទេ? តើភ្នាក់ងារបានប្រើទិន្នន័យដែលបានផ្ទៀងផ្ទាត់ជំនួសឱ្យការរំភើបចិត្តដែរឬទេ?",
    "Risk before return, evidence before enthusiasm. This order is why a Japanese client trusts one agent over another.":
        "ហានិភ័យមុនផលចំណេញ ភស្តុតាងមុនភាពរំភើប។ លំដាប់នេះហើយជាមូលហេតុដែលអតិថិជនជប៉ុនទុកចិត្តភ្នាក់ងារម្នាក់ជាងភ្នាក់ងារម្នាក់ទៀត។",

    # L23: The European & German investor protocol
    "Logic and precision, not lifestyle words": "តក្កវិជ្ជា និងភាពជាក់លាក់ មិនមែនពាក្យអួតពីរបៀបរស់នៅទេ",
    "Analytical and skeptical of promotional words. They want structure, numbers and an honest downside.":
        "ចូលចិត្តការវិភាគ និងមានការសង្ស័យលើពាក្យផ្សព្វផ្សាយ។ ពួកគេចង់បានរចនាសម្ព័ន្ធ តួលេខ និងគុណវិបត្តិដ៏ស្មោះត្រង់។",
    "European investors in Cambodia are usually analytical, good with numbers and very skeptical of promotional language. They respond to structure, numbers and an honest downside.":
        "វិនិយោគិនអឺរ៉ុបនៅកម្ពុជាជាទូទៅចូលចិត្តការវិភាគ ពូកែខាងតួលេខ និងមានការសង្ស័យខ្ពស់ចំពោះភាសាផ្សព្វផ្សាយពាណិជ្ជកម្ម។ ពួកគេឆ្លើយតបនឹងរចនាសម្ព័ន្ធ តួលេខ និងគុណវិបត្តិដ៏ស្មោះត្រង់។",
    "Their 3 real questions": "សំណួរពិតប្រាកដទាំង ៣ របស់ពួកគេ",
    "Answer these before they ask": "ឆ្លើយសំណួរទាំងនេះមុនពេលពួកគេសួរ",
    "They rarely ask these out loud, but they are always thinking them.":
        "ពួកគេកម្រនឹងសួរវាឮៗណាស់ ប៉ុន្តែពួកគេតែងតែគិតពីវាក្នុងចិត្តជានិច្ច។",
    "European clients rarely ask these out loud, but they are always thinking them.":
        "អតិថិជនអឺរ៉ុបកម្រនឹងសួរវាឮៗណាស់ ប៉ុន្តែពួកគេតែងតែគិតពីវាក្នុងចិត្តជានិច្ច។",
    "\"What's my real monthly income?\"": "«តើប្រាក់ចំណូលប្រចាំខែពិតប្រាកដរបស់ខ្ញុំមានចំនួនប៉ុន្មាន?»",
    "Rent after costs, not the advertised gross. Example: $800 rent, minus $95 management, minus $112 rental tax (14% for an owner living abroad), leaves about $593 a month, about 4.7% of the price.":
        "ថ្លៃជួលបន្ទាប់ពីកាត់ការចំណាយ មិនមែនតួលេខដុលដែលផ្សាយពាណិជ្ជកម្មទេ។ ឧទាហរណ៍៖ ថ្លៃជួល $800 ដកថ្លៃគ្រប់គ្រង $95 ដកពន្ធជួល $112 (១៤% សម្រាប់ម្ចាស់នៅបរទេស) នៅសល់ប្រហែល $593 ក្នុងមួយខែ ឬប្រហែល ៤.៧% នៃតម្លៃទិញ។",
    "Always show the calculation, not just the result.":
        "បង្ហាញការគណនាជានិច្ច មិនមែនត្រឹមតែលទ្ធផលចុងក្រោយនោះទេ។",
    "\"What's my downside?\"": "«តើគុណវិបត្តិ ឬហានិភ័យរបស់ខ្ញុំជាអ្វី?»",
    "Selling can be slow. Cambodia is improving but is not as fast as Germany or France. A sale within 2 or 3 years may be hard at the price they want.":
        "ការលក់ចេញវិញអាចនឹងយឺត។ ប្រទេសកម្ពុជាកំពុងមានការរីកចម្រើន ប៉ុន្តែមិនទាន់លឿនដូចប្រទេសអាល្លឺម៉ង់ ឬបារាំងនោះទេ។ ការលក់ចេញក្នុងរយៈពេល ២ ឬ ៣ ឆ្នាំអាចនឹងពិបាកក្នុងតម្លៃដែលពួកគេចង់បាន។",
    "Name this risk clearly. Vague reassurance is worse than no answer.":
        "បញ្ជាក់ហានិភ័យនេះឱ្យបានច្បាស់លាស់។ ការលួងចិត្តស្រពេចស្រពិលគឺអាក្រក់ជាងការគ្មានចម្លើយទៅទៀត។",
    "\"What protects me legally?\"": "«តើអ្វីជាការការពារផ្លូវច្បាប់សម្រាប់ខ្ញុំ?»",
    "A strata title, registered with the government. The 70% foreign quota keeps Cambodian owners in the majority of every building. An independent contract review is standard.":
        "ប្លង់រឹងចំណែកឯកជន (Strata title) ដែលចុះបញ្ជីជាមួយរាជរដ្ឋាភិបាល។ កូតាជនបរទេស ៧០% រក្សាម្ចាស់កម្មសិទ្ធិជនជាតិខ្មែរជាភាគច្រើននៅក្នុងគ្រប់អគារ។ ការពិនិត្យកិច្ចសន្យាដោយមេធាវីឯករាជ្យគឺជាស្តង់ដារ។",
    "Always present an independent legal review as a normal step, not an extra.":
        "បង្ហាញការពិនិត្យផ្លូវច្បាប់ឯករាជ្យជាជំហានធម្មតាជានិច្ច មិនមែនជាការចំណាយបន្ថែមចម្លែកនោះឡើយ។",
    "Common mistakes": "កំហុសទូទៅ",
    "What breaks trust with this client fastest": "អ្វីដែលបំផ្លាញការទុកចិត្តជាមួយអតិថិជននេះលឿនបំផុត",
    "These habits end a European client's confidence fast.":
        "ទម្លាប់ទាំងនេះបញ្ចប់ទំនុកចិត្តរបស់អតិថិជនអឺរ៉ុបយ៉ាងរហ័ស។",
    "These habits end a European client's confidence quickly.":
        "ទម្លាប់ទាំងនេះបញ្ចប់ទំនុកចិត្តរបស់អតិថិជនអឺរ៉ុបយ៉ាងឆាប់រហ័ស។",
    "Lifestyle words instead of numbers": "ពាក្យអួតពីរបៀបរស់នៅជំនួសឱ្យតួលេខ",
    "\"Beautiful lifestyle\" or \"vibrant community\" tells this client you don't understand them. They want returns, not adjectives.":
        "«របៀបរស់នៅដ៏ស្រស់ស្អាត» ឬ «សហគមន៍ដ៏រស់រវើក» ប្រាប់អតិថិជននេះថាអ្នកមិនយល់ពីពួកគេឡើយ។ ពួកគេចង់បានផលចំណេញ មិនមែនគុណនាមពិពណ៌នាឡើយ។",
    "If a sentence has no number or fact, consider cutting it.":
        "ប្រសិនបើប្រយោគមួយគ្មានតួលេខ ឬការពិតទេ សូមពិចារណាកាត់វាចោល។",
    "Upside without the downside": "និយាយតែផលល្អ ដោយមិននិយាយពីផលលំបាក",
    "Talking about price growth without CGT, vacancy or how hard it is to sell is a red flag to an analytical investor. They notice what's missing.":
        "ការនិយាយអំពីកំណើនតម្លៃដោយមិនលើកឡើងពីពន្ធ CGT បន្ទប់ទំនេរ ឬភាពលំបាកក្នុងការលក់ចេញវិញ គឺជាសញ្ញាព្រមានសម្រាប់វិនិយោគិនដែលពូកែវិភាគ។ ពួកគេកត់សម្គាល់ឃើញភ្លាមនូវអ្វីដែលបាត់។",
    "Name at least one real risk before the client asks.":
        "លើកឡើងយ៉ាងហោចណាស់ហានិភ័យពិតប្រាកដមួយ មុនពេលអតិថិជនសួរ។",
    "Going it alone": "ការធ្វើសកម្មភាពតែម្នាក់ឯង",
    "European clients expect depth on numbers and law. If your agency has a specialist, bring them in from the second conversation.":
        "អតិថិជនអឺរ៉ុបរំពឹងទុកនូវជម្រៅលើតួលេខ និងច្បាប់។ ប្រសិនបើស្ថាប័នរបស់អ្នកមានអ្នកឯកទេស សូមនាំពួកគេចូលរួមតាំងពីការសន្ទនាលើកទីពីរ។",
    "Offer a specialist or a lawyer by the second meeting.":
        "ស្នើឱ្យមានអ្នកឯកទេស ឬមេធាវីត្រឹមការប្រជុំលើកទីពីរ។",
    "A German investor asks for their real monthly income on a $150K unit. You:":
        "វិនិយោគិនអាល្លឺម៉ង់ម្នាក់សួររកប្រាក់ចំណូលប្រចាំខែពិតប្រាកដលើកយូនីតតម្លៃ $150K។ អ្នក៖",
    "This client wants to check the math. Show every step.":
        "អតិថិជននេះចង់ផ្ទៀងផ្ទាត់ការគណនា។ ចូរបង្ហាញគ្រប់ជំហានទាំងអស់។",
    "Which risk do you raise first with a European investor?":
        "តើហានិភ័យមួយណាដែលអ្នកលើកឡើងមុនគេជាមួយវិនិយោគិនអឺរ៉ុប?",
    "How fast they could sell is the most relevant downside. Name it clearly, before they ask.":
        "តើអាចលក់ចេញវិញបានលឿនប៉ុណ្ណា គឺជាគុណវិបត្តិដែលពាក់ព័ន្ធបំផុត។ ចូរប្រាប់វាឱ្យច្បាស់ មុនពេលពួកគេសួរ។",
    "When do you bring a specialist colleague in for a German or European client?":
        "តើពេលណាដែលអ្នកនាំសហការីឯកទេសចូលរួមសម្រាប់អតិថិជនអាល្លឺម៉ង់ ឬអឺរ៉ុប?",
    "These clients want depth. Bringing a specialist in early is an advantage, not a weakness.":
        "អតិថិជនទាំងនេះចង់បានជម្រៅព័ត៌មាន។ ការនាំអ្នកឯកទេសចូលរួមឱ្យបានឆាប់គឺជាគុណសម្បត្តិមួយ មិនមែនជាភាពទន់ខ្សោយឡើយ។",
    "Which phrase damages trust with a European investor fastest?":
        "តើឃ្លាណាដែលបំផ្លាញការទុកចិត្តជាមួយវិនិយោគិនអឺរ៉ុបលឿនបំផុត?",
    "Lifestyle words tell this client you don't understand them.":
        "ពាក្យអួតពីរបៀបរស់នៅប្រាប់អតិថិជននេះថាអ្នកមិនយល់ពីពួកគេឡើយ។",
    "Write a short follow-up summary for a German client after a first meeting, who is interested in a completed, managed BKK1 condo.":
        "សរសេរសេចក្តីសង្ខេបតាមដានខ្លីមួយសម្រាប់អតិថិជនអាល្លឺម៉ង់បន្ទាប់ពីការប្រជុំដំបូង ដែលចាប់អារម្មណ៍លើខុនដូនៅបឹងកេងកង ១ ដែលសាងសង់រួច និងមានការគ្រប់គ្រងស្រាប់។",
    "Presenting net yield to a German investor":
        "ការបង្ហាញទិន្នផលសុទ្ធដល់វិនិយោគិនអាល្លឺម៉ង់",
    "Lead with the calculation, not the headline number.":
        "ផ្តោតលើការគណនាជាមុន មិនមែនតួលេខចំណងជើងធំនោះឡើយ។",
    "Did the agent lead with the calculation? Was any lifestyle language used?":
        "តើភ្នាក់ងារបានចាប់ផ្តើមដោយការគណនាដែរឬទេ? តើមានភាសាអួតពីរបៀបរស់នៅត្រូវបានប្រើប្រាស់ដែរឬទេ?",
    "German and European clients trust a number they can check more than any adjective. Show your math every time.":
        "អតិថិជនអាល្លឺម៉ង់ និងអឺរ៉ុបទុកចិត្តលើតួលេខដែលពួកគេអាចផ្ទៀងផ្ទាត់បាន ច្រើនជាងគុណនាមពិពណ៌នាណាមួយ។ ចូរបង្ហាញការគណនារបស់អ្នកគ្រប់ពេលវេលា។",

    # L24: Serving Khmer & overseas Cambodian clients
    "Overseas Cambodians": "ខ្មែរនៅបរទេស",
    "Understand what local Khmer and overseas Cambodian clients value most":
        "យល់ដឹងពីអ្វីដែលអតិថិជនខ្មែរក្នុងស្រុក និងខ្មែរនៅបរទេសឱ្យតម្លៃបំផុត",
    "Adapt your approach, projects and support for each":
        "កែសម្រួលវិធីសាស្ត្រ គម្រោង និងការគាំទ្ររបស់អ្នកសម្រាប់ក្រុមនីមួយៗ",
    "Avoid the assumptions that damage trust with these clients":
        "ជៀសវាងការសន្មតដែលបំផ្លាញការទុកចិត្តជាមួយអតិថិជនទាំងនេះ",
    "Two different clients": "អតិថិជនខុសគ្នាពីរក្រុម",
    "\"Khmer client\" is not one profile. It's two":
        "«អតិថិជនខ្មែរ» មិនមែនជាទម្រង់តែមួយនោះទេ។ វាមានពីរ",
    "Local Khmer buyers and overseas Cambodians are two different clients.":
        "អ្នកទិញខ្មែរក្នុងស្រុក និងខ្មែរនៅបរទេសគឺជាអតិថិជនខុសគ្នាពីរក្រុម។",
    "Local Khmer buyers and overseas Cambodians have different goals, decision speeds and feelings about buying. Treating them the same is the first mistake most agents make.":
        "អ្នកទិញខ្មែរក្នុងស្រុក និងខ្មែរនៅបរទេសមានគោលដៅ ល្បឿនសម្រេចចិត្ត និងអារម្មណ៍ចំពោះការទិញខុសៗគ្នា។ ការប្រព្រឹត្តចំពោះពួកគេដូចគ្នា គឺជាកំហុសដំបូងដែលភ្នាក់ងារភាគច្រើនប្រព្រឹត្ត។",
    "Local Khmer clients": "អតិថិជនខ្មែរក្នុងស្រុក",
    "Community and family come before yield": "សហគមន៍ និងក្រុមគ្រួសារមកមុនទិន្នផល",
    "For local Khmer buyers, family and community come before yield.":
        "សម្រាប់អ្នកទិញខ្មែរក្នុងស្រុក ក្រុមគ្រួសារ និងសហគមន៍មកមុនទិន្នផល។",
    "Local Khmer buyers are rarely driven by investment numbers first. Lead with what matters to them.":
        "អ្នកទិញខ្មែរក្នុងស្រុកកម្រត្រូវបានជំរុញដោយតួលេខវិនិយោគជាចម្បងណាស់។ ចូរចាប់ផ្តើមដោយអ្វីដែលសំខាន់ចំពោះពួកគេ។",
    "Lead with safety and community": "ចាប់ផ្តើមដោយសុវត្ថិភាព និងសហគមន៍",
    "\"This developer has finished 7 buildings on schedule. It has 24-hour security and good schools nearby.\" This lands. Net yield does not.":
        "«ក្រុមហ៊ុនអភិវឌ្ឍន៍នេះបានបញ្ចប់អគារចំនួន ៧ តាមកាលវិភាគ។ មានសន្តិសុខ ២៤ ម៉ោង និងសាលារៀនល្អៗនៅក្បែរ។» ចំណុចនេះត្រូវចិត្តពួកគេ។ ទិន្នផលសុទ្ធមិនសូវទាក់ទាញឡើយ។",
    "Mention the developer's record and the neighborhood before any numbers.":
        "លើកឡើងពីប្រវត្តិរបស់ក្រុមហ៊ុនអភិវឌ្ឍន៍ និងបរិយាកាសជុំវិញមុនពេលនិយាយពីតួលេខណាមួយ។",
    "Support the family decision": "គាំទ្រការសម្រេចចិត្តរបស់ក្រុមគ្រួសារ",
    "Parents, siblings or a spouse are often part of the decision. That is normal, not a delay to overcome.":
        "ឪពុកម្តាយ បងប្អូន ឬប្តីប្រពន្ធ តែងតែជាផ្នែកមួយនៃការសម្រេចចិត្ត។ នោះគឺជារឿងធម្មតា មិនមែនជាការពន្យារពេលដែលត្រូវជម្នះឡើយ។",
    "Prepare a simple document the client can take home to the family.":
        "រៀបចំឯកសារសាមញ្ញមួយដែលអតិថិជនអាចយកទៅផ្ទះជូនក្រុមគ្រួសារពិនិត្យបាន។",
    "Flexible payment matters": "ការបង់ប្រាក់បត់បែនមានសារៈសំខាន់",
    "Know the payment plan for every project. Some let buyers pay up to 50% at handover, which lowers their risk during construction.":
        "ដឹងពីគម្រោងបង់ប្រាក់សម្រាប់គ្រប់គម្រោង។ គម្រោងខ្លះអនុញ្ញាតឱ្យអ្នកទិញបង់រហូតដល់ ៥០% ពេលប្រគល់ផ្ទះ ដែលកាត់បន្ថយហានិភ័យរបស់ពួកគេក្នុងអំឡុងពេលសាងសង់។",
    "Lead with a flexible payment plan whenever a project has one.":
        "ចាប់ផ្តើមដោយគម្រោងបង់ប្រាក់បត់បែន រាល់ពេលដែលគម្រោងមានជម្រើសនេះ។",
    "Remote buyers need more support, not lower standards":
        "អ្នកទិញពីចម្ងាយត្រូវការការគាំទ្រច្រើនជាងមុន មិនមែនស្តង់ដារទាបជាងមុនទេ",
    "Overseas buyers decide faster, but worry about what they can't see.":
        "អ្នកទិញនៅបរទេសសម្រេចចិត្តលឿនជាង ប៉ុន្តែព្រួយបារម្ភអំពីអ្វីដែលពួកគេមិនអាចមើលឃើញផ្ទាល់ភ្នែក។",
    "Overseas Cambodians often decide faster, but they worry about buying something they can't see in person.":
        "ខ្មែរនៅបរទេសតែងតែសម្រេចចិត្តលឿនជាង ប៉ុន្តែពួកគេព្រួយបារម្ភអំពីការទិញអ្វីមួយដែលពួកគេមិនអាចមើលឃើញដោយផ្ទាល់។",
    "Lead with the developer's record": "ចាប់ផ្តើមដោយប្រវត្តិរបស់ក្រុមហ៊ុនអភិវឌ្ឍន៍",
    "\"This developer has delivered 7 projects. Here are the handover photos from their last building, and a sample strata title.\" Proof of past deliveries replaces the visit they can't make.":
        "«ក្រុមហ៊ុនអភិវឌ្ឍន៍នេះបានប្រគល់គម្រោងចំនួន ៧ រួចមកហើយ។ នេះជារូបភាពប្រគល់ផ្ទះពីអគារចុងក្រោយរបស់ពួកគេ និងគំរូប្លង់រឹងចំណែកឯកជន។» ភស្តុតាងនៃការប្រគល់កន្លងមកជំនួសឱ្យការចុះទស្សនាផ្ទាល់ដែលពួកគេមិនអាចធ្វើបាន។",
    "Send proof of past deliveries before they ask.":
        "ផ្ញើភស្តុតាងនៃការប្រគល់កន្លងមក មុនពេលពួកគេសួរ។",
    "A flawless remote process": "ដំណើរការពីចម្ងាយដ៏ឥតខ្ចោះ",
    "Give them a written payment schedule, an online contract review, the title transfer documents and a property management option.":
        "ផ្តល់ឱ្យពួកគេនូវកាលវិភាគបង់ប្រាក់ជាលាយលក្ខណ៍អក្សរ ការពិនិត្យកិច្ចសន្យាតាមអ៊ីនធឺណិត ឯកសារផ្ទេរប្លង់កម្មសិទ្ធិ និងជម្រើសគ្រប់គ្រងអចលនទ្រព្យ។",
    "\"You don't need to be here\" only works if every step is in writing.":
        "«លោកអ្នកមិនចាំបាច់មកទីនេះទេ» អាចដំណើរការបានលុះត្រាតែគ្រប់ជំហានទាំងអស់មានជាលាយលក្ខណ៍អក្សរ។",
    "Reply fast, across time zones": "ឆ្លើយតបឱ្យលឿន ឆ្លងតំបន់ពេលវេលា",
    "These clients often message outside Phnom Penh office hours. A slow reply loses them to a competitor.":
        "អតិថិជនទាំងនេះតែងតែផ្ញើសារក្រៅម៉ោងធ្វើការនៅភ្នំពេញ។ ការឆ្លើយតបយឺតយ៉ាវនឹងធ្វើឱ្យបាត់បង់ពួកគេទៅដៃគូប្រកួតប្រជែង។",
    "Reply as fast as you can, even outside normal hours.":
        "ឆ្លើយតបឱ្យបានលឿនតាមដែលអាចធ្វើទៅបាន ទោះបីជានៅក្រៅម៉ោងធម្មតាក៏ដោយ។",
    "A local Khmer buyer says \"my parents want to see the building first.\" You:":
        "អ្នកទិញខ្មែរក្នុងស្រុកម្នាក់និយាយថា «ឪពុកម្តាយខ្ញុំចង់មើលអគារសិន»។ អ្នក៖",
    "A family that has seen the building is far more likely to support the decision.":
        "ក្រុមគ្រួសារដែលបានឃើញអគារផ្ទាល់ភ្នែក គឺទំនងជានឹងគាំទ្រការសម្រេចចិត្តច្រើនជាងឆ្ងាយណាស់។",
    "An overseas Cambodian messages you at 10 p.m. from Los Angeles. You:":
        "ខ្មែរនៅបរទេសម្នាក់ផ្ញើសារមកអ្នកនៅម៉ោង ១០ យប់ពីទីក្រុង Los Angeles។ អ្នក៖",
    "Remote clients have small windows. Fast replies are a real advantage.":
        "អតិថិជនពីចម្ងាយមានចន្លោះពេលខ្លី។ ការឆ្លើយតបរហ័សគឺជាគុណសម្បត្តិពិតប្រាកដ។",
    "For local Khmer buyers, what matters most when choosing a project?":
        "សម្រាប់អ្នកទិញខ្មែរក្នុងស្រុក តើអ្វីដែលសំខាន់បំផុតនៅពេលជ្រើសរើសគម្រោង?",
    "Buyers who will live in the unit care about community, safety, the developer and payment flexibility.":
        "អ្នកទិញដែលនឹងរស់នៅជាក់ស្តែងយកចិត្តទុកដាក់លើសហគមន៍ សុវត្ថិភាព ក្រុមហ៊ុនអភិវឌ្ឍន៍ និងភាពបត់បែននៃការបង់ប្រាក់។",
    "What do you send an overseas Cambodian before they ask?":
        "តើអ្នកផ្ញើអ្វីខ្លះទៅកាន់ខ្មែរនៅបរទេស មុនពេលពួកគេសួរ?",
    "Proof of past deliveries replaces the visit they can't easily make.":
        "ភស្តុតាងនៃការប្រគល់កន្លងមកជំនួសឱ្យការទស្សនាផ្ទាល់ដែលពួកគេមិនងាយស្រួលនឹងធ្វើបាន។",
    "How would you open a conversation with a 35-year-old Khmer professional buying a first home, compared with a 45-year-old Cambodian-American investing remotely? What changes, and what stays the same?":
        "តើអ្នកនឹងបើកការសន្ទនាជាមួយយុវជនអាជីពខ្មែរអាយុ ៣៥ ឆ្នាំដែលទិញផ្ទះដំបូងដោយរបៀបណា បើប្រៀបធៀបជាមួយជនជាតិអាមេរិកកាត់ខ្មែរអាយុ ៤៥ ឆ្នាំដែលវិនិយោគពីចម្ងាយ? តើអ្វីដែលផ្លាស់ប្តូរ ហើយអ្វីដែលនៅដដែល?",
    "Supporting a family decision for a local Khmer buyer":
        "ការគាំទ្រការសម្រេចចិត្តរបស់ក្រុមគ្រួសារសម្រាប់អ្នកទិញខ្មែរក្នុងស្រុក",
    "Support the family process. Don't rush it.":
        "គាំទ្រដំណើរការគ្រួសារ។ កុំប្រញាប់ប្រញាល់ឡើយ។",
    "Did the agent create urgency, or truly support the family process?":
        "តើភ្នាក់ងារបានបង្កើតភាពបន្ទាន់ ឬបានគាំទ្រដំណើរការគ្រួសារដោយស្មោះត្រង់?",
    "For Khmer clients, family is part of the process. An agent who helps the family conversation closes more deals than one who tries to go around it.":
        "សម្រាប់អតិថិជនខ្មែរ ក្រុមគ្រួសារគឺជាផ្នែកមួយនៃដំណើរការ។ ភ្នាក់ងារដែលជួយសម្រួលដល់ការពិភាក្សាក្នុងគ្រួសារ អាចបិទកិច្ចព្រមព្រៀងបានច្រើនជាងភ្នាក់ងារដែលព្យាយាមគេចវេះពីរឿងនេះ។",

    # L25: Handling objections
    "Recognize the most common objections in Cambodian property":
        "ទទួលស្គាល់ការជំទាស់ទូទៅបំផុតនៅក្នុងវិស័យអចលនទ្រព្យកម្ពុជា",
    "Answer each one with data and calm, never pressure":
        "ឆ្លើយតបការជំទាស់នីមួយៗដោយទិន្នន័យ និងភាពស្ងប់ស្ងាត់ កុំដាក់សម្ពាធឱ្យសោះ",
    "Tell a buying signal from a real deal-breaker":
        "បែងចែកសញ្ញាចង់ទិញ ចេញពីឧបសគ្គដែលមិនអាចដោះស្រាយបានពិតប្រាកដ",
    "What an objection is": "តើអ្វីទៅជាការជំទាស់",
    "Information, not rejection": "ជាព័ត៌មាន មិនមែនជាការបដិសេធឡើយ",
    "An objection carries information. Listen for the real meaning, and answer that.":
        "ការជំទាស់តែងតែបង្កប់ព័ត៌មាន។ ស្តាប់រកអត្ថន័យពិតប្រាកដ រួចឆ្លើយតបនឹងចំណុចនោះ។",
    "Every objection carries information. \"It's too expensive\" means \"help me see the value.\" \"I need more time\" means \"I don't have enough to decide yet.\" Listen for the real meaning and answer that. Trying to overpower an objection loses the client.":
        "រាល់ការជំទាស់តែងតែបង្កប់ព័ត៌មាន។ «វាថ្លៃពេក» មានន័យថា «សូមជួយឱ្យខ្ញុំមើលឃើញពីតម្លៃរបស់វា»។ «ខ្ញុំត្រូវការពេលបន្ថែម» មានន័យថា «ខ្ញុំមិនទាន់មានព័ត៌មានគ្រប់គ្រាន់ដើម្បីសម្រេចចិត្តនៅឡើយទេ»។ ស្តាប់រកអត្ថន័យពិតប្រាកដ រួចឆ្លើយតបនឹងចំណុចនោះ។ ការព្យាយាមយកឈ្នះការជំទាស់នឹងធ្វើឱ្យអ្នកបាត់បង់អតិថិជន។",
    "Acknowledge": "ទទួលស្គាល់",
    "Show you heard them": "បង្ហាញថាអ្នកបានស្តាប់ពួកគេ",
    "Clarify": "សាកសួរឱ្យច្បាស់",
    "One question to find the real concern": "សំណួរមួយដើម្បីស្វែងរកការព្រួយបារម្ភពិតប្រាកដ",
    "Answer with data": "ឆ្លើយតបជាមួយទិន្នន័យ",
    "Never with pressure": "មិនប្រើសម្ពាធឡើយ",
    "Confirm": "ផ្ទៀងផ្ទាត់បញ្ជាក់",
    "Check the concern is resolved": "ពិនិត្យមើលថាតើការព្រួយបារម្ភត្រូវបានដោះស្រាយហើយឬនៅ",
    "Move forward": "បន្តទៅមុខ",
    "Suggest the next step": "ស្នើឡើងនូវជំហានបន្ទាប់",
    "The common objections": "ការជំទាស់ទូទៅ",
    "Know the answer before you hear the question":
        "ដឹងចម្លើយមុនពេលអ្នកឮសំណួរ",
    "Prepare these answers with facts, not memorized scripts.":
        "រៀបចំចម្លើយទាំងនេះជាមួយការពិតជាក់ស្តែង មិនមែនអត្ថបទដែលទន្ទេញចាំមាត់ឡើយ។",
    "Every agent hears these often. Prepare with facts, not memorized scripts.":
        "ភ្នាក់ងារគ្រប់រូបតែងតែឮរឿងទាំងនេះញឹកញាប់។ រៀបចំជាមួយការពិត មិនមែនអត្ថបទចាំមាត់ឡើយ។",
    "\"The market feels risky\"": "«ទីផ្សារហាក់ដូចជាមានហានិភ័យ»",
    "Acknowledge: \"That's a fair concern.\" Then data: REAKH's 2026 report shows a flight to quality. Buyers are choosing trusted developers, four major projects launched in early 2026, and Cambodian buyers grew to 22%. The risk is real, but the direction is clear for long-term owners.":
        "ទទួលស្គាល់៖ «នោះជាការព្រួយបារម្ភដ៏ត្រឹមត្រូវមួយ។» បន្ទាប់មកទិន្នន័យ៖ របាយការណ៍ឆ្នាំ ២០២៦ របស់ REAKH បង្ហាញពីនិន្នាការងាកមករកគុណភាព។ អ្នកទិញកំពុងជ្រើសរើសក្រុមហ៊ុនអភិវឌ្ឍន៍ដែលគួរឱ្យទុកចិត្ត គម្រោងធំៗចំនួន ៤ បានបើកសម្ពោធនៅដើមឆ្នាំ ២០២៦ ហើយអ្នកទិញខ្មែរកើនឡើងដល់ ២២%។ ហានិភ័យគឺពិតជាមាន ប៉ុន្តែទិសដៅគឺច្បាស់លាស់សម្រាប់ម្ចាស់កាន់កាប់រយៈពេលវែង។",
    "Always ask: \"Which risk worries you most?\"":
        "សួរជានិច្ចថា៖ «តើហានិភ័យណាដែលលោកអ្នកព្រួយបារម្ភបំផុត?»",
    "\"The yield is lower than elsewhere\"": "«ទិន្នផលទាបជាងកន្លែងផ្សេង»",
    "Agree in part: \"Net yield here is 5 to 7%. Lower than some emerging markets, higher than most developed ones.\" It's in US dollars, with no currency risk, in a market recovering from its low.":
        "យល់ស្របមួយផ្នែក៖ «ទិន្នផលសុទ្ធនៅទីនេះគឺពី ៥ ទៅ ៧%។ ទាបជាងទីផ្សារកំពុងរីកចម្រើនមួយចំនួន ប៉ុន្តែខ្ពស់ជាងទីផ្សារអភិវឌ្ឍន៍ភាគច្រើន។» វាគិតជាប្រាក់ដុល្លារអាមេរិក គ្មានហានិភ័យប្តូរប្រាក់ ក្នុងទីផ្សារដែលកំពុងងើបឡើងវិញពីចំណុចទាប។",
    "Bring in a verified case, like REAKH's BKK1 study (about 6.85% a year), as real evidence.":
        "លើកយកករណីដែលបានផ្ទៀងផ្ទាត់ ដូចជាការសិក្សានៅបឹងកេងកង ១ របស់ REAKH (ប្រហែល ៦.៨៥% ក្នុងមួយឆ្នាំ) ជាភស្តុតាងជាក់ស្តែង។",
    "\"I don't know this developer\"": "«ខ្ញុំមិនស្គាល់ក្រុមហ៊ុនអភិវឌ្ឍន៍នេះទេ»",
    "\"That's the right instinct. The developer's record is the biggest risk here. This developer has finished 7 projects. Would their delivery record help?\"":
        "«នោះជាការគិតដ៏ត្រឹមត្រូវ។ ប្រវត្តិរបស់ក្រុមហ៊ុនអភិវឌ្ឍន៍គឺជាហានិភ័យធំបំផុតនៅទីនេះ។ ក្រុមហ៊ុននេះបានបញ្ចប់គម្រោងចំនួន ៧ រួចមកហើយ។ តើការពិនិត្យមើលប្រវត្តិប្រគល់ផ្ទះរបស់ពួកគេអាចជួយបានទេ?»",
    "Always offer proof, not just reassurance.":
        "ផ្តល់ភស្តុតាងជានិច្ច មិនមែនគ្រាន់តែជាការលួងចិត្តនោះឡើយ។",
    "\"Capital Gains Tax makes it less attractive\"":
        "«ពន្ធលើចំណេញមូលធនធ្វើឱ្យវាមិនសូវទាក់ទាញ»",
    "\"The tax is on the profit, not the sale price. Sell for $200,000 after buying for $100,000 with $40,000 in costs, and the tax is $12,000: a small part of a 7 to 10 year return.\"":
        "«ពន្ធគឺគិតលើប្រាក់ចំណេញ មិនមែនលើតម្លៃលក់សរុបទេ។ លក់បាន $200,000 បន្ទាប់ពីទិញ $100,000 និងមានចំណាយ $40,000 ពន្ធគឺត្រឹមតែ $12,000 ប៉ុណ្ណោះ៖ ជាចំណែកតូចមួយនៃផលចំណេញរយៈពេល ៧ ទៅ ១០ ឆ្នាំ។»",
    "Always work out the real number. Never leave CGT as a vague worry.":
        "គណនាតួលេខពិតប្រាកដជានិច្ច។ កុំទុកឱ្យពន្ធ CGT ក្លាយជាការព្រួយបារម្ភស្រពេចស្រពិលឱ្យសោះ។",
    "\"I want to think about it\"": "«ខ្ញុំចង់គិតមើលសិន»",
    "Ask: \"Of course. Is there a part you'd like to think through more?\" Then answer the real concern.":
        "សួរថា៖ «ពិតប្រាកដណាស់។ តើមានផ្នែកណាដែលលោកអ្នកចង់ពិចារណាបន្ថែមដែរឬទេ?» រួចឆ្លើយតបនឹងការព្រួយបារម្ភពិតប្រាកដ។",
    "Never accept it as final without asking what's behind it.":
        "កុំទទួលយកវាថាជាការសម្រេចចិត្តចុងក្រោយ ដោយមិនបានសួរពីអ្វីដែលនៅពីក្រោយវាឱ្យសោះ។",
    "\"The yield seems lower than other markets.\" The professional answer is:":
        "«ទិន្នផលហាក់ដូចជាទាបជាងទីផ្សារផ្សេងទៀត។» ចម្លើយបែបវិជ្ជាជីវៈគឺ៖",
    "Partial agreement, context and real evidence. Never argue with a fact, and never dodge.":
        "ការយល់ស្របមួយផ្នែក ការពន្យល់ពីបរិបទ និងភស្តុតាងជាក់ស្តែង។ កុំប្រកែកជាមួយការពិត និងកុំគេចវេះឱ្យសោះ។",
    "What is always your first step with an objection?":
        "តើអ្វីជាជំហានដំបូងជានិច្ចរបស់អ្នកចំពោះការជំទាស់?",
    "Jumping to a counter-argument feels like you aren't listening, even if your facts are right.":
        "ការប្រញាប់ប្រកែកតបវិញធ្វើឱ្យមានអារម្មណ៍ថាអ្នកមិនបានស្តាប់ ទោះបីជាការពិតរបស់អ្នកត្រឹមត្រូវក៏ដោយ។",
    "\"I want to think about it.\" Next you:":
        "«ខ្ញុំចង់គិតមើលសិន។» បន្ទាប់មកអ្នក៖",
    "It almost always hides a specific concern. Asking brings it out.":
        "វាស្ទើរតែតែងតែលាក់បាំងនូវការព្រួយបារម្ភជាក់លាក់មួយ។ ការសួរបញ្ជាក់ទាញវាចេញមកក្រៅ។",
    "The Capital Gains Tax (CGT) objection is best handled by:":
        "ការជំទាស់លើពន្ធលើចំណេញមូលធន (CGT) ត្រូវបានដោះស្រាយល្អបំផុតដោយ៖",
    "A vague worry becomes manageable once the client sees the real, modest number.":
        "ការព្រួយបារម្ភស្រពេចស្រពិលក្លាយជារឿងដែលអាចគ្រប់គ្រងបាន នៅពេលអតិថិជនឃើញតួលេខពិតប្រាកដដ៏សមរម្យ។",
    "Which objection would you find hardest to answer? Write how you would handle it: acknowledge, clarify, answer with data, confirm, move forward.":
        "តើការជំទាស់ណាដែលអ្នកយល់ថាពិបាកឆ្លើយបំផុត? សរសេរពីរបៀបដែលអ្នកនឹងដោះស្រាយវា៖ ទទួលស្គាល់, សាកសួរឱ្យច្បាស់, ឆ្លើយតបដោយទិន្នន័យ, ផ្ទៀងផ្ទាត់បញ្ជាក់, បន្តទៅមុខ។",
    "Handling \"the market feels risky\"":
        "ការដោះស្រាយ «ទីផ្សារហាក់ដូចជាមានហានិភ័យ»",
    "Acknowledge, clarify, answer with data, confirm.":
        "ទទួលស្គាល់, សាកសួរឱ្យច្បាស់, ឆ្លើយតបដោយទិន្នន័យ, ផ្ទៀងផ្ទាត់បញ្ជាក់។",
    "Did the agent acknowledge before answering? Did they ask what was behind the objection?":
        "តើភ្នាក់ងារបានទទួលស្គាល់មុនពេលឆ្លើយដែរឬទេ? តើពួកគេបានសួរពីអ្វីដែលនៅពីក្រោយការជំទាស់ដែរឬទេ?",
    "Acknowledge, clarify, answer with data. Skipping \"clarify\" is the most common mistake: you end up guessing at the concern instead of answering it.":
        "ទទួលស្គាល់, សាកសួរឱ្យច្បាស់, ឆ្លើយតបដោយទិន្នន័យ។ ការរំលង «ការសាកសួរឱ្យច្បាស់» គឺជាកំហុសទូទៅបំផុត៖ អ្នកនឹងបញ្ចប់ដោយការទាយពីការព្រួយបារម្ភ ជំនួសឱ្យការឆ្លើយតបចំៗ។",

    # L26: Site visits & property presentations
    "Prepare, run and debrief a site visit professionally":
        "រៀបចំ ដំណើរការ និងវាយតម្លៃឡើងវិញនូវការចុះទស្សនាទីតាំងប្រកបដោយវិជ្ជាជីវៈ",
    "Know what to point out on a walkthrough, and what never to say":
        "ដឹងពីអ្វីដែលត្រូវចង្អុលបង្ហាញក្នុងពេលដើរមើល និងអ្វីដែលមិនត្រូវនិយាយដាច់ខាត",
    "Turn a strong site visit into one clear next step":
        "បង្វែរការទស្សនាទីតាំងដ៏រលូនឱ្យទៅជាជំហានបន្ទាប់ដ៏ច្បាស់លាស់មួយ",
    "Before the visit": "មុនការទស្សនា",
    "Preparation is the visit": "ការរៀបចំទុកជាមុនកំណត់ភាពជោគជ័យនៃការទស្សនា",
    "Preparation decides most of the visit, before a single door opens.":
        "ការរៀបចំទុកជាមុនសម្រេចលទ្ធផលភាគច្រើននៃការទស្សនា មុនពេលទ្វារមួយរបើកទៅទៀត។",
    "Most agents turn up and react to whatever happens. Professional agents prepare, and preparation decides most of the outcome. A well-prepared visit builds authority before a single door opens.":
        "ភ្នាក់ងារភាគច្រើនគ្រាន់តែទៅដល់ទីតាំង ហើយចាំដោះស្រាយតាមកាលៈទេសៈ។ ភ្នាក់ងារអាជីពរៀបចំទុកជាមុន ហើយការរៀបចំសម្រេចលទ្ធផលភាគច្រើន។ ការទស្សនាដែលបានរៀបចំយ៉ាងល្អកសាងអំណាចនៃវិជ្ជាជីវៈ មុនពេលទ្វារមួយរបើកទៅទៀត។",
    "Research the unit before you arrive": "ស្រាវជ្រាវយូនីតមុនពេលអ្នកទៅដល់",
    "Know the floor, unit number, size, view, management fee and payment schedule. If you check your phone for basic answers on site, you have already lost ground.":
        "ដឹងពីជាន់ លេខយូនីត ទំហំ ប្លង់ទិដ្ឋភាព ថ្លៃសេវាគ្រប់គ្រង និងកាលវិភាគបង់ប្រាក់។ ប្រសិនបើអ្នកអោនមើលទូរសព្ទដើម្បីរកចម្លើយមូលដ្ឋាននៅនឹងកន្លែង អ្នកបានបាត់បង់ប្រៀបរួចទៅហើយ។",
    "Set the agenda before arrival": "កំណត់របៀបវារៈមុនពេលទៅដល់",
    "Message the client first: \"We'll see the unit and the facilities, meet the building team if they're in, and I'll take you through the full costs.\" It signals structure.":
        "ផ្ញើសារទៅកាន់អតិថិជនជាមុន៖ «យើងនឹងមើលយូនីត និងគ្រឿងបរិក្ខារ ជួបក្រុមការងារអគារប្រសិនបើពួកគេនៅទីនោះ ហើយខ្ញុំនឹងពន្យល់លោកអ្នកពីការចំណាយពេញលេញ។» វាបង្ហាញពីភាពមានរចនាសម្ព័ន្ធ។",
    "Know the foreign quota": "ដឹងពីកូតាជនបរទេស",
    "Confirm how much of the foreign quota is left before the visit. If it's low, tell the client before, not on site. Surprises on site destroy confidence.":
        "ផ្ទៀងផ្ទាត់ថាតើនៅសល់កូតាជនបរទេសប៉ុន្មានមុនពេលទស្សនា។ ប្រសិនបើវានៅសល់តិច ចូរប្រាប់អតិថិជនជាមុន មិនមែនចាំដល់កន្លែងទើបប្រាប់ទេ។ ការភ្ញាក់ផ្អើលនៅនឹងកន្លែងបំផ្លាញទំនុកចិត្ត។",
    "Prepare your answers": "រៀបចំចម្លើយរបស់អ្នកទុកជាមុន",
    "Expect the 2 or 3 concerns most likely for this client's profile, and prepare the data before you walk in.":
        "រំពឹងទុកនូវការព្រួយបារម្ភ ២ ឬ ៣ ដែលទំនងជានឹងកើតមានបំផុតសម្រាប់អតិថិជននេះ ហើយរៀបចំទិន្នន័យឱ្យរួចរាល់មុនពេលអ្នកដើរចូល។",
    "Research the unit": "ស្រាវជ្រាវយូនីត",
    "Floor, sqm, view, fees, payment plan": "ជាន់, ទំហំម២, ទិដ្ឋភាព, ថ្លៃសេវា, គម្រោងបង់ប្រាក់",
    "Set the agenda": "កំណត់របៀបវារៈ",
    "Tell the client what to expect": "ប្រាប់អតិថិជនពីអ្វីដែលត្រូវរំពឹងទុក",
    "Check the quota": "ពិនិត្យកូតា",
    "Confirm the foreign share left": "បញ្ជាក់ចំណែកជនបរទេសដែលនៅសល់",
    "Prepare for objections": "រៀបចំសម្រាប់ការជំទាស់",
    "Think through likely concerns": "គិតគូរឱ្យច្បាស់ពីការព្រួយបារម្ភដែលអាចកើតមាន",
    "During the visit": "ក្នុងអំឡុងពេលទស្សនា",
    "What to do, and what never to say": "អ្វីដែលត្រូវធ្វើ និងអ្វីដែលមិនត្រូវនិយាយ",
    "The visit is the client's chance to check. Guide, don't sell.":
        "ការទស្សនាគឺជាឱកាសរបស់អតិថិជនក្នុងការត្រួតពិនិត្យ។ ធ្វើជាអ្នកណែនាំ កុំធ្វើជាអ្នកលក់។",
    "A site visit is not a sales show. It is the client's chance to discover and check. Your role is to guide, not to sell.":
        "ការចុះទស្សនាទីតាំងមិនមែនជាការសម្តែងលក់ដូរទេ។ វាជាឱកាសរបស់អតិថិជនក្នុងការស្វែងយល់ និងត្រួតពិនិត្យ។ តួនាទីរបស់អ្នកគឺណែនាំ មិនមែនលក់ឡើយ។",
    "Let the client lead": "ទុកឱ្យអតិថិជនដើរនាំមុខ",
    "Open the door and step back. Let the client move through the space and note what they comment on. Their reactions are qualifying information.":
        "បើកទ្វារ រួចថយក្រោយមួយជំហាន។ ទុកឱ្យអតិថិជនដើរមើលលំហ និងកត់សម្គាល់អ្វីដែលពួកគេបញ្ចេញយោបល់។ ប្រតិកម្មរបស់ពួកគេគឺជាព័ត៌មានវាយតម្លៃដ៏សំខាន់។",
    "Specifics, not general praise": "និយាយចំណុចជាក់លាក់ មិនមែនការសរសើរទូទៅឡើយ",
    "\"This is the 17th floor, facing south. Direct sun from 9 a.m. to 3 p.m.\" Not \"the views are amazing.\" Specifics sound like an expert. Praise sounds like a tour guide.":
        "«នេះជាជាន់ទី ១៧ បែរមុខទៅទិសខាងត្បូង។ ពន្លឺថ្ងៃចំពីម៉ោង ៩ ព្រឹកដល់ ៣ រសៀល។» មិនមែននិយាយថា «ទេសភាពស្អាតអស្ចារ្យណាស់» នោះទេ។ ភាពជាក់លាក់ស្តាប់ទៅដូចជាអ្នកជំនាញ។ ការសរសើរទូទៅស្តាប់ទៅដូចជាមគ្គុទ្ទេសក៍ទេសចរណ៍។",
    "Introduce the building team": "ណែនាំក្រុមការងារគ្រប់គ្រងអគារ",
    "If you can, introduce the building manager or reception. A third party, especially a Japanese management brand, carries more weight than you do.":
        "ប្រសិនបើអាច សូមណែនាំអ្នកគ្រប់គ្រងអគារ ឬផ្នែកទទួលភ្ញៀវ។ ភាគីទីបី ជាពិសេសម៉ាកគ្រប់គ្រងបែបជប៉ុន មានទម្ងន់ទុកចិត្តច្រើនជាងអ្នកទៅទៀត។",
    "No urgency on site": "កុំបង្កើតភាពបន្ទាន់នៅនឹងកន្លែង",
    "\"Only 3 units left on this floor\" is a pressure tactic serious buyers see at once. If stock really is low, say it once, as a fact.":
        "«សល់តែ ៣ យូនីតទៀតប៉ុណ្ណោះនៅលើជាន់នេះ» គឺជាល្បិចដាក់សម្ពាធដែលអ្នកទិញពិតប្រាកដមើលធ្លុះភ្លាមៗ។ ប្រសិនបើចំនួនពិតជាសល់តិចមែន សូមនិយាយវាម្តងជាការពិតជាក់ស្តែង។",
    "After the visit": "បន្ទាប់ពីការទស្សនា",
    "The debrief is where deals are won": "ការវាយតម្លៃឡើងវិញគឺជាកន្លែងដែលកិច្ចព្រមព្រៀងត្រូវបានឈ្នះ",
    "The 15 minutes after the visit are the most valuable advisory time.":
        "១៥ នាទីបន្ទាប់ពីការទស្សនា គឺជាពេលវេលាប្រឹក្សាដែលមានតម្លៃបំផុត។",
    "The 15 minutes after a visit, in the lobby, a café or on the phone, are the most valuable advisory time in the whole process. Use them on purpose.":
        "១៥ នាទីបន្ទាប់ពីការទស្សនា នៅកន្លែងទទួលភ្ញៀវ ហាងកាហ្វេ ឬតាមទូរសព្ទ គឺជាពេលវេលាប្រឹក្សាដែលមានតម្លៃបំផុតក្នុងដំណើរការទាំងមូល។ ចូរប្រើប្រាស់វាដោយមានគោលដៅច្បាស់លាស់។",
    "Ask three questions straight away": "សួរសំណួរ ៣ ភ្លាមៗ",
    "\"What did you like most?\" \"What concerned you?\" \"Does this feel like the right kind of property for what you told me?\" Their answers show you the next step.":
        "«តើលោកអ្នកពេញចិត្តអ្វីជាងគេ?» «តើមានចំណុចណាដែលលោកអ្នកបារម្ភដែរឬទេ?» «តើនេះមានអារម្មណ៍ថាជាប្រភេទអចលនទ្រព្យត្រឹមត្រូវសម្រាប់អ្វីដែលលោកអ្នកបានប្រាប់ខ្ញុំដែរឬទេ?» ចម្លើយរបស់ពួកគេបង្ហាញអ្នកពីជំហានបន្ទាប់។",
    "Confirm or change your recommendation": "បញ្ជាក់ ឬផ្លាស់ប្តូរការណែនាំរបស់អ្នក",
    "\"Given what you said about space, the 2-bedroom in the same building may fit better. Can I show you that one next?\"":
        "«ផ្អែកលើអ្វីដែលលោកអ្នកបានលើកឡើងអំពីទំហំ បន្ទប់គេង ២ នៅក្នុងអគារដដែលនេះអាចនឹងសមស្របជាង។ តើខ្ញុំអាចបង្ហាញលោកអ្នកនូវយូនីតនោះបន្ទាប់បានទេ?»",
    "Propose one next step": "ស្នើឡើងនូវជំហានបន្ទាប់តែមួយគត់",
    "\"The natural next step is to review the contract together. Shall I arrange it with our legal team this week?\" One step. Never push to close.":
        "«ជំហានបន្ទាប់ដ៏ត្រឹមត្រូវ គឺការពិនិត្យមើលកិច្ចសន្យាជាមួយគ្នា។ តើខ្ញុំគួររៀបចំវាជាមួយក្រុមច្បាប់របស់យើងក្នុងសប្តាហ៍នេះដែរឬទេ?» ជំហានតែមួយ។ កុំរុញច្រានដើម្បីបិទការលក់ឱ្យសោះ។",
    "Send a written summary within 24 hours": "ផ្ញើសេចក្តីសង្ខេបជាលាយលក្ខណ៍អក្សរក្នុងរយៈពេល ២៤ ម៉ោង",
    "The unit you saw, what you noticed, open questions and the agreed next step. Standard after every visit.":
        "យូនីតដែលបានមើល អ្វីដែលបានកត់សម្គាល់ សំណួរដែលនៅសេសសល់ និងជំហានបន្ទាប់ដែលបានព្រមព្រៀងគ្នា។ ជាស្តង់ដារបន្ទាប់ពីរាល់ការទស្សនា។",
    "Before a site visit, the most important thing to confirm is:":
        "មុនការចុះទស្សនាទីតាំង អ្វីដែលសំខាន់បំផុតដែលត្រូវផ្ទៀងផ្ទាត់គឺ៖",
    "Know the unit before you go, especially the foreign quota. If it's nearly full, say so before the visit.":
        "ដឹងពីយូនីតឱ្យច្បាស់មុនពេលអ្នកទៅ ជាពិសេសកូតាជនបរទេស។ ប្រសិនបើវាជិតពេញ ចូរប្រាប់មុនពេលទស្សនា។",
    "On site, the client says \"the views are amazing.\" You say:":
        "នៅនឹងកន្លែង អតិថិជននិយាយថា «ទេសភាពស្អាតអស្ចារ្យណាស់»។ អ្នកនិយាយថា៖",
    "Specifics sound like an Investment Advisor. Agreeing with \"amazing\" sounds like a tour guide.":
        "ភាពជាក់លាក់ស្តាប់ទៅដូចជាទីប្រឹក្សាវិនិយោគ។ ការគ្រាន់តែយល់ស្របថា «ស្អាតអស្ចារ្យ» ស្តាប់ទៅដូចជាមគ្គុទ្ទេសក៍ទេសចរណ៍។",
    "Right after a visit, you ask:": "ភ្លាមៗបន្ទាប់ពីការទស្សនា អ្នកសួរថា៖",
    "These three show what they liked, what still worries them, and whether it fits.":
        "សំណួរទាំងបីនេះបង្ហាញពីអ្វីដែលពួកគេចូលចិត្ត អ្វីដែលពួកគេនៅបារម្ភ និងថាតើវាសមស្របដែរឬទេ។",
    "After a strong first site visit, the right next step is:":
        "បន្ទាប់ពីការចុះទស្សនាទីតាំងលើកដំបូងដ៏រលូន ជំហានបន្ទាប់ដ៏ត្រឹមត្រូវគឺ៖",
    "One clear step. Pushing to close on the day of a first visit is pressure, not advice.":
        "ជំហានច្បាស់លាស់តែមួយ។ ការព្យាយាមបិទការលក់នៅថ្ងៃទស្សនាលើកដំបូង គឺជាការដាក់សម្ពាធ មិនមែនជាការផ្តល់ដំបូន្មានឡើយ។",
    "Describe your ideal site visit, from the message you send before arrival to the written summary the next day.":
        "រៀបរាប់ពីការចុះទស្សនាទីតាំងដ៏ល្អឥតខ្ចោះរបស់អ្នក ចាប់ពីសារដែលអ្នកផ្ញើមុនពេលទៅដល់ រហូតដល់សេចក្តីសង្ខេបជាលាយលក្ខណ៍អក្សរនៅថ្ងៃបន្ទាប់។",
    "The debrief after a site visit": "ការវាយតម្លៃឡើងវិញបន្ទាប់ពីការទស្សនាទីតាំង",
    "Ask all three questions before you suggest anything.":
        "សួរសំណួរទាំងបីឱ្យអស់ មុនពេលអ្នកស្នើអ្វីមួយ។",
    "Did the agent ask all three questions before proposing anything? Did the change of unit feel natural?":
        "តើភ្នាក់ងារបានសួរសំណួរទាំងបីមុនពេលស្នើអ្វីមួយដែរឬទេ? តើការផ្លាស់ប្តូរយូនីតមានអារម្មណ៍ធម្មជាតិដែរឬទេ?",
    "The three questions are not small talk. The client's answers tell you exactly what to do next. Listen before you speak.":
        "សំណួរទាំងបីមិនមែនជាការជជែកលេងនោះទេ។ ចម្លើយរបស់អតិថិជនប្រាប់អ្នកយ៉ាងច្បាស់ពីអ្វីដែលត្រូវធ្វើបន្ទាប់។ ស្តាប់មុនពេលអ្នកនិយាយ។",

    # L27: Writing proposals & follow-ups
    "Write a professional proposal after every client meeting":
        "សរសេរសំណើប្រកបដោយវិជ្ជាជីវៈបន្ទាប់ពីរាល់ការប្រជុំជាមួយអតិថិជន",
    "Write follow-ups that add value instead of pressure":
        "សរសេរសារតាមដានដែលបន្ថែមតម្លៃ ជំនួសឱ្យការដាក់សម្ពាធ",
    "Know the difference between a check-in and a chase":
        "ដឹងពីភាពខុសគ្នារវាងការតាមដានសួរសុខទុក្ខ និងការដេញតាម",
    "Why writing matters": "ហេតុអ្វីការសរសេរមានសារៈសំខាន់",
    "The document is the professional": "ឯកសារគឺជាតំណាងនៃវិជ្ជាជីវៈ",
    "Conversations are forgotten. The written summary is what the client decides with.":
        "ការសន្ទនានឹងត្រូវភ្លេច។ សេចក្តីសង្ខេបជាលាយលក្ខណ៍អក្សរគឺជាអ្វីដែលអតិថិជនប្រើដើម្បីសម្រេចចិត្ត។",
    "Conversations are forgotten. A written summary is what the client goes back to when deciding, often days later and often shared with family or advisors abroad. A good proposal can close a deal without another meeting. A poor one can undo a great meeting.":
        "ការសន្ទនានឹងត្រូវភ្លេច។ សេចក្តីសង្ខេបជាលាយលក្ខណ៍អក្សរគឺជាអ្វីដែលអតិថិជនត្រឡប់ទៅមើលឡើងវិញនៅពេលសម្រេចចិត្ត ជាញឹកញាប់ច្រើនថ្ងៃក្រោយមក និងត្រូវបានចែករំលែកជាមួយគ្រួសារ ឬទីប្រឹក្សានៅបរទេស។ សំណើដ៏ល្អមួយអាចបិទកិច្ចព្រមព្រៀងបានដោយមិនចាំបាច់មានការប្រជុំមួយទៀតឡើយ។ សំណើខ្សោយអាចបំផ្លាញការប្រជុំដ៏អស្ចារ្យមួយបាន។",
    "Every client meeting: a same-day written summary":
        "រាល់ការប្រជុំជាមួយអតិថិជន៖ សេចក្តីសង្ខេបជាលាយលក្ខណ៍អក្សរក្នុងថ្ងៃដដែល",
    "Every site visit: a written summary within 24 hours":
        "រាល់ការទស្សនាទីតាំង៖ សេចក្តីសង្ខេបជាលាយលក្ខណ៍អក្សរក្នុងរយៈពេល ២៤ ម៉ោង",
    "Every qualified investor: a written proposal within 48 hours of the first meeting":
        "រាល់វិនិយោគិនដែលមានលក្ខណៈសម្បត្តិគ្រប់គ្រាន់៖ សំណើជាលាយលក្ខណ៍អក្សរក្នុងរយៈពេល ៤៨ ម៉ោងបន្ទាប់ពីការប្រជុំដំបូង",
    "Clear, structured, data-led. No marketing language, no pressure":
        "ច្បាស់លាស់ មានរចនាសម្ព័ន្ធ ផ្អែកលើទិន្នន័យ។ គ្មានភាសាទីផ្សារ គ្មានសម្ពាធ",
    "The proposal": "សំណើ",
    "What a professional proposal must contain": "អ្វីដែលសំណើវិជ្ជាជីវៈត្រូវតែមាន",
    "A proposal is an advisory document, not a brochure. Every section has a job.":
        "សំណើគឺជាឯកសារផ្តល់ដំបូន្មាន មិនមែនជាខិត្តប័ណ្ណឡើយ។ ផ្នែកនីមួយៗសុទ្ធតែមានតួនាទីរបស់វា។",
    "A proposal is not a brochure. It is an advisory document, and every section has a job.":
        "សំណើមិនមែនជាខិត្តប័ណ្ណទេ។ វាជាឯកសារផ្តល់ដំបូន្មាន ហើយផ្នែកនីមួយៗមានតួនាទីរបស់វា។",
    "The client's situation": "ស្ថានភាពរបស់អតិថិជន",
    "Two or three sentences on what the client told you: goal, timeline, budget and risk comfort. It shows you listened.":
        "ពីរ ឬបីប្រយោគអំពីអ្វីដែលអតិថិជនបានប្រាប់អ្នក៖ គោលដៅ ពេលវេលា ថវិកា និងកម្រិតទទួលយកហានិភ័យ។ វាបង្ហាញថាអ្នកបានស្តាប់។",
    "Your recommendation, and why": "ការណែនាំរបស់អ្នក និងហេតុផល",
    "The 1 or 2 projects you recommend, and why each one fits what this client said, not why it's a good project in general.":
        "គម្រោង ១ ឬ ២ ដែលអ្នកណែនាំ និងហេតុផលដែលគម្រោងនីមួយៗសមស្របនឹងអ្វីដែលអតិថិជននេះបាននិយាយ មិនមែនគ្រាន់តែជាគម្រោងល្អទូទៅនោះឡើយ។",
    "The numbers": "តួលេខ",
    "Net yield, the total cost including transfer tax, the monthly income estimate, and Capital Gains Tax (CGT) on an example sale. Show your working.":
        "ទិន្នផលសុទ្ធ ការចំណាយសរុបរួមទាំងពន្ធប្រថាប់ត្រា ការប៉ាន់ស្មានប្រាក់ចំណូលប្រចាំខែ និងពន្ធលើចំណេញមូលធន (CGT) លើការលក់ជាឧទាហរណ៍។ បង្ហាញការគណនារបស់អ្នក។",
    "The risks, stated clearly": "ហានិភ័យ បញ្ជាក់ឱ្យបានច្បាស់លាស់",
    "The 2 or 3 risks that matter most for this client: how fast they could sell, CGT, vacancy, construction risk if it's off-plan. This section builds the most trust.":
        "ហានិភ័យ ២ ឬ ៣ ដែលសំខាន់បំផុតសម្រាប់អតិថិជននេះ៖ តើអាចលក់ចេញវិញបានលឿនប៉ុណ្ណា ពន្ធ CGT បន្ទប់ទំនេរ ហានិភ័យសំណង់បើជាគម្រោងប្លង់។ ផ្នែកនេះហើយដែលកសាងការទុកចិត្តខ្លាំងបំផុត។",
    "One next step": "ជំហានបន្ទាប់តែមួយគត់",
    "One action: \"I suggest a contract review with our legal team this week.\" Not a list of options.":
        "សកម្មភាពតែមួយ៖ «ខ្ញុំសូមស្នើឱ្យមានការពិនិត្យកិច្ចសន្យាជាមួយក្រុមច្បាប់របស់យើងក្នុងសប្តាហ៍នេះ។» មិនមែនជាបញ្ជីជម្រើសឡើយ។",
    "Situation": "ស្ថានភាព",
    "What the client told you": "អ្វីដែលអតិថិជនបានប្រាប់អ្នក",
    "Recommendation": "ការណែនាំ",
    "1 or 2 projects, and why": "គម្រោង ១ ឬ ២ និងមូលហេតុ",
    "Net yield, full cost, CGT": "ទិន្នផលសុទ្ធ, ថ្លៃដើមពេញលេញ, ពន្ធ CGT",
    "Stated clearly, not hidden": "បញ្ជាក់ច្បាស់លាស់ មិនលាក់បាំង",
    "One clear action": "សកម្មភាពច្បាស់លាស់តែមួយ",
    "Follow-up principles": "គោលការណ៍តាមដាន",
    "Add value or stay silent": "បន្ថែមតម្លៃ ឬនៅស្ងៀម",
    "Every follow-up adds something: an update, a useful number, an answer. Never just “checking in.”":
        "រាល់ការតាមដានត្រូវបន្ថែមអ្វីមួយជានិច្ច៖ បច្ចុប្បន្នភាព តួលេខមានប្រយោជន៍ ឬចម្លើយ។ កុំគ្រាន់តែ «សួរសុខទុក្ខ» ឱ្យសោះ។",
    "The most common mistake is a message that adds nothing and just says \"checking in.\" That is pressure dressed up as care. Professional follow-ups always add something: a market update, a useful number, or the answer to an open question.":
        "កំហុសទូទៅបំផុតគឺសារដែលមិនបន្ថែមតម្លៃអ្វីសោះ ហើយគ្រាន់តែនិយាយថា «សួរសុខទុក្ខ»។ នោះគឺជាសម្ពាធដែលបន្លំខ្លួនជាការយកចិត្តទុកដាក់។ ការតាមដានបែបវិជ្ជាជីវៈតែងតែបន្ថែមអ្វីមួយ៖ បច្ចុប្បន្នភាពទីផ្សារ តួលេខមានប្រយោជន៍ ឬចម្លើយចំពោះសំណួរដែលនៅសេសសល់។",
    "The check-in with a reason": "ការសួរសុខទុក្ខដោយមានមូលហេតុច្បាស់លាស់",
    "\"The foreign quota in the building you liked is now 64% this week, which matters for your timeline. Happy to discuss.\"":
        "«កូតាជនបរទេសនៅក្នុងអគារដែលលោកអ្នកពេញចិត្តឥឡូវនេះឡើងដល់ ៦៤% ក្នុងសប្តាហ៍នេះ ដែលវាពាក់ព័ន្ធនឹងពេលវេលាកំណត់របស់លោកអ្នក។ រីករាយនឹងពិភាក្សាជានិច្ច។»",
    "The answer to an open question": "ចម្លើយចំពោះសំណួរដែលនៅសេសសល់",
    "If you couldn't answer something in the meeting, the follow-up is the answer: \"You asked about the management fee. I confirmed it's $1.8 per sqm a month.\"":
        "ប្រសិនបើអ្នកមិនអាចឆ្លើយអ្វីមួយក្នុងការប្រជុំ ការតាមដានគឺជាចម្លើយ៖ «លោកអ្នកបានសួរអំពីថ្លៃសេវាគ្រប់គ្រង។ ខ្ញុំបានផ្ទៀងផ្ទាត់ហើយ គឺ ១.៨ ដុល្លារក្នុងមួយម៉ែត្រការ៉េក្នុងមួយខែ។»",
    "After silence": "បន្ទាប់ពីភាពស្ងាត់ស្ងៀម",
    "After 7 to 10 days with no reply: \"I wanted to reach out, not to push, but to check if anything has changed in your timeline. I'm happy to send anything new that helps.\" \"Are you still interested?\" is not professional.":
        "បន្ទាប់ពី ៧ ទៅ ១០ ថ្ងៃដោយគ្មានការឆ្លើយតប៖ «ខ្ញុំចង់ទាក់ទងមកលោកអ្នក មិនមែនដើម្បីដាក់សម្ពាធទេ ប៉ុន្តែដើម្បីសួរថាតើមានការផ្លាស់ប្តូរណាមួយនៅក្នុងកាលវិភាគរបស់លោកអ្នកដែរឬទេ។ ខ្ញុំរីករាយនឹងផ្ញើព័ត៌មានថ្មីៗដែលអាចជួយបាន។» សំណួរថា «តើលោកអ្នកនៅតែចាប់អារម្មណ៍ទេ?» គឺមិនមែនជាវិជ្ជាជីវៈឡើយ។",
    "A professional proposal must always include:":
        "សំណើប្រកបដោយវិជ្ជាជីវៈត្រូវតែរួមបញ្ចូលជានិច្ចនូវ៖",
    "Situation shows you listened. Recommendation shows you matched. Numbers show precision. Risks show honesty. One step shows clarity.":
        "ស្ថានភាពបង្ហាញថាអ្នកបានស្តាប់។ ការណែនាំបង្ហាញថាអ្នកបានផ្គូផ្គងត្រឹមត្រូវ។ តួលេខបង្ហាញពីភាពជាក់លាក់។ ហានិភ័យបង្ហាញពីភាពស្មោះត្រង់។ ជំហានតែមួយបង្ហាញពីភាពច្បាស់លាស់។",
    "A client hasn't replied for 8 days. You send:":
        "អតិថិជនមិនបានឆ្លើយតបរយៈពេល ៨ ថ្ងៃ។ អ្នកផ្ញើ៖",
    "It opens the door without pushing through it.":
        "វាបើកទ្វារដោយមិនចាំបាច់រុញច្រានចូលឡើយ។",
    "The risks section of a proposal is:":
        "ផ្នែកហានិភ័យនៃសំណើគឺ៖",
    "It is the most trust-building part of the proposal. Make it clear and specific, not a legal footnote.":
        "វាជាផ្នែកដែលកសាងការទុកចិត្តខ្លាំងបំផុតនៃសំណើ។ ធ្វើឱ្យវាច្បាស់លាស់ និងជាក់លាក់ កុំធ្វើដូចជាកំណត់សម្គាល់ច្បាប់នៅបាតទំព័រឱ្យសោះ។",
    "Which is a professional follow-up?":
        "តើមួយណាជាការតាមដានបែបវិជ្ជាជីវៈ?",
    "It answers an open question with new information, and adds no pressure.":
        "វាឆ្លើយតបសំណួរដែលនៅសេសសល់ជាមួយព័ត៌មានថ្មី និងមិនបន្ថែមសម្ពាធអ្វីឡើយ។",
    "Write a professional proposal for a Japanese investor with a budget of $200K, whose main concern is whether the developer is reliable.":
        "សរសេរសំណើវិជ្ជាជីវៈសម្រាប់វិនិយោគិនជប៉ុនដែលមានថវិកា $200K ដែលការព្រួយបារម្ភចម្បងរបស់គាត់គឺថាតើក្រុមហ៊ុនអភិវឌ្ឍន៍គួរឱ្យទុកចិត្តដែរឬទេ។",
    "A follow-up after a first meeting with a German investor":
        "ការតាមដានបន្ទាប់ពីការប្រជុំដំបូងជាមួយវិនិយោគិនអាល្លឺម៉ង់",
    "He is 52, interested in a completed, managed BKK1 condo, with a budget of $200K and 3 to 6 months. His main worry is selling later. You're writing his follow-up.":
        "គាត់មានអាយុ ៥២ ឆ្នាំ ចាប់អារម្មណ៍លើខុនដូនៅបឹងកេងកង ១ ដែលសាងសង់រួច និងមានការគ្រប់គ្រងស្រាប់ ជាមួយថវិកា $200K ក្នុងរយៈពេល ៣ ទៅ ៦ ខែ។ ការព្រួយបារម្ភចម្បងរបស់គាត់គឺការលក់ចេញវិញនៅពេលក្រោយ។ អ្នកកំពុងសរសេរសារតាមដានជូនគាត់។",
    "Read your message aloud to a colleague, then swap.":
        "អានសាររបស់អ្នកឮៗទៅកាន់សហការី រួចប្តូរវេនគ្នា។",
    "Any pressure language? Were the risks visible? Was there exactly one next step?":
        "តើមានភាសាដាក់សម្ពាធដែរឬទេ? តើហានិភ័យត្រូវបានបង្ហាញច្បាស់ដែរឬទេ? តើមានជំហានបន្ទាប់តែមួយគត់ដែរឬទេ?",
    "The best follow-up reads like a memo from a trusted advisor. If any agent could have sent it, it isn't good enough. Make it specific to what this client told you.":
        "ការតាមដានដ៏ល្អបំផុតស្តាប់ទៅដូចជាកំណត់ត្រាពីទីប្រឹក្សាដែលគួរឱ្យទុកចិត្ត។ ប្រសិនបើភ្នាក់ងារណាក៏អាចផ្ញើវាបាន នោះវាមិនទាន់ល្អគ្រប់គ្រាន់ទេ។ ធ្វើឱ្យវាជាក់លាក់ទៅនឹងអ្វីដែលអតិថិជននេះបានប្រាប់អ្នក។"
}

with open("tools/translations/group3_translated.json", "w", encoding="utf-8") as f:
    json.dump(translations, f, ensure_ascii=False, indent=2)

print(f"Saved Group 3 translations: {len(translations)} entries")

translations.update({
    "Risks": "ហានិភ័យ",
    "Next step": "ជំហានបន្ទាប់",
    "Understand how German and European investors decide":
        "យល់ដឹងពីរបៀបដែលវិនិយោគិនអាល្លឺម៉ង់ និងអឺរ៉ុបសម្រេចចិត្ត",
    "Present yield, legal structure and risk the way this client wants":
        "បង្ហាញទិន្នផល រចនាសម្ព័ន្ធផ្លូវច្បាប់ និងហានិភ័យតាមរបៀបដែលអតិថិជននេះចង់បាន",
    "Avoid the mistakes that break trust with European clients":
        "ជៀសវាងកំហុសដែលបំផ្លាញការទុកចិត្តជាមួយអតិថិជនអឺរ៉ុប"
})

with open("tools/translations/group3_translated.json", "w", encoding="utf-8") as f:
    json.dump(translations, f, ensure_ascii=False, indent=2)

print(f"Updated Group 3 translations: {len(translations)} entries")
