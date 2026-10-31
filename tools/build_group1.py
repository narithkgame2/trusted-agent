import json

translations = {
    # UI Words
    "Home": "ទំព័រដើម",
    "Step": "ជំហាន",
    "Level": "កម្រិត",
    "The professional way": "វិធីសាស្ត្រវិជ្ជាជីវៈ",
    "Risky": "ប្រថុយប្រថាន",
    "Not the professional way": "មិនមែនជាវិធីអាជីពទេ",
    "Practice the conversation": "អនុវត្តការសន្ទនា",
    "With a colleague:": "ជាមួយសហការី៖",
    "Debrief": "ការវាយតម្លៃឡើងវិញ",
    "Before you speak": "មុនពេលអ្នកនិយាយ",
    "Breathe with the circle": "ដកដង្ហើមតាមរង្វង់",
    "Tough call": "ការសម្រេចចិត្តលំបាក",
    "Decide": "សម្រេចចិត្ត",
    "Continue": "បន្ត",
    "Start": "ចាប់ផ្តើម",
    "Check": "ពិនិត្យ",
    "Skip": "រំលង",
    "Again": "ម្តងទៀត",
    "Done": "រួចរាល់",

    # L0
    "Many buyers in Cambodia are foreigners or first-time buyers. They can't easily check titles, prices or a developer's record, so they rely on what their agent says. Most agents are paid only when a sale happens, which pushes them to sell.<br><br>Here is the most important idea in this lesson: <strong>a professional agent is an advisor first.</strong> A salesperson's job is to close. An advisor's job is to give honest advice, even when that advice is \"don't buy this one.\" That is what clients remember, and who they recommend.":
        "អ្នកទិញភាគច្រើននៅកម្ពុជាគឺជាជនបរទេស ឬអ្នកទិញលើកដំបូង។ ពួកគេមិនងាយស្រួលក្នុងការផ្ទៀងផ្ទាត់ប្លង់កម្មសិទ្ធិ តម្លៃ ឬប្រវត្តិក្រុមហ៊ុនអភិវឌ្ឍន៍នោះទេ ដូច្នេះពួកគេពឹងផ្អែកលើអ្វីដែលភ្នាក់ងាររបស់ពួកគេនិយាយ។ ភ្នាក់ងារភាគច្រើនទទួលបានប្រាក់កម្រៃជើងសារតែនៅពេលការលក់កើតឡើងប៉ុណ្ណោះ ដែលធ្វើឱ្យពួកគេព្យាយាមជំរុញការលក់។<br><br>នេះគឺជាគំនិតសំខាន់បំផុតនៅក្នុងមេរៀននេះ៖ <strong>ភ្នាក់ងារអាជីពគឺជាទីប្រឹក្សាជាមុនសិន។</strong> ការងាររបស់អ្នកលក់គឺបិទការលក់។ ការងាររបស់ទីប្រឹក្សាគឺផ្តល់ដំបូន្មានស្មោះត្រង់ ទោះបីជាដំបូន្មាននោះគឺ «កុំទិញមួយនេះ» ក៏ដោយ។ នោះហើយជាអ្វីដែលអតិថិជនចងចាំ និងណែនាំបន្ត។",
    "Many buyers in Cambodia are foreigners or first-time buyers. They can't easily check titles, prices or a developer's record, so they rely on what their agent says. Most agents are paid only when a sale happens, which pushes them to sell.":
        "អ្នកទិញភាគច្រើននៅកម្ពុជាគឺជាជនបរទេស ឬអ្នកទិញលើកដំបូង។ ពួកគេមិនងាយស្រួលក្នុងការផ្ទៀងផ្ទាត់ប្លង់កម្មសិទ្ធិ តម្លៃ ឬប្រវត្តិក្រុមហ៊ុនអភិវឌ្ឍន៍នោះទេ ដូច្នេះពួកគេពឹងផ្អែកលើអ្វីដែលភ្នាក់ងាររបស់ពួកគេនិយាយ។ ភ្នាក់ងារភាគច្រើនទទួលបានប្រាក់កម្រៃជើងសារតែនៅពេលការលក់កើតឡើងប៉ុណ្ណោះ ដែលធ្វើឱ្យពួកគេព្យាយាមជំរុញការលក់។",
    "Here is the most important idea in this lesson: ":
        "នេះគឺជាគំនិតសំខាន់បំផុតនៅក្នុងមេរៀននេះ៖ ",
    "a professional agent is an advisor first.":
        "ភ្នាក់ងារអាជីពគឺជាទីប្រឹក្សាជាមុនសិន។",
    "A salesperson's job is to close. An advisor's job is to give honest advice, even when that advice is \"don't buy this one.\" That is what clients remember, and who they recommend.":
        "ការងាររបស់អ្នកលក់គឺបិទការលក់។ ការងាររបស់ទីប្រឹក្សាគឺផ្តល់ដំបូន្មានស្មោះត្រង់ ទោះបីជាដំបូន្មាននោះគឺ «កុំទិញមួយនេះ» ក៏ដោយ។ នោះហើយជាអ្វីដែលអតិថិជនចងចាំ និងណែនាំបន្ត។",
    "These two jobs sound similar. They are not the same job. Read the difference below before you meet your first client.":
        "ការងារទាំងពីរនេះស្តាប់ទៅស្រដៀងគ្នា ប៉ុន្តែវាមិនមែនជាការងារដូចគ្នាទេ។ សូមអានភាពខុសគ្នានៅខាងក្រោម មុនពេលអ្នកជួបអតិថិជនដំបូងរបស់អ្នក។",
    "These 3 rules apply in every conversation, with every client, every time. There are no exceptions.":
        "ច្បាប់ទាំង ៣ នេះត្រូវអនុវត្តក្នុងរាល់ការសន្ទនា ជាមួយអតិថិជនគ្រប់រូប គ្រប់ពេលវេលា។ គ្មានការលើកលែងឡើយ។",
    "A client tests you in the first minute":
        "អតិថិជនសាកសួរអ្នកក្នុងនាទីដំបូង",
    "One person plays AGENT. One person plays CLIENT. Try it once, then switch roles.":
        "ម្នាក់ដើរតួជា ភ្នាក់ងារ។ ម្នាក់ទៀតដើរតួជា អតិថិជន។ សាកល្បងម្តង រួចប្តូរតួនាទីគ្នា។",
    "Did the agent sound confident, or like they were reading a script? Did the client feel like the difference was real?":
        "តើភ្នាក់ងារនិយាយដោយទំនុកចិត្ត ឬដូចជាកំពុងអានអត្ថបទ? តើអតិថិជនមានអារម្មណ៍ថាភាពខុសគ្នានោះពិតប្រាកដដែរឬទេ?",
    "The goal is not to memorize these exact words. The goal is to mean them. If the client does not feel the difference, practice again.":
        "គោលដៅមិនមែនដើម្បីទន្ទេញពាក្យទាំងនេះឱ្យចាំមាត់នោះទេ។ គោលដៅគឺត្រូវនិយាយចេញពីចិត្ត។ ប្រសិនបើអតិថិជនមិនទាន់មានអារម្មណ៍ពីភាពខុសគ្នាទេ សូមអនុវត្តម្តងទៀត។",

    # L1
    "Where these numbers come from": "ប្រភពនៃតួលេខទាំងនេះ",
    "Every number in this lesson comes from Realestate.com.kh (REAKH), the leading property platform in Cambodia. When you say a number to a client, you can say where it came from. That is what makes the number trustworthy instead of a guess.":
        "រាល់តួលេខនៅក្នុងមេរៀននេះបានមកពី Realestate.com.kh (REAKH) ដែលជាវេទិកាអចលនទ្រព្យឈានមុខគេនៅកម្ពុជា។ នៅពេលអ្នកប្រាប់តួលេខទៅកាន់អតិថិជន អ្នកអាចបញ្ជាក់ពីប្រភពរបស់វា។ នោះហើយជាអ្វីដែលធ្វើឱ្យតួលេខគួរឱ្យទុកចិត្ត មិនមែនជាការទាយឡើយ។",
    "Average price across Phnom Penh: $1,800/sqm (gross floor area)":
        "តម្លៃជាមធ្យមទូទាំងរាជធានីភ្នំពេញ៖ ១,៨០០ ដុល្លារ/ម៉ែត្រការ៉េ (ផ្ទៃក្រឡាសរុប)",
    "BKK1, the city's benchmark: $2,300/sqm gross, and 36% of buyer interest":
        "បឹងកេងកង ១ ដែលជាស្តង់ដារគោលរបស់ទីក្រុង៖ ២,៣០០ ដុល្លារ/ម៉ែត្រការ៉េដុល និងទទួលបាន ៣៦% នៃការចាប់អារម្មណ៍របស់អ្នកទិញ",
    "A typical 1-bedroom: 56 sqm, about $105,000. 1-bedrooms are 61% of sales and 72% of rentals":
        "យូនីតបន្ទប់គេង ១ ទូទៅ៖ ៥៦ ម៉ែត្រការ៉េ តម្លៃប្រហែល ១០៥,០០០ ដុល្លារ។ បន្ទប់គេង ១ មាន ៦១% នៃការលក់ និង ៧២% នៃការជួល",
    "Buyers: 22% Cambodian, up from 19% a year before. The largest foreign groups: American 12%, Russian 9.6%, Polish 9.1%, French 7.4%":
        "អ្នកទិញ៖ ២២% ជនជាតិខ្មែរ កើនឡើងពី ១៩% កាលពីមួយឆ្នាំមុន។ ក្រុមបរទេសធំបំផុត៖ អាមេរិក ១២%, រុស្ស៊ី ៩.៦%, ប៉ូឡូញ ៩.១%, បារាំង ៧.៤%",
    "Supply: 64,000 condo units across Cambodia in 2025. Four major projects launched in early 2026":
        "ការផ្គត់ផ្គង់៖ យូនីតខុនដូ ៦៤,០០០ យូនីតទូទាំងប្រទេសកម្ពុជាក្នុងឆ្នាំ ២០២៥។ គម្រោងធំៗចំនួន ៤ បានបើកសម្ពោធនៅដើមឆ្នាំ ២០២៦",
    "The trend: a flight to quality. Buyers choose trusted developers, good locations and fair prices":
        "និន្នាការ៖ ងាកមករកគុណភាព។ អ្នកទិញជ្រើសរើសក្រុមហ៊ុនអភិវឌ្ឍន៍ដែលគួរឱ្យទុកចិត្ត ទីតាំងល្អ និងតម្លៃសមរម្យ",
    "Prices and rent by district": "តម្លៃទិញ និងថ្លៃជួលតាមខណ្ឌ",
    "Buy prices are gross floor area, per square meter, from the REAKH 2026 report. Rents are for a condo with normal shared facilities (pool, gym, lobby), the standard for newer buildings.":
        "តម្លៃទិញគិតលើផ្ទៃក្រឡាសរុបក្នុងមួយម៉ែត្រការ៉េ ពីរបាយការណ៍ REAKH ឆ្នាំ ២០២៦។ ថ្លៃជួលគឺសម្រាប់ខុនដូដែលមានគ្រឿងបរិក្ខាររួមស្តង់ដារ (អាងហែលទឹក កន្លែងហាត់ប្រាណ កន្លែងទទួលភ្ញៀវ) ដែលជាស្តង់ដារសម្រាប់អគារថ្មីៗ។",
    "District": "ខណ្ឌ",
    "Buy $/sqm": "តម្លៃទិញ $/ម២",
    "1BR rent": "ជួលបន្ទប់ ១",
    "2BR rent": "ជួលបន្ទប់ ២",
    "3BR rent": "ជួលបន្ទប់ ៣",
    "BKK1": "បឹងកេងកង ១",
    "Tonle Bassac": "ទន្លេបាសាក់",
    "Daun Penh": "ដូនពេញ",
    "Chroy Changvar": "ជ្រោយចង្វារ",
    "Toul Kork": "ទួលគោក",
    "Toul Tompoung": "ទួលទំពូង",
    "BKK3": "បឹងកេងកង ៣",
    "Sen Sok": "សែនសុខ",
    "Capital Gains Tax (CGT)": "ពន្ធលើចំណេញមូលធន (CGT)",
    "Capital Gains Tax (CGT) is a tax on profit, not on the full sale price. Many clients confuse the two, and this mistake makes them think the tax is much bigger than it really is. Clear this up early, with real numbers. Sellers can deduct either a flat allowance or their actual documented costs. This example uses documented costs.":
        "ពន្ធលើចំណេញមូលធន (CGT) គឺជាពន្ធលើប្រាក់ចំណេញ មិនមែនលើតម្លៃលក់សរុបនោះទេ។ អតិថិជនជាច្រើនច្រឡំចំណុចទាំងពីរនេះ ហើយការភាន់ច្រឡំនេះធ្វើឱ្យពួកគេគិតថាពន្ធនេះធំជាងការពិត។ សូមពន្យល់រឿងនេះឱ្យច្បាស់តាំងពីដំបូងជាមួយតួលេខពិត។ អ្នកលក់អាចកាត់កងតាមអត្រាកំណត់ ឬចំណាយជាក់ស្តែងដែលមានឯកសារត្រឹមត្រូវ។ ឧទាហរណ៍នេះប្រើប្រាស់ការចំណាយជាក់ស្តែងដែលមានឯកសារ។",
    "Example: bought for $100,000, sold for $200,000, $40,000 in documented costs":
        "ឧទាហរណ៍៖ ទិញតម្លៃ ១០០,០០០ ដុល្លារ លក់បាន ២០០,០០០ ដុល្លារ និងមានចំណាយមានឯកសារ ៤០,០០០ ដុល្លារ",
    "Think of Capital Gains Tax like paying tax on your salary, not on the whole company's revenue. You are only taxed on what you actually gained: the sale price, minus what you originally paid and your documented costs.":
        "សូមគិតថាពន្ធលើចំណេញមូលធនដូចជាការបង់ពន្ធលើប្រាក់បៀវត្សរ៍របស់អ្នក មិនមែនលើប្រាក់ចំណូលរបស់ក្រុមហ៊ុនទាំងមូលនោះទេ។ អ្នកត្រូវបង់ពន្ធតែលើប្រាក់ចំណេញពិតប្រាកដដែលអ្នកទទួលបានប៉ុណ្ណោះ៖ តម្លៃលក់ ដកតម្លៃទិញដើម និងដកការចំណាយដែលមានឯកសារត្រឹមត្រូវ។",
    "A real, verified result": "លទ្ធផលពិតប្រាកដដែលបានផ្ទៀងផ្ទាត់",
    "This case is documented in Realestate.com.kh's market report (2026 edition): a 2-bedroom condo in BKK1. The 5 years were 3 years of construction, then 2 years rented. Use it as evidence in conversation, never as a promise of what will happen to a new buyer.":
        "ករណីនេះត្រូវបានកត់ត្រាក្នុងរបាយការណ៍ទីផ្សាររបស់ Realestate.com.kh (ការបោះពុម្ពឆ្នាំ ២០២៦)៖ ខុនដូបន្ទប់គេង ២ នៅបឹងកេងកង ១។ រយៈពេល ៥ ឆ្នាំរួមមាន ការសាងសង់ ៣ ឆ្នាំ និងជួលបាន ២ ឆ្នាំ។ សូមប្រើវាជាភស្តុតាងក្នុងការសន្ទនា កុំប្រើជាការសន្យាចំពោះអ្វីដែលនឹងកើតឡើងចំពោះអ្នកទិញថ្មីឡើយ។",
    "BKK1 2-bedroom, bought 2019, sold 2024 (REAKH case study)":
        "បន្ទប់គេង ២ នៅបឹងកេងកង ១ ទិញឆ្នាំ ២០១៩ លក់ឆ្នាំ ២០២៤ (ករណីសិក្សា REAKH)",
    "According to Realestate.com.kh (REAKH) data, what is the average price per sqm in BKK1?":
        "យោងតាមទិន្នន័យរបស់ Realestate.com.kh (REAKH) តើតម្លៃជាមធ្យមក្នុងមួយម៉ែត្រការ៉េនៅបឹងកេងកង ១ មានចំនួនប៉ុន្មាន?",
    "BKK1 averages $2,300 per sqm gross in the REAKH 2026 report. It is the city's premium benchmark.":
        "បឹងកេងកង ១ មានតម្លៃជាមធ្យម ២,៣០០ ដុល្លារក្នុងមួយម៉ែត្រការ៉េដុល ក្នុងរបាយការណ៍ REAKH ឆ្នាំ ២០២៦។ វាជាស្តង់ដារកម្រិតខ្ពស់របស់ទីក្រុង។",
    "What share of condo buyers were Cambodian in the REAKH 2026 report?":
        "តើអ្នកទិញខុនដូជាជនជាតិខ្មែរមានចំណែកប៉ុន្មានភាគរយក្នុងរបាយការណ៍ REAKH ឆ្នាំ ២០២៦?",
    "22%, up from 19% a year before. Foreign buyers are still about 78%, but Cambodian demand is growing.":
        "២២% កើនឡើងពី ១៩% កាលពីមួយឆ្នាំមុន។ អ្នកទិញបរទេសនៅតែមានប្រហែល ៧៨% ប៉ុន្តែតម្រូវការពីជនជាតិខ្មែរកំពុងកើនឡើង។",
    "Capital Gains Tax (CGT) is a tax on:":
        "ពន្ធលើចំណេញមូលធន (CGT) គឺជាពន្ធលើ៖",
    "Capital Gains Tax applies to the gain only: sale price minus original price minus documented costs. Never let a client think it applies to the full sale amount.":
        "ពន្ធលើចំណេញមូលធនអនុវត្តតែលើប្រាក់ចំណេញប៉ុណ្ណោះ៖ តម្លៃលក់ ដកតម្លៃទិញដើម ដកចំណាយមានឯកសារ។ កុំឱ្យអតិថិជនគិតថាវាអនុវត្តលើចំនួនលក់សរុបឱ្យសោះ។",
    "A unit was bought for $100K and sold for $200K with $40K in documented costs. What is the Capital Gains Tax (CGT) owed?":
        "យូនីតមួយត្រូវបានទិញក្នុងតម្លៃ ១០០,០០០ ដុល្លារ និងលក់បាន ២០០,០០០ ដុល្លារ ដោយមានចំណាយមានឯកសារ ៤០,០០០ ដុល្លារ។ តើត្រូវបង់ពន្ធលើចំណេញមូលធន (CGT) ប៉ុន្មាន?",
    "Taxable gain = $200K − $100K − $40K = $60K. CGT = 20% of $60K = $12,000.":
        "ចំណេញជាប់ពន្ធ = $200K − $100K − $40K = $60K។ CGT = 20% នៃ $60K = $12,000។",
    "Explain Capital Gains Tax (CGT) to a first-time investor, in your own words, using real numbers.":
        "ពន្យល់អំពីពន្ធលើចំណេញមូលធន (CGT) ដល់អ្នកវិនិយោគលើកដំបូង តាមពាក្យផ្ទាល់ខ្លួនរបស់អ្នក ដោយប្រើតួលេខជាក់ស្តែង។",
    "Explaining CGT to a first-time investor":
        "ការពន្យល់អំពី CGT ដល់អ្នកវិនិយោគលើកដំបូង",
    "Practice being calm and specific with numbers, not vague reassurance.":
        "អនុវត្តការរក្សាភាពស្ងប់ស្ងាត់ និងបញ្ជាក់តួលេខច្បាស់លាស់ កុំផ្តល់ការលួងចិត្តស្រពេចស្រពិល។",
    "Did the agent use real numbers instead of vague reassurance? Did they distinguish between the gain and the whole sale price?":
        "តើភ្នាក់ងារបានប្រើតួលេខពិតប្រាកដជំនួសឱ្យការលួងចិត្តស្រពេចស្រពិលដែរឬទេ? តើពួកគេបានបែងចែកច្បាស់រវាងប្រាក់ចំណេញ និងតម្លៃលក់សរុបដែរឬទេ?",
    "Never say \"don't worry about the tax.\" Always say \"here's the calculation.\" Numbers create calm.":
        "កុំនិយាយថា «កុំបារម្ភរឿងពន្ធ» ឱ្យសោះ។ ត្រូវនិយាយជានិច្ចថា «នេះគឺជាការគណនា»។ តួលេខបង្កើតនូវភាពស្ងប់ស្ងាត់។",

    # L2
    "Title types": "ប្រភេទប្លង់កម្មសិទ្ធិ",
    "\"Title\" is the legal document that proves who owns a property. Different title types give different rights. The wrong title can mean the client doesn't legally own what they think they bought.":
        "«ប្លង់កម្មសិទ្ធិ» គឺជាឯកសារផ្លូវច្បាប់ដែលបញ្ជាក់ពីភាពជាម្ចាស់លើអចលនទ្រព្យ។ ប្រភេទប្លង់ខុសគ្នាផ្តល់សិទ្ធិខុសគ្នា។ ប្លង់ខុសអាចមានន័យថាអតិថិជនមិនមានកម្មសិទ្ធិស្របច្បាប់លើអ្វីដែលពួកគេគិតថាបានទិញនោះឡើយ។",
    "A strata title works like a car registration from the national government. It proves you own your exact vehicle, with its own number, that nobody else can claim.":
        "ប្លង់រឹងចំណែកឯកជន (Strata Title) មានដំណើរការដូចជាប័ណ្ណសម្គាល់រថយន្តពីរដ្ឋាភិបាលជាតិ។ វាបញ្ជាក់ថាអ្នកជាម្ចាស់យានយន្តពិតប្រាកដរបស់អ្នក ដែលមានស្លាកលេខផ្ទាល់ខ្លួន និងគ្មាននរណាអាចទាមទារបានឡើយ។",
    "Strata Title: permanent ownership. Registered with the national government (Ministry of Land). The only title a foreign buyer can hold in their own name.":
        "ប្លង់រឹងចំណែកឯកជន (Strata Title)៖ កម្មសិទ្ធិអចិន្ត្រៃយ៍។ ចុះបញ្ជីជាមួយថ្នាក់ជាតិ (ក្រសួងរៀបចំដែនដី)។ ជាប្លង់តែមួយគត់ដែលអ្នកទិញបរទេសអាចកាន់កាប់ជាឈ្មោះផ្ទាល់ខ្លួនបាន។",
    "Soft Title: registered only with a local authority, not the national government. Foreigners cannot own soft title. A common mistake for new agents is showing a soft-title unit to a foreigner.":
        "ប្លង់ទន់៖ ចុះបញ្ជីត្រឹមអាជ្ញាធរមូលដ្ឋានប៉ុណ្ណោះ មិនមែនថ្នាក់ជាតិទេ។ ជនបរទេសមិនអាចកាន់កាប់ប្លង់ទន់បានទេ។ កំហុសទូទៅសម្រាប់ភ្នាក់ងារថ្មីគឺការបង្ហាញយូនីតប្លង់ទន់ទៅកាន់ជនបរទេស។",
    "Buildings from before 2010, or built without a strata licence, can't give a strata title. Always check before you recommend a project.":
        "អគារដែលសាងសង់មុនឆ្នាំ ២០១០ ឬសាងសង់ដោយគ្មានអាជ្ញាប័ណ្ណប្លង់ចំណែកឯកជន មិនអាចចេញប្លង់រឹងចំណែកឯកជនបានទេ។ ត្រូវពិនិត្យជានិច្ចមុនពេលណែនាំគម្រោង។",
    "Foreign ownership rules": "ច្បាប់ស្តីពីកម្មសិទ្ធិជនបរទេស",
    "Cambodia does allow foreigners to own property, but only under 3 specific rules. Every foreign client will ask about these. Know them cold.":
        "ប្រទេសកម្ពុជាអនុញ្ញាតឱ្យជនបរទេសកាន់កាប់អចលនទ្រព្យ ប៉ុន្តែស្ថិតក្រោមច្បាប់ជាក់លាក់ចំនួន ៣ ប៉ុណ្ណោះ។ អតិថិជនបរទេសគ្រប់រូបនឹងសាកសួរអំពីរឿងនេះ។ ចូរចងចាំឱ្យច្បាស់។",
    "The buying process": "ដំណើរការនៃការទិញ",
    "Most condos in Cambodia follow these same steps. What changes from project to project is the payment schedule.":
        "ខុនដូភាគច្រើននៅកម្ពុជាអនុវត្តតាមជំហានដូចគ្នានេះ។ អ្វីដែលខុសគ្នារវាងគម្រោងនីមួយៗគឺកាលវិភាគបង់ប្រាក់។",
    "Once the unit is fully paid and finished, the strata title is registered in the buyer's name. A 4% transfer tax (stamp duty) is due at this point.":
        "នៅពេលយូនីតត្រូវបានទូទាត់ពេញលេញ និងសាងសង់រួចរាល់ ប្លង់រឹងចំណែកឯកជននឹងត្រូវចុះបញ្ជីផ្ទេរជាឈ្មោះអ្នកទិញ។ ពន្ធប្រថាប់ត្រា ៤% ត្រូវបង់នៅដំណាក់កាលនេះ។",
    "Tell the client about this step from the start, and follow up until they hold the hard title.":
        "ប្រាប់អតិថិជនអំពីជំហាននេះតាំងពីដំបូង ហើយតាមដានរហូតដល់ពួកគេទទួលបានប្លង់រឹងនៅក្នុងដៃ។",
    "Choose a unit and pay a booking fee, usually $500 to $2,000, to hold it.":
        "ជ្រើសរើសយូនីត និងបង់ប្រាក់កក់ទុក ជាទូទៅពី ៥០០ ទៅ ២,០០០ ដុល្លារ ដើម្បីរក្សាយូនីតនោះ។",
    "About 20% of the price, paid when the client signs the Sale and Purchase Agreement (SPA).":
        "ប្រហែល ២០% នៃតម្លៃសរុប ត្រូវបង់នៅពេលអតិថិជនចុះហត្ថលេខាលើកិច្ចសន្យាទិញលក់ (SPA)។",
    "Paid during construction: monthly, quarterly, or at construction stages. For example, 1% a month for 30 months.":
        "បង់ក្នុងអំឡុងពេលសាងសង់៖ ប្រចាំខែ ប្រចាំត្រីមាស ឬតាមដំណាក់កាលសាងសង់។ ឧទាហរណ៍ ១% ក្នុងមួយខែសម្រាប់រយៈពេល ៣០ ខែ។",
    "The rest, often 40 to 50%, at handover: in cash, or with a bank loan.":
        "ប្រាក់នៅសល់ ជាទូទៅពី ៤០ ទៅ ៥០% ត្រូវបង់ពេលប្រគល់ផ្ទះ៖ ជាសាច់ប្រាក់ ឬកម្ចីធនាគារ។",
    "Inspect the finished unit and collect the keys.":
        "ត្រួតពិនិត្យយូនីតដែលបានបញ្ចប់ និងទទួលយកកូនសោ។",
    "Once fully paid, the strata title is registered in the buyer's name with the Ministry of Land.":
        "នៅពេលទូទាត់ពេញលេញ ប្លង់រឹងចំណែកឯកជននឹងត្រូវចុះបញ្ជីជាឈ្មោះអ្នកទិញជាមួយក្រសួងរៀបចំដែនដី។",
    "A typical off-plan payment plan, for a unit at $90,000":
        "គម្រោងបង់ប្រាក់ប្លង់ទូទៅ សម្រាប់យូនីតតម្លៃ ៩០,០០០ ដុល្លារ",
    "A foreign buyer wants to buy a ground-floor unit in a new BKK1 condo. What do you do?":
        "អ្នកទិញបរទេសម្នាក់ចង់ទិញយូនីតជាន់ផ្ទាល់ដីក្នុងខុនដូថ្មីនៅបឹងកេងកង ១។ តើអ្នកធ្វើដូចម្តេច?",
    "In their own name, foreigners own from the 1st floor up. The ground floor needs a legal route, like a licensed trust or a company at least 51% Cambodian-owned, set up with a lawyer. Never improvise one.":
        "ជាឈ្មោះផ្ទាល់ខ្លួន ជនបរទេសកាន់កាប់បានពីជាន់ទី ១ ឡើងទៅ។ ជាន់ផ្ទាល់ដីត្រូវការផ្លូវច្បាប់ ដូចជាក្រុមហ៊ុនបរធនបាលកិច្ចដែលមានអាជ្ញាប័ណ្ណ ឬក្រុមហ៊ុនដែលមានភាគហ៊ុនខ្មែរយ៉ាងតិច ៥១% ដែលរៀបចំឡើងជាមួយមេធាវី។ កុំបង្កើតវិធីផ្ទាល់ខ្លួនដោយគ្មានច្បាប់ឱ្យសោះ។",
    "A building already has 68% foreign ownership. A Japanese investor wants to buy a unit there. What do you do?":
        "អគារមួយមានកម្មសិទ្ធិជនបរទេស ៦៨% រួចទៅហើយ។ វិនិយោគិនជប៉ុនម្នាក់ចង់ទិញយូនីតនៅទីនោះ។ តើអ្នកធ្វើដូចម្តេច?",
    "Only 2% of the foreign quota is left. This must be said clearly. The building could hit its limit before handover, which would block title registration.":
        "នៅសល់កូតាជនបរទេសត្រឹមតែ ២% ប៉ុណ្ណោះ។ ចំណុចនេះត្រូវតែនិយាយឱ្យច្បាស់។ អគារអាចនឹងពេញកូតាមុនពេលប្រគល់ផ្ទះ ដែលនឹងរារាំងដល់ការចុះបញ្ជីប្លង់កម្មសិទ្ធិ។",
    "What is an SPA?": "តើ SPA គឺជាអ្វី?",
    "SPA = Sale & Purchase Agreement. It is a binding legal contract. Always recommend the client's own independent lawyer review it before signing.":
        "SPA = កិច្ចសន្យាទិញលក់ (Sale & Purchase Agreement)។ វាជាកិច្ចសន្យាផ្លូវច្បាប់ដែលមានកាតព្វកិច្ច។ សូមណែនាំជានិច្ចឱ្យមេធាវីឯករាជ្យផ្ទាល់ខ្លួនរបស់អតិថិជនពិនិត្យមើលវា មុនពេលចុះហត្ថលេខា។",
    "What is the first step a buyer takes to hold a specific unit?":
        "តើជំហានដំបូងអ្វីខ្លះដែលអ្នកទិញត្រូវធ្វើដើម្បីរក្សាយូនីតជាក់លាក់មួយ?",
    "A booking fee comes first, often $1,000. It holds the unit while the contract is prepared and is usually counted toward the down payment. Confirm the refund terms before the client pays.":
        "ប្រាក់កក់ទុកមកមុនគេ ជាញឹកញាប់គឺ ១,០០០ ដុល្លារ។ វាជួយរក្សាយូនីតខណៈពេលកិច្ចសន្យាកំពុងរៀបចំ ហើយជាធម្មតាត្រូវបានរាប់បញ្ចូលក្នុងប្រាក់បង់ដំបូង។ ត្រូវបញ្ជាក់លក្ខខណ្ឌបង្វិលសងវិញ មុនពេលអតិថិជនបង់ប្រាក់។",
    "Soft Title is:": "ប្លង់ទន់គឺ៖",
    "Soft Title is not recognized at the national level. It is only for Cambodian citizens. Never recommend it to a foreign client.":
        "ប្លង់ទន់មិនត្រូវបានទទួលស្គាល់នៅថ្នាក់ជាតិទេ។ វាសម្រាប់តែពលរដ្ឋកម្ពុជាប៉ុណ្ណោះ។ កុំណែនាំវាដល់អតិថិជនបរទេសឱ្យសោះ។",
    "A unit costs $90,000. The plan is 20% down, then 1% a month for 35 months. How much is due at handover?":
        "យូនីតមួយមានតម្លៃ ៩០,០០០ ដុល្លារ។ គម្រោងគឺបង់ដំបូង ២០% បន្ទាប់មក ១% ក្នុងមួយខែសម្រាប់រយៈពេល ៣៥ ខែ។ តើត្រូវបង់ប៉ុន្មានពេលប្រគល់ផ្ទះ?",
    "20% down is $18,000, the monthly payments add up to 35%, $31,500, so 45% is left at handover: $40,500. Clients need to plan for this last, largest payment.":
        "បង់ដំបូង ២០% គឺ $18,000 ការបង់ប្រចាំខែសរុប ៣៥% គឺ $31,500 ដូច្នេះនៅសល់ ៤៥% ពេលប្រគល់ផ្ទះ គឺ $40,500។ អតិថិជនត្រូវរៀបចំផែនការសម្រាប់ការបង់ប្រាក់ដុំចុងក្រោយដ៏ធំនេះ។",
    "In your own simple words, explain the foreign ownership rules to a first-time buyer from Japan who has never bought property outside Japan before.":
        "តាមពាក្យសាមញ្ញផ្ទាល់ខ្លួនរបស់អ្នក សូមពន្យល់ពីច្បាប់កម្មសិទ្ធិជនបរទេសដល់អ្នកទិញលើកដំបូងមកពីប្រទេសជប៉ុន ដែលមិនធ្លាប់ទិញអចលនទ្រព្យនៅក្រៅប្រទេសជប៉ុនពីមុនមក។",
    "Explaining the foreign ownership rules": "ការពន្យល់អំពីច្បាប់កម្មសិទ្ធិជនបរទេស",
    "Practice sounding calm and direct, not like you are reciting a rulebook. The client needs clarity, not a lecture.":
        "អនុវត្តការនិយាយដោយស្ងប់ស្ងាត់ និងចំៗ កុំធ្វើដូចជាអ្នកកំពុងទន្ទេញសៀវភៅច្បាប់។ អតិថិជនត្រូវការភាពច្បាស់លាស់ មិនមែនការបង្រៀនឡើយ។",
    "Did the agent sound clear without being harsh? Did the client hear both paths: one floor up, or a legal route with a lawyer?":
        "តើភ្នាក់ងារនិយាយបានច្បាស់លាស់ដោយមិនគំរោះគំរើយដែរឬទេ? តើអតិថិជនបានឮជម្រើសទាំងពីរ៖ មួយជាន់ឡើងលើ ឬតាមផ្លូវច្បាប់ជាមួយមេធាវីដែរឬទេ?",
    "Be exact: not in their own name. Then show both paths. Never improvise a workaround, and never promise a route before a lawyer and your manager have checked it.":
        "ត្រូវនិយាយឱ្យច្បាស់៖ មិនអាចដាក់ឈ្មោះផ្ទាល់ខ្លួនបានទេ។ បន្ទាប់មកបង្ហាញជម្រើសទាំងពីរ។ កុំបង្កើតវិធីកាត់កងដោយខ្លួនឯង និងកុំសន្យាផ្លូវណាមួយ មុនពេលមេធាវី និងអ្នកគ្រប់គ្រងរបស់អ្នកបានត្រួតពិនិត្យរួចរាល់។",

    # L3
    "Why client types matter": "ហេតុអ្វីប្រភេទអតិថិជនមានសារៈសំខាន់",
    "The biggest mistake a new agent makes is treating every client the same way. A safety-focused Japanese investor needs a very different conversation from a young Khmer professional buying a first home. Know the client's type before you talk about any project. That is the foundation of good advice.":
        "កំហុសធំបំផុតដែលភ្នាក់ងារថ្មីតែងតែប្រព្រឹត្ត គឺការប្រព្រឹត្តចំពោះអតិថិជនគ្រប់រូបតាមរបៀបដូចគ្នា។ វិនិយោគិនជប៉ុនដែលផ្តោតលើសុវត្ថិភាព ត្រូវការការសន្ទនាខុសគ្នាស្រឡះពីយុវជនអាជីពខ្មែរដែលទិញផ្ទះដំបូង។ ត្រូវស្គាល់ប្រភេទអតិថិជន មុនពេលអ្នកនិយាយអំពីគម្រោងណាមួយ។ នោះគឺជាមូលដ្ឋានគ្រឹះនៃដំបូន្មានដ៏ល្អ។",
    "Identify the client type first. Match the project second. Never the other way around.":
        "កំណត់ប្រភេទអតិថិជនជាមុនសិន។ ជ្រើសរើសគម្រោងឱ្យត្រូវជាបន្ទាប់។ កុំធ្វើបញ្ច្រាសទិសដៅឱ្យសោះ។",
    "The 5 client types": "ប្រភេទអតិថិជនទាំង ៥",
    "These are the five types of condo client you will meet most. Each one has a different goal, decision style and best-fit property. Right now, 22% of condo buyers are Cambodian, and the fastest-growing foreign buyers are Russian and Polish (REAKH 2026).":
        "ទាំងនេះគឺជាអតិថិជនខុនដូ ៥ ប្រភេទដែលអ្នកនឹងជួបញឹកញាប់បំផុត។ ម្នាក់ៗមានគោលដៅ របៀបសម្រេចចិត្ត និងអចលនទ្រព្យសមស្របខុសៗគ្នា។ បច្ចុប្បន្ន ២២% នៃអ្នកទិញខុនដូគឺជាជនជាតិខ្មែរ ហើយអ្នកទិញបរទេសដែលមានកំណើនលឿនបំផុតគឺជនជាតិរុស្ស៊ី និងប៉ូឡូញ (REAKH ឆ្នាំ ២០២៦)។",
    "The 5-minute test": "ការធ្វើតេស្ត ៥ នាទី",
    "In the first 5 minutes of any first meeting, ask these three questions in this order. By the end, you'll know who you're talking to.":
        "ក្នុងរយៈពេល ៥ នាទីដំបូងនៃការជួបលើកដំបូងណាមួយ ចូរសួរសំណួរទាំង ៣ នេះតាមលំដាប់លំដោយ។ នៅចុងបញ្ចប់ អ្នកនឹងដឹងថាអ្នកកំពុងនិយាយជាមួយនរណា។",
    "A 52-year-old German client says their main goal is \"reliable monthly income to add to my pension.\" Which client type is this?":
        "អតិថិជនជនជាតិអាល្លឺម៉ង់អាយុ ៥២ ឆ្នាំម្នាក់និយាយថា គោលដៅចម្បងរបស់គាត់គឺ «ចំណូលប្រចាំខែដែលគួរឱ្យទុកចិត្តដើម្បីបន្ថែមលើប្រាក់សោធននិវត្តន៍»។ តើនេះជាអតិថិជនប្រភេទណា?",
    "German and European. Pension income, European nationality and a logical approach fit the profile. If your agency has a specialist for these clients, bring them in early.":
        "អឺរ៉ុប និងអាល្លឺម៉ង់។ ប្រាក់ចំណូលសោធននិវត្តន៍ សញ្ជាតិអឺរ៉ុប និងវិធីសាស្ត្របែបតក្កវិជ្ជាត្រូវគ្នានឹងទម្រង់នេះ។ ប្រសិនបើស្ថាប័នរបស់អ្នកមានអ្នកឯកទេសសម្រាប់អតិថិជនទាំងនេះ សូមនាំពួកគេចូលរួមឱ្យបានឆាប់។",
    "A local Khmer buyer says \"I need to talk to my parents before deciding.\" What do you do?":
        "អ្នកទិញក្នុងស្រុកជនជាតិខ្មែរម្នាក់និយាយថា «ខ្ញុំត្រូវពិភាក្សាជាមួយឪពុកម្តាយខ្ញុំសិន មុនពេលសម្រេចចិត្ត»។ តើអ្នកធ្វើដូចម្តេច?",
    "Family agreement is a normal part of buying for local Khmer clients. Support it, and prepare documents they can share.":
        "ការយល់ព្រមពីក្រុមគ្រួសារគឺជាផ្នែកធម្មតានៃការទិញសម្រាប់អតិថិជនខ្មែរក្នុងស្រុក។ ចូរគាំទ្រចំណុចនេះ និងរៀបចំឯកសារដែលពួកគេអាចចែករំលែកបាន។",
    "Which of the three questions tells you the most?":
        "តើសំណួរមួយណាក្នុងចំណោមសំណួរទាំងបីដែលប្រាប់អ្នកបានច្រើនបំផុត?",
    "It shows risk tolerance, worries and decision criteria all at once. It is the most valuable question you can ask.":
        "វាបង្ហាញពីការទទួលយកហានិភ័យ ការព្រួយបារម្ភ និងលក្ខខណ្ឌសម្រេចចិត្តក្នុងពេលតែមួយ។ វាជាសំណួរដែលមានតម្លៃបំផុតដែលអ្នកអាចសួរបាន។",
    "An overseas Cambodian contacts you about a home for their family in Phnom Penh. What matters most?":
        "ខ្មែរនៅបរទេសម្នាក់ទាក់ទងមកអ្នកអំពីផ្ទះសម្រាប់ក្រុមគ្រួសាររបស់គាត់នៅភ្នំពេញ។ តើអ្វីដែលសំខាន់បំផុត?",
    "Overseas Cambodians often decide faster, but they need clear comparisons and remote support. Fast replies matter.":
        "ខ្មែរនៅបរទេសតែងតែសម្រេចចិត្តលឿនជាង ប៉ុន្តែពួកគេត្រូវការការប្រៀបធៀបច្បាស់លាស់ និងការគាំទ្រពីចម្ងាយ។ ការឆ្លើយតបរហ័សគឺសំខាន់ណាស់។",
    "You meet a new client. In the first 5 minutes, what 3 things do you want to know, and why those 3?":
        "អ្នកជួបអតិថិជនថ្មីម្នាក់។ ក្នុងរយៈពេល ៥ នាទីដំបូង តើ ៣ យ៉ាងណាខ្លះដែលអ្នកចង់ដឹង ហើយហេតុអ្វីបានជា ៣ យ៉ាងនោះ?",
    "Finding the client type in 5 minutes": "ស្វែងរកប្រភេទអតិថិជនក្នុងរយៈពេល ៥ នាទី",
    "Make the three questions feel natural, not like an interview.":
        "ធ្វើយ៉ាងណាឱ្យសំណួរទាំងបីមានអារម្មណ៍ធម្មជាតិ មិនដូចជាការសម្ភាសន៍ឡើយ។",
    "Did the agent avoid showing anything before qualifying? Did the handoff to the specialist feel smooth?":
        "តើភ្នាក់ងារបានជៀសវាងការបង្ហាញអ្វីៗទាំងអស់មុនពេលវាយតម្លៃដែរឬទេ? តើការបញ្ជូនបន្តទៅកាន់អ្នកឯកទេសមានភាពរលូនដែរឬទេ?",
    "The agent showed nothing. In four questions they found: European, retiring soon, part-year use plus rental, so a specialist colleague. Client type first. Always.":
        "ភ្នាក់ងារមិនបានបង្ហាញអ្វីទាំងអស់។ តាមរយៈសំណួរ ៤ ពួកគេបានរកឃើញថា៖ ជនជាតិអឺរ៉ុប ជិតចូលនិវត្តន៍ ប្រើប្រាស់មួយចំណែកនៃឆ្នាំបូកនឹងការជួល ដូច្នេះត្រូវបញ្ជូនទៅសហការីឯកទេស។ ប្រភេទអតិថិជនជាមុនសិន។ ជានិច្ចកាល។",

    # L4
    "The routine": "ទម្លាប់អនុវត្ត",
    "Before a client meeting, adrenaline speeds up your breathing and your voice. Clients hear that as nerves. A long, slow exhale is the quickest way to calm your body: <strong>in for 4, out for 6</strong>. Do it three times before you walk in, and once, quietly, before any hard question.":
        "មុនការប្រជុំជាមួយអតិថិជន អ័រម៉ូន adrenaline ធ្វើឱ្យការដកដង្ហើម និងសំឡេងរបស់អ្នកលឿន។ អតិថិជនស្តាប់ដឹងពីភាពភ័យនោះ។ ការដកដង្ហើមចេញវែងៗយឺតៗ គឺជាវិធីលឿនបំផុតដើម្បីធ្វើឱ្យរាងកាយរបស់អ្នកស្ងប់៖ <strong>ដកចូល ៤ ដកចេញ ៦</strong>។ ធ្វើវាបីដងមុនពេលអ្នកដើរចូល ហើយធ្វើវាម្តងដោយស្ងប់ស្ងាត់មុនសំណួរពិបាកណាមួយ។",
    "Before a client meeting, adrenaline speeds up your breathing and your voice. Clients hear that as nerves. A long, slow exhale is the quickest way to calm your body: ":
        "មុនការប្រជុំជាមួយអតិថិជន អ័រម៉ូន adrenaline ធ្វើឱ្យការដកដង្ហើម និងសំឡេងរបស់អ្នកលឿន។ អតិថិជនស្តាប់ដឹងពីភាពភ័យនោះ។ ការដកដង្ហើមចេញវែងៗយឺតៗ គឺជាវិធីលឿនបំផុតដើម្បីធ្វើឱ្យរាងកាយរបស់អ្នកស្ងប់៖ ",
    "in for 4, out for 6": "ដកចូល ៤ ដកចេញ ៦",
    "Do it three times before you walk in, and once, quietly, before any hard question.":
        "ធ្វើវាបីដងមុនពេលអ្នកដើរចូល ហើយធ្វើវាម្តងដោយស្ងប់ស្ងាត់មុនសំណួរពិបាកណាមួយ។",
    "Sitting down": "ការអង្គុយចុះ",
    "Don't start talking while you're still arranging papers or your phone. Settle, breathe out, look up, then speak. Three seconds of calm looks like control, not delay.":
        "កុំទាន់ចាប់ផ្តើមនិយាយ ខណៈពេលអ្នកកំពុងរៀបចំឯកសារ ឬទូរសព្ទរបស់អ្នក។ អង្គុយឱ្យស្រួល ដកដង្ហើមចេញ សម្លឹងមើលទៅមុខ រួចចាំនិយាយ។ ភាពស្ងប់ស្ងាត់ ៣ វិនាទីបង្ហាញពីការគ្រប់គ្រងស្ថានការណ៍បាន មិនមែនជាការពន្យារពេលឡើយ។",
    "A client asks a hard question. What do you do first?":
        "អតិថិជនសួរសំណួរពិបាកមួយ។ តើអ្នកធ្វើអ្វីមុនគេ?",
    "A slow exhale steadies your voice, and the pause looks thoughtful, not lost.":
        "ការដកដង្ហើមចេញយឺតៗធ្វើឱ្យសំឡេងរបស់អ្នកមានលំនឹង ហើយការផ្អាកមើលទៅដូចជាការគិតពិចារណា មិនមែនជាការទាល់គំនិតឡើយ។",
    "You feel nervous at the start of a meeting. You…":
        "អ្នកមានអារម្មណ៍ភ័យនៅពេលចាប់ផ្តើមការប្រជុំ។ អ្នក…",
    "Nobody sees your nerves unless you show them through speed, or say them out loud.":
        "គ្មាននរណាឃើញភាពភ័យរបស់អ្នកទេ លុះត្រាតែអ្នកបង្ហាញវាតាមរយៈការនិយាយលឿន ឬនិយាយវាចេញមកក្រៅ។",
    "When do you feel most nervous with clients? Write the moment, and what you'll do in the three seconds before you speak.":
        "តើនៅពេលណាដែលអ្នកមានអារម្មណ៍ភ័យបំផុតជាមួយអតិថិជន? សរសេរពីពេលវេលានោះ និងអ្វីដែលអ្នកនឹងធ្វើក្នុងរយៈពេល ៣ វិនាទីមុនពេលអ្នកនិយាយ។",
    "The first minute with a new client": "នាទីដំបូងជាមួយអតិថិជនថ្មី",
    "Practice with a colleague: one plays the client, then switch.":
        "អនុវត្តជាមួយសហការី៖ ម្នាក់ដើរតួជាអតិថិជន រួចប្តូរតួនាទីគ្នា។",
    "Did your voice sound lower and steadier than when you start cold?":
        "តើសំឡេងរបស់អ្នកស្តាប់ទៅទាប និងមានលំនឹងជាងពេលចាប់ផ្តើមភ្លាមៗដែរឬទេ?",
    "Use the routine in the car or outside the door, before every meeting.":
        "អនុវត្តទម្លាប់នេះនៅក្នុងឡាន ឬនៅខាងក្រៅមាត់ទ្វារ មុនរាល់ការប្រជុំ។",

    # L5
    "Your title": "តួនាទីរបស់អ្នក",
    "“I'm Dara, from the agency” is forgettable. A strong introduction has your name, what you do, and one line about how you help clients. Present yourself as a <strong>property advisor</strong>, not a salesperson.":
        "«ខ្ញុំដារ៉ា មកពីក្រុមហ៊ុន» គឺងាយនឹងភ្លេចណាស់។ ការណែនាំខ្លួនដ៏រឹងមាំមានឈ្មោះរបស់អ្នក អ្វីដែលអ្នកធ្វើ និងមួយឃ្លាអំពីរបៀបដែលអ្នកជួយអតិថិជន។ បង្ហាញខ្លួនអ្នកជា <strong>ទីប្រឹក្សាអចលនទ្រព្យ</strong> មិនមែនជាអ្នកលក់ទេ។",
    "“I'm Dara, from the agency” is forgettable. A strong introduction has your name, what you do, and one line about how you help clients. Present yourself as a ":
        "«ខ្ញុំដារ៉ា មកពីក្រុមហ៊ុន» គឺងាយនឹងភ្លេចណាស់។ ការណែនាំខ្លួនដ៏រឹងមាំមានឈ្មោះរបស់អ្នក អ្វីដែលអ្នកធ្វើ និងមួយឃ្លាអំពីរបៀបដែលអ្នកជួយអតិថិជន។ បង្ហាញខ្លួនអ្នកជា ",
    "property advisor": "ទីប្រឹក្សាអចលនទ្រព្យ",
    ", not a salesperson.": " មិនមែនជាអ្នកលក់ទេ។",
    "The setting": "បរិបទនៃការជួប",
    "Across a table: your name first, then your line. With Japanese clients, follow the greeting ritual first: a slight bow, and your card offered with both hands. Then speak calmly.":
        "ឆ្លងកាត់តុ៖ ឈ្មោះរបស់អ្នកជាមុន រួចបន្តដោយឃ្លារបស់អ្នក។ ជាមួយអតិថិជនជប៉ុន សូមអនុវត្តតាមទំនៀមទម្លាប់ស្វាគមន៍ជាមុនសិន៖ ឱនក្បាលបន្តិច និងហុចនាមប័ណ្ណដោយដៃទាំងពីរ។ បន្ទាប់មកនិយាយដោយស្ងប់ស្ងាត់។",
    "Right after your name, you say…": "ភ្លាមៗបន្ទាប់ពីឈ្មោះរបស់អ្នក អ្នកនិយាយថា…",
    "A title and a clear line get remembered and repeated.":
        "តួនាទី និងឃ្លាច្បាស់លាស់មួយត្រូវបានគេចងចាំ និងលើកឡើងបន្ត។",
    "A Japanese client offers their business card. You…":
        "អតិថិជនជប៉ុនម្នាក់ហុចនាមប័ណ្ណរបស់គាត់។ អ្នក…",
    "Both hands, and read it. It shows respect before you say anything else.":
        "ទទួលដោយដៃទាំងពីរ និងអានវា។ វាបង្ហាញពីការគោរព មុនពេលអ្នកនិយាយអ្វីផ្សេងទៀត។",
    "Write your own introduction: your name, your title, and one line about what you do for clients.":
        "សរសេរការណែនាំខ្លួនផ្ទាល់ខ្លួនរបស់អ្នក៖ ឈ្មោះរបស់អ្នក តួនាទីរបស់អ្នក និងមួយឃ្លាអំពីអ្វីដែលអ្នកធ្វើសម្រាប់អតិថិជន។",
    "Meeting a client for the first time": "ការជួបអតិថិជនជាលើកដំបូង",
    "Did you say your title clearly, and pause after your name?":
        "តើអ្នកបាននិយាយតួនាទីរបស់អ្នកច្បាស់លាស់ និងផ្អាកបន្ទាប់ពីឈ្មោះរបស់អ្នកដែរឬទេ?",
    "Use your own name. Say it until it sounds like you.":
        "ប្រើឈ្មោះផ្ទាល់ខ្លួនរបស់អ្នក។ និយាយវារហូតដល់វាស្តាប់ទៅដូចជាខ្លួនអ្នកពិតប្រាកដ។",

    # L6
    "Pace": "ល្បឿននិយាយ",
    "Nervous agents rush, their pitch rises, and the last words fade. Clients trust a voice that seems to have time. Speak about 20% slower than feels natural, and keep your volume up to the final word. The final word is usually the important one.":
        "ភ្នាក់ងារដែលភ័យតែងតែនិយាយប្រញាប់ សំឡេងឡើងខ្ពស់ ហើយពាក្យចុងក្រោយស្រាលទៅៗ។ អតិថិជនទុកចិត្តសំឡេងដែលមានភាពនឹងនរ និងមិនប្រញាប់។ និយាយយឺតជាងធម្មតាប្រហែល ២០% ហើយរក្សាកម្រិតសំឡេងឱ្យរឹងមាំរហូតដល់ពាក្យចុងក្រោយ។ ពាក្យចុងក្រោយជាទូទៅគឺជាពាក្យសំខាន់។",
    "Where does the pause go?": "តើគួរផ្អាកនៅត្រង់ណា?",
    "Slow down just before the number. It tells the client: this matters.":
        "បន្ថយល្បឿនមុនតួលេខបន្តិច។ វាប្រាប់អតិថិជនថា៖ ចំណុចនេះសំខាន់ណាស់។",
    "Which word must stay strongest?": "តើពាក្យមួយណាដែលត្រូវរក្សាឱ្យរឹងមាំបំផុត?",
    "Keep the volume up to the last word. Here it's the project name.":
        "រក្សាកម្រិតសំឡេងឱ្យច្បាស់រហូតដល់ពាក្យចុងក្រោយ។ នៅទីនេះគឺឈ្មោះគម្រោង។",
    "Record yourself giving one price and one yield. What did you notice?":
        "ថតសំឡេងខ្លួនឯងពេលប្រាប់តម្លៃមួយ និងទិន្នផលមួយ។ តើអ្នកកត់សម្គាល់ឃើញអ្វីខ្លះ?",
    "Giving the key numbers": "ការប្រាប់តួលេខសំខាន់ៗ",
    "Did you rush? Did your pitch rise? Did the last word fade?":
        "តើអ្នកបានប្រញាប់ដែរឬទេ? តើសំឡេងរបស់អ្នកឡើងខ្ពស់ដែរឬទេ? តើពាក្យចុងក្រោយស្រាលទៅៗដែរឬទេ?",
    "Record yourself. Fix one thing, then record again.":
        "ថតសំឡេងខ្លួនឯង។ កែតម្រូវចំណុចមួយ រួចថតម្តងទៀត។",

    # L7
    "After a number": "បន្ទាប់ពីតួលេខ",
    "After a price, most agents keep talking: discounts, maybes, extra details. Whoever fills the silence usually gives something away. State the number, then wait. Two seconds feels long to you and normal to the client.":
        "បន្ទាប់ពីប្រាប់តម្លៃ ភ្នាក់ងារភាគច្រើនបន្តនិយាយ៖ ការបញ្ចុះតម្លៃ ប្រហែលជា ឬព័ត៌មានលម្អិតបន្ថែម។ អ្នកណាដែលបំពេញភាពស្ងៀមស្ងាត់នោះ ជាទូទៅតែងតែបាត់បង់ប្រៀប។ ចូរប្រាប់តួលេខ រួចរង់ចាំ។ ពីរវិនាទីមានអារម្មណ៍ថាយូរសម្រាប់អ្នក ប៉ុន្តែវាជារឿងធម្មតាសម្រាប់អតិថិជន។",
    "Where do you stay silent?": "តើអ្នកគួររក្សាភាពស្ងៀមស្ងាត់នៅត្រង់ណា?",
    "After a number, stop and wait. Whoever talks first usually gives something away.":
        "បន្ទាប់ពីតួលេខ សូមឈប់ ហើយរង់ចាំ។ អ្នកណាដែលនិយាយមុន ជាទូទៅតែងតែបាត់បង់ប្រៀប។",
    "The client goes quiet after you state the price. You…":
        "អតិថិជននៅស្ងៀមបន្ទាប់ពីអ្នកប្រាប់តម្លៃ។ អ្នក…",
    "Let the silence work. Whoever talks first usually gives something away.":
        "ទុកឱ្យភាពស្ងៀមស្ងាត់ដំណើរការ។ អ្នកណាដែលនិយាយមុន ជាទូទៅតែងតែបាត់បង់ប្រៀប។",
    "Where do you usually fill silence with extra words? Write one moment when you'll hold the pause instead.":
        "តើនៅត្រង់ណាដែលអ្នកតែងតែបំពេញភាពស្ងៀមស្ងាត់ដោយពាក្យបន្ថែម? សរសេរពីពេលវេលាមួយដែលអ្នកនឹងផ្អាករង់ចាំជំនួសវិញ។",
    "The price conversation": "ការសន្ទនាអំពីតម្លៃ",
    "Did you hold the silence after the price?":
        "តើអ្នកបានរក្សាភាពស្ងៀមស្ងាត់បន្ទាប់ពីប្រាប់តម្លៃដែរឬទេ?",
    "The pause feels long to you. It isn't. Hold it.":
        "ការផ្អាកមានអារម្មណ៍ថាយូរសម្រាប់អ្នក។ តាមពិតវាមិនយូរទេ។ ចូររក្សាវា។",

    # L8
    "Weak words": "ពាក្យទន់ខ្សោយ",
    "I think, maybe, just, sort of: each one asks the client to doubt you. Clients come to an advisor for clear advice. Say your recommendation straight, and let your pitch fall at the end, like setting something down on a table.":
        "«ខ្ញុំគិតថា», «ប្រហែលជា», «គ្រាន់តែ», «ហាក់ដូចជា»៖ ពាក្យនីមួយៗសុទ្ធតែធ្វើឱ្យអតិថិជនសង្ស័យលើអ្នក។ អតិថិជនមករកទីប្រឹក្សាដើម្បីទទួលបានដំបូន្មានច្បាស់លាស់។ និយាយការណែនាំរបស់អ្នកឱ្យត្រង់ ហើយទម្លាក់សំឡេងចុះនៅចុងបញ្ចប់ ដូចជាការដាក់របស់អ្វីមួយចុះលើតុ។",
    "Tap the weak words": "ចុចលើពាក្យទន់ខ្សោយ",
    "Remove them and the same advice sounds twice as strong.":
        "ដកពាក្យទាំងនោះចេញ នោះដំបូន្មានដដែលនឹងស្តាប់ទៅរឹងមាំទ្វេដង។",
    "How should your voice end a recommendation?":
        "តើសំឡេងរបស់អ្នកគួរបញ្ចប់ការណែនាំដោយរបៀបណា?",
    "A rising end turns a statement into a question.":
        "សំឡេងឡើងខ្ពស់នៅចុងបញ្ចប់បង្វែរការបញ្ជាក់ឱ្យទៅជាសំណួរ។",
    "Write your recommendation for a current client in one sentence, with no weak words.":
        "សរសេរការណែនាំរបស់អ្នកសម្រាប់អតិថិជនបច្ចុប្បន្នជាប្រយោគមួយ ដោយគ្មានពាក្យទន់ខ្សោយ។",
    "Making a recommendation": "ការផ្តល់អនុសាសន៍ណែនាំ",
    "Did your voice fall at the end of the recommendation?":
        "តើសំឡេងរបស់អ្នកបានទម្លាក់ចុះនៅចុងបញ្ចប់នៃការណែនាំដែរឬទេ?",
    "Certain and honest. That's what clients pay an advisor for.":
        "ច្បាស់លាស់ និងស្មោះត្រង់។ នោះហើយជាអ្វីដែលអតិថិជនចំណាយប្រាក់ដើម្បីទទួលបានពីទីប្រឹក្សា។",

    # L9
    "Brevity": "ភាពសង្ខេបខ្លី",
    "Long answers sound like selling. Senior clients judge you by precision: short sentences, exact numbers, and questions that show you understand their situation. Answer first, give one reason, then stop.":
        "ចម្លើយវែងអន្លាយស្តាប់ទៅដូចជាការលក់។ អតិថិជនជាន់ខ្ពស់វិនិច្ឆ័យអ្នកតាមរយៈភាពជាក់លាក់៖ ប្រយោគខ្លីៗ តួលេខច្បាស់លាស់ និងសំណួរដែលបង្ហាញថាអ្នកយល់ពីស្ថានភាពរបស់ពួកគេ។ ឆ្លើយចំៗមុន ផ្តល់ហេតុផលមួយ រួចឈប់។",
    "Tap the words to cut": "ចុចលើពាក្យដែលត្រូវកាត់ចេញ",
    "Say it straight: this project will work for you.":
        "និយាយឱ្យត្រង់៖ គម្រោងនេះនឹងស័ក្តិសមសម្រាប់លោកអ្នក។",
    "“Your numbers look optimistic.” Your best reply?":
        "«តួលេខរបស់អ្នកមើលទៅសុទិដ្ឋិនិយមពេកហើយ។» តើចម្លើយល្អបំផុតរបស់អ្នកជាអ្វី?",
    "A calm question sounds more secure than any defense.":
        "សំណួរដែលស្ងប់ស្ងាត់ស្តាប់ទៅមានទំនុកចិត្តជាងការការពារខ្លួនណាមួយ។",
    "Think of the last client question you answered too long. Write the short version: answer, one reason, stop.":
        "គិតពីសំណួររបស់អតិថិជនចុងក្រោយដែលអ្នកបានឆ្លើយវែងពេក។ សរសេរទម្រង់ខ្លី៖ ឆ្លើយចំ ហេតុផលមួយ ឈប់។",
    "A challenged number": "តួលេខដែលត្រូវបានចោទសួរ",
    "No defending, no “really”, no long explanation.":
        "កុំការពារខ្លួន កុំនិយាយថា «ពិតមែន» កុំពន្យល់វែងអន្លាយ។",
    "The data does the defending for you.":
        "ទិន្នន័យជាអ្នកការពារជំនួសអ្នក។",

    # L10: The ground-floor unit
    "A Japanese client loves unit G-02: ground floor, private garden, perfect layout. The developer's sales manager tells you quietly: “Don't worry, we can find a way for foreigners.”":
        "អតិថិជនជប៉ុនម្នាក់ពេញចិត្តយូនីត G-02 ខ្លាំងណាស់៖ ជាន់ផ្ទាល់ដី មានសួនច្បារផ្ទាល់ខ្លួន និងប្លង់ស្អាតឥតខ្ចោះ។ អ្នកគ្រប់គ្រងផ្នែកលក់របស់ក្រុមហ៊ុនអភិវឌ្ឍន៍ប្រាប់អ្នកតិចៗថា៖ «កុំបារម្ភ យើងអាចរកវិធីសម្រាប់ជនបរទេសបាន។»",
    "A hard rule gets an exact answer, then real options. Redirect, don't reject.":
        "ច្បាប់តឹងរ៉ឹងត្រូវតែទទួលបានចម្លើយច្បាស់លាស់ រួចផ្តល់ជម្រើសពិតប្រាកដ។ ណែនាំផ្លូវថ្មី កុំបដិសេធចោល។",
    "What do you do?": "តើអ្នកធ្វើដូចម្តេច?",
    "Trust the developer. They know the rules.":
        "ទុកចិត្តលើក្រុមហ៊ុនអភិវឌ្ឍន៍។ ពួកគេដឹងពីច្បាប់ទម្លាប់។",
    "The developer isn't the one giving the advice. A ground-floor unit can't be registered in the client's own name, so it needs a proper legal route, checked by a lawyer, not a promise.":
        "ក្រុមហ៊ុនអភិវឌ្ឍន៍មិនមែនជាអ្នកផ្តល់ដំបូន្មានទេ។ យូនីតជាន់ផ្ទាល់ដីមិនអាចចុះបញ្ជីជាឈ្មោះផ្ទាល់ខ្លួនរបស់អតិថិជនបានទេ ដូច្នេះវាត្រូវការផ្លូវច្បាប់ត្រឹមត្រូវ ដែលពិនិត្យដោយមេធាវី មិនមែនគ្រាន់តែជាការសន្យានោះទេ។",
    "Tell the client it can't be in their own name, and explain both paths: one floor up, or a legal route with a lawyer.":
        "ប្រាប់អតិថិជនថាវាមិនអាចដាក់ឈ្មោះផ្ទាល់ខ្លួនបានទេ ហើយពន្យល់ពីជម្រើសទាំងពីរ៖ មួយជាន់ឡើងលើ ឬតាមផ្លូវច្បាប់ជាមួយមេធាវី។",
    "Exact, then options. The client decides with the full picture.":
        "និយាយឱ្យច្បាស់ រួចផ្តល់ជម្រើស។ អតិថិជនសម្រេចចិត្តដោយឃើញរូបភាពទាំងមូល។",
    "Say nothing for now and let the lawyer raise it later.":
        "នៅស្ងៀមសិន ហើយទុកឱ្យមេធាវីលើកឡើងនៅពេលក្រោយ។",
    "Delaying a hard truth feels polite, but the client keeps falling for a unit they can't own in their name, and trust breaks later.":
        "ការពន្យារពេលការពិតហាក់ដូចជាគួរសម ប៉ុន្តែអតិថិជននឹងកាន់តែស្រឡាញ់យូនីតដែលពួកគេមិនអាចកាន់កាប់ជាឈ្មោះខ្លួនឯង ហើយការទុកចិត្តនឹងត្រូវបែកបាក់នៅពេលក្រោយ។",
    "The client says: “But I really want the garden.” Now?":
        "អតិថិជននិយាយថា៖ «ប៉ុន្តែខ្ញុំពិតជាចង់បានសួនច្បារណាស់។» ឥឡូវតើធ្វើដូចម្តេច?",
    "Suggest buying it in a Cambodian friend's name.":
        "ណែនាំឱ្យទិញដោយដាក់ឈ្មោះមិត្តភក្តិជនជាតិខ្មែរ។",
    "A nominee puts the client's money in one person's hands. A professional agent never arranges it.":
        "ការឱ្យអ្នកដទៃឈរឈ្មោះជំនួស (Nominee) ដាក់ប្រាក់របស់អតិថិជនក្នុងកណ្តាប់ដៃមនុស្សម្នាក់។ ភ្នាក់ងារអាជីពមិនដែលរៀបចំរឿងនេះឡើយ។",
    "Show both: a 1st-floor unit with a big terrace, and the legal routes, with your manager and an independent lawyer.":
        "បង្ហាញទាំងពីរ៖ យូនីតជាន់ទី ១ ដែលមានវេរ៉ង់ដាធំ និងផ្លូវច្បាប់ស្របច្បាប់ ជាមួយអ្នកគ្រប់គ្រងរបស់អ្នក និងមេធាវីឯករាជ្យ។",
    "Redirect, don't reject. A legal route exists. Make sure it's done properly, by people qualified to do it.":
        "ណែនាំផ្លូវថ្មី កុំបដិសេធ។ ផ្លូវច្បាប់មាន។ ត្រូវប្រាកដថាវាត្រូវបានធ្វើឡើងយ៉ាងត្រឹមត្រូវ ដោយអ្នកដែលមានលក្ខណៈសម្បត្តិគ្រប់គ្រាន់។",
    "Tell them you can't help with that.":
        "ប្រាប់ពួកគេថាអ្នកមិនអាចជួយរឿងនេះបានទេ។",
    "Not true, and a dead end. There are legal routes, and there may be a better unit. Offer real options.":
        "មិនពិតនោះទេ ហើយជាផ្លូវទាល់។ ផ្លូវច្បាប់មាន ហើយអាចមានយូនីតដែលល្អជាងនេះ។ ផ្តល់ជម្រើសពិតប្រាកដដល់អតិថិជន។",

    # L11: The missing title
    "The client is ready to pay a $2,000 reservation today. You ask the developer for proof of strata title. They say: “It's coming, just take the deposit.”":
        "អតិថិជនត្រៀមខ្លួនបង់ប្រាក់កក់ ២,០០០ ដុល្លារថ្ងៃនេះ។ អ្នកសុំភស្តុតាងប្លង់រឹងចំណែកឯកជនពីក្រុមហ៊ុនអភិវឌ្ឍន៍។ គេឆ្លើយថា៖ «ប្លង់ជិតចេញហើយ យកប្រាក់កក់សិនទៅ។»",
    "No proof of strata title, no deposit. Tell your manager before anything else.":
        "គ្មានភស្តុតាងប្លង់រឹងចំណែកឯកជន មិនត្រូវយកប្រាក់កក់ឡើយ។ រាយការណ៍ទៅអ្នកគ្រប់គ្រងរបស់អ្នកជាមុនសិន។",
    "Take the deposit. The title will come.":
        "ទទួលយកប្រាក់កក់។ ប្លង់នឹងចេញមកពេលក្រោយ។",
    "Without proof of strata title, the client may not legally own anything. That's the biggest mistake in the job.":
        "បើគ្មានភស្តុតាងប្លង់រឹងចំណែកឯកជនទេ អតិថិជនប្រហែលជាមិនមានកម្មសិទ្ធិស្របច្បាប់លើអ្វីទាំងអស់។ នោះគឺជាកំហុសធំបំផុតក្នុងការងារនេះ។",
    "Pause, don't take the deposit, and tell your manager first.":
        "ផ្អាកសិន កុំទាន់យកប្រាក់កក់ ហើយរាយការណ៍ទៅអ្នកគ្រប់គ្រងរបស់អ្នកជាមុនសិន។",
    "No proof, no deposit. The rule from Step 3: if a developer can't prove strata title, stop and tell your manager.":
        "គ្មានភស្តុតាង មិនយកប្រាក់កក់។ ច្បាប់ពីជំហានទី ៣៖ ប្រសិនបើក្រុមហ៊ុនអភិវឌ្ឍន៍មិនអាចបង្ហាញភស្តុតាងប្លង់ចំណែកឯកជនទេ ចូរឈប់ ហើយប្រាប់អ្នកគ្រប់គ្រងរបស់អ្នក។",
    "Let the client decide whether to pay.":
        "ទុកឱ្យអតិថិជនសម្រេចចិត្តខ្លួនឯងថាតើត្រូវបង់ឬអត់។",
    "The client relies on your advice. Leaving it to them hides the risk instead of explaining it.":
        "អតិថិជនពឹងផ្អែកលើដំបូន្មានរបស់អ្នក។ ការរុញការសម្រេចចិត្តឱ្យពួកគេ គឺជាការលាក់បាំងហានិភ័យ មិនមែនជាការពន្យល់នោះឡើយ។",
    "The client is upset: “I'll lose the unit!” What do you say?":
        "អតិថិជនមិនសប្បាយចិត្ត៖ «ខ្ញុំនឹងបាត់យូនីតនេះមិនខាន!» តើអ្នកនិយាយដូចម្តេច?",
    "“Don't worry, it's refundable anyway.”":
        "«កុំបារម្ភ ប្រាក់កក់នេះអាចដកវិញបានតើ។»",
    "Refund policies differ, and you haven't confirmed it in writing. Never reassure without facts.":
        "គោលការណ៍បង្វិលសងខុសៗគ្នា ហើយអ្នកមិនទាន់បានបញ្ជាក់ជាលាយលក្ខណ៍អក្សរនៅឡើយទេ។ កុំលួងចិត្តដោយគ្មានការពិតឱ្យសោះ។",
    "“I'll have an answer on the title by tomorrow. I'd rather lose the unit than risk your money.”":
        "«ខ្ញុំនឹងទទួលបានចម្លើយអំពីប្លង់ត្រឹមថ្ងៃស្អែក។ ខ្ញុំសុខចិត្តឱ្យបាត់យូនីត ជាជាងយកប្រាក់របស់អ្នកទៅប្រថុយ។»",
    "Honest, specific, with a time. Trust is the real product.":
        "ស្មោះត្រង់ ច្បាស់លាស់ និងមានពេលវេលាជាក់លាក់។ ការទុកចិត្តគឺជាផលិតផលពិតប្រាកដ។",
    "“Let me see if the developer can hold it for you.”":
        "«ចាំខ្ញុំសួរក្រុមហ៊ុនអភិវឌ្ឍន៍សិន មើលថាតើគេអាចរក្សាទុកជូនលោកអ្នកបានទេ?»",
    "Fine to ask, but it dodges the real issue: the title. Say why you're pausing.":
        "ការសួរគឺមិនអីទេ ប៉ុន្តែវាគេចវេះពីបញ្ហាពិតប្រាកដ៖ ប្លង់កម្មសិទ្ធិ។ ប្រាប់ពីមូលហេតុដែលអ្នកកំពុងផ្អាក។",

    # L12: The extra commission
    "A developer offers you a personal bonus if you bring clients to their new project. Your client wants hands-off rental income, and a completed, managed condo fits that much better.":
        "ក្រុមហ៊ុនអភិវឌ្ឍន៍ផ្តល់ប្រាក់រង្វាន់ផ្ទាល់ខ្លួនឱ្យអ្នក ប្រសិនបើអ្នកនាំអតិថិជនមកកាន់គម្រោងថ្មីរបស់ពួកគេ។ អតិថិជនរបស់អ្នកចង់បានចំណូលជួលដោយមិនបាច់មើលថែ ហើយខុនដូដែលសាងសង់រួចរាល់ និងមានការគ្រប់គ្រងស្រាប់គឺសមស្របជាងឆ្ងាយណាស់។",
    "Recommend what fits the client. Disclose any incentive, and tell your manager before you answer.":
        "ណែនាំអ្វីដែលសមស្របនឹងអតិថិជន។ បង្ហាញការលើកទឹកចិត្តណាមួយឱ្យមានតម្លាភាព និងប្រាប់អ្នកគ្រប់គ្រងរបស់អ្នកមុនពេលអ្នកឆ្លើយតប។",
    "What do you recommend to the client?":
        "តើអ្នកណែនាំអ្វីដល់អតិថិជន?",
    "The developer's project. The bonus is good money.":
        "គម្រោងរបស់ក្រុមហ៊ុនអភិវឌ្ឍន៍។ ប្រាក់រង្វាន់នោះបានប្រាក់ច្រើន។",
    "One client who feels sold to tells others not to trust you. The bonus costs more than it pays.":
        "អតិថិជនម្នាក់ដែលមានអារម្មណ៍ថាត្រូវគេលក់ឱ្យ នឹងប្រាប់អ្នកដទៃកុំឱ្យទុកចិត្តអ្នក។ ប្រាក់រង្វាន់នោះខាតបង់ច្រើនជាងអ្វីដែលវាផ្តល់ឱ្យទៅទៀត។",
    "The completed, managed condo, because it fits the client's goal.":
        "ខុនដូដែលសាងសង់រួចរាល់ និងមានការគ្រប់គ្រង ពីព្រោះវាត្រូវនឹងគោលដៅរបស់អតិថិជន។",
    "Recommend what fits the client. That is the whole point of an advisor.":
        "ណែនាំអ្វីដែលសមស្របនឹងអតិថិជន។ នោះហើយជាចំណុចស្នូលនៃទីប្រឹក្សា។",
    "Both, and let the client choose.":
        "បង្ហាញទាំងពីរ ហើយឱ្យអតិថិជនជ្រើសរើស។",
    "Showing an option that doesn't fit, for your own benefit, is persuading, not advising.":
        "ការបង្ហាញជម្រើសដែលមិនសមស្រប ដើម្បីផលប្រយោជន៍ផ្ទាល់ខ្លួន គឺជាការបញ្ចុះបញ្ចូល មិនមែនជាការប្រឹក្សាឡើយ។",
    "What do you do about the offer itself?":
        "តើអ្នកធ្វើដូចម្តេចចំពោះការផ្តល់ជូននោះ?",
    "Keep it to yourself.": "លាក់ទុកសម្រាប់ខ្លួនឯង។",
    "Hidden incentives are exactly what makes clients distrust agents. Be open about them.":
        "ការលើកទឹកចិត្តលាក់កំបាំង គឺជាអ្វីដែលធ្វើឱ្យអតិថិជនបាត់បង់ការទុកចិត្តលើភ្នាក់ងារ។ ចូរមានតម្លាភាពអំពីរឿងនេះ។",
    "Tell your manager about the offer before you answer the developer.":
        "រាយការណ៍ទៅអ្នកគ្រប់គ្រងរបស់អ្នកអំពីការផ្តល់ជូននោះ មុនពេលអ្នកឆ្លើយតបទៅកាន់ក្រុមហ៊ុនអភិវឌ្ឍន៍។",
    "Follow the system. Any incentive offered to you goes to your manager first, and the client should know about it.":
        "អនុវត្តតាមប្រព័ន្ធ។ រាល់ការលើកទឹកចិត្តដែលផ្តល់ឱ្យអ្នក ត្រូវរាយការណ៍ទៅអ្នកគ្រប់គ្រងរបស់អ្នកជាមុន ហើយអតិថិជនគួរតែដឹងអំពីវា។",
    "Accept it, but only for clients it fits.":
        "ទទួលយកវា ប៉ុន្តែសម្រាប់តែអតិថិជនណាដែលសមស្របប៉ុណ្ណោះ។",
    "Maybe fine, but it isn't your call alone. Tell your manager first.":
        "ប្រហែលជាមិនអីទេ ប៉ុន្តែវាមិនមែនជាការសម្រេចចិត្តតែម្នាក់ឯងរបស់អ្នកឡើយ។ ប្រាប់អ្នកគ្រប់គ្រងរបស់អ្នកជាមុនសិន។",

    # L13: “Just use my friend's name”
    "A client wants land for a villa. Foreigners can't own land in their own name, so he says: “I'll buy it in my Cambodian friend's name. You can arrange that, right?”":
        "អតិថិជនម្នាក់ចង់ទិញដីសម្រាប់សាងសង់វីឡា។ ជនបរទេសមិនអាចកាន់កាប់ដីជាឈ្មោះផ្ទាល់ខ្លួនបានទេ ដូច្នេះគាត់និយាយថា៖ «ខ្ញុំនឹងទិញដោយដាក់ឈ្មោះមិត្តភក្តិខ្មែរខ្ញុំ។ អ្នកអាចរៀបចំរឿងហ្នឹងបាន មែនទេ?»",
    "A professional agent never arranges a nominee. Explain the risk, then the legal routes.":
        "ភ្នាក់ងារអាជីពមិនដែលរៀបចំឱ្យមានអ្នកឈរឈ្មោះជំនួស (Nominee) ឡើយ។ ពន្យល់ពីហានិភ័យ រួចបង្ហាញផ្លូវច្បាប់ត្រឹមត្រូវ។",
    "What do you say?": "តើអ្នកនិយាយដូចម្តេច?",
    "“Sure, lots of people do it.”": "«ប្រាកដណាស់ មានមនុស្សជាច្រើនធ្វើបែបនេះ។»",
    "Common isn't safe. If the friendship or the friend changes, the client can lose everything, and your name is on it.":
        "អ្វីដែលគេនិយមធ្វើ មិនមែនមានន័យថាមានសុវត្ថិភាពនោះទេ។ ប្រសិនបើមិត្តភាព ឬមិត្តភក្តិផ្លាស់ប្តូរ អតិថិជនអាចនឹងបាត់បង់អ្វីៗទាំងអស់ ហើយឈ្មោះរបស់អ្នកជាប់ពាក់ព័ន្ធក្នុងនោះ។",
    "“I can't arrange that. Let me explain the risk, and the legal options you do have.”":
        "«ខ្ញុំមិនអាចរៀបចំរឿងនោះជូនបានទេ។ ខ្ញុំសូមពន្យល់ពីហានិភ័យ និងជម្រើសស្របច្បាប់ដែលលោកអ្នកអាចធ្វើបាន។»",
    "Clear no, then the legal routes: a licensed trust, or a land-holding company at least 51% Cambodian-owned. Or a strata-title condo in his own name. Always with his own independent lawyer.":
        "បដិសេធឱ្យច្បាស់ រួចបង្ហាញផ្លូវច្បាប់៖ ក្រុមហ៊ុនបរធនបាលកិច្ចដែលមានអាជ្ញាប័ណ្ណ ឬក្រុមហ៊ុនកាន់កាប់ដីដែលមានភាគហ៊ុនខ្មែរយ៉ាងតិច ៥១%។ ឬខុនដូប្លង់រឹងចំណែកឯកជនជាឈ្មោះផ្ទាល់ខ្លួន។ ជានិច្ចកាលត្រូវធ្វើឡើងជាមួយមេធាវីឯករាជ្យរបស់គាត់។",
    "“That's between you and your friend.”": "«រឿងនោះគឺជារឿងរវាងលោកអ្នក និងមិត្តភក្តិរបស់លោកអ្នកទេ។»",
    "Stepping back isn't advice. The client still needs to hear the risk from you.":
        "ការដកខ្លួនថយមិនមែនជាការផ្តល់ដំបូន្មាននោះឡើយ។ អតិថិជននៅតែត្រូវការស្តាប់អំពីហានិភ័យពីអ្នក។",

    # L14: The quota is almost full
    "A building is 68% foreign-owned. Your client wants to sign today, before “someone else takes it”.":
        "អគារមួយមានកម្មសិទ្ធិជនបរទេស ៦៨% រួចទៅហើយ។ អតិថិជនរបស់អ្នកចង់ចុះហត្ថលេខាថ្ងៃនេះ មុនពេល «អ្នកផ្សេងយកបាត់»។",
    "Say how much quota is left, clearly. Check it in writing before the client commits.":
        "ប្រាប់ឱ្យច្បាស់ថានៅសល់កូតាប៉ុន្មាន។ ផ្ទៀងផ្ទាត់ជាលាយលក្ខណ៍អក្សរ មុនពេលអតិថិជនសម្រេចចិត្តប្តេជ្ញាចិត្ត។",
    "Sign today, before the quota fills.": "ចុះហត្ថលេខាថ្ងៃនេះទៅ មុនពេលកូតាពេញ។",
    "Rushing is how mistakes happen. If the quota fills before handover, the title may not register.":
        "ការប្រញាប់ប្រញាល់គឺជាប្រភពនៃកំហុសឆ្គង។ ប្រសិនបើកូតាពេញមុនពេលប្រគល់ផ្ទះ ប្លង់កម្មសិទ្ធិប្រហែលជាមិនអាចចុះបញ្ជីបានឡើយ។",
    "Tell the client only 2% is left, and confirm the quota with the developer in writing first.":
        "ប្រាប់អតិថិជនថានៅសល់តែ ២% ប៉ុណ្ណោះ ហើយបញ្ជាក់អំពីកូតាជាមួយក្រុមហ៊ុនអភិវឌ្ឍន៍ជាលាយលក្ខណ៍អក្សរជាមុនសិន។",
    "Say it clearly, then check. Under 5% left must always be said out loud.":
        "និយាយឱ្យច្បាស់ រួចពិនិត្យផ្ទៀងផ្ទាត់។ ប្រសិនបើសល់ក្រោម ៥% ត្រូវតែនិយាយឱ្យឮៗជានិច្ច។",
    "Quietly steer them to another building.": "ណែនាំពួកគេស្ងាត់ៗទៅកាន់អគារផ្សេងទៀត។",
    "A good alternative, but explain why. Hidden reasons break trust.":
        "ជាជម្រើសដ៏ល្អមួយ ប៉ុន្តែត្រូវពន្យល់ពីមូលហេតុ។ ហេតុផលលាក់កំបាំងបំផ្លាញការទុកចិត្ត។",

    # L15: “Guarantee me 8%”
    "A client with $300,000 says: “I'll buy today if you guarantee me 8% a year.”":
        "អតិថិជនម្នាក់ដែលមានថវិកា ៣០០,០០០ ដុល្លារនិយាយថា៖ «ខ្ញុំនឹងទិញថ្ងៃនេះ ប្រសិនបើអ្នកធានាផលចំណេញឱ្យខ្ញុំ ៨% ក្នុងមួយឆ្នាំ។»",
    "Never guarantee returns. Show real past results as data, never as a promise.":
        "កុំធានាផលចំណេញឱ្យសោះ។ បង្ហាញលទ្ធផលពិតប្រាកដកន្លងមកជាទិន្នន័យ កុំបង្ហាញជាការសន្យាឡើយ។",
    "“Yes, 8% is realistic here.”": "«បាទ/ចាស ៨% គឺអាចទៅរួចនៅទីនេះ។»",
    "Never use the word guarantee for returns. A promise you can't keep costs you the client, and the next ten.":
        "កុំប្រើពាក្យធានាសម្រាប់ផលចំណេញ។ ការសន្យាដែលអ្នកមិនអាចរក្សាបាន នឹងធ្វើឱ្យអ្នកបាត់បង់អតិថិជនម្នាក់នេះ និងដប់នាក់ទៀតនៅពេលក្រោយ។",
    "“No one can honestly guarantee a return. Here's a real past result, as data, not a promise.”":
        "«គ្មាននរណាម្នាក់អាចធានាផលចំណេញដោយស្មោះត្រង់បានទេ។ នេះជាលទ្ធផលពិតប្រាកដកន្លងមក ជាទិន្នន័យ មិនមែនជាការសន្យាឡើយ។»",
    "Honest, then evidence: a verified BKK1 case returned about 6.85% a year, and that's what happened, not what will happen.":
        "ស្មោះត្រង់ រួចបង្ហាញភស្តុតាង៖ ករណីដែលបានផ្ទៀងផ្ទាត់នៅបឹងកេងកង ១ ទទួលបានផលចំណេញប្រហែល ៦.៨៥% ក្នុងមួយឆ្នាំ ហើយនោះគឺជាអ្វីដែលបានកើតឡើងរួចហើយ មិនមែនជាអ្វីដែលនឹងកើតឡើងនោះទេ។",
    "“Probably around 8%, maybe more.”": "«ប្រហែលជាប្រហាក់ប្រហែល ៨% ឬអាចច្រើនជាងនេះ។»",
    "A guess dressed as advice. If it's wrong, the trust is gone.":
        "ការទាយដែលក្លែងខ្លួនជាដំបូន្មាន។ ប្រសិនបើវាខុស ការទុកចិត្តនឹងរលាយបាត់។"
}

