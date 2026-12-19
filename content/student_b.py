"""ToolKaro page content: student and exam tools (set B)."""

PAGES = [
    {
        "slug": "percentage-calculator-for-exam-marks",
        "keyword": "percentage calculator for exam marks",
        "category": "Student & exam tools",
        "title": "Percentage Calculator for Exam Marks | ToolKaro",
        "meta": "Calculate your exam percentage from subject-wise marks, see the weighted total, and find how many more marks you need to reach your target percentage.",
        "h1": "Percentage Calculator for Exam Marks",
        "intro": "Enter the marks you scored and the maximum marks for each subject to get your overall exam percentage. Add a target percentage if you want to know how many more marks that target would require.",
        "tool_html": """<form class="tool" data-tool="marks" novalidate>
<div class="rows" data-rows="subjects"></div>
<button type="button" class="btn ghost" data-add="subjects">Add subject</button>
<label class="field">Target percentage (optional)<input class="input" type="number" name="target" min="0" max="100" step="any" inputmode="decimal" placeholder="e.g. 85"></label>
<button type="button" class="btn">Calculate percentage</button>
<div class="result" aria-live="polite"></div>
</form>""",
        "sections": [
            (
                "How the percentage formula works",
                """<p>Percentage means marks per hundred. For one subject, divide the marks obtained by the maximum marks and multiply by 100. For several subjects, add all the obtained marks, add all the maximum marks, and apply the same formula to those totals. Do not simply average the subject percentages unless every subject has the same maximum, because a 40-mark practical and a 100-mark theory paper carry different weight. The weighted total method used here gives larger papers proportionally more influence on your final percentage.</p>""",
            ),
            (
                "Sample marksheet and how to read it",
                """<p>A typical Class 10 or Class 12 marksheet lists each subject with its own maximum, and boards generally calculate the overall percentage from the grand total rather than averaging the rows. Use the sample below to check your entries: if one subject is out of 50 while others are out of 100, enter those maxima exactly as printed, because changing a maximum changes that subject's weight in the final result.</p><table><thead><tr><th>Subject</th><th>Obtained</th><th>Maximum</th><th>Percentage</th></tr></thead><tbody><tr><td>Maths</td><td>82</td><td>100</td><td>82%</td></tr><tr><td>Science</td><td>85</td><td>100</td><td>85%</td></tr><tr><td>English</td><td>88</td><td>100</td><td>88%</td></tr><tr><td>Social Science</td><td>90</td><td>100</td><td>90%</td></tr><tr><td>Hindi</td><td>68</td><td>100</td><td>68%</td></tr><tr><td>Total</td><td>413</td><td>500</td><td>82.6%</td></tr></tbody></table>""",
            ),
            (
                "Worked example: percentage and marks needed for a target",
                """<p>Using the sample marksheet, the obtained total is 82 + 85 + 88 + 90 + 68 = 413 out of 500. The percentage is 413 / 500 x 100 = 82.6%. Now suppose the target is 85%. That target equals 85 / 100 x 500 = 425 marks, so the shortfall is 425 - 413 = 12 marks. In general, marks needed = (target / 100 x total maximum) - total obtained. If this figure is zero or negative, the target is already reached.</p>""",
            ),
            (
                "Common mistakes, divisions and rounding",
                """<p>The most common error is averaging percentages from subjects with unequal maxima, which quietly overweights small papers. Another is entering theory marks only when the marksheet total already includes internal assessment. Division bands are a common convention in many Indian boards: 60% and above is often called first division, 50% to below 60% second, and 40% to below 50% third, but exact bands, grace marks and rounding rules vary by board and year. Always confirm the official rule before using a division label on a form.</p>""",
            ),
        ],
        "faq": [
            (
                "How do I calculate percentage from marks out of 500?",
                "Divide your total obtained marks by 500 and multiply by 100. For example, 413 out of 500 gives 413 / 500 x 100 = 82.6%. The same method works for any total: obtained divided by maximum, multiplied by 100, gives the percentage.",
            ),
            (
                "Should I average subject percentages or use the total?",
                "Use the total whenever subjects have different maximum marks. Averaging percentages treats a 50-mark subject as equal to a 100-mark subject, which distorts the result. Adding obtained marks and maximum marks first, then dividing, weights each subject correctly by its size.",
            ),
            (
                "How many more marks do I need for 90 percent?",
                "Multiply 90% by your total maximum marks to get the marks required, then subtract what you have scored. Out of 500, 90% is 450 marks. If you have 413, you need 37 more marks across your subjects to reach that target.",
            ),
            (
                "What percentage is first division in India?",
                "In many Indian boards, 60% and above is commonly treated as first division, 50% and above as second, and 40% and above as third. This is a widespread convention, not a universal rule, so check your own board or university notification for the exact bands.",
            ),
            (
                "Can percentage be calculated if one subject is out of 50?",
                "Yes. Enter 50 as that subject's maximum and the other subjects' maxima as printed. The calculator adds all obtained marks and all maximum marks before dividing, so the 50-mark subject automatically carries half the weight of a 100-mark subject in the overall percentage.",
            ),
        ],
        "related": [
            "best-of-5-percentage-calculator-cbse",
            "gpa-to-percentage-india",
            "internal-marks-calculator",
        ],
    },
    {
        "slug": "best-of-5-percentage-calculator-cbse",
        "keyword": "best of 5 percentage calculator cbse",
        "category": "Student & exam tools",
        "title": "Best of 5 Percentage Calculator CBSE | ToolKaro",
        "meta": "Calculate your CBSE Class 10 best-of-5 percentage using the official two-languages rule, English plus best 4, plain best 5, or all subjects together.",
        "h1": "Best of 5 Percentage Calculator for CBSE",
        "intro": "Enter your CBSE Class 10 subject marks out of 100 and choose how the percentage should be counted. The official mode follows the CBSE skill-education circular: two languages plus the best three of the remaining subjects.",
        "tool_html": """<form class="tool" data-tool="cbse" novalidate>
<label class="field">Language 1, e.g. English (out of 100)<input class="input" type="number" name="eng" min="0" max="100" step="any" inputmode="decimal" placeholder="e.g. 88"></label>
<label class="field">Language 2, e.g. Hindi (out of 100)<input class="input" type="number" name="lang2" min="0" max="100" step="any" inputmode="decimal" placeholder="e.g. 68"></label>
<label class="field">Maths (out of 100)<input class="input" type="number" name="maths" min="0" max="100" step="any" inputmode="decimal" placeholder="e.g. 82"></label>
<label class="field">Science (out of 100)<input class="input" type="number" name="science" min="0" max="100" step="any" inputmode="decimal" placeholder="e.g. 85"></label>
<label class="field">Social Science (out of 100)<input class="input" type="number" name="sst" min="0" max="100" step="any" inputmode="decimal" placeholder="e.g. 90"></label>
<label class="field">Skill subject, optional - leave blank if none (out of 100)<input class="input" type="number" name="skill" min="0" max="100" step="any" inputmode="decimal" placeholder="e.g. 98"></label>
<label class="field">Counting method<select class="input" name="mode"><option value="official">CBSE rule: two languages + best 3 of the rest</option><option value="english4">English + best 4 (school convention)</option><option value="all">All subjects</option><option value="plain5">Plain best 5</option></select></label>
<button type="button" class="btn">Calculate best-of-5 percentage</button>
<div class="result" aria-live="polite"></div>
</form>""",
        "sections": [
            (
                "The official CBSE best-of-five rule",
                """<p>CBSE's skill-education circular dated 10 January 2025 says the best five subjects, including the two languages (subjects 1 and 2) plus the best three from subjects 3, 4, 5 and 6, including a skill subject where taken, can be considered for calculating percentage. CBSE itself reports subject-wise marks; schools and admitting institutions compute the percentage. Both languages stay in the count under this rule, even if one language score is your lowest.</p>""",
            ),
            (
                "How the four counting methods compare",
                """<p>Different schools and admission forms ask for different counts, so this calculator offers four modes. The official mode matches the circular wording. English plus best four is a widespread school and admission convention, but it is not the circular's wording, because it can drop the second language. Plain best five drops any lowest subject, including a language. All subjects includes everything you entered. Check which method your school or college actually asks for before quoting a figure.</p><table><thead><tr><th>Method</th><th>Subjects counted</th><th>Can drop Language 2?</th></tr></thead><tbody><tr><td>CBSE rule</td><td>Two languages + best 3 of the rest</td><td>No</td></tr><tr><td>English + best 4</td><td>Language 1 + best 4 others</td><td>Yes</td></tr><tr><td>Plain best 5</td><td>Five highest scores</td><td>Yes</td></tr><tr><td>All subjects</td><td>Every subject entered</td><td>No</td></tr></tbody></table>""",
            ),
            (
                "Worked example: 85.8 percent under the CBSE rule",
                """<p>Take English 88, Hindi 68, Maths 82, Science 85, Social Science 90 and a skill subject, IT, at 98. Under the official rule, both languages count: 88 + 68 = 156. From Maths, Science, Social Science and IT, the best three are 98, 90 and 85, totalling 273. The best-five total is 156 + 273 = 429 out of 500, which is 85.8%. Notice Hindi stays in despite being lowest, while Maths at 82 is the subject dropped.</p>""",
            ),
            (
                "Passing rules and common mistakes",
                """<p>In CBSE Class 10, passing generally requires 33 out of 100 in a subject, counting theory and internal assessment together. A skill subject can replace a failed Maths, Science or Social Science subject for the purpose of passing, which is separate from the percentage calculation. Common mistakes include dropping a language under the official rule, counting six subjects in a best-of-five figure, and assuming every college accepts the same method. When a form specifies a method, follow the form, not habit.</p>""",
            ),
        ],
        "faq": [
            (
                "Does CBSE officially calculate a best-of-5 percentage?",
                "CBSE reports subject-wise marks rather than printing one overall percentage. Its 10 January 2025 skill-education circular says best five including two languages plus the best three remaining subjects, including a skill subject, can be considered for percentage. Schools and colleges then compute it.",
            ),
            (
                "Can I drop Hindi in CBSE best of five?",
                "Not under the official circular method, because both languages, subjects 1 and 2, are included. Some schools instead use English plus best four, which can drop the second language. That is a school or admission convention, so confirm which method your institution requires.",
            ),
            (
                "How does a skill subject help in Class 10?",
                "A skill subject such as IT is counted among subjects 3 to 6 when choosing the best three under the official method, so a high skill score can raise the percentage. It can also replace a failed Maths, Science or Social Science subject for passing.",
            ),
            (
                "What are the passing marks in CBSE Class 10?",
                "Passing generally requires 33 marks out of 100 in each subject, with theory and internal assessment counted together. Meeting the pass mark in individual subjects is separate from the best-of-five percentage, which is calculated afterwards from the subjects selected by the chosen method.",
            ),
            (
                "Why do different calculators give different percentages?",
                "They usually use different counting methods: official two-languages-plus-best-three, English plus best four, plain best five, or all subjects. With a low second-language score these methods can differ by several percentage points, so always state which method produced the percentage you are quoting.",
            ),
        ],
        "related": [
            "percentage-calculator-for-exam-marks",
            "internal-marks-calculator",
            "age-calculator-for-government-exam",
        ],
    },
    {
        "slug": "internal-marks-calculator",
        "keyword": "internal marks calculator",
        "category": "Student & exam tools",
        "title": "Internal Marks Calculator | ToolKaro",
        "meta": "Add your internal assessment components with their weights, see your internal contribution, and find the external exam marks needed to reach your target.",
        "h1": "Internal Marks Calculator",
        "intro": "Enter each internal component with the marks you scored, its maximum and its weight in the final total. The calculator shows your internal contribution and how much you need in the external exam to reach your target.",
        "tool_html": """<form class="tool" data-tool="internal" novalidate>
<div class="rows" data-rows="components"></div>
<button type="button" class="btn ghost" data-add="components">Add component</button>
<label class="field">External exam max marks<input class="input" type="number" name="extmax" min="0" step="any" inputmode="decimal" value="75"></label>
<label class="field">Target total out of 100<input class="input" type="number" name="target" min="0" max="100" step="any" inputmode="decimal" value="40"></label>
<button type="button" class="btn">Calculate internal marks</button>
<div class="result" aria-live="polite"></div>
</form>""",
        "sections": [
            (
                "How weighted internal marks are calculated",
                """<p>Each internal component contributes in proportion to its weight. The contribution of one component is scored divided by maximum, multiplied by its weight percentage. For example, 18 out of 20 in a component weighted at 10% contributes 18 / 20 x 10 = 9 marks toward a total of 100. Add the contributions of all components, such as mid-term tests, assignments, quizzes and attendance, to get your internal total. The external exam then supplies the remaining weight.</p>""",
            ),
            (
                "Common internal and external patterns in Indian colleges",
                """<p>There is no single national pattern. Many Indian colleges use 25 internal plus 75 external, while 30 plus 70 and 40 plus 60 are also common, and some courses weight practicals or projects separately. Mid-1 and Mid-2 tests are often averaged, or the better of the two is counted, before scaling to the internal weight. Because patterns differ by university, college and even department, always confirm your own pattern from the syllabus or exam section before planning around a number.</p><table><thead><tr><th>Pattern</th><th>Internal weight</th><th>External weight</th></tr></thead><tbody><tr><td>25 + 75</td><td>25%</td><td>75%</td></tr><tr><td>30 + 70</td><td>30%</td><td>70%</td></tr><tr><td>40 + 60</td><td>40%</td><td>60%</td></tr></tbody></table>""",
            ),
            (
                "Worked example: marks needed in the external exam",
                """<p>Suppose your internal components contribute 19 marks out of a possible 25, the external exam is out of 75 with 75% weight, and your target total is 60 out of 100. You still need 60 - 19 = 41 weighted marks from the external. Converting back, external marks needed = (target - internal contribution) / external weight x external maximum = 41 / 75 x 75 = 41 marks out of 75. If the result exceeds the external maximum, the target is no longer reachable.</p>""",
            ),
            (
                "Common mistakes and practical tips",
                """<p>The frequent error is adding raw component scores without scaling them to their weights, which overstates the internal total when a test was out of 40 but weighted at only 10%. Another is assuming the external pass mark and the overall pass mark are the same; many colleges require a minimum in the external paper separately. Enter each component's weight exactly as your college states it, check whether mid-term marks are averaged or best-of-two, and recheck after every internal result.</p>""",
            ),
        ],
        "faq": [
            (
                "How are internal marks converted to their weight?",
                "Divide marks scored by the component maximum, then multiply by the component's weight. Scoring 18 out of 20 in a 10% component gives 9 marks toward the total of 100. Adding every component's converted contribution gives your overall internal marks.",
            ),
            (
                "What internal and external split is most common?",
                "Patterns of 25 internal plus 75 external, 30 plus 70, and 40 plus 60 are all common in Indian colleges. There is no single standard, and practicals may be weighted separately, so confirm the exact split in your syllabus or from your exam section.",
            ),
            (
                "How do I find external marks needed to pass?",
                "Subtract your internal contribution from the target total, divide by the external weight, and multiply by the external maximum marks. With 19 internal marks, a target of 40 and a 75-mark external at 75% weight, you need 21 marks in the external exam.",
            ),
            (
                "Are Mid-1 and Mid-2 marks averaged?",
                "In many colleges the two mid-term tests are averaged, while some count the better score or weight them unequally, before scaling to the internal component weight. The rule varies by institution, so enter the combined figure the way your college calculates it.",
            ),
            (
                "Can strong internal marks compensate for a weak external?",
                "Only partly. Internal marks raise your total, but many colleges also require a minimum score in the external paper itself. Check both conditions: the overall target total and any separate external pass requirement stated in your university regulations.",
            ),
        ],
        "related": [
            "percentage-calculator-for-exam-marks",
            "how-many-classes-can-i-bunk-calculator",
            "cgpa-to-percentage-calculator-vtu",
        ],
    },
    {
        "slug": "how-many-classes-can-i-bunk-calculator",
        "keyword": "how many classes can i bunk calculator",
        "category": "Student & exam tools",
        "title": "How Many Classes Can I Bunk Calculator | ToolKaro",
        "meta": "Check your attendance percentage, how many classes you can miss and stay above 75% or 85%, or how many you must attend to climb back to the minimum.",
        "h1": "How Many Classes Can I Bunk Calculator",
        "intro": "Enter the classes you have attended and the total classes held so far to see your attendance buffer. The calculator shows how many more you can miss, or how many you must attend, to stay at your target.",
        "tool_html": """<form class="tool" data-tool="bunk" novalidate>
<label class="field">Classes attended<input class="input" type="number" name="attended" min="0" step="1" inputmode="numeric" placeholder="e.g. 45"></label>
<label class="field">Total classes held<input class="input" type="number" name="total" min="0" step="1" inputmode="numeric" placeholder="e.g. 55"></label>
<label class="field">Target attendance percentage<input class="input" type="number" name="target" min="1" max="100" step="any" inputmode="decimal" value="75"></label>
<button type="button" class="btn ghost" data-target="75">75% target</button>
<button type="button" class="btn ghost" data-target="85">85% target</button>
<div class="rows" data-rows="ledger"></div>
<button type="button" class="btn ghost" data-add="ledger">Add subject to ledger</button>
<button type="button" class="btn">Check my attendance buffer</button>
<div class="result" aria-live="polite"></div>
</form>""",
        "sections": [
            (
                "The maths behind your attendance buffer",
                """<p>Your current attendance is attended divided by total classes, multiplied by 100. If you are above target, the classes you can still miss are floor(attended / target fraction - total), because each missed class raises the total while attended stays fixed. If you are below target, the classes you must attend in a row are ceil((target fraction x total - attended) / (1 - target fraction)), since every attended class raises both numbers. Rounding direction matters: round misses down and required attendance up.</p>""",
            ),
            (
                "Attendance examples at a 75 percent target",
                """<p>A 75% minimum is common in many Indian colleges and universities, while some institutions require 85% overall or apply the rule subject by subject. Reports on VTU's 2022 scheme, for instance, describe an 85% requirement in some contexts, so the safe target depends on your own regulations. The table shows how the buffer changes with different records at 75%. Notice that a high percentage early in the term still allows only a few misses.</p><table><thead><tr><th>Attended / Total</th><th>Attendance</th><th>Can miss at 75%</th></tr></thead><tbody><tr><td>45 / 55</td><td>81.8%</td><td>5</td></tr><tr><td>30 / 40</td><td>75.0%</td><td>0</td></tr><tr><td>60 / 70</td><td>85.7%</td><td>10</td></tr><tr><td>38 / 50</td><td>76.0%</td><td>0</td></tr></tbody></table>""",
            ),
            (
                "Worked example: 45 out of 55 classes",
                """<p>Attending 45 of 55 classes gives 45 / 55 x 100 = 81.8%, comfortably above a 75% target. The missable classes are floor(45 / 0.75 - 55) = floor(60 - 55) = 5. Checking directly, missing five more makes the record 45 out of 60, which is exactly 75%. A sixth miss would drop it to 45 / 61 = 73.8%, below the line. Treat those five as a buffer for illness or travel, not as a plan to spend immediately.</p>""",
            ),
            (
                "Use the buffer responsibly and check your college rules",
                """<p>Know your buffer, but do not plan to sit exactly on the minimum: one cancelled class, a timetable change or a recording error can push you below it. Many colleges apply attendance per subject, so a healthy overall figure can hide one short subject; use the subject ledger to track each paper separately. Medical leave and condonation rules vary widely and often need documents submitted within a deadline. Check your college handbook, and keep a margin above the minimum whenever you can.</p>""",
            ),
        ],
        "faq": [
            (
                "How many classes can I miss at 75 percent attendance?",
                "Use floor(attended / 0.75 - total classes). If you attended 45 of 55 classes, that is floor(60 - 55) = 5 classes. Missing those five leaves 45 out of 60, exactly 75%, so one more miss would take you below the minimum.",
            ),
            (
                "How many classes must I attend to reach 75 percent?",
                "If you are below target, required classes equal ceil((0.75 x total - attended) / 0.25), assuming you attend every class from now on. For 30 attended out of 50 held, that is ceil(7.5 / 0.25) = 30 classes in a row.",
            ),
            (
                "Is 75 percent attendance compulsory everywhere in India?",
                "No. A 75% minimum is common, but some universities require 85%, and others apply the rule separately to each subject rather than overall. VTU's 2022 scheme is reported with an 85% requirement in some contexts. Always check your own college or university regulations.",
            ),
            (
                "Does medical leave count toward attendance?",
                "It depends on your institution. Many colleges allow medical leave or condonation within limits, usually with a medical certificate submitted by a deadline, but the percentage credited and the maximum condonable shortage vary. Confirm the process with your department before relying on it.",
            ),
            (
                "Why track attendance subject by subject?",
                "Where the minimum applies per subject, one neglected paper can make you ineligible even when overall attendance looks safe. The subject ledger lets you record attended and total classes for each subject, so you can see which paper has the smallest buffer.",
            ),
        ],
        "related": [
            "internal-marks-calculator",
            "percentage-calculator-for-exam-marks",
            "date-duration-calculator",
        ],
    },
]
