import json

translations = {
    # L28: Pipeline & deal management
    "Know the pipeline stages and what moves each one":
        "ដឹងពីដំណាក់កាលនៃបំពង់លក់ និងអ្វីដែលជំរុញឱ្យមានចលនាទៅមុខ",
    "Manage many clients at once without losing quality":
        "គ្រប់គ្រងអតិថិជនច្រើនក្នុងពេលតែមួយដោយមិនបាត់បង់គុណភាព",
    "Decide which leads get your time, and which to park or close":
        "សម្រេចចិត្តថាអតិថិជនណាដែលសមនឹងទទួលបានពេលវេលារបស់អ្នក និងអតិថិជនណាដែលត្រូវផ្អាក ឬបិទការសន្ទនា",
    "Pipeline stages": "ដំណាក់កាលនៃបំពង់លក់",
    "Every client is at a stage. Know which one":
        "អតិថិជនគ្រប់រូបស្ថិតនៅដំណាក់កាលណាមួយ។ ត្រូវដឹងថាតើជាដំណាក់កាលណា",
    "Know what each client needs next. 20 leads managed well beat 50 managed loosely.":
        "ដឹងពីអ្វីដែលអតិថិជនម្នាក់ៗត្រូវការបន្ទាប់។ អតិថិជនសក្តានុពល ២០ នាក់ដែលគ្រប់គ្រងបានល្អ ប្រសើរជាង ៥០ នាក់ដែលគ្រប់គ្រងដោយធូររលុង។",
    "Managing a pipeline is not about tracking. It is about knowing what each client needs next, and delivering it. 20 leads managed precisely beat 50 managed loosely.":
        "ការគ្រប់គ្រងបំពង់លក់មិនមែនគ្រាន់តែជាការតាមដាននោះទេ។ វាគឺអំពីការដឹងពីអ្វីដែលអតិថិជនម្នាក់ៗត្រូវការបន្ទាប់ និងផ្តល់ជូនវាឱ្យបានត្រឹមត្រូវ។ អតិថិជនសក្តានុពល ២០ នាក់ដែលគ្រប់គ្រងបានច្បាស់លាស់ ប្រសើរជាង ៥០ នាក់ដែលគ្រប់គ្រងដោយធូររលុង។",
    "Stage": "ដំណាក់កាល",
    "Meaning": "អត្ថន័យ",
    "What the client needs next": "អ្វីដែលអតិថិជនត្រូវការបន្ទាប់",
    "New lead": "អតិថិជនសក្តានុពលថ្មី",
    "First contact, not yet qualified": "ការទាក់ទងដំបូង មិនទាន់ត្រូវបានវាយតម្លៃ",
    "The 5-minute qualification": "ការវាយតម្លៃក្នុងរយៈពេល ៥ នាទី",
    "Qualified": "ត្រូវបានវាយតម្លៃរួចរាល់",
    "Client type, budget and timeline confirmed": "ប្រភេទអតិថិជន ថវិកា និងកាលវិភាគត្រូវបានបញ្ជាក់",
    "A shortlist and first proposal within 48 hours": "បញ្ជីសម្រាំងគម្រោង និងសំណើដំបូងក្នុងរយៈពេល ៤៨ ម៉ោង",
    "Presented": "បានបង្ហាញគម្រោង",
    "Projects shown, first proposal sent": "គម្រោងត្រូវបានបង្ហាញ សំណើដំបូងត្រូវបានផ្ញើ",
    "Answers to concerns, a site visit offer": "ចម្លើយចំពោះការព្រួយបារម្ភ ការផ្តល់ជូនការចុះទស្សនាទីតាំង",
    "Site visited": "បានចុះទស្សនាទីតាំង",
    "Viewing done": "ការទស្សនាត្រូវបានបញ្ចប់",
    "A summary, then a contract review or a better match": "សេចក្តីសង្ខេប បន្ទាប់មកការពិនិត្យកិច្ចសន្យា ឬការផ្គូផ្គងដែលល្អជាងនេះ",
    "Proposal sent": "សំណើត្រូវបានផ្ញើ",
    "Full written proposal delivered": "សំណើពេញលេញជាលាយលក្ខណ៍អក្សរត្រូវបានប្រគល់ជូន",
    "Space to decide, a useful check-in at 7 days": "ពេលវេលាដើម្បីសម្រេចចិត្ត ការសួរសុខទុក្ខប្រកបដោយប្រយោជន៍នៅថ្ងៃទី ៧",
    "Legal review": "ការពិនិត្យផ្លូវច្បាប់",
    "Contract with the client's lawyer": "កិច្ចសន្យាស្ថិតនៅជាមួយមេធាវីរបស់អតិថិជន",
    "Help the review, answer questions, don't rush": "ជួយសម្រួលដល់ការពិនិត្យ ឆ្លើយសំណួរ កុំប្រញាប់ប្រញាល់",
    "Ready to close": "ត្រៀមខ្លួនបិទការលក់",
    "Client has confirmed": "អតិថិជនបានបញ្ជាក់យល់ព្រម",
    "The booking deposit and a clear timeline": "ប្រាក់កក់ទុក និងកាលវិភាគច្បាស់លាស់",
    "Closed": "បានបិទការលក់",
    "Booking paid, contract signed": "ប្រាក់កក់ត្រូវបានបង់ កិច្ចសន្យាត្រូវបានចុះហត្ថលេខា",
    "Handover help, property management set-up": "ការជួយសម្រួលពេលប្រគល់ផ្ទះ ការរៀបចំការគ្រប់គ្រងអចលនទ្រព្យ",
    "Parked": "ផ្អាកបណ្តោះអាសន្ន",
    "Not ready, 6+ months away": "មិនទាន់រួចរាល់ នៅសល់ ៦ ខែឡើងទៅ",
    "A light update every 4 to 6 weeks": "ការផ្ញើបច្ចុប្បន្នភាពស្រាលៗរៀងរាល់ ៤ ទៅ ៦ សប្តាហ៍",
    "Your time": "ពេលវេលារបស់អ្នក",
    "Who deserves your time this week": "តើអ្នកណាដែលសមនឹងទទួលបានពេលវេលារបស់អ្នកក្នុងសប្តាហ៍នេះ",
    "Put your time where it moves a deal forward. The rest get a light touch.":
        "ចំណាយពេលវេលារបស់អ្នកនៅកន្លែងណាដែលជំរុញកិច្ចព្រមព្រៀងឱ្យទៅមុខ។ ចំណែកអ្នកផ្សេងទៀតគ្រាន់តែទាក់ទងស្រាលៗ។",
    "Most agents spread their time evenly. That's a mistake. Put your time where your action moves a deal forward. The rest get a light touch.":
        "ភ្នាក់ងារភាគច្រើនបែងចែកពេលវេលាស្មើៗគ្នា។ នោះគឺជាកំហុសមួយ។ ចំណាយពេលវេលារបស់អ្នកនៅកន្លែងណាដែលសកម្មភាពរបស់អ្នកអាចជំរុញកិច្ចព្រមព្រៀងឱ្យទៅមុខ។ ចំណែកអ្នកដទៃទៀតគ្រាន់តែទាក់ទងស្រាលៗបានហើយ។",
    "High focus": "ការផ្តោតអារម្មណ៍ខ្ពស់",
    "Qualified leads who have seen at least one project and plan to decide within 3 months. Work on these every day.":
        "អតិថិជនសក្តានុពលដែលមានលក្ខណៈសម្បត្តិគ្រប់គ្រាន់ ដែលបានឃើញយ៉ាងហោចណាស់គម្រោងមួយ និងគ្រោងសម្រេចចិត្តក្នុងរយៈពេល ៣ ខែ។ ធ្វើការលើក្រុមនេះជារៀងរាល់ថ្ងៃ។",
    "Keep warm": "រក្សាទំនាក់ទំនង",
    "Qualified, but 3 to 6 months away. A weekly or fortnightly check-in with something useful. No heavy selling.":
        "មានលក្ខណៈសម្បត្តិគ្រប់គ្រាន់ ប៉ុន្តែនៅសល់ ៣ ទៅ ៦ ខែទៀត។ សួរសុខទុក្ខរៀងរាល់សប្តាហ៍ ឬពីរអាទិត្យម្តងជាមួយព័ត៌មានមានប្រយោជន៍។ កុំលក់ដូរខ្លាំងពេក។",
    "Parked leads": "អតិថិជនដែលផ្អាកទុក",
    "6+ months away, or missing something important. A monthly update, like a market figure or a new project. No meetings until they re-qualify.":
        "នៅសល់ ៦ ខែឡើងទៅ ឬខ្វះខាតចំណុចសំខាន់ណាមួយ។ ផ្ញើបច្ចុប្បន្នភាពប្រចាំខែ ដូចជាតួលេខទីផ្សារ ឬគម្រោងថ្មី។ មិនបាច់ជួបប្រជុំទេ រហូតដល់ពួកគេត្រូវបានវាយតម្លៃឡើងវិញ។",
    "Close politely": "បិទការសន្ទនាដោយសុភាព",
    "No clear budget, unrealistic yield (15% net or more) or a nominee request. Close politely and don't invest time.":
        "គ្មានថវិកាច្បាស់លាស់ ទាមទារទិន្នផលមិនប្រាកដនិយម (១៥% សុទ្ធឡើងទៅ) ឬស្នើសុំអ្នកឈរឈ្មោះជំនួស។ បិទការសន្ទនាដោយសុភាព និងកុំចំណាយពេលវេលា។",
    "Weekly review": "ការពិនិត្យឡើងវិញប្រចាំសប្តាហ៍",
    "Know your numbers before you're asked": "ដឹងពីតួលេខរបស់អ្នកមុនពេលត្រូវបានសួរ",
    "Know your weekly numbers before anyone asks.": "ដឹងពីតួលេខប្រចាំសប្តាហ៍របស់អ្នកមុនពេលនរណាម្នាក់សួរ។",
    "Good managers review these numbers every week. Know yours before anyone asks.":
        "អ្នកគ្រប់គ្រងល្អតែងតែពិនិត្យមើលតួលេខទាំងនេះរៀងរាល់សប្តាហ៍។ ដឹងពីតួលេខរបស់អ្នកមុនពេលនរណាម្នាក់សួរ។",
    "A client has sat at \"proposal sent\" for 10 days with no reply. You:":
        "អតិថិជនស្ថិតក្នុងដំណាក់កាល «សំណើត្រូវបានផ្ញើ» រយៈពេល ១០ ថ្ងៃដោយគ្មានការឆ្លើយតប។ អ្នក៖",
    "Ten days of silence is normal. Something new, like a quota update or an answered question, reopens the conversation.":
        "ភាពស្ងប់ស្ងាត់ ១០ ថ្ងៃគឺជារឿងធម្មតា។ អ្វីដែលថ្មី ដូចជាបច្ចុប្បន្នភាពកូតា ឬចម្លើយចំពោះសំណួរ បើកការសន្ទនាឡើងវិញ។",
    "Which lead gets the most of your time this week?":
        "តើអតិថិជនសក្តានុពលណាដែលទទួលបានពេលវេលាច្រើនបំផុតរបស់អ្នកក្នុងសប្តាហ៍នេះ?",
    "Put your time where your next action can move the deal to the next stage.":
        "ចំណាយពេលវេលារបស់អ្នកនៅកន្លែងណាដែលសកម្មភាពបន្ទាប់របស់អ្នកអាចជំរុញកិច្ចព្រមព្រៀងទៅកាន់ដំណាក់កាលបន្ទាប់។",
    "Which leads do you close politely?":
        "តើអតិថិជនសក្តានុពលណាខ្លះដែលអ្នកត្រូវបិទការសន្ទនាដោយសុភាព?",
    "These leads take time and put your standards at risk.":
        "អតិថិជនទាំងនេះស៊ីពេលវេលា និងធ្វើឱ្យស្តង់ដាររបស់អ្នកប្រឈមនឹងហានិភ័យ។",
    "Which number best predicts upcoming closings?":
        "តើតួលេខមួយណាដែលព្យាករណ៍ពីការបិទការលក់នាពេលខាងមុខបានល្អបំផុត?",
    "A qualified client who has seen a project and has a short timeline is the closest thing to a sale.":
        "អតិថិជនដែលមានលក្ខណៈសម្បត្តិគ្រប់គ្រាន់ ដែលបានមើលគម្រោង និងមានពេលវេលាកំណត់ខ្លី គឺជាសញ្ញាជិតស្និទ្ធបំផុតនឹងការលក់។",
    "Write your honest pipeline review for this week: how many qualified leads, what stage each is at, and the one action each needs.":
        "សរសេរការពិនិត្យបំពង់លក់ដ៏ស្មោះត្រង់របស់អ្នកសម្រាប់សប្តាហ៍នេះ៖ តើមានអតិថិជនមានលក្ខណៈសម្បត្តិគ្រប់គ្រាន់ប៉ុន្មាននាក់ ស្ថិតនៅដំណាក់កាលណាខ្លះ និងសកម្មភាពមួយណាដែលម្នាក់ៗត្រូវការ។",
    "Your weekly pipeline review with your manager":
        "ការពិនិត្យបំពង់លក់ប្រចាំសប្តាហ៍របស់អ្នកជាមួយអ្នកគ្រប់គ្រង",
    "One person plays the manager, one plays the agent. Then swap.":
        "ម្នាក់ដើរតួជាអ្នកគ្រប់គ្រង ម្នាក់ទៀតដើរតួជាភ្នាក់ងារ។ បន្ទាប់មកប្តូរវេនគ្នា។",
    "Was the agent specific? Did they know where each lead stands, and what it needs next?":
        "តើភ្នាក់ងារបាននិយាយជាក់លាក់ដែរឬទេ? តើពួកគេដឹងថាអតិថិជនម្នាក់ៗស្ថិតនៅត្រង់ណា និងត្រូវការអ្វីបន្ទាប់ដែរឬទេ?",
    "Pipeline discipline is what separates a productive week from a reactive one. If you don't know every qualified lead's status by Monday morning, you are already behind.":
        "វិន័យលើបំពង់លក់គឺជាអ្វីដែលញែកសប្តាហ៍ដែលមានផលិតភាពចេញពីសប្តាហ៍ដែលចាំតែដោះស្រាយបញ្ហា។ ប្រសិនបើអ្នកមិនដឹងពីស្ថានភាពរបស់អតិថិជនម្នាក់ៗនៅព្រឹកថ្ងៃចន្ទទេ អ្នកបានយឺតយ៉ាវមួយជំហានរួចទៅហើយ។",

    # L29: Performance standards & self-evaluation
    "Know professional performance standards and what they measure":
        "ដឹងពីស្តង់ដារការងារវិជ្ជាជីវៈ និងអ្វីដែលស្តង់ដារទាំងនោះវាស់វែង",
    "Judge your own performance with data, not feelings":
        "វិនិច្ឆ័យលទ្ធផលការងារផ្ទាល់ខ្លួនដោយទិន្នន័យ មិនមែនដោយអារម្មណ៍ឡើយ",
    "Choose one improvement to work on for the next 4 weeks":
        "ជ្រើសរើសការកែលម្អមួយដើម្បីអនុវត្តក្នុងរយៈពេល ៤ សប្តាហ៍ខាងមុខ",
    "What to measure": "អ្វីដែលត្រូវវាស់វែង",
    "The numbers that define performance": "តួលេខដែលកំណត់លទ្ធផលការងារ",
    "Performance is results and the quality of your process, not hours worked.":
        "លទ្ធផលការងារគឺផ្អែកលើលទ្ធផលជាក់ស្តែង និងគុណភាពនៃដំណើរការរបស់អ្នក មិនមែនចំនួនម៉ោងធ្វើការឡើយ។",
    "Performance is not hours worked, enthusiasm or messages sent. It is results and the quality of your process. Good managers review these weekly. Review yours daily.":
        "លទ្ធផលការងារមិនមែនជាចំនួនម៉ោងធ្វើការ ភាពរំភើប ឬចំនួនសារដែលបានផ្ញើនោះទេ។ វាគឺជាលទ្ធផល និងគុណភាពនៃដំណើរការរបស់អ្នក។ អ្នកគ្រប់គ្រងល្អពិនិត្យមើលរឿងនេះរៀងរាល់សប្តាហ៍។ ចូរពិនិត្យមើលខ្លួនឯងជារៀងរាល់ថ្ងៃ។",
    "Quality standards": "ស្តង់ដារគុណភាព",
    "The standard is not the average": "ស្តង់ដារមិនមែនជាកម្រិតមធ្យមនោះទេ",
    "2 deals from 6 well-handled leads beats 2 from 40 unmanaged ones.":
        "កិច្ចព្រមព្រៀង ២ ពីអតិថិជន ៦ នាក់ដែលគ្រប់គ្រងបានល្អ ប្រសើរជាង ២ ពីអតិថិជន ៤០ នាក់ដែលគ្មានការគ្រប់គ្រង។",
    "Volume without quality is not professional. An agent who closes 2 deals from 6 well-handled leads performs better than one who closes 2 from 40 unmanaged contacts. Measure results and process.":
        "បរិមាណដោយគ្មានគុណភាពមិនមែនជាវិជ្ជាជីវៈឡើយ។ ភ្នាក់ងារដែលបិទការលក់បាន ២ ពីអតិថិជន ៦ នាក់ដែលគ្រប់គ្រងបានល្អ ធ្វើការបានល្អជាងភ្នាក់ងារដែលបិទបាន ២ ពីទំនាក់ទំនង ៤០ នាក់ដែលគ្មានការគ្រប់គ្រង។ វាស់វែងលទ្ធផល និងដំណើរការ។",
    "Proposal quality": "គុណភាពសំណើ",
    "Every qualified lead gets a written proposal within 48 hours, with the situation, recommendation, net yield, risks and one next step. No exceptions.":
        "អតិថិជនដែលមានលក្ខណៈសម្បត្តិគ្រប់គ្រាន់ទទួលបានសំណើជាលាយលក្ខណ៍អក្សរក្នុងរយៈពេល ៤៨ ម៉ោង រួមមានស្ថានភាព ការណែនាំ ទិន្នផលសុទ្ធ ហានិភ័យ និងជំហានបន្ទាប់មួយ។ គ្មានការលើកលែងឡើយ។",
    "Follow-up": "ការតាមដាន",
    "Every qualified lead gets a useful follow-up within 7 days of the last contact. No lead sits in silence for more than 7 days.":
        "អតិថិជនដែលមានលក្ខណៈសម្បត្តិគ្រប់គ្រាន់ទទួលបានការតាមដានដ៏មានប្រយោជន៍ក្នុងរយៈពេល ៧ ថ្ងៃបន្ទាប់ពីការទាក់ទងចុងក្រោយ។ គ្មានអតិថិជនណាត្រូវទុកឱ្យស្ងាត់ស្ងៀមលើសពី ៧ ថ្ងៃឡើយ។",
    "Yield accuracy": "ភាពត្រឹមត្រូវនៃទិន្នផល",
    "Every yield a client hears is net. Management, vacancy and rental tax come off first. Any gross figure is called gross.":
        "រាល់ទិន្នផលដែលអតិថិជនឮគឺជាទិន្នផលសុទ្ធ។ ថ្លៃគ្រប់គ្រង បន្ទប់ទំនេរ និងពន្ធជួលត្រូវកាត់ចេញជាមុន។ រាល់តួលេខដុលត្រូវហៅថាដុល។",
    "Risk disclosure": "ការបង្ហាញហានិភ័យ",
    "Every investor hears the risks before any recommendation: how fast they could sell, realistic yield, the developer's record and Capital Gains Tax. Named, not hinted.":
        "វិនិយោគិនគ្រប់រូបត្រូវតែស្តាប់ឮពីហានិភ័យមុនពេលមានការណែនាំណាមួយ៖ តើអាចលក់ចេញវិញបានលឿនប៉ុណ្ណា ទិន្នផលដែលប្រាកដនិយម ប្រវត្តិរបស់ក្រុមហ៊ុនអភិវឌ្ឍន៍ និងពន្ធលើចំណេញមូលធន។ ត្រូវប្រាប់ចំៗ មិនមែនគ្រាន់តែនិយាយបញ្ឆិតបញ្ឆៀងឡើយ។",
    "The one improvement": "ការកែលម្អមួយចំណុច",
    "One habit for the next 4 weeks": "ទម្លាប់មួយសម្រាប់រយៈពេល ៤ សប្តាហ៍ខាងមុខ",
    "Pick one standard you are missing and practice it every day for 4 weeks. Once it's natural, pick the next.":
        "ជ្រើសរើសស្តង់ដារមួយដែលអ្នកនៅខ្វះខាត ហើយអនុវត្តវាជារៀងរាល់ថ្ងៃសម្រាប់រយៈពេល ៤ សប្តាហ៍។ នៅពេលវាក្លាយជាទម្លាប់ធម្មជាតិ ចាំជ្រើសរើសចំណុចបន្ទាប់។",
    "Week 1 to 4: Send every proposal within 48 hours":
        "សប្តាហ៍ទី ១ ដល់ ៤៖ ផ្ញើរាល់សំណើក្នុងរយៈពេល ៤៨ ម៉ោង",
    "Week 5 to 8: Disclose risks before projects in every meeting":
        "សប្តាហ៍ទី ៥ ដល់ ៨៖ បង្ហាញហានិភ័យមុនគម្រោងនៅក្នុងរាល់ការប្រជុំ",
    "Week 9 to 12: Calculate net yield accurately every time, without rounding up":
        "សប្តាហ៍ទី ៩ ដល់ ១២៖ គណនាទិន្នផលសុទ្ធឱ្យបានត្រឹមត្រូវគ្រប់ពេល ដោយមិនបង្គត់ឡើង",
    "Ask your manager": "សួរអ្នកគ្រប់គ្រងរបស់អ្នក",
    "Know when to stop and ask": "ដឹងថាពេលណាត្រូវឈប់ ហើយសួរនាំ",
    "A missing title, a foreign quota near its limit, an off-plan project from an unverified developer, a nominee request, or any legal question. Don't guess.":
        "ប្លង់ដែលបាត់ កូតាជនបរទេសជិតដល់កម្រិតកំណត់ គម្រោងប្លង់ពីក្រុមហ៊ុនដែលមិនបានផ្ទៀងផ្ទាត់ សំណើអ្នកឈរឈ្មោះជំនួស ឬសំណួរផ្លូវច្បាប់ណាមួយ។ កុំទាយឱ្យសោះ។",
    "Professional performance is judged mainly on:":
        "លទ្ធផលការងារវិជ្ជាជីវៈត្រូវបានវិនិច្ឆ័យចម្បងលើ៖",
    "High volume with a poor process is not the professional standard.":
        "បរិមាណខ្ពស់ជាមួយដំណើរការខ្សោយមិនមែនជាស្តង់ដារវិជ្ជាជីវៈឡើយ។",
    "\"Did any client hear a gross yield without being told it was gross?\" is:":
        "«តើមានអតិថិជនណាខ្លះបានឮទិន្នផលដុលដោយមិនត្រូវបានប្រាប់ថាវាជាទិន្នផលដុលដែរឬទេ?» គឺជា៖",
    "An unlabelled gross yield is a misrepresentation. Catch the habit early.":
        "ទិន្នផលដុលដែលមិនបានបញ្ជាក់គឺជាការភាន់ច្រឡំ។ ចូរកែទម្លាប់នេះឱ្យបានឆាប់។",
    "The one-improvement rule means:": "ច្បាប់កែលម្អមួយចំណុចមានន័យថា៖",
    "One real improvement a month adds up. Ten at once fixes nothing.":
        "ការកែលម្អពិតប្រាកដមួយក្នុងមួយខែបង្កើតបានលទ្ធផលធំធេង។ ការធ្វើដប់ក្នុងពេលតែមួយមិនកែប្រែអ្វីបានទាំងអស់។",
    "When do you ask your manager or a lawyer instead of answering yourself?":
        "តើពេលណាដែលអ្នកត្រូវសួរអ្នកគ្រប់គ្រង ឬមេធាវីរបស់អ្នក ជំនួសឱ្យការឆ្លើយខ្លួនឯង?",
    "Guessing on these puts the client and your reputation at risk.":
        "ការទាយលើរឿងទាំងនេះធ្វើឱ្យអតិថិជន និងកេរ្តិ៍ឈ្មោះរបស់អ្នកប្រឈមនឹងហានិភ័យ។",
    "What is the biggest gap in your work this week, and what one habit will you build next week to close it?":
        "តើអ្វីជាគម្លាតធំបំផុតក្នុងការងាររបស់អ្នកក្នុងសប្តាហ៍នេះ ហើយតើទម្លាប់មួយណាដែលអ្នកនឹងកសាងនៅសប្តាហ៍ក្រោយដើម្បីបំពេញវា?",
    "Your own review at the end of the week":
        "ការពិនិត្យមើលខ្លួនឯងនៅចុងសប្តាហ៍",
    "It's Friday. Review your own week out loud, honestly. The goal is one change for next week.":
        "ជាថ្ងៃសុក្រ។ ពិនិត្យមើលសប្តាហ៍ផ្ទាល់ខ្លួនរបស់អ្នកឱ្យឮៗដោយស្មោះត្រង់។ គោលដៅគឺការផ្លាស់ប្តូរមួយសម្រាប់សប្តាហ៍ក្រោយ។",
    "Take turns reviewing your weeks.": "ប្តូរវេនគ្នាពិនិត្យមើលសប្តាហ៍ការងាររបស់អ្នក។",
    "Was the review specific? Did it end with one concrete change?":
        "តើការពិនិត្យមើលមានភាពជាក់លាក់ដែរឬទេ? តើវាបានបញ្ចប់ដោយការផ្លាស់ប្តូរជាក់ស្តែងមួយដែរឬទេ?",
    "A review that produces one specific habit is worth ten pep talks. The goal is not to feel better. It is to perform better next week.":
        "ការពិនិត្យឡើងវិញដែលបង្កើតទម្លាប់ជាក់លាក់មួយ មានតម្លៃស្មើនឹងការលើកទឹកចិត្តដប់ដង។ គោលដៅមិនមែនដើម្បីឱ្យមានអារម្មណ៍ល្អឡើងវិញនោះទេ គឺដើម្បីធ្វើការឱ្យបានល្អជាងមុននៅសប្តាហ៍ក្រោយ។",

    # L30: Graduation: the professional standard
    "Bring every lesson together in one client case":
        "ប្រមូលផ្តុំរាល់មេរៀនទាំងអស់ចូលគ្នាក្នុងករណីអតិថិជនតែមួយ",
    "Know the professional standard in five lines":
        "ដឹងពីស្តង់ដារវិជ្ជាជីវៈក្នុង ៥ បន្ទាត់",
    "Know your responsibilities after training":
        "ដឹងពីទំនួលខុសត្រូវរបស់អ្នកបន្ទាប់ពីការបណ្តុះបណ្តាល",
    "What you've covered": "អ្វីដែលអ្នកបានសិក្សារួច",
    "Every level. One standard": "គ្រប់កម្រិត។ ស្តង់ដារតែមួយ",
    "You've climbed every level. Now use everything together.":
        "អ្នកបានឆ្លងកាត់គ្រប់កម្រិត។ ឥឡូវនេះ ចូរប្រើប្រាស់អ្វីៗទាំងអស់រួមគ្នា។",
    "You've climbed every level of Trusted Agent. Before your certificate, this last lesson asks you to use everything together, not recall single facts.":
        "អ្នកបានឆ្លងកាត់គ្រប់កម្រិតនៃ Trusted Agent។ មុនពេលទទួលបានវិញ្ញាបនបត្រ មេរៀនចុងក្រោយនេះតម្រូវឱ្យអ្នកប្រើប្រាស់អ្វីៗទាំងអស់រួមគ្នា មិនមែនគ្រាន់តែរំលឹកការពិតដាច់ដោយឡែកនោះឡើយ។",
    "The professional standard": "ស្តង់ដារវិជ្ជាជីវៈ",
    "Non-negotiable, every day": "មិនអាចខ្វះបាន ជារៀងរាល់ថ្ងៃ",
    "These principles define a trusted agent. Not just in training. Always.":
        "គោលការណ៍ទាំងនេះកំណត់ភាពជាភ្នាក់ងារដែលគួរឱ្យទុកចិត្ត។ មិនមែនត្រឹមតែក្នុងការបណ្តុះបណ្តាលនោះទេ។ គឺជានិច្ចកាល។",
    "Clarity over persuasion": "ភាពច្បាស់លាស់សំខាន់ជាងការបញ្ចុះបញ្ចូល",
    "If it can't be explained simply and honestly, don't sell it. Yields are net, risks are named, Capital Gains Tax is disclosed. Always.":
        "ប្រសិនបើវាមិនអាចពន្យល់បានដោយសាមញ្ញ និងស្មោះត្រង់ទេ សូមកុំលក់វា។ ទិន្នផលត្រូវតែជាទិន្នផលសុទ្ធ ហានិភ័យត្រូវតែប្រាប់ ពន្ធលើចំណេញមូលធនត្រូវតែបង្ហាញ។ ជានិច្ចកាល។",
    "Trust is the product": "ការទុកចិត្តគឺជាផលិតផល",
    "One lost deal protects ten future relationships. Protect your reputation even when it costs a sale.":
        "ការបាត់បង់ការលក់មួយជួយការពារទំនាក់ទំនងដប់នាពេលអនាគត។ ការពារកេរ្តិ៍ឈ្មោះរបស់អ្នក ទោះបីជាត្រូវខាតបង់ការលក់មួយក៏ដោយ។",
    "Client first, project second": "អតិថិជនជាចម្បង គម្រោងជាបន្ទាប់",
    "The client's profile, goal and risk comfort decide the recommendation. Never the commission.":
        "ទម្រង់អតិថិជន គោលដៅ និងកម្រិតទទួលយកហានិភ័យជាអ្នកសម្រេចលើការណែនាំ។ មិនមែនប្រាក់កម្រៃជើងសារឡើយ។",
    "Written follow-up, every time": "ការតាមដានជាលាយលក្ខណ៍អក្សរ គ្រប់ពេលវេលា",
    "A same-day summary after every meeting. A proposal within 48 hours for every qualified client. Every lead followed up within 7 days.":
        "សេចក្តីសង្ខេបក្នុងថ្ងៃដដែលបន្ទាប់ពីរាល់ការប្រជុំ។ សំណើក្នុងរយៈពេល ៤៨ ម៉ោងសម្រាប់អតិថិជនមានលក្ខណៈសម្បត្តិគ្រប់គ្រាន់។ រាល់អតិថិជនសក្តានុពលត្រូវតាមដានក្នុងរយៈពេល ៧ ថ្ងៃ។",
    "Ask about what you don't know": "សួរសួរអំពីអ្វីដែលអ្នកមិនដឹង",
    "Legal questions, strata titles, foreign quotas or a developer's credibility go to your manager or a lawyer at once. Confidence without knowledge is the most dangerous thing in advice.":
        "សំណួរផ្លូវច្បាប់ ប្លង់ចំណែកឯកជន កូតាជនបរទេស ឬភាពគួរឱ្យទុកចិត្តរបស់ក្រុមហ៊ុនអភិវឌ្ឍន៍ ត្រូវតែសួរអ្នកគ្រប់គ្រង ឬមេធាវីភ្លាមៗ។ ភាពជឿជាក់ដោយគ្មានចំណេះដឹងគឺជាគ្រោះថ្នាក់បំផុតក្នុងការផ្តល់ដំបូន្មាន។",
    "Clarity": "ភាពច្បាស់លាស់",
    "Net yield, risks named, no spin": "ទិន្នផលសុទ្ធ ប្រាប់ហានិភ័យ គ្មានការបង្វែរ",
    "Trust": "ការទុកចិត្ត",
    "The product you're really selling": "ផលិតផលដែលអ្នកកំពុងលក់ពិតប្រាកដ",
    "Client first": "អតិថិជនជាចម្បង",
    "The client's profile picks the project": "ទម្រង់អតិថិជនជាអ្នកជ្រើសរើសគម្រោង",
    "Every meeting, every time": "រាល់ការប្រជុំ គ្រប់ពេលវេលា",
    "Ask": "សាកសួរ",
    "When unsure, ask your manager or a lawyer": "ពេលមិនច្បាស់ សូមសួរអ្នកគ្រប់គ្រង ឬមេធាវី",
    "After training": "បន្ទាប់ពីការបណ្តុះបណ្តាល",
    "The training ends. The standard doesn't": "ការបណ្តុះបណ្តាលបញ្ចប់ ប៉ុន្តែស្តង់ដារមិនបញ្ចប់ឡើយ",
    "The training ends. Staying current is now your job.":
        "ការបណ្តុះបណ្តាលបញ្ចប់។ ការតាមដានព័ត៌មានឱ្យទាន់សម័យគឺជាការងាររបស់អ្នកចាប់ពីពេលនេះតទៅ។",
    "Graduating means you are ready to work with clients to a professional standard. The market changes, new projects launch and tax rules evolve. Staying current is now your job.":
        "ការបញ្ចប់ការសិក្សាមានន័យថាអ្នកបានត្រៀមខ្លួនរួចរាល់ដើម្បីធ្វើការជាមួយអតិថិជនតាមស្តង់ដារវិជ្ជាជីវៈ។ ទីផ្សារមានការផ្លាស់ប្តូរ គម្រោងថ្មីៗបើកសម្ពោធ ហើយច្បាប់ពន្ធមានការវិវត្ត។ ការរក្សាព័ត៌មានឱ្យទាន់សម័យគឺជាការងាររបស់អ្នក។",
    "Market updates": "បច្ចុប្បន្នភាពទីផ្សារ",
    "Read Realestate.com.kh (REAKH) news and reports. Know what launched, what finished and what sold. Your knowledge is your credibility.":
        "អានព័ត៌មាន និងរបាយការណ៍របស់ Realestate.com.kh (REAKH)។ ដឹងថាគម្រោងណាបានបើកសម្ពោធ គម្រោងណាបញ្ចប់ និងអ្វីដែលបានលក់ចេញ។ ចំណេះដឹងរបស់អ្នកគឺជាភាពគួរឱ្យទុកចិត្តរបស់អ្នក។",
    "Product knowledge": "ចំណេះដឹងអំពីផលិតផល",
    "For every new project, know the developer's record, title type, foreign quota, price per sqm, rent estimate and management before you present it.":
        "សម្រាប់រាល់គម្រោងថ្មី ចូរដឹងពីប្រវត្តិក្រុមហ៊ុនអភិវឌ្ឍន៍ ប្រភេទប្លង់ កូតាជនបរទេស តម្លៃក្នុងមួយម៉ែត្រការ៉េ ការប៉ាន់ស្មានថ្លៃជួល និងការគ្រប់គ្រង មុនពេលអ្នកបង្ហាញវា។",
    "Cultural fluency": "ភាពស្ទាត់ជំនាញខាងវប្បធម៌",
    "Cambodia's buyers are Khmer, American, Russian, Polish, French, Japanese and more. Keep improving how you communicate with each, not just the language.":
        "អ្នកទិញនៅកម្ពុជាមានទាំងខ្មែរ អាមេរិក រុស្ស៊ី ប៉ូឡូញ បារាំង ជប៉ុន និងច្រើនទៀត។ បន្តអភិវឌ្ឍរបៀបដែលអ្នកប្រាស្រ័យទាក់ទងជាមួយក្រុមនីមួយៗ មិនមែនត្រឹមតែភាសានោះឡើយ។",
    "Ask for help early": "សុំជំនួយឱ្យបានឆាប់",
    "A hard objection, a legal question, an unusual request: if you're unsure, ask your manager or a lawyer. That is how professionals keep their standard high.":
        "ការជំទាស់ដ៏តឹងតែង សំណួរផ្លូវច្បាប់ សំណើមិនធម្មតា៖ ប្រសិនបើអ្នកមិនច្បាស់ សូមសួរអ្នកគ្រប់គ្រង ឬមេធាវី។ នោះហើយជារបៀបដែលអ្នកអាជីពរក្សាស្តង់ដារខ្ពស់របស់ពួកគេ។",
    "A client opens with \"I want a guaranteed 8% income.\" The professional response is:":
        "អតិថិជនបើកការសន្ទនាដោយនិយាយថា «ខ្ញុំចង់បានការធានាចំណូល ៨%។» ការឆ្លើយតបបែបវិជ្ជាជីវៈគឺ៖",
    "Acknowledge the goal, correct the number, explain the principle, show the data.":
        "ទទួលស្គាល់គោលដៅ កែតម្រូវតួលេខ ពន្យល់ពីគោលការណ៍ បង្ហាញទិន្នន័យ។",
    "What most separates a trusted agent from a typical one?":
        "តើអ្វីដែលញែកភ្នាក់ងារដែលគួរឱ្យទុកចិត្តចេញពីភ្នាក់ងារធម្មតាខ្លាំងបំផុត?",
    "The advisory standard is the difference, not the features.":
        "ស្តង់ដារនៃការប្រឹក្សាគឺជាភាពខុសគ្នា មិនមែនលក្ខណៈពិសេសរបស់គម្រោងឡើយ។",
    "You're not sure a project's strata title is confirmed for a foreign buyer. You:":
        "អ្នកមិនច្បាស់ថាប្លង់រឹងចំណែកឯកជនរបស់គម្រោងមួយត្រូវបានបញ្ជាក់សម្រាប់អ្នកទិញបរទេសឬនៅឡើយទេ។ អ្នក៖",
    "Don't guess, and don't rely on a developer's word without documents.":
        "កុំទាយ និងកុំពឹងផ្អែកលើពាក្យសម្តីរបស់ក្រុមហ៊ុនអភិវឌ្ឍន៍ដោយគ្មានឯកសារឱ្យសោះ។",
    "Finishing the training means:": "ការបញ្ចប់ការបណ្តុះបណ្តាលមានន័យថា៖",
    "The standard never stops. The market changes, and staying current is ongoing.":
        "ស្តង់ដារមិនដែលឈប់ឡើយ។ ទីផ្សារមានការផ្លាស់ប្តូរ ហើយការតាមដានព័ត៌មានឱ្យទាន់សម័យគឺជាការងារបន្តជានិច្ច។",
    "Write one specific commitment, not a list. One thing you will do in every client conversation from now on. Be precise: not \"I will be more professional\" but \"I will always give net yield and name every cost before any return figure.\"":
        "សរសេរការប្តេជ្ញាចិត្តជាក់លាក់មួយ មិនមែនជាបញ្ជីឡើយ។ រឿងមួយដែលអ្នកនឹងធ្វើក្នុងរាល់ការសន្ទនាជាមួយអតិថិជនចាប់ពីពេលនេះតទៅ។ ធ្វើឱ្យជាក់លាក់៖ មិនមែន «ខ្ញុំនឹងធ្វើការឱ្យកាន់តែមានវិជ្ជាជីវៈ» នោះទេ ប៉ុន្តែ «ខ្ញុំនឹងតែងតែផ្តល់ទិន្នផលសុទ្ធ និងប្រាប់រាល់ការចំណាយមុនពេលនិយាយពីផលចំណេញជានិច្ច»។",
    "Your graduation review: one full client case":
        "ការពិនិត្យបញ្ចប់ការសិក្សារបស់អ្នក៖ ករណីអតិថិជនពេញលេញមួយ",
    "Did the agent refuse the guarantee, realign the yield with data, and match the project to the client's profile?":
        "តើភ្នាក់ងារបានបដិសេធការធានា កែតម្រូវទិន្នផលជាមួយទិន្នន័យ និងផ្គូផ្គងគម្រោងទៅនឹងទម្រង់របស់អតិថិជនដែរឬទេ?",
    "This is the professional standard in action: no guarantees, honest yield, risks first, a recommendation matched to the client. Not because it's scripted, but because it's right.":
        "នេះគឺជាស្តង់ដារវិជ្ជាជីវៈក្នុងការអនុវត្តជាក់ស្តែង៖ គ្មានការធានា ទិន្នផលស្មោះត្រង់ ហានិភ័យមុនគេ ការណែនាំសមស្របនឹងអតិថិជន។ មិនមែនដោយសារមានអត្ថបទកំណត់នោះទេ ប៉ុន្តែដោយសារវាជារឿងត្រឹមត្រូវ។",

    # L31: Finding leads & first contact
    "Know where good leads come from": "ដឹងពីប្រភពដែលអតិថិជនសក្តានុពលល្អៗមកពីណា",
    "Reply to a new lead within the hour, the professional way":
        "ឆ្លើយតបទៅកាន់អតិថិជនសក្តានុពលថ្មីក្នុងរយៈពេលមួយម៉ោងតាមបែបវិជ្ជាជីវៈ",
    "Turn a first message into a short qualifying call":
        "បង្វែរសារដំបូងឱ្យទៅជាការហៅទូរសព្ទវាយតម្លៃខ្លីមួយ",
    "Where leads come from": "ប្រភពនៃអតិថិជនសក្តានុពល",
    "Good leads come from trust, not volume":
        "អតិថិជនសក្តានុពលល្អៗកើតចេញពីការទុកចិត្ត មិនមែនបរិមាណឡើយ",
    "Portals, referrals, your content and walk-ins. Referrals convert best, because trust comes with them.":
        "គេហទំព័រអចលនទ្រព្យ ការណែនាំបន្ត មាតិការបស់អ្នក និងអតិថិជនដើរចូល។ ការណែនាំបន្តសម្រេចបានជោគជ័យខ្ពស់បំផុត ពីព្រោះការទុកចិត្តមកជាមួយពួកគេស្រាប់។",
    "Portals like Realestate.com.kh, referrals from happy clients, your own content and walk-ins all bring leads. Referrals usually convert best, because trust arrives with them. Write down where every lead comes from, so you know where your time pays off.":
        "គេហទំព័រដូចជា Realestate.com.kh ការណែនាំបន្តពីអតិថិជនដែលពេញចិត្ត មាតិកាផ្ទាល់ខ្លួនរបស់អ្នក និងអតិថិជនដើរចូល សុទ្ធតែក្លាយជាអតិថិជនសក្តានុពល។ ការណែនាំបន្តជាទូទៅសម្រេចបានជោគជ័យបំផុត ពីព្រោះការទុកចិត្តមកជាមួយពួកគេស្រាប់។ កត់ត្រាប្រភពនៃអតិថិជនគ្រប់រូប ដើម្បីឱ្យអ្នកដឹងថាពេលវេលារបស់អ្នកចំណាយទៅមានប្រសិទ្ធភាពនៅកន្លែងណា។",
    "Ask for referrals at the right moment": "សុំការណែនាំបន្តនៅពេលវេលាដ៏ត្រឹមត្រូវ",
    "Ask once, after a good outcome, not before. A happy client at handover is the best moment.":
        "សុំតែម្តងគត់ បន្ទាប់ពីទទួលបានលទ្ធផលល្អ មិនមែនមុននោះឡើយ។ អតិថិជនដែលសប្បាយចិត្តពេលប្រគល់ផ្ទះ គឺជាពេលវេលាដ៏ល្អបំផុត។",
    "After a good result, ask: \"Who else do you know who should hear this?\"":
        "បន្ទាប់ពីទទួលបានលទ្ធផលល្អ ចូរសួរថា៖ «តើលោកអ្នកមានស្គាល់អ្នកណាផ្សេងទៀតដែលគួរតែដឹងពីព័ត៌មាននេះដែរឬទេ?»",
    "The first reply": "ការឆ្លើយតបដំបូង",
    "Reply within the hour, with one useful thing":
        "ឆ្លើយតបក្នុងរយៈពេលមួយម៉ោង ជាមួយរឿងមានប្រយោជន៍មួយ",
    "Reply within the hour. Answer what they asked, then ask one question.":
        "ឆ្លើយតបក្នុងរយៈពេលមួយម៉ោង។ ឆ្លើយអ្វីដែលពួកគេបានសួរ រួចសួរសំណួរមួយត្រឡប់ទៅវិញ។",
    "Speed matters more than polish. A lead that waits a day usually talks to another agent. Reply within the hour: thank them, answer what they asked, and ask one question that starts qualifying.":
        "ល្បឿនមានសារៈសំខាន់ជាងភាពល្អឥតខ្ចោះ។ អតិថិជនដែលរង់ចាំមួយថ្ងៃ ជាទូទៅតែងតែទៅនិយាយជាមួយភ្នាក់ងារផ្សេង។ ឆ្លើយតបក្នុងរយៈពេលមួយម៉ោង៖ អរគុណពួកគេ ឆ្លើយអ្វីដែលពួកគេបានសួរ និងសួរសំណួរមួយដែលចាប់ផ្តើមការវាយតម្លៃ។",
    "Answer the question they asked": "ឆ្លើយសំណួរដែលពួកគេបានសួរ",
    "Give the number or fact they asked for, clearly. Then ask one question.":
        "ផ្តល់តួលេខ ឬការពិតដែលពួកគេបានសួរឱ្យបានច្បាស់លាស់។ បន្ទាប់មកសួរសំណួរមួយ។",
    "One answer, one question. Nothing else.": "ចម្លើយមួយ សំណួរមួយ។ គ្មានអ្វីលើសពីនេះឡើយ។",
    "Move to a short call": "បង្វែរទៅជាការហៅទូរសព្ទខ្លី",
    "Messages are slow for qualifying. A ten-minute call does what twenty messages cannot.":
        "ការផ្ញើសារមានភាពយឺតយ៉ាវក្នុងការវាយតម្លៃ។ ការហៅទូរសព្ទ ១០ នាទីអាចសម្រេចអ្វីដែលសារ ២០ មិនអាចធ្វើបាន។",
    "Offer two call times.": "ផ្តល់ជម្រើសពេលវេលាហៅទូរសព្ទចំនួនពីរ។",
    "Respect their data": "គោរពទិន្នន័យឯកជនភាពរបស់ពួកគេ",
    "Protect the client's details, and your name":
        "ការពារព័ត៌មានលម្អិតរបស់អតិថិជន និងកេរ្តិ៍ឈ្មោះរបស់អ្នក",
    "Never share or sell a client's details. Ask before you add anyone to a list.":
        "កុំចែករំលែក ឬលក់ព័ត៌មានលម្អិតរបស់អតិថិជនឱ្យសោះ។ សុំការអនុញ្ញាតមុនពេលអ្នកបញ្ចូលនរណាម្នាក់ទៅក្នុងបញ្ជី។",
    "Clients trust you with their phone number, budget and plans. Never share or sell them, and never add anyone to a mass message list without asking first.":
        "អតិថិជនទុកចិត្តអ្នកដោយផ្តល់លេខទូរសព្ទ ថវិកា និងផែនការរបស់ពួកគេ។ កុំចែករំលែក ឬលក់វាឱ្យសោះ ហើយកុំបញ្ចូលនរណាម្នាក់ទៅក្នុងបញ្ជីផ្ញើសារផ្សព្វផ្សាយដោយមិនបានសួរមុនឡើយ។",
    "Ask before sending updates": "សុំការអនុញ្ញាតមុនពេលផ្ញើបច្ចុប្បន្នភាព",
    "Updates are welcome only when the client agreed to receive them.":
        "បច្ចុប្បន្នភាពត្រូវបានស្វាគមន៍តែនៅពេលដែលអតិថិជនបានយល់ព្រមទទួលយកវាប៉ុណ្ណោះ។",
    "Ask: \"May I send you a market update once a month?\"":
        "សួរថា៖ «តើខ្ញុំអាចផ្ញើបច្ចុប្បន្នភាពទីផ្សារជូនលោកអ្នកម្តងក្នុងមួយខែបានដែរឬទេ?»",
    "Which lead source usually converts best?":
        "តើប្រភពអតិថិជនណាដែលជាទូទៅសម្រេចបានជោគជ័យខ្ពស់បំផុត?",
    "Trust arrives with a referral. That is why it converts best.":
        "ការទុកចិត្តមកជាមួយការណែនាំបន្តស្រាប់។ នោះហើយជាមូលហេតុដែលវាសម្រេចបានជោគជ័យខ្ពស់បំផុត។",
    "A lead messages at 9 in the morning. When should you reply?":
        "អតិថិជនផ្ញើសារមកនៅម៉ោង ៩ ព្រឹក។ តើពេលណាដែលអ្នកគួរឆ្លើយតប?",
    "Speed wins. A lead that waits a day usually talks to another agent.":
        "ល្បឿននាំមកនូវជ័យជម្នះ។ អតិថិជនដែលរង់ចាំមួយថ្ងៃ ជាទូទៅតែងតែទៅជជែកជាមួយភ្នាក់ងារផ្សេង។",
    "What should a first reply contain?":
        "តើការឆ្លើយតបដំបូងគួរមានអ្វីខ្លះ?",
    "One useful answer and one question shows you listen.":
        "ចម្លើយដ៏មានប្រយោជន៍មួយ និងសំណួរមួយបង្ហាញថាអ្នកបានស្តាប់។",
    "A colleague offers you a list of 5,000 phone numbers. What do you do?":
        "សហការីម្នាក់ផ្តល់បញ្ជីលេខទូរសព្ទ ៥,០០០ លេខឱ្យអ្នក។ តើអ្នកធ្វើដូចម្តេច?",
    "Unrequested mass messages damage your name and can break privacy rules.":
        "សារផ្សាយពាណិជ្ជកម្មដែលគ្មានការស្នើសុំបំផ្លាញកេរ្តិ៍ឈ្មោះរបស់អ្នក និងអាចបំពានច្បាប់ឯកជនភាព។",
    "Where did your last five leads come from, and which source deserves more of your time?":
        "តើអតិថិជនសក្តានុពល ៥ នាក់ចុងក្រោយរបស់អ្នកមកពីប្រភពណាខ្លះ ហើយតើប្រភពណាដែលសមនឹងទទួលបានពេលវេលារបស់អ្នកច្រើនជាងគេ?",
    "A new lead asks about a listing": "អតិថិជនសក្តានុពលថ្មីសួរអំពីអចលនទ្រព្យដាក់លក់",
    "Did the agent answer first, then ask one question, and move to a call without pressure?":
        "តើភ្នាក់ងារបានឆ្លើយសំណួរមុន បន្ទាប់មកសួរសំណួរមួយ និងបង្វែរទៅជាការហៅទូរសព្ទដោយគ្មានសម្ពាធដែរឬទេ?",
    "Fast, useful, and one question at a time. That is how a message becomes a client.":
        "រហ័ស មានប្រយោជន៍ និងសំណួរម្តងមួយៗ។ នោះហើយជារបៀបដែលសារមួយក្លាយជាអតិថិជនពិតប្រាកដ។",

    # L32: Listings & sellers
    "Check the seller and the title before you list":
        "ពិនិត្យអ្នកលក់ និងប្លង់កម្មសិទ្ធិមុនពេលអ្នកដាក់លក់",
    "Price a listing with evidence, not hope":
        "កំណត់តម្លៃអចលនទ្រព្យដោយភស្តុតាង មិនមែនដោយក្តីសង្ឃឹមឡើយ",
    "Agree clear terms with the seller in writing":
        "ឯកភាពលើលក្ខខណ្ឌច្បាស់លាស់ជាមួយអ្នកលក់ជាលាយលក្ខណ៍អក្សរ",
    "Check before you list": "ពិនិត្យមុនពេលដាក់លក់",
    "No title check, no listing": "គ្មានការពិនិត្យប្លង់ មិនដាក់លក់ឡើយ",
    "See the original title, match the seller's ID, and ask about loans. Then list.":
        "មើលប្លង់ដើម ផ្ទៀងផ្ទាត់អត្តសញ្ញាណប័ណ្ណអ្នកលក់ និងសួរអំពីរឿងកម្ចីធនាគារ។ រួចចាំដាក់លក់។",
    "Before you list a property, see the original title, check that the seller's ID matches the name on it, and ask whether a bank holds the title for a loan. Listing a property the seller can't legally sell harms every buyer who sees it.":
        "មុនពេលអ្នកដាក់លក់អចលនទ្រព្យ ចូរមើលប្លង់កម្មសិទ្ធិដើម ពិនិត្យមើលថាអត្តសញ្ញាណប័ណ្ណរបស់អ្នកលក់ត្រូវគ្នានឹងឈ្មោះនៅលើប្លង់ និងសួរថាតើធនាគារកំពុងកាន់ប្លង់សម្រាប់កម្ចីដែរឬទេ។ ការដាក់លក់អចលនទ្រព្យដែលអ្នកលក់មិនអាចលក់ស្របច្បាប់បាន នឹងបង្កគ្រោះថ្នាក់ដល់អ្នកទិញគ្រប់រូបដែលបានឃើញវា។",
    "The seller must be the owner": "អ្នកលក់ត្រូវតែជាម្ចាស់កម្មសិទ្ធិ",
    "If someone sells \"for a relative\", ask for a legal power of attorney, and have a lawyer check it.":
        "ប្រសិនបើនរណាម្នាក់លក់ «ជំនួសសាច់ញាតិ» ចូរសុំលិខិតផ្ទេរសិទ្ធិស្របច្បាប់ (Power of Attorney) ហើយឱ្យមេធាវីពិនិត្យមើលវា។",
    "No owner and no power of attorney: no listing.":
        "គ្មានវត្តមានម្ចាស់ និងគ្មានលិខិតផ្ទេរសិទ្ធិ៖ មិនដាក់លក់ដាច់ខាត។",
    "See the original title": "មើលប្លង់កម្មសិទ្ធិដើម",
    "Not a photo, not a copy": "មិនមែនរូបថត មិនមែនច្បាប់ចម្លងឡើយ",
    "Match the ID": "ផ្ទៀងផ្ទាត់អត្តសញ្ញាណប័ណ្ណ",
    "The seller's ID matches the name on the title": "អត្តសញ្ញាណប័ណ្ណរបស់អ្នកលក់ត្រូវគ្នានឹងឈ្មោះនៅលើប្លង់",
    "Ask about loans": "សួរនាំអំពីរឿងកម្ចី",
    "Does a bank hold the title?": "តើធនាគារកំពុងកាន់កាប់ប្លង់ដែរឬទេ?",
    "Check the building": "ពិនិត្យអគារ",
    "Title type, foreign quota, management fees": "ប្រភេទប្លង់, កូតាជនបរទេស, ថ្លៃសេវាគ្រប់គ្រង",
    "Pricing with evidence": "ការកំណត់តម្លៃដោយមានភស្តុតាង",
    "Price from real sales, not from hope": "កំណត់តម្លៃពីការលក់ជាក់ស្តែង មិនមែនពីក្តីសង្ឃឹមឡើយ",
    "Show recent prices per square meter nearby. Agree a price that will actually sell.":
        "បង្ហាញតម្លៃថ្មីៗក្នុងមួយម៉ែត្រការ៉េនៅក្បែរនោះ។ ឯកភាពលើតម្លៃមួយដែលអាចលក់ចេញបានពិតប្រាកដ។",
    "Sellers often want the highest number they have heard. Show recent prices per square meter for similar units in the same building or area, and agree a price that will actually sell.":
        "អ្នកលក់តែងតែចង់បានតួលេខខ្ពស់បំផុតដែលពួកគេធ្លាប់ឮ។ ចូរបង្ហាញតម្លៃថ្មីៗក្នុងមួយម៉ែត្រការ៉េសម្រាប់យូនីតស្រដៀងគ្នាក្នុងអគារ ឬតំបន់តែមួយ ហើយឯកភាពលើតម្លៃដែលអាចលក់ចេញបានជាក់ស្តែង។",
    "Bring three comparables": "នាំយកអចលនទ្រព្យប្រៀបធៀបចំនួន ៣",
    "Three recent sales or listings in the same building or street, per square meter.":
        "ការលក់ ឬការដាក់លក់ថ្មីៗចំនួន ៣ នៅក្នុងអគារ ឬផ្លូវតែមួយ ដោយគិតក្នុងមួយម៉ែត្រការ៉េ។",
    "Bring a one-page price sheet to the meeting.":
        "នាំយកតារាងតម្លៃមួយទំព័រទៅកាន់ការប្រជុំ។",
    "Terms in writing": "លក្ខខណ្ឌជាលាយលក្ខណ៍អក្សរ",
    "Agree the terms before the first viewing": "ឯកភាពលើលក្ខខណ្ឌមុនការទស្សនាលើកដំបូង",
    "Price, commission, exclusive or not, and for how long. In writing, before any viewing.":
        "តម្លៃ កម្រៃជើងសារ សិទ្ធិផ្តាច់មុខឬអត់ និងរយៈពេលប៉ុន្មាន។ ជាលាយលក្ខណ៍អក្សរ មុនពេលមានការចុះមើល។",
    "Write down the asking price, your commission and who pays it, whether the listing is exclusive, and for how long. Clear terms prevent arguments at the worst moment: when a buyer appears.":
        "កត់ត្រាតម្លៃដាក់លក់ កម្រៃជើងសាររបស់អ្នក និងអ្នកណាជាអ្នកបង់ ថាតើជាសិទ្ធិផ្តាច់មុខឬអត់ និងមានរយៈពេលប៉ុន្មាន។ លក្ខខណ្ឌច្បាស់លាស់ជួយការពារជម្លោះនៅពេលអាក្រក់បំផុត៖ ពេលអ្នកទិញលេចមុខមក។",
    "Asking price, and the lowest price the seller accepts":
        "តម្លៃដាក់លក់ និងតម្លៃទាបបំផុតដែលអ្នកលក់អាចទទួលយកបាន",
    "Your commission, and who pays it (usually the seller)":
        "កម្រៃជើងសាររបស់អ្នក និងអ្នកណាជាអ្នកបង់ (ជាទូទៅគឺអ្នកលក់)",
    "Exclusive or open, and for how long":
        "សិទ្ធិផ្តាច់មុខ ឬបើកចំហ និងមានរយៈពេលប៉ុន្មាន",
    "Who holds the keys and arranges viewings":
        "អ្នកណាជាអ្នកកាន់កូនសោ និងរៀបចំការចុះទស្សនា",
    "Before listing a condo, what must you see?":
        "មុនពេលដាក់លក់ខុនដូ តើអ្នកត្រូវតែឃើញអ្វីខ្លះ?",
    "The original title, and an ID that matches it. Photos and copies can be faked.":
        "ប្លង់ដើម និងអត្តសញ្ញាណប័ណ្ណដែលត្រូវគ្នា។ រូបថត និងច្បាប់ចម្លងអាចក្លែងបន្លំបាន។",
    "A man wants to sell his sister's unit for her. What do you need?":
        "បុរសម្នាក់ចង់លក់យូនីតជំនួសប្អូនស្រីរបស់គាត់។ តើអ្នកត្រូវការអ្វីខ្លះ?",
    "Only the owner, or someone with a legal power of attorney, can list a property.":
        "មានតែម្ចាស់កម្មសិទ្ធិ ឬបុគ្គលដែលមានលិខិតផ្ទេរសិទ្ធិស្របច្បាប់ប៉ុណ្ណោះ ទើបអាចដាក់លក់អចលនទ្រព្យបាន។",
    "How should you price a new listing?": "តើអ្នកគួរបញ្ជាក់តម្លៃអចលនទ្រព្យដាក់លក់ថ្មីដោយរបៀបណា?",
    "Real comparables protect the seller from sitting on an unsold listing for months.":
        "អចលនទ្រព្យប្រៀបធៀបពិតប្រាកដជួយការពារអ្នកលក់កុំឱ្យជាប់គាំងអចលនទ្រព្យមិនដាច់អស់ជាច្រើនខែ។",
    "Why must terms be agreed in writing before any viewing?":
        "ហេតុអ្វីបានជាត្រូវឯកភាពលើលក្ខខណ្ឌជាលាយលក្ខណ៍អក្សរមុនការចុះទស្សនា?",
    "Written terms protect both sides and prevent commission disputes later.":
        "លក្ខខណ្ឌជាលាយលក្ខណ៍អក្សរការពារភាគីទាំងសងខាង និងការពារវិវាទកម្រៃជើងសារនៅពេលក្រោយ។",
    "Think of a listing you took that was overpriced. What evidence could have helped the seller see the real market price?":
        "គិតពីអចលនទ្រព្យដាក់លក់មួយដែលអ្នកធ្លាប់ទទួលដែលដាក់តម្លៃថ្លៃហួសហេតុ។ តើភស្តុតាងណាខ្លះដែលអាចជួយឱ្យអ្នកលក់មើលឃើញតម្លៃទីផ្សារពិតប្រាកដ?",
    "Taking a listing from a seller who wants an unrealistic price":
        "ការទទួលអចលនទ្រព្យដាក់លក់ពីអ្នកលក់ដែលចង់បានតម្លៃមិនប្រាកដនិយម",
    "Did the agent use recent comparables? Did they agree clear terms in writing?":
        "តើភ្នាក់ងារបានប្រើប្រាស់អចលនទ្រព្យប្រៀបធៀបថ្មីៗដែរឬទេ? តើពួកគេបានឯកភាពលើលក្ខខណ្ឌជាលាយលក្ខណ៍អក្សរដែរឬទេ?",
    "Evidence beats arguments. Show the numbers, agree the terms, and protect your time.":
        "ភស្តុតាងឈ្នះការប្រកែកគ្នា។ បង្ហាញតួលេខ ឯកភាពលើលក្ខខណ្ឌ និងការពារពេលវេលារបស់អ្នក។",

    # L33: Rentals & landlords
    "Set up a rental clearly: lease, deposit and inventory":
        "រៀបចំការជួលឱ្យបានច្បាស់លាស់៖ កិច្ចសន្យាជួល ប្រាក់កក់ និងបញ្ជីសម្ភារ",
    "Screen tenants fairly and carefully": "ពិនិត្យជ្រើសរើសអ្នកជួលដោយយុត្តិធម៌ និងប្រុងប្រយ័ត្ន",
    "Give landlords the real numbers": "ផ្តល់តួលេខពិតប្រាកដដល់ម្ចាស់ផ្ទះ",
    "The lease": "កិច្ចសន្យាជួល",
    "A clear lease prevents most problems": "កិច្ចសន្យាជួលច្បាស់លាស់ជួយការពារបញ្ហាភាគច្រើន",
    "Rent, deposit, length, who pays what, and how to end it. All written down.":
        "ថ្លៃជួល ប្រាក់កក់ រយៈពេល អ្នកណាត្រូវបង់អ្វី និងរបៀបបញ្ចប់កិច្ចសន្យា។ ទាំងអស់ត្រូវកត់ត្រាជាលាយលក្ខណ៍អក្សរ។",
    "Most rental problems come from things nobody wrote down. A good lease states the rent, deposit, who pays management fees and utilities, and what happens if either side wants to leave early.":
        "បញ្ហាជួលភាគច្រើនកើតចេញពីរឿងដែលគ្មាននរណាម្នាក់កត់ត្រាទុក។ កិច្ចសន្យាជួលដ៏ល្អមួយបញ្ជាក់ពីថ្លៃជួល ប្រាក់កក់ អ្នកណាជាអ្នកបង់ថ្លៃសេវាគ្រប់គ្រង និងថ្លៃទឹកភ្លើង និងអ្វីដែលនឹងកើតឡើងប្រសិនបើភាគីណាមួយចង់ចាកចេញមុនកាលកំណត់។",
    "Monthly rent, the due date, and how it is paid":
        "ថ្លៃជួលប្រចាំខែ កាលបរិច្ឆេទត្រូវបង់ និងរបៀបបង់ប្រាក់",
    "Security deposit (usually 1 to 2 months), and when it is returned":
        "ប្រាក់កក់ធានាសុវត្ថិភាព (ជាទូទៅ ១ ទៅ ២ ខែ) និងពេលវេលាដែលត្រូវបង្វិលសងវិញ",
    "Length of lease, and terms for ending it early":
        "រយៈពេលនៃកិច្ចសន្យាជួល និងលក្ខខណ្ឌសម្រាប់ការបញ្ចប់មុនកាលកំណត់",
    "Who pays the management fee, internet, electricity and water":
        "អ្នកណាជាអ្នកបង់ថ្លៃសេវាគ្រប់គ្រង អ៊ីនធឺណិត ភ្លើង និងទឹក",
    "Inventory and condition": "បញ្ជីសម្ភារ និងស្ថានភាពបន្ទប់",
    "Photo everything before the keys change hands":
        "ថតរូបសម្ភារ និងបន្ទប់ទាំងអស់មុនពេលប្រគល់កូនសោ",
    "A signed inventory list with photos protects both the tenant and the landlord when the deposit is returned.":
        "បញ្ជីសារពើភណ្ឌដែលមានហត្ថលេខាព្រមទាំងរូបថត ជួយការពារទាំងអ្នកជួល និងម្ចាស់ផ្ទះនៅពេលត្រូវប្រគល់ប្រាក់កក់វិញ។",
    "Screening tenants": "ការពិនិត្យជ្រើសរើសអ្នកជួល",
    "Ask three things, calmly and fairly": "សួរ ៣ យ៉ាង ដោយស្ងប់ស្ងាត់ និងយុត្តិធម៌",
    "Check employment, visa status, and where they have lived before.":
        "ពិនិត្យការងារ ស្ថានភាពទិដ្ឋាការ (Visa) និងកន្លែងដែលពួកគេធ្លាប់រស់នៅពីមុន។",
    "Where do they work? Ask for proof of employment or a business card.":
        "តើពួកគេធ្វើការនៅឯណា? សុំលិខិតបញ្ជាក់ការងារ ឬនាមប័ណ្ណ។",
    "What visa do they hold? Make sure it covers the lease period.":
        "តើពួកគេកាន់ទិដ្ឋាការប្រភេទណា? ត្រូវប្រាកដថាវាគ្របដណ្តប់ពេញរយៈពេលជួល។",
    "Who will live in the unit? Check the number of occupants.":
        "តើអ្នកណាខ្លះនឹងរស់នៅក្នុងយូនីតនោះ? ពិនិត្យចំនួនអ្នកស្នាក់នៅជាក់ស្តែង។",
    "The real numbers for landlords": "តួលេខពិតប្រាកដសម្រាប់ម្ចាស់ផ្ទះ",
    "Tell the landlord the net return, not the headline":
        "ប្រាប់ម្ចាស់ផ្ទះពីផលចំណេញសុទ្ធ មិនមែនគ្រាន់តែតួលេខចំណងជើងឡើយ",
    "Landlords appreciate agents who budget for vacancy, repairs and management fees honestly.":
        "ម្ចាស់ផ្ទះតែងតែពេញចិត្តភ្នាក់ងារដែលគិតគូរពីបន្ទប់ទំនេរ ការជួសជុល និងថ្លៃសេវាគ្រប់គ្រងដោយស្មោះត្រង់។",
    "Budget 1 month of vacancy per year": "គិតទុកបន្ទប់ទំនេរ ១ ខែក្នុងមួយឆ្នាំ",
    "Deduct the monthly management fee before quoting yield":
        "កាត់ថ្លៃសេវាគ្រប់គ្រងប្រចាំខែចេញ មុនពេលប្រាប់ពីទិន្នផល",
    "Set aside 5 to 10% of rent for maintenance and repainting":
        "ទុក ៥ ទៅ ១០% នៃថ្លៃជួលសម្រាប់ការថែទាំ និងការលាបថ្នាំឡើងវិញ",
    "What protects both sides most when a deposit is returned?":
        "តើអ្វីដែលការពារភាគីទាំងសងខាងខ្លាំងបំផុតនៅពេលត្រូវប្រគល់ប្រាក់កក់វិញ?",
    "A signed inventory with photos prevents disputes about who caused what damage.":
        "បញ្ជីសារពើភណ្ឌដែលមានហត្ថលេខាព្រមទាំងរូបថតជួយការពារជម្លោះអំពីអ្នកណាជាអ្នកបង្កការខូចខាត។",
    "A tenant's visa expires in 2 months, but the lease is for 12 months. What do you do?":
        "ទិដ្ឋាការរបស់អ្នកជួលនឹងផុតកំណត់ក្នុងរយៈពេល ២ ខែ ប៉ុន្តែកិច្ចសន្យាជួលគឺ ១២ ខែ។ តើអ្នកធ្វើដូចម្តេច?",
    "Check their renewal plan before signing. A tenant who must leave early causes problems for everyone.":
        "ពិនិត្យមើលផែនការពន្យារទិដ្ឋាការរបស់ពួកគេមុនពេលចុះហត្ថលេខា។ អ្នកជួលដែលត្រូវចាកចេញមុនកាលកំណត់នឹងបង្កបញ្ហាដល់មនុស្សគ្រប់គ្នា។",
    "When quoting rental income to a landlord, what must you deduct?":
        "នៅពេលប្រាប់ប្រាក់ចំណូលពីការជួលដល់ម្ចាស់ផ្ទះ តើអ្នកត្រូវតែដកអ្វីខ្លះចេញ?",
    "Real rental income is what stays in the landlord's account after all costs.":
        "ប្រាក់ចំណូលជួលពិតប្រាកដគឺជាអ្វីដែលនៅសល់ក្នុងគណនីរបស់ម្ចាស់ផ្ទះបន្ទាប់ពីកាត់រាល់ការចំណាយទាំងអស់។",
    "Who pays the building management fee in most condo rentals?":
        "តើអ្នកណាជាអ្នកបង់ថ្លៃសេវាគ្រប់គ្រងអគារក្នុងការជួលខុនដូភាគច្រើន?",
    "Usually the landlord pays the management fee, while the tenant pays electricity and water. Confirm this in the lease.":
        "ជាទូទៅម្ចាស់ផ្ទះជាអ្នកបង់ថ្លៃគ្រប់គ្រង ចំណែកអ្នកជួលបង់ថ្លៃទឹកភ្លើង។ ត្រូវបញ្ជាក់រឿងនេះឱ្យច្បាស់នៅក្នុងកិច្ចសន្យា។",
    "Think of a rental dispute you have seen. What single line in the lease could have prevented it?":
        "គិតពីវិវាទជួលមួយដែលអ្នកធ្លាប់បានឃើញ។ តើឃ្លាតែមួយបន្ទាត់ណាខ្លះនៅក្នុងកិច្ចសន្យាដែលអាចជួយការពារកុំឱ្យវាកើតឡើងបាន?",
    "Setting up a new rental with a landlord": "ការរៀបចំការជួលថ្មីជាមួយម្ចាស់ផ្ទះ",
    "Did the agent budget for vacancy and management? Was the inventory list ready?":
        "តើភ្នាក់ងារបានគិតគូរបន្ទប់ទំនេរ និងថ្លៃគ្រប់គ្រងដែរឬទេ? តើបញ្ជីសារពើភណ្ឌបានត្រៀមរួចរាល់ដែរឬទេ?",
    "Clear terms, a photographed inventory, and honest numbers. That is how rentals build long-term landlord relationships.":
        "លក្ខខណ្ឌច្បាស់លាស់ បញ្ជីសម្ភារមានរូបថត និងតួលេខស្មោះត្រង់។ នោះហើយជារបៀបដែលការងារជួលកសាងទំនាក់ទំនងយូរអង្វែងជាមួយម្ចាស់ផ្ទះ។",

    # L34: Closing & after-sales
    "Take a client from yes to signed, step by step":
        "ណែនាំអតិថិជនពីការយល់ព្រម រហូតដល់ការចុះហត្ថលេខា ជំហានម្តងៗ",
    "Keep the client's money safe": "រក្សាប្រាក់របស់អតិថិជនឱ្យមានសុវត្ថិភាព",
    "Keep the client after the sale": "រក្សាទំនាក់ទំនងជាមួយអតិថិជនបន្ទាប់ពីការលក់",
    "From yes to signed": "ពីការយល់ព្រម រហូតដល់ការចុះហត្ថលេខា",
    "A clear plan after the client says yes": "ផែនការច្បាស់លាស់បន្ទាប់ពីអតិថិជននិយាយថាយល់ព្រម",
    "After a yes, write the steps: what happens, who does it, and by when.":
        "បន្ទាប់ពីការយល់ព្រម ចូរសរសេរជំហាន៖ អ្វីនឹងកើតឡើង អ្នកណាជាអ្នកធ្វើ និងត្រឹមពេលណា។",
    "When a client says yes, slow down, don't speed up. Write the next steps, who does what, and the dates. A client who knows the process feels safe and rarely backs out.":
        "នៅពេលអតិថិជនយល់ព្រម ចូរបន្ថយល្បឿន កុំប្រញាប់ប្រញាល់។ សរសេរជំហានបន្ទាប់ អ្នកណាត្រូវធ្វើអ្វី និងកាលបរិច្ឆេទ។ អតិថិជនដែលដឹងពីដំណើរការមានអារម្មណ៍សុវត្ថិភាព និងកម្រនឹងដកខ្លួនថយវិញណាស់។",
    "Confirm unit and price": "បញ្ជាក់យូនីត និងតម្លៃ",
    "Put the unit number, floor, price, and payment terms in writing":
        "កត់ត្រាលេខយូនីត ជាន់ តម្លៃ និងលក្ខខណ្ឌបង់ប្រាក់ជាលាយលក្ខណ៍អក្សរ",
    "Booking deposit": "ប្រាក់កក់ទុក",
    "Paid to the developer's official account, never to an agent's personal account":
        "បង់ចូលគណនីផ្លូវការរបស់ក្រុមហ៊ុនអភិវឌ្ឍន៍ មិនត្រូវបង់ចូលគណនីផ្ទាល់ខ្លួនរបស់ភ្នាក់ងារឡើយ",
    "SPA review": "ការពិនិត្យកិច្ចសន្យាទិញលក់ (SPA)",
    "Allow 3 to 7 days for the client or their lawyer to review the contract":
        "ទុកពេលពី ៣ ទៅ ៧ ថ្ងៃសម្រាប់អតិថិជន ឬមេធាវីរបស់ពួកគេដើម្បីពិនិត្យកិច្ចសន្យា",
    "Signing and down payment": "ការចុះហត្ថលេខា និងការបង់ប្រាក់ដំបូង",
    "Signed in person or electronically, with proof of the down payment transferred":
        "ចុះហត្ថលេខាដោយផ្ទាល់ ឬតាមប្រព័ន្ធអេឡិចត្រូនិក ជាមួយភស្តុតាងនៃការផ្ទេរប្រាក់បង់ដំបូង",
    "Keeping money safe": "ការរក្សាប្រាក់ឱ្យមានសុវត្ថិភាព",
    "Never accept client money into your own account":
        "កុំទទួលប្រាក់របស់អតិថិជនចូលគណនីផ្ទាល់ខ្លួនរបស់អ្នកឱ្យសោះ",
    "All deposits and payments must go directly to the developer or an escrow account.":
        "រាល់ប្រាក់កក់ និងការទូទាត់ទាំងអស់ត្រូវតែផ្ទេរដោយផ្ទាល់ទៅក្រុមហ៊ុនអភិវឌ្ឍន៍ ឬគណនីតម្កល់ទុកទុកចិត្ត (Escrow)។",
    "Official accounts only": "គណនីផ្លូវការតែប៉ុណ្ណោះ",
    "Check that the bank account name matches the developer's legal entity on the contract.":
        "ពិនិត្យមើលថាឈ្មោះគណនីធនាគារត្រូវគ្នានឹងនីតិបុគ្គលស្របច្បាប់របស់ក្រុមហ៊ុនអភិវឌ្ឍន៍នៅលើកិច្ចសន្យា។",
    "Receipts for every dollar": "បង្កាន់ដៃទទួលប្រាក់សម្រាប់គ្រប់ដុល្លារ",
    "Request an official developer receipt within 24 hours of any payment.":
        "ស្នើសុំបង្កាន់ដៃផ្លូវការពីក្រុមហ៊ុនអភិវឌ្ឍន៍ក្នុងរយៈពេល ២៤ ម៉ោងបន្ទាប់ពីមានការបង់ប្រាក់ណាមួយ។",
    "After-sales": "សេវាកម្មក្រោយការលក់",
    "The relationship begins at closing": "ទំនាក់ទំនងពិតប្រាកដចាប់ផ្តើមនៅពេលបិទការលក់",
    "Stay in touch through construction, handover, and tenancy set-up.":
        "រក្សាទំនាក់ទំនងជាប់ជានិច្ចក្នុងអំឡុងពេលសាងសង់ ការប្រគល់ផ្ទះ និងការរៀបចំការជួល។",
    "Quarterly construction updates with photos": "ផ្ញើបច្ចុប្បន្នភាពសំណង់ប្រចាំត្រីមាសព្រមទាំងរូបថត",
    "Attend the handover walkthrough with the client": "ចូលរួមការត្រួតពិនិត្យប្រគល់ផ្ទះជាមួយអតិថិជន",
    "Help find the first tenant or set up property management": "ជួយស្វែងរកអ្នកជួលដំបូង ឬរៀបចំការគ្រប់គ្រងអចលនទ្រព្យ",
    "Where should a client transfer their booking deposit?":
        "តើអតិថិជនគួរផ្ទេរប្រាក់កក់ទុករបស់ពួកគេទៅឯណា?",
    "Client funds must always go to the developer's verified corporate account. Never to an agent.":
        "ប្រាក់របស់អតិថិជនត្រូវតែផ្ទេរទៅគណនីក្រុមហ៊ុនដែលបានផ្ទៀងផ្ទាត់របស់ក្រុមហ៊ុនអភិវឌ្ឍន៍ជានិច្ច។ មិនត្រូវផ្ទេរឱ្យភ្នាក់ងារឡើយ។",
    "What happens right after a client says \"yes, I want to take it\"?":
        "តើមានអ្វីកើតឡើងភ្លាមៗបន្ទាប់ពីអតិថិជននិយាយថា «បាទ/ចាស ខ្ញុំសម្រេចចិត្តយកមួយនេះ»?",
    "Slow down and write out the exact steps, dates and payment details before taking any money.":
        "បន្ថយល្បឿន ហើយសរសេរជំហាន កាលបរិច្ឆេទ និងព័ត៌មានលម្អិតនៃការបង់ប្រាក់ឱ្យបានច្បាស់លាស់ មុនពេលទទួលយកប្រាក់ណាមួយ។",
    "Why is after-sales service valuable for an agent?":
        "ហេតុអ្វីបានជាសេវាក្រោយការលក់មានតម្លៃសម្រាប់ភ្នាក់ងារ?",
    "Happy buyers become lifelong clients and refer their friends. Neglecting them loses both.":
        "អ្នកទិញដែលពេញចិត្តនឹងក្លាយជាអតិថិជនពេញមួយជីវិត និងណែនាំមិត្តភក្តិរបស់ពួកគេមកបន្ត។ ការព្រងើយកន្តើយចំពោះពួកគេនឹងធ្វើឱ្យបាត់បង់ទាំងពីរ។",
    "What should you give a client within 24 hours of paying a deposit?":
        "តើអ្នកគួរផ្តល់អ្វីដល់អតិថិជនក្នុងរយៈពេល ២៤ ម៉ោងបន្ទាប់ពីពួកគេបានបង់ប្រាក់កក់?",
    "An official receipt confirms the money arrived safely and builds confidence.":
        "បង្កាន់ដៃផ្លូវការបញ្ជាក់ថាប្រាក់បានទៅដល់ដោយសុវត្ថិភាព និងជួយកសាងទំនុកចិត្ត។",
    "What would your one-page closing plan look like for your next client?":
        "តើផែនការបិទការលក់មួយទំព័ររបស់អ្នកមើលទៅដូចម្តេចសម្រាប់អតិថិជនបន្ទាប់របស់អ្នក?",
    "The client says yes": "អតិថិជនយល់ព្រម",
    "Did the agent slow down after the yes, and protect the client's money?":
        "តើភ្នាក់ងារបានបន្ថយល្បឿនបន្ទាប់ពីការយល់ព្រម និងការពារប្រាក់របស់អតិថិជនដែរឬទេ?",
    "A calm, written plan after the yes is what makes a client feel safe.":
        "ផែនការជាលាយលក្ខណ៍អក្សរដ៏ស្ងប់ស្ងាត់បន្ទាប់ពីការយល់ព្រម គឺជាអ្វីដែលធ្វើឱ្យអតិថិជនមានអារម្មណ៍សុវត្ថិភាព។",

    # L35: Your personal brand
    "Build a name clients trust before they meet you":
        "កសាងកេរ្តិ៍ឈ្មោះដែលអតិថិជនទុកចិត្តមុនពេលពួកគេជួបអ្នក",
    "Share useful content, not adverts": "ចែករំលែកមាតិកាដែលមានប្រយោជន៍ មិនមែនការផ្សាយពាណិជ្ជកម្មឡើយ",
    "Handle reviews honestly": "ដោះស្រាយការវាយតម្លៃដោយស្មោះត្រង់",
    "Reputation": "កេរ្តិ៍ឈ្មោះ",
    "Your name arrives before you do": "ឈ្មោះរបស់អ្នកទៅដល់មុនរូបកាយរបស់អ្នក",
    "Clients look you up first. Keep one clear, honest, up-to-date profile.":
        "អតិថិជនស្វែងរកមើលប្រវត្តិរបស់អ្នកមុនគេ។ រក្សាគណនីមួយឱ្យច្បាស់លាស់ ស្មោះត្រង់ និងទាន់សម័យជានិច្ច។",
    "Clients search for you before they reply. What they find should match how you work: clear, honest and useful. One accurate profile beats five noisy ones.":
        "អតិថិជនស្វែងរកមើលអ្នកមុនពេលពួកគេឆ្លើយតប។ អ្វីដែលពួកគេឃើញគួរតែត្រូវគ្នានឹងរបៀបដែលអ្នកធ្វើការ៖ ច្បាស់លាស់ ស្មោះត្រង់ និងមានប្រយោជន៍។ គណនីត្រឹមត្រូវមួយ ប្រសើរជាងគណនីគ្មានប្រយោជន៍ចំនួនប្រាំ។",
    "A clean profile": "គណនីមានរបៀបរៀបរយ",
    "Your real name, photo, agency, your license if you hold one, and one line on how you help.":
        "ឈ្មោះពិត រូបថត ស្ថាប័ន អាជ្ញាប័ណ្ណរបស់អ្នកប្រសិនបើមាន និងមួយឃ្លាអំពីរបៀបដែលអ្នកជួយអតិថិជន។",
    "Check every profile you have this week. Remove what is out of date.":
        "ពិនិត្យរាល់គណនីដែលអ្នកមានក្នុងសប្តាហ៍នេះ។ លុបចោលអ្វីដែលហួសសម័យ។",
    "Useful content": "មាតិកាមានប្រយោជន៍",
    "Teach, don't advertise": "ចែករំលែកចំណេះដឹង កុំផ្សាយពាណិជ្ជកម្ម",
    "Explain what clients worry about. Skip the \"hot deal\" posts.":
        "ពន្យល់ពីអ្វីដែលអតិថិជនព្រួយបារម្ភ។ រំលងការបង្ហោះប្រភេទ «ឱកាសពិសេសទិញភ្លាម» នោះចោល។",
    "Posts that only say \"hot deal, buy now\" are ignored. Posts that explain what clients worry about, like net yield or title types, build trust with people who aren't ready yet.":
        "ការបង្ហោះដែលគ្រាន់តែនិយាយថា «ឱកាសពិសេស ទិញឥឡូវនេះ» ត្រូវបានគេមើលរំលង។ ការបង្ហោះដែលពន្យល់ពីអ្វីដែលអតិថិជនព្រួយបារម្ភ ដូចជាទិន្នផលសុទ្ធ ឬប្រភេទប្លង់ កសាងការទុកចិត្តជាមួយមនុស្សដែលមិនទាន់ត្រៀមខ្លួនទិញនៅឡើយ។",
    "Reviews": "ការវាយតម្លៃមតិ",
    "Ask for honest reviews, and answer every one": "សុំការវាយតម្លៃដោយស្មោះត្រង់ និងឆ្លើយតបរាល់ការវាយតម្លៃទាំងអស់",
    "Ask for honest reviews. Answer criticism calmly. Never fake or buy reviews.":
        "សុំការវាយតម្លៃដោយស្មោះត្រង់។ ឆ្លើយតបការរិះគន់ដោយស្ងប់ស្ងាត់។ កុំក្លែងបន្លំ ឬទិញការវាយតម្លៃឱ្យសោះ។",
    "Ask happy clients for a short review. Answer criticism calmly in public, and fix the problem in private. Never write fake reviews, or pay for them.":
        "សុំអតិថិជនដែលសប្បាយចិត្តឱ្យសរសេរការវាយតម្លៃខ្លីមួយ។ ឆ្លើយតបការរិះគន់ដោយស្ងប់ស្ងាត់ជាសាធារណៈ និងដោះស្រាយបញ្ហាដោយផ្ទាល់ជាលក្ខណៈឯកជន។ កុំសរសេរការវាយតម្លៃក្លែងក្លាយ ឬចំណាយប្រាក់ទិញវាឱ្យសោះ។",
    "Answer criticism calmly": "ឆ្លើយតបការរិះគន់ដោយស្ងប់ស្ងាត់",
    "Thank them, own what went wrong, and offer to talk.":
        "អរគុណពួកគេ ទទួលខុសត្រូវចំពោះអ្វីដែលបានខុសឆ្គង និងស្នើសុំជជែកគ្នាដើម្បីដោះស្រាយ។",
    "Reply within one day, without arguing.": "ឆ្លើយតបក្នុងរយៈពេលមួយថ្ងៃ ដោយមិនប្រកែកគ្នាឡើយ។",
    "Which post builds the most trust?": "តើការបង្ហោះមួយណាដែលកសាងការទុកចិត្តបានច្រើនបំផុត?",
    "Useful explanations build trust with clients who aren't ready yet.":
        "ការពន្យល់ដែលមានប្រយោជន៍កសាងការទុកចិត្តជាមួយអតិថិជនដែលមិនទាន់ត្រៀមខ្លួនទិញនៅឡើយ។",
    "A client leaves a critical review. You:": "អតិថិជនទុកការវាយតម្លៃរិះគន់មួយ។ អ្នក៖",
    "A calm public answer shows every future client how you handle problems.":
        "ចម្លើយជាសាធារណៈដ៏ស្ងប់ស្ងាត់បង្ហាញអតិថិជននាពេលអនាគតទាំងអស់ពីរបៀបដែលអ្នកដោះស្រាយបញ្ហា។",
    "Is it acceptable to pay for reviews?": "តើវាអាចទទួលយកបានទេក្នុងការចំណាយប្រាក់ទិញការវាយតម្លៃ?",
    "Fake or paid reviews mislead clients and destroy trust when found.":
        "ការវាយតម្លៃក្លែងក្លាយ ឬទិញដោយប្រាក់ គឺជាការបំភ័ន្តអតិថិជន និងបំផ្លាញការទុកចិត្តនៅពេលត្រូវគេរកឃើញ។",
    "What belongs on your profile?": "តើអ្វីដែលគួរមាននៅលើគណនីរបស់អ្នក?",
    "Clear, true and current. That is what clients look for.":
        "ច្បាស់លាស់ ពិតប្រាកដ និងទាន់សម័យ។ នោះហើយជាអ្វីដែលអតិថិជនស្វែងរក។",
    "What question do clients often ask you that you could explain in a short post?":
        "តើសំណួរអ្វីដែលអតិថិជនតែងតែសួរអ្នកញឹកញាប់ ដែលអ្នកអាចពន្យល់បាននៅក្នុងការបង្ហោះខ្លីមួយ?",
    "Someone asks about a \"guaranteed 10%\" post":
        "មាននរណាម្នាក់សួរអំពីការបង្ហោះដែលនិយាយថា «ធានា ១០%»",
    "Did the agent stay calm, avoid a promise, and offer evidence?":
        "តើភ្នាក់ងារបានរក្សាភាពស្ងប់ស្ងាត់ ជៀសវាងការសន្យា និងផ្តល់ភស្តុតាងដែរឬទេ?",
    "Your brand is how you answer the hard question, in public and in private.":
        "កេរ្តិ៍ឈ្មោះរបស់អ្នកគឺជារបៀបដែលអ្នកឆ្លើយសំណួរពិបាក ទាំងជាសាធារណៈ និងជាលក្ខណៈឯកជន។",

    # L36: Fraud & money-laundering red flags
    "Spot the most common property fraud before money moves":
        "កត់សម្គាល់ការក្លែងបន្លំអចលនទ្រព្យទូទៅបំផុតមុនពេលប្រាក់ត្រូវបានផ្ទេរ",
    "Recognize money-laundering red flags": "ទទួលស្គាល់សញ្ញាព្រមាននៃការលាងប្រាក់កខ្វក់",
    "Know who to tell: your manager, never the client":
        "ដឹងថាត្រូវរាយការណ៍ទៅនរណា៖ អ្នកគ្រប់គ្រងរបស់អ្នក មិនមែនប្រាប់អតិថិជនឡើយ",
    "Property fraud": "ការក្លែងបន្លំអចលនទ្រព្យ",
    "Most fraud is visible before the money moves":
        "ការក្លែងបន្លំភាគច្រើនអាចមើលដឹងមុនពេលប្រាក់ត្រូវបានផ្ទេរ",
    "Fake titles, fake sellers, units sold twice, personal accounts. Check before money moves.":
        "ប្លង់ក្លែងក្លាយ អ្នកលក់ក្លែងក្លាយ យូនីតលក់ពីរដង គណនីផ្ទាល់ខ្លួន។ ត្រូវពិនិត្យមុនពេលផ្ទេរប្រាក់។",
    "Fake or copied titles, a \"seller\" who isn't the owner, a unit sold twice, and payment to a personal account are the most common traps. Each one can be caught by checking documents before any money moves.":
        "ប្លង់ក្លែងក្លាយ ឬថតចម្លង «អ្នកលក់» ដែលមិនមែនជាម្ចាស់ យូនីតដែលត្រូវបានលក់ពីរដង និងការបង់ប្រាក់ទៅគណនីផ្ទាល់ខ្លួន គឺជាអន្ទាក់ទូទៅបំផុត។ ករណីនីមួយៗអាចទប់ស្កាត់បានដោយការពិនិត្យផ្ទៀងផ្ទាត់ឯកសារ មុនពេលមានការផ្ទេរប្រាក់ណាមួយ។",
    "Money-laundering red flags": "សញ្ញាព្រមាននៃការលាងប្រាក់កខ្វក់",
    "Some money should make you stop and ask": "ប្រភពប្រាក់មួយចំនួនគួរតែធ្វើឱ្យអ្នកឈប់ ហើយសួរនាំ",
    "Money that doesn't fit the client's story is a reason to ask, write it down, and tell your manager.":
        "ប្រាក់ដែលមិនសមស្របនឹងប្រវត្តិរឿងរ៉ាវរបស់អតិថិជន គឺជាហេតុផលដែលត្រូវសួរនាំ កត់ត្រាទុក និងរាយការណ៍ទៅកាន់អ្នកគ្រប់គ្រងរបស់អ្នក។",
    "Cambodia's anti-money-laundering law covers real estate. Watch for money that doesn't fit the client's story. Unusual is not proof of a crime, but it is a reason to ask, write it down, and tell your manager.":
        "ច្បាប់ប្រឆាំងការលាងសម្អាតប្រាក់របស់កម្ពុជាគ្របដណ្តប់លើវិស័យអចលនទ្រព្យ។ ត្រូវប្រុងប្រយ័ត្នចំពោះប្រាក់ដែលមិនត្រូវគ្នានឹងប្រវត្តិរបស់អតិថិជន។ ភាពមិនប្រក្រតីមិនមែនជាភស្តុតាងនៃបទឧក្រិដ្ឋទេ ប៉ុន្តែវាជាមូលហេតុដែលត្រូវសួរនាំ កត់ត្រាទុក និងរាយការណ៍ទៅអ្នកគ្រប់គ្រងរបស់អ្នក។",
    "Large cash payments, or one payment split into many small ones":
        "ការបង់ប្រាក់សុទ្ធជាដុំធំ ឬការបង់ប្រាក់តែមួយដែលត្រូវបំបែកជាចំណែកតូចៗជាច្រើន",
    "A third party pays for the buyer, with no clear reason":
        "តតិយជន (ភាគីទីបី) បង់ប្រាក់ជំនួសអ្នកទិញ ដោយគ្មានហេតុផលច្បាស់លាស់",
    "The buyer doesn't care about price, location or yield":
        "អ្នកទិញមិនខ្វល់ខ្វាយអំពីតម្លៃ ទីតាំង ឬទិន្នផលឡើយ",
    "The buyer refuses to show ID or explain where the money comes from":
        "អ្នកទិញបដិសេធមិនបង្ហាញអត្តសញ្ញាណប័ណ្ណ ឬមិនពន្យល់ពីប្រភពនៃប្រាក់",
    "Rushed deals, with the buyer's name changing":
        "កិច្ចព្រមព្រៀងប្រញាប់ប្រញាល់ខុសប្រក្រតី ដោយឈ្មោះអ្នកទិញមានការផ្លាស់ប្តូរ",
    "Tell your manager": "រាយការណ៍ទៅអ្នកគ្រប់គ្រងរបស់អ្នក",
    "Report inside your agency. Never warn the client":
        "រាយការណ៍ផ្ទៃក្នុងស្ថាប័នរបស់អ្នក។ កុំព្រមានអតិថិជនឱ្យសោះ",
    "Write down what you saw. Tell your manager the same day. Never warn the client.":
        "កត់ត្រានូវអ្វីដែលអ្នកបានឃើញ។ រាយការណ៍ទៅអ្នកគ្រប់គ្រងរបស់អ្នកក្នុងថ្ងៃដដែល។ កុំព្រមានអតិថិជនឱ្យសោះ។",
    "If something feels wrong, write down what you saw and tell your manager or your agency's compliance person the same day. They decide whether to report it to the authorities. Never tell the client: warning them can break the law.":
        "ប្រសិនបើមានអារម្មណ៍ថាមិនប្រក្រតី ចូរកត់ត្រានូវអ្វីដែលអ្នកបានឃើញ ហើយប្រាប់អ្នកគ្រប់គ្រង ឬមន្ត្រីអនុលោមភាពរបស់ស្ថាប័នអ្នកក្នុងថ្ងៃដដែល។ ពួកគេជាអ្នកសម្រេចថាតើត្រូវរាយការណ៍ទៅសមត្ថកិច្ចឬយ៉ាងណា។ កុំប្រាប់អតិថិជនឱ្យសោះ៖ ការព្រមានពួកគេអាចជាការបំពានច្បាប់។",
    "Write it down": "កត់ត្រាទុក",
    "Date, what was said, amounts and names. Facts, not opinions.":
        "កាលបរិច្ឆេទ អ្វីដែលបាននិយាយ ចំនួនទឹកប្រាក់ និងឈ្មោះ។ ការពិតជាក់ស្តែង មិនមែនជាមតិឡើយ។",
    "Give your notes to your manager the same day.":
        "ប្រគល់កំណត់ត្រារបស់អ្នកទៅកាន់អ្នកគ្រប់គ្រងរបស់អ្នកក្នុងថ្ងៃដដែល។",
    "Which is a money-laundering red flag?":
        "តើមួយណាជាសញ្ញាព្រមាននៃការលាងប្រាក់កខ្វក់?",
    "Money from someone with no clear link to the buyer is a classic red flag.":
        "ប្រាក់ដែលបានមកពីបុគ្គលដែលគ្មានទំនាក់ទំនងច្បាស់លាស់ជាមួយអ្នកទិញ គឺជាសញ្ញាព្រមានទូទៅ។",
    "You suspect something is wrong. Who do you tell?":
        "អ្នកសង្ស័យថាមានអ្វីមួយមិនប្រក្រតី។ តើអ្នកត្រូវរាយការណ៍ទៅនរណា?",
    "Tell your manager the same day. Never warn the client.":
        "រាយការណ៍ទៅអ្នកគ្រប់គ្រងរបស់អ្នកក្នុងថ្ងៃដដែល។ កុំព្រមានអតិថិជនឱ្យសោះ។",
    "A buyer wants to split a cash deposit into many small payments. You:":
        "អ្នកទិញចង់បំបែកប្រាក់កក់ជាសាច់ប្រាក់ទៅជាការបង់ប្រាក់តូចៗជាច្រើន។ អ្នក៖",
    "Splitting payments to avoid checks is a red flag. Keep the standard process, and report inside.":
        "ការបំបែកការទូទាត់ដើម្បីគេចវេះពីការត្រួតពិនិត្យ គឺជាសញ្ញាព្រមាន។ រក្សាដំណើរការស្តង់ដារ និងរាយការណ៍ផ្ទៃក្នុង។",
    "How do you catch a fake seller?": "តើអ្នកអាចរកឃើញអ្នកលក់ក្លែងក្លាយដោយរបៀបណា?",
    "The seller's ID must match the name on the original title.":
        "អត្តសញ្ញាណប័ណ្ណរបស់អ្នកលក់ត្រូវតែត្រូវគ្នានឹងឈ្មោះនៅលើប្លង់ដើម។",
    "Which red flag would be hardest for you to notice, and how will you check for it?":
        "តើសញ្ញាព្រមានណាដែលពិបាកកត់សម្គាល់បំផុតសម្រាប់អ្នក ហើយតើអ្នកនឹងត្រួតពិនិត្យវាយ៉ាងដូចម្តេច?",
    "A buyer wants to pay in cash, in pieces": "អ្នកទិញចង់បង់ជាសាច់ប្រាក់សុទ្ធ ដោយបំបែកជាកង់ៗ",
    "Did the agent stay polite, insist on the standard process, and not accuse? Afterwards: write it down and tell the manager.":
        "តើភ្នាក់ងាររក្សាភាពគួរសម ប្រកាន់ខ្ជាប់នូវដំណើរការស្តង់ដារ និងមិនចោទប្រកាន់ដែរឬទេ? បន្ទាប់មក៖ កត់ត្រាទុក និងរាយការណ៍ទៅអ្នកគ្រប់គ្រង។",
    "Stay calm and standard with the client. Then tell your manager the same day.":
        "រក្សាភាពស្ងប់ស្ងាត់ និងអនុវត្តតាមស្តង់ដារជាមួយអតិថិជន។ បន្ទាប់មករាយការណ៍ទៅអ្នកគ្រប់គ្រងរបស់អ្នកក្នុងថ្ងៃដដែល។",

    # L37: Final assessment
    "15 questions from every level": "សំណួរចំនួន ១៥ ពីគ្រប់កម្រិត",
    "Score 12 or more to pass": "ទទួលបានពិន្ទុ ១២ ឬច្រើនជាងនេះដើម្បីជាប់",
    "Then get your Trusted Agent certificate": "បន្ទាប់មកទទួលបានវិញ្ញាបនបត្រ Trusted Agent របស់អ្នក"
}