with open("tools/translations/group1_translated.json", "w", encoding="utf-8") as f:
    json.dump(translations, f, ensure_ascii=False, indent=2)

print(f"Saved Group 1 translations: {len(translations)} entries")

translations.update({
    "Explain Capital Gains Tax (CGT) to a first-time investor, in your own words, using this example: bought for $100,000, sold for $200,000, $40,000 in documented costs.":
        "ពន្យល់អំពីពន្ធលើចំណេញមូលធន (CGT) ដល់អ្នកវិនិយោគលើកដំបូង តាមពាក្យផ្ទាល់ខ្លួនរបស់អ្នក ដោយប្រើឧទាហរណ៍នេះ៖ ទិញតម្លៃ ១០០,០០០ ដុល្លារ លក់បាន ២០០,០០០ ដុល្លារ និងចំណាយមានឯកសារ ៤០,០០០ ដុល្លារ។",
    "Did the agent use real numbers instead of vague reassurance? Did they distinguish long-term holding from quick flipping?":
        "តើភ្នាក់ងារបានប្រើតួលេខពិតប្រាកដជំនួសឱ្យការលួងចិត្តស្រពេចស្រពិលដែរឬទេ? តើពួកគេបានបែងចែកច្បាស់រវាងការកាន់កាប់រយៈពេលវែង និងការលក់យកចំណេញរហ័សដែរឬទេ?",
    "Never say \"don't worry about the tax.\" Always say \"here's the calculation.\" Numbers build trust; reassurance without numbers does not.":
        "កុំនិយាយថា «កុំបារម្ភរឿងពន្ធ» ឱ្យសោះ។ ត្រូវនិយាយជានិច្ចថា «នេះគឺជាការគណនា»។ តួលេខកសាងការទុកចិត្ត ការលួងចិត្តដោយគ្មានតួលេខមិនអាចកសាងការទុកចិត្តបានឡើយ។",
    "\"Title\" is the legal document that proves who owns a property. Different title types give different rights. If a client buys the wrong title type, they may not legally own anything. This is the single biggest mistake to avoid in your entire job.":
        "«ប្លង់កម្មសិទ្ធិ» គឺជាឯកសារផ្លូវច្បាប់ដែលបញ្ជាក់ពីភាពជាម្ចាស់លើអចលនទ្រព្យ។ ប្រភេទប្លង់ខុសគ្នាផ្តល់សិទ្ធិខុសគ្នា។ ប្រសិនបើអតិថិជនទិញប៉ះប្រភេទប្លង់ខុស ពួកគេប្រហែលជាមិនមានកម្មសិទ្ធិស្របច្បាប់លើអ្វីទាំងអស់។ នេះជាកំហុសដ៏ធំបំផុតតែមួយគត់ដែលត្រូវជៀសវាងក្នុងអាជីពការងារទាំងមូលរបស់អ្នក។",
    "A strata title works like a car registration from the national government. It proves that exact car belongs to you, anywhere in the country, and any police officer can check it. A soft title is more like a note from your neighborhood chief. It might be true, but nobody outside that neighborhood has to accept it, and there is no national record of it at all.":
        "ប្លង់រឹងចំណែកឯកជន (Strata title) ដំណើរការដូចជាប័ណ្ណសម្គាល់រថយន្តពីរដ្ឋាភិបាលជាតិ។ វាបញ្ជាក់ថារថយន្តជាក់លាក់នោះជារបស់អ្នកគ្រប់ទីកន្លែងក្នុងប្រទេស ហើយសមត្ថកិច្ចណាៗក៏អាចផ្ទៀងផ្ទាត់បានដែរ។ ប្លង់ទន់គឺដូចជាលិខិតបញ្ជាក់ពីមេភូមិ/ចៅសង្កាត់របស់អ្នក។ វាអាចជាការពិត ប៉ុន្តែគ្មាននរណាម្នាក់នៅក្រៅតំបន់នោះត្រូវតែទទួលស្គាល់វាទេ ហើយក៏គ្មានកំណត់ត្រាថ្នាក់ជាតិទាល់តែសោះ។",
    "Strata Title: permanent ownership. Registered with the national government (Ministry of Land Management). The only title type foreigners can legally use. Never sell a foreigner a condo without it.":
        "ប្លង់រឹងចំណែកឯកជន (Strata Title)៖ កម្មសិទ្ធិអចិន្ត្រៃយ៍។ ចុះបញ្ជីជាមួយថ្នាក់ជាតិ (ក្រសួងរៀបចំដែនដី)។ ជាប្រភេទប្លង់តែមួយគត់ដែលជនបរទេសអាចប្រើប្រាស់ស្របច្បាប់បាន។ កុំលក់ខុនដូដល់ជនបរទេសដោយគ្មានប្លង់នេះឱ្យសោះ។",
    "Soft Title: registered only with a local authority, not the national government. Not legally valid nationwide. Only for Cambodian citizens. Never recommend it to a foreign client.":
        "ប្លង់ទន់៖ ចុះបញ្ជីត្រឹមអាជ្ញាធរមូលដ្ឋានប៉ុណ្ណោះ មិនមែនថ្នាក់ជាតិទេ។ មិនមានសុពលភាពផ្លូវច្បាប់ទូទាំងប្រទេសឡើយ។ សម្រាប់តែពលរដ្ឋកម្ពុជាប៉ុណ្ណោះ។ កុំណែនាំវាដល់អតិថិជនបរទេសឱ្យសោះ។",
    "Buildings from before 2010, or built without a strata licence, can't give a strata title, even if they sell units on a contract. Always check.":
        "អគារដែលសាងសង់មុនឆ្នាំ ២០១០ ឬសាងសង់ដោយគ្មានអាជ្ញាប័ណ្ណប្លង់ចំណែកឯកជន មិនអាចចេញប្លង់រឹងចំណែកឯកជនបានទេ ទោះបីជាពួកគេលក់យូនីតតាមកិច្ចសន្យាក៏ដោយ។ ត្រូវពិនិត្យជានិច្ច។",
    "Cambodia does allow foreigners to own property, but only under 3 specific rules. A client will ask about this in almost every conversation. A wrong answer here breaks trust immediately. The two diagrams below show the two rules that are easiest to get wrong. Look at the picture, then read the rule.":
        "ប្រទេសកម្ពុជាអនុញ្ញាតឱ្យជនបរទេសកាន់កាប់អចលនទ្រព្យ ប៉ុន្តែស្ថិតក្រោមច្បាប់ជាក់លាក់ចំនួន ៣ ប៉ុណ្ណោះ។ អតិថិជននឹងសាកសួរអំពីរឿងនេះស្ទើរតែរាល់ការសន្ទនា។ ចម្លើយខុសនៅត្រង់នេះនឹងបំផ្លាញការទុកចិត្តភ្លាមៗ។ រូបភាពទាំងពីរខាងក្រោមបង្ហាញពីច្បាប់ពីរដែលងាយនឹងយល់ខុសបំផុត។ មើលរូបភាព រួចអានច្បាប់។",
    "Most condos in Cambodia follow these same steps. What changes from project to project is the money: how much is paid at each step, and over how long. Learn the steps once, then learn each project's numbers.":
        "ខុនដូភាគច្រើននៅកម្ពុជាអនុវត្តតាមជំហានដូចគ្នានេះ។ អ្វីដែលខុសគ្នារវាងគម្រោងនីមួយៗគឺរឿងប្រាក់កាស៖ តើត្រូវបង់ប៉ុន្មាននៅជំហាននីមួយៗ និងក្នុងរយៈពេលប៉ុន្មាន។ រៀនជំហានឱ្យច្បាស់ម្តង រួចចាំរៀនតួលេខរបស់គម្រោងនីមួយៗជាក្រោយ។",
    "Once the unit is fully paid and finished, the strata title is registered in the buyer's name with the Ministry of Land Management, Urban Planning and Construction (MLMUPC). This is what makes them the legal owner.":
        "នៅពេលដែលយូនីតត្រូវបានទូទាត់ពេញលេញ និងបញ្ចប់ការសាងសង់ ប្លង់រឹងចំណែកឯកជននឹងត្រូវចុះបញ្ជីផ្ទេរជាឈ្មោះអ្នកទិញជាមួយក្រសួងរៀបចំដែនដី នគរូបនីយកម្ម និងសំណង់ (MLMUPC)។ នេះជាអ្វីដែលធ្វើឱ្យពួកគេក្លាយជាម្ចាស់ស្របច្បាប់។",
    "Tell the client about this step from the start, and follow up until they hold the title.":
        "ប្រាប់អតិថិជនអំពីជំហាននេះតាំងពីដំបូង ហើយតាមដានរហូតដល់ពួកគេទទួលបានប្លង់កម្មសិទ្ធិ។",
    "Paid during construction: monthly, quarterly, or at construction stages. For example 1% a month for 35 months.":
        "បង់ក្នុងអំឡុងពេលសាងសង់៖ ប្រចាំខែ ប្រចាំត្រីមាស ឬតាមដំណាក់កាលសាងសង់។ ឧទាហរណ៍ ១% ក្នុងមួយខែសម្រាប់រយៈពេល ៣៥ ខែ។",
    "Once fully paid, the strata title is registered in the buyer's name with the Ministry of Land Management (MLMUPC).":
        "នៅពេលទូទាត់ពេញលេញ ប្លង់រឹងចំណែកឯកជននឹងត្រូវចុះបញ្ជីជាឈ្មោះអ្នកទិញជាមួយក្រសួងរៀបចំដែនដី (MLMUPC)។"
})

with open("tools/translations/group1_translated.json", "w", encoding="utf-8") as f:
    json.dump(translations, f, ensure_ascii=False, indent=2)

print(f"Updated Group 1 translations: {len(translations)} entries")