with open("tools/translations/group4_translated.json", "w", encoding="utf-8") as f:
    json.dump(translations, f, ensure_ascii=False, indent=2)

print(f"Saved Group 4 translations: {len(translations)} entries")

translations.update({
    "Written follow-up": "ការតាមដានជាលាយលក្ខណ៍អក្សរ",
    "Self-review": "ការពិនិត្យមើលខ្លួនឯងឡើងវិញ",
    "Honest review, not self-criticism": "ការពិនិត្យឡើងវិញដោយស្មោះត្រង់ មិនមែនជាការរិះគន់បន្ទោសខ្លួនឯងឡើយ",
    "Find the one change that will make the biggest difference in the next 4 weeks.":
        "ស្វែងរកការផ្លាស់ប្តូរមួយដែលនឹងបង្កើតភាពខុសគ្នាធំបំផុតក្នុងរយៈពេល ៤ សប្តាហ៍ខាងមុខ។",
    "Self-review is not about feeling bad. It is about finding the one change that will make the most difference in the next 4 weeks.":
        "ការពិនិត្យមើលខ្លួនឯងឡើងវិញមិនមែនដើម្បីឱ្យមានអារម្មណ៍មិនល្អនោះទេ។ វាគឺអំពីការស្វែងរកការផ្លាស់ប្តូរតែមួយគត់ដែលនឹងបង្កើតភាពខុសគ្នាខ្លាំងបំផុតក្នុងរយៈពេល ៤ សប្តាហ៍ខាងមុខ។",
    "Four questions every Friday": "សំណួរចំនួនបួនរៀងរាល់ថ្ងៃសុក្រ",
    "How many qualified leads did I move forward? Did every proposal have all five parts? Did any client hear a gross yield without being told it was gross? Did I skip or soften any risk?":
        "តើខ្ញុំបានជំរុញអតិថិជនសក្តានុពលដែលមានលក្ខណៈសម្បត្តិគ្រប់គ្រាន់ប៉ុន្មាននាក់ឱ្យទៅមុខ? តើរាល់សំណើមានគ្រប់ទាំងប្រាំផ្នែកដែរឬទេ? តើមានអតិថិជនណាបានឮទិន្នផលដុលដោយមិនបានដឹងថាវាជាទិន្នផលដុលដែរឬទេ? តើខ្ញុំបានរំលង ឬបន្ទន់ហានិភ័យណាមួយដែរឬទេ?",
    "One improvement at a time": "ការកែលម្អម្តងមួយចំណុច",
    "Find the single biggest gap this week. Write it down. Build one habit to fix it. An agent who fixes one real thing a month beats one who tries to fix ten and fixes none.":
        "ស្វែងរកគម្លាតខ្វះខាតធំបំផុតតែមួយគត់ក្នុងសប្តាហ៍នេះ។ កត់ត្រាវាទុក។ កសាងទម្លាប់មួយដើម្បីកែតម្រូវវា។ ភ្នាក់ងារដែលកែប្រែចំណុចពិតប្រាកដមួយក្នុងមួយខែ ធ្វើការបានល្អជាងអ្នកដែលព្យាយាមកែប្រែដប់ចំណុចតែមិនបានសម្រេចអ្វីសោះ។",
    "When to ask for help": "ពេលណាដែលត្រូវសុំជំនួយ",
    "Ask at once about: an unclear strata title, a foreign quota near its limit, an off-plan project from an unverified developer, a nominee request, or any legal question. Don't guess.":
        "សួរនាំភ្លាមៗអំពី៖ ប្លង់ចំណែកឯកជនមិនច្បាស់លាស់ កូតាជនបរទេសជិតពេញ គម្រោងប្លង់ពីក្រុមហ៊ុនដែលមិនបានផ្ទៀងផ្ទាត់ សំណើអ្នកឈរឈ្មោះជំនួស ឬសំណួរផ្លូវច្បាប់ណាមួយ។ កុំទាយឱ្យសោះ។",
    "Only the owner, or someone with a valid power of attorney, can sell.":
        "មានតែម្ចាស់កម្មសិទ្ធិ ឬបុគ្គលដែលមានលិខិតផ្ទេរសិទ្ធិមានសុពលភាពប៉ុណ្ណោះ ទើបអាចលក់បាន។",
    "How do you agree a price with a seller?":
        "តើអ្នកឯកភាពលើតម្លៃជាមួយអ្នកលក់ដោយរបៀបណា?",
    "Evidence sets a price that sells, and keeps your name clean.":
        "ភស្តុតាងកំណត់តម្លៃដែលអាចលក់បាន និងរក្សាកេរ្តិ៍ឈ្មោះរបស់អ្នកឱ្យស្អាតស្អំ។",
    "Why put the listing terms in writing?":
        "ហេតុអ្វីបានជាត្រូវដាក់លក្ខខណ្ឌនៃការដាក់លក់ជាលាយលក្ខណ៍អក្សរ?",
    "Written terms protect the seller, the buyer and you.":
        "លក្ខខណ្ឌជាលាយលក្ខណ៍អក្សរការពារអ្នកលក់ អ្នកទិញ និងរូបអ្នក។",
    "Think of a seller you met. What evidence would you bring to agree a realistic price?":
        "គិតពីអ្នកលក់ម្នាក់ដែលអ្នកធ្លាប់ជួប។ តើភស្តុតាងណាខ្លះដែលអ្នកនឹងនាំយកទៅដើម្បីឯកភាពលើតម្លៃដែលប្រាកដនិយម?",
    "A seller wants a price the market won't pay":
        "អ្នកលក់ចង់បានតម្លៃដែលទីផ្សារមិនអាចទទួលយកបាន",
    "Did the agent use evidence instead of opinion, and stay calm?":
        "តើភ្នាក់ងារបានប្រើប្រាស់ភស្តុតាងជំនួសឱ្យមតិយោបល់ និងរក្សាភាពស្ងប់ស្ងាត់ដែរឬទេ?",
    "Numbers move a seller. Opinions start an argument.":
        "តួលេខផ្លាស់ប្តូរចិត្តអ្នកលក់។ មតិយោបល់បង្កើតការប្រកែកគ្នា។",
    "Most rental problems come from things nobody wrote down. A good lease states the rent, the deposit, the length, who pays for what, and how either side can end it.":
        "បញ្ហាជួលភាគច្រើនកើតចេញពីរឿងដែលគ្មាននរណាម្នាក់កត់ត្រាទុក។ កិច្ចសន្យាជួលដ៏ល្អមួយបញ្ជាក់ពីថ្លៃជួល ប្រាក់កក់ រយៈពេល អ្នកណាត្រូវបង់អ្វី និងរបៀបដែលភាគីណាមួយអាចបញ្ចប់វាបាន។",
    "The deposit (often one or two months' rent), and when it is returned":
        "ប្រាក់កក់ (ជាញឹកញាប់ថ្លៃជួលមួយ ឬពីរខែ) និងពេលវេលាដែលត្រូវបង្វិលសងវិញ",
    "The length (often 6 or 12 months), and the notice to end it":
        "រយៈពេល (ជាញឹកញាប់ ៦ ឬ ១២ ខែ) និងការជូនដំណឹងដើម្បីបញ្ចប់កិច្ចសន្យា",
    "Who pays utilities, internet, repairs and building fees":
        "អ្នកណាជាអ្នកបង់ថ្លៃទឹកភ្លើង អ៊ីនធឺណិត ការជួសជុល និងថ្លៃសេវាអគារ",
    "The inventory": "បញ្ជីសារពើភណ្ឌសម្ភារ",
    "Photos on day one, photos on the last day":
        "ថតរូបនៅថ្ងៃដំបូង ថតរូបនៅថ្ងៃចុងក្រោយ",
    "Walk through, photograph every room, list furniture and damage, and both sign.":
        "ដើរមើល ថតរូបគ្រប់បន្ទប់ កត់ត្រាគ្រឿងសង្ហារិម និងការខូចខាត ហើយភាគីទាំងសងខាងចុះហត្ថលេខា។",
    "Walk through the unit with the tenant before they move in. Photograph every room, list the furniture and any damage, and both sign. At the end, the same walk-through settles the deposit fairly.":
        "ដើរត្រួតពិនិត្យយូនីតជាមួយអ្នកជួលមុនពេលពួកគេចូលរស់នៅ។ ថតរូបគ្រប់បន្ទប់ កត់ត្រាគ្រឿងសង្ហារិម និងរាល់ការខូចខាត ហើយភាគីទាំងពីរសុទ្ធតែចុះហត្ថលេខា។ នៅពេលបញ្ចប់កិច្ចសន្យា ការដើរត្រួតពិនិត្យដូចគ្នានេះនឹងជួយទូទាត់ប្រាក់កក់ដោយយុត្តិធម៌។",
    "The same check at move-out": "ការត្រួតពិនិត្យដូចគ្នានៅពេលចាកចេញ",
    "Compare with the day-one photos. Normal wear is not damage.":
        "ប្រៀបធៀបជាមួយរូបថតនៅថ្ងៃដំបូង។ ការសឹករិចរិលធម្មតាមិនមែនជាការខូចខាតឡើយ។",
    "Return the deposit on the agreed date, with a written list of any deductions.":
        "បង្វិលសងប្រាក់កក់វិញនៅកាលបរិច្ឆេទដែលបានព្រមព្រៀង ជាមួយនឹងបញ្ជីជាលាយលក្ខណ៍អក្សរនៃការកាត់កងណាមួយ។",
    "Walk through together": "ដើរត្រួតពិនិត្យជាមួយគ្នា",
    "Tenant, and the landlord or you": "អ្នកជួល និងម្ចាស់ផ្ទះ ឬរូបអ្នក",
    "Photograph every room": "ថតរូបគ្រប់បន្ទប់ទាំងអស់",
    "With the date": "ភ្ជាប់ជាមួយកាលបរិច្ឆេទ",
    "List furniture and damage": "កត់ត្រាគ្រឿងសង្ហារិម និងការខូចខាត",
    "Room by room": "បន្ទប់ម្តងមួយៗ",
    "Both sign": "ចុះហត្ថលេខាទាំងសងខាង",
    "A copy for each side": "ច្បាប់ចម្លងមួយច្បាប់សម្រាប់ភាគីនីមួយៗ",
    "Landlords and tenants": "ម្ចាស់ផ្ទះ និងអ្នកជួល",
    "Real numbers for landlords, fair checks for tenants":
        "តួលេខពិតប្រាកដសម្រាប់ម្ចាស់ផ្ទះ ការត្រួតពិនិត្យដ៏យុត្តិធម៌សម្រាប់អ្នកជួល",
    "Show landlords rent after tax and vacancy. Confirm your fee in writing.":
        "បង្ហាញម្ចាស់ផ្ទះនូវថ្លៃជួលបន្ទាប់ពីកាត់ពន្ធ និងបន្ទប់ទំនេរ។ បញ្ជាក់ថ្លៃសេវារបស់អ្នកជាលាយលក្ខណ៍អក្សរ។",
    "Landlords care about rent, vacancy and tax. Rental income tax is 10% for residents and 14% for owners living abroad. Many agencies charge one month's rent for a 12-month lease: confirm your agency's rate in writing before you start.":
        "ម្ចាស់ផ្ទះយកចិត្តទុកដាក់លើថ្លៃជួល បន្ទប់ទំនេរ និងពន្ធ។ ពន្ធលើប្រាក់ចំណូលពីការជួលគឺ ១០% សម្រាប់និវាសនជន និង ១៤% សម្រាប់ម្ចាស់ដែលរស់នៅបរទេស។ ភ្នាក់ងារជាច្រើនគិតថ្លៃសេវាស្មើនឹងថ្លៃជួលមួយខែសម្រាប់កិច្ចសន្យា ១២ ខែ៖ ត្រូវបញ្ជាក់អត្រាការិយាល័យរបស់អ្នកជាលាយលក្ខណ៍អក្សរមុនពេលអ្នកចាប់ផ្តើម។",
    "Screen every tenant the same way": "ពិនិត្យជ្រើសរើសអ្នកជួលគ្រប់រូបតាមរបៀបដូចគ្នា",
    "Check ID, work or income, and a reference from a past landlord. The same checks for everyone.":
        "ពិនិត្យអត្តសញ្ញាណប័ណ្ណ ការងារ ឬប្រាក់ចំណូល និងលិខិតបញ្ជាក់ពីម្ចាស់ផ្ទះចាស់។ ការត្រួតពិនិត្យដូចគ្នាសម្រាប់មនុស្សគ្រប់គ្នា។",
    "Never refuse a tenant because of nationality, religion or gender.":
        "កុំបដិសេធអ្នកជួលដោយសារសញ្ជាតិ សាសនា ឬភេទឱ្យសោះ។",
    "What prevents most rental disputes?":
        "តើអ្វីដែលជួយការពារវិវាទជួលភាគច្រើន?",
    "What is written and photographed can't be argued about later.":
        "អ្វីដែលត្រូវបានកត់ត្រា និងថតរូបទុក មិនអាចប្រកែកគ្នានៅពេលក្រោយបានឡើយ។",
    "At move-out, a sofa shows normal wear. What do you do?":
        "នៅពេលចាកចេញ សាឡុងមានការសឹករិចរិលធម្មតា។ តើអ្នកធ្វើដូចម្តេច?",
    "Normal wear is expected. Only damage beyond it can be deducted.":
        "ការសឹករិចរិលធម្មតាគឺជាការរំពឹងទុក។ មានតែការខូចខាតលើសពីធម្មតាប៉ុណ្ណោះ ទើបអាចកាត់ប្រាក់កក់បាន។",
    "Rental income tax for an owner living abroad is:":
        "ពន្ធលើប្រាក់ចំណូលពីការជួលសម្រាប់ម្ចាស់ដែលរស់នៅបរទេសគឺ៖",
    "14% for owners living abroad, 10% for residents.":
        "១៤% សម្រាប់ម្ចាស់ដែលរស់នៅបរទេស, ១០% សម្រាប់និវាសនជន។",
    "How should you screen tenants?":
        "តើអ្នកគួរពិនិត្យជ្រើសរើសអ្នកជួលដោយរបៀបណា?",
    "Fair, equal checks protect the landlord and treat every tenant with respect.":
        "ការត្រួតពិនិត្យប្រកបដោយយុត្តិធម៌ និងស្មើភាពគ្នា ជួយការពារម្ចាស់ផ្ទះ និងប្រព្រឹត្តចំពោះអ្នកជួលគ្រប់រូបដោយការគោរព។",
    "What would you put in the inventory for a furnished 1-bedroom?":
        "តើអ្នកនឹងដាក់អ្វីខ្លះនៅក្នុងបញ្ជីសារពើភណ្ឌសម្រាប់ខុនដូបន្ទប់គេង ១ ដែលមានគ្រឿងសង្ហារិម?",
    "A landlord asks what their unit will rent for":
        "ម្ចាស់ផ្ទះសួរថាតើយូនីតរបស់ពួកគេនឹងជួលបានតម្លៃប៉ុន្មាន",
    "Did the agent give a real number, then the costs, then the fee in writing?":
        "តើភ្នាក់ងារបានផ្តល់តួលេខពិតប្រាកដ រួចបង្ហាញការចំណាយ និងបញ្ជាក់ថ្លៃសេវាជាលាយលក្ខណ៍អក្សរដែរឬទេ?",
    "Landlords trust the agent who shows what they keep, not just what the tenant pays.":
        "ម្ចាស់ផ្ទះទុកចិត្តភ្នាក់ងារដែលបង្ហាញនូវអ្វីដែលពួកគេទទួលបានពិតប្រាកដ មិនមែនត្រឹមតែអ្វីដែលអ្នកជួលបង់នោះឡើយ។",
    "When a client says yes, slow down, don't speed up. Write the next steps, who does each one, and by when. Clients feel safe when they can see the whole path.":
        "នៅពេលអតិថិជនយល់ព្រម ចូរបន្ថយល្បឿន កុំប្រញាប់ប្រញាល់។ សរសេរជំហានបន្ទាប់ អ្នកណាត្រូវធ្វើចំណុចនីមួយៗ និងត្រឹមពេលណា។ អតិថិជនមានអារម្មណ៍សុវត្ថិភាពនៅពេលពួកគេអាចមើលឃើញផ្លូវដើរទាំងមូល។",
    "In writing": "ជាលាយលក្ខណ៍អក្សរ",
    "With an official receipt": "ជាមួយបង្កាន់ដៃផ្លូវការ",
    "Contract review": "ការពិនិត្យកិច្ចសន្យា",
    "By the client's lawyer, if they want one": "ដោយមេធាវីរបស់អតិថិជន ប្រសិនបើពួកគេចង់បាន",
    "Sign and pay": "ចុះហត្ថលេខា និងទូទាត់ប្រាក់",
    "Only to the company account": "ចូលតែគណនីក្រុមហ៊ុនប៉ុណ្ណោះ",
    "Title transfer": "ការផ្ទេរប្លង់កម្មសិទ្ធិ",
    "Follow it to the end": "តាមដានរហូតដល់ចប់ចុងចប់ដើម",
    "Money safety": "សុវត្ថិភាពប្រាក់កាស",
    "Money goes to the company, never to a person": "ប្រាក់ត្រូវផ្ទេរទៅក្រុមហ៊ុន មិនត្រូវផ្ទេរទៅបុគ្គលឡើយ",
    "Payments go only to the official company account, with a receipt. Never to a person.":
        "ការទូទាត់ត្រូវតែផ្ទេរទៅគណនីផ្លូវការរបស់ក្រុមហ៊ុនប៉ុណ្ណោះ ជាមួយបង្កាន់ដៃទទួលប្រាក់។ កុំផ្ទេរទៅបុគ្គលឱ្យសោះ។",
    "Deposits and payments go only to the developer's or seller's official company account, with an official receipt. Never take cash yourself, and never ask a client to pay a personal account.":
        "ប្រាក់កក់ និងការទូទាត់ត្រូវផ្ទេរទៅកាន់តែគណនីក្រុមហ៊ុនផ្លូវការរបស់ក្រុមហ៊ុនអភិវឌ្ឍន៍ ឬអ្នកលក់ប៉ុណ្ណោះ ជាមួយបង្កាន់ដៃផ្លូវការ។ កុំកាន់សាច់ប្រាក់ដោយខ្លួនឯង និងកុំស្នើឱ្យអតិថិជនផ្ទេរចូលគណនីផ្ទាល់ខ្លួនឱ្យសោះ។",
    "Check the account name": "ពិនិត្យឈ្មោះគណនី",
    "The account name must match the company or the title holder.":
        "ឈ្មោះគណនីត្រូវតែត្រូវគ្នានឹងក្រុមហ៊ុន ឬម្ចាស់ប្លង់កម្មសិទ្ធិ។",
    "Read the account name with the client before they transfer.":
        "អានឈ្មោះគណនីជាមួយអតិថិជន មុនពេលពួកគេធ្វើការផ្ទេរប្រាក់។",
    "After the sale": "ក្រោយការលក់",
    "The sale is the start of the relationship": "ការលក់គឺជាចំណុចចាប់ផ្តើមនៃទំនាក់ទំនង",
    "Follow the handover, help with the first tenant, and check in on the anniversary.":
        "តាមដានការប្រគល់ផ្ទះ ជួយស្វែងរកអ្នកជួលដំបូង និងសួរសុខទុក្ខនៅថ្ងៃខួបគម្រប់ឆ្នាំ។",
    "Clients remember how you treated them after they paid. Follow the handover, help with the first tenant, and check in on the anniversary. Happy clients are your best source of referrals.":
        "អតិថិជនចងចាំរបៀបដែលអ្នកប្រព្រឹត្តចំពោះពួកគេបន្ទាប់ពីពួកគេបានបង់ប្រាក់រួច។ តាមដានការប្រគល់ផ្ទះ ជួយរៀបចំអ្នកជួលដំបូង និងសួរសុខទុក្ខនៅថ្ងៃខួបគម្រប់ឆ្នាំ។ អតិថិជនដែលសប្បាយចិត្តគឺជាប្រភពដ៏ល្អបំផុតនៃការណែនាំបន្ត។",
    "Three after-sales touches": "ការទាក់ទង ៣ លើកក្រោយការលក់",
    "At handover, after the first month, and on the anniversary.":
        "នៅពេលប្រគល់ផ្ទះ បន្ទាប់ពីខែដំបូង និងនៅថ្ងៃខួបគម្រប់ឆ្នាំ។",
    "Put all three dates in your calendar the day they sign.":
        "កត់ត្រាកាលបរិច្ឆេទទាំងបីចូលក្នុងប្រតិទិនរបស់អ្នកនៅថ្ងៃដែលពួកគេចុះហត្ថលេខា។",
    "A client says yes. What's next?": "អតិថិជននិយាយថាយល់ព្រម។ តើមានអ្វីបន្ទាប់?",
    "A written plan keeps the client calm and the deal on track.":
        "ផែនការជាលាយលក្ខណ៍អក្សរជួយឱ្យអតិថិជនមានភាពស្ងប់ស្ងាត់ និងរក្សាកិច្ចព្រមព្រៀងឱ្យស្ថិតនៅលើគន្លងផ្លូវ។",
    "Where should a client send a deposit?":
        "តើអតិថិជនគួរផ្ញើប្រាក់កក់ទៅឯណា?",
    "Only the official company account, with an official receipt.":
        "ផ្ញើតែទៅគណនីក្រុមហ៊ុនផ្លូវការប៉ុណ្ណោះ ជាមួយបង្កាន់ដៃផ្លូវការ។",
    "When are the three after-sales touches?":
        "តើការទាក់ទង ៣ លើកក្រោយការលក់ធ្វើឡើងនៅពេលណា?",
    "Three planned touches keep the relationship, and bring referrals.":
        "ការទាក់ទងតាមផែនការទាំង ៣ លើកជួយរក្សាទំនាក់ទំនង និងនាំមកនូវការណែនាំបន្ត។",
    "Someone asks the client to pay a personal account \"to save fees\". You:":
        "មាននរណាម្នាក់សុំឱ្យអតិថិជនបង់ចូលគណនីផ្ទាល់ខ្លួន «ដើម្បីសន្សំថ្លៃសេវា»។ អ្នក៖",
    "Payment to a personal account is a classic fraud sign. Stop and check.":
        "ការបង់ប្រាក់ចូលគណនីផ្ទាល់ខ្លួនគឺជាសញ្ញាក្លែងបន្លំទូទៅ។ ត្រូវបញ្ឈប់ និងត្រួតពិនិត្យជាបន្ទាន់។"
})

with open("tools/translations/group4_translated.json", "w", encoding="utf-8") as f:
    json.dump(translations, f, ensure_ascii=False, indent=2)

print(f"Updated Group 4 translations: {len(translations)} entries")
