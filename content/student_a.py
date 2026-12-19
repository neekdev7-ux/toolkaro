"""ToolKaro page content: student and exam tools (set A)."""

PAGES = [
    {
        "slug": "age-calculator-for-government-exam",
        "keyword": "age calculator for government exam",
        "category": "Student & exam tools",
        "title": "Age Calculator for Government Exam | ToolKaro",
        "meta": "Check your age on the exam cut-off date, see if you fit the minimum and maximum age limits, and find the born-between dates for UPSC, SSC, IBPS and RRB.",
        "h1": "Age Calculator for Government Exam",
        "intro": "<p>Most government exam notifications do not ask how old you are today. They ask how old you are on one fixed cut-off date, and whether that age falls inside the limits for the post.</p><p>Enter your date of birth and the cut-off date from the notification, pick a preset or type the limits yourself, and this tool shows your exact age and whether you are eligible on age.</p>",
        "tool_html": """<form class="tool" data-tool="age" novalidate>
<label class="field">Date of birth
<input class="input" type="date" name="dob">
</label>
<label class="field">Age as on date / cut-off date
<input class="input" type="date" name="ason">
</label>
<label class="field">Exam preset
<select class="input" name="preset">
<option value="custom">Enter limits myself</option>
<option value="upsc">UPSC CSE (typical 21-32)</option>
<option value="ssc">SSC CGL (typical 18-32)</option>
<option value="ibps">IBPS PO (typical 20-30)</option>
<option value="rrb">RRB NTPC graduate posts (typical 18-33)</option>
</select>
</label>
<label class="field">Minimum age (years)
<input class="input" type="number" name="minage" min="0" step="1">
</label>
<label class="field">Maximum age (years)
<input class="input" type="number" name="maxage" min="0" step="1">
</label>
<label class="field">Age relaxation years
<input class="input" type="number" name="relax" min="0" step="1" value="0">
</label>
<button type="button" class="btn">Check my age eligibility</button>
<div class="result" aria-live="polite"></div>
</form>""",
        "sections": [
            (
                "How age eligibility is counted",
                "<p>Eligibility is worked out from your date of birth to the cut-off date printed in the notification, often worded as &ldquo;age as on&rdquo; a specific day. Your age on that date, in completed years, months and days, must be at least the minimum and not more than the maximum for your category. A birthday falling a few days either side of the cut-off can move you across a limit, so even a small date error matters. Always copy the cut-off date and limits from the official notification, because they change between recruitment cycles.</p>",
            ),
            (
                "Typical age limits by exam",
                "<p>The presets below are typical general-category limits from recent cycles, given only as a starting point. Reserved-category relaxation for OBC, SC, ST and PwBD candidates varies by exam and post, so verify your exact limit in the official notification before applying.</p><table><thead><tr><th>Exam</th><th>Typical limits</th><th>Note</th></tr></thead><tbody><tr><td>UPSC CSE</td><td>21 to 32 years</td><td>Verify in notification</td></tr><tr><td>SSC CGL</td><td>18 to 32 years</td><td>Verify in notification</td></tr><tr><td>IBPS PO</td><td>20 to 30 years</td><td>Verify in notification</td></tr><tr><td>RRB NTPC graduate</td><td>18 to 33 years</td><td>Verify in notification</td></tr></tbody></table>",
            ),
            (
                "Worked example with dates",
                "<p>Suppose you were born on 15 June 2003 and a notification says candidates must be 21 to 32 years old as on 1 August 2026. On that cut-off date you are 23 years, 1 month and 17 days old, so you are comfortably inside the window. Working backwards, the limits mean applicants must have been born between 2 August 1993 and 1 August 2005. If your birth date falls inside that born-between window, you pass the age test; outside it, you do not, whatever your age is today.</p>",
            ),
            (
                "Common mistakes and tips",
                "<p>The most common error is checking age as on today, or as on the exam day, instead of the notification cut-off date. Another is using last year&rsquo;s limits: maximum ages are revised, sometimes for one cycle only, so an old screenshot can mislead you. Do not assume a standard relaxation either, because OBC, SC, ST and PwBD relaxation differs across exams and sometimes across posts in the same notification. Finally, make sure the date of birth on your application matches your Class 10 certificate, since that is what document verification usually checks.</p>",
            ),
        ],
        "faq": [
            (
                "Which date should I enter as the cut-off date?",
                "Use the exact date the notification gives for age calculation, often phrased as age as on a named day. It may be 1 January or 1 August of the recruitment year, or another fixed date. Do not use today&rsquo;s date or the exam date unless the notification says so.",
            ),
            (
                "What does the born-between window mean?",
                "It is the range of birth dates that satisfies the age limits on the cut-off date. If you were born on or after the earliest date and on or before the latest date in that window, your age is within limits. Many notifications state eligibility this way directly.",
            ),
            (
                "How much age relaxation do OBC, SC, ST and PwBD candidates get?",
                "There is no single figure that applies everywhere. Relaxation for OBC, SC, ST and PwBD candidates varies by exam, post and sometimes by the number of attempts allowed. Enter the relaxation years stated for your category in the official notification, and check whether it applies to the maximum age only.",
            ),
            (
                "I turn 32 a few days after the cut-off date. Am I eligible?",
                "Usually yes, if the maximum age is 32 and you have not yet completed 32 years on the cut-off date itself. Eligibility is judged on that one date, not on when the exam or interview happens. Still, confirm the exact wording in the official notification before applying.",
            ),
            (
                "Are the preset limits in this tool final?",
                "No. The presets show typical general-category limits from recent cycles to save you typing, but limits change and notifications sometimes revise them for a single year. Treat the result as a quick check, then verify the minimum, maximum and relaxation figures in the official notification for your post.",
            ),
        ],
        "related": [
            "percentage-calculator-for-exam-marks",
            "date-duration-calculator",
            "how-many-classes-can-i-bunk-calculator",
        ],
    },
    {
        "slug": "gpa-to-percentage-india",
        "keyword": "gpa to percentage india",
        "category": "Student & exam tools",
        "title": "GPA to Percentage India Calculator | ToolKaro",
        "meta": "Convert CGPA to percentage using the formula your board or university actually uses: CBSE x 9.5, Anna University and AKTU x 10, VTU and JNTUH variants.",
        "h1": "GPA to Percentage in India",
        "intro": "<p>India has no single national formula for turning a CGPA into a percentage. CBSE, Anna University, VTU, JNTUH and AKTU each publish their own conversion, and using the wrong one can shift your result by several marks.</p><p>Pick the preset that matches your board or university, or enter a custom multiplier and offset, and convert in either direction.</p>",
        "tool_html": """<form class="tool" data-tool="gpa" novalidate>
<label class="field">CGPA (10-point scale)
<input class="input" type="number" name="cgpa" min="0" max="10" step="0.01">
</label>
<label class="field">Board / university formula
<select class="input" name="preset">
<option value="cbse">CBSE Class 10 / DU (CGPA x 9.5)</option>
<option value="anna">Anna University (x 10)</option>
<option value="vtu-new">VTU 2021/2022 scheme (x 10)</option>
<option value="vtu-old">VTU 2015/2017/2018 schemes ((CGPA-0.75) x 10)</option>
<option value="jntuh">JNTUH ((CGPA-0.5) x 10)</option>
<option value="aktu">AKTU (x 10)</option>
<option value="custom">Custom formula</option>
</select>
</label>
<label class="field">Custom multiplier
<input class="input" type="number" name="mult" step="0.01">
</label>
<label class="field">Custom offset
<input class="input" type="number" name="offset" step="0.01">
</label>
<label class="field">Percentage (reverse: percentage to CGPA)
<input class="input" type="number" name="pct" min="0" max="100" step="0.01">
</label>
<button type="button" class="btn">Convert</button>
<div class="result" aria-live="polite"></div>
</form>""",
        "sections": [
            (
                "Why there is no single formula",
                "<p>Each board and university defines its own grading scale, so each one also defines how its CGPA maps to a percentage. CBSE uses an indicative multiplier of 9.5 for Class 10, while Anna University and AKTU simply multiply by 10. VTU and JNTUH subtract a small value before multiplying under some schemes. That is why the same 8.0 CGPA can honestly become 76, 75 or 80 percent depending on where you studied. The correct formula is always the one your own institution publishes, not the one a random website prefers.</p>",
            ),
            (
                "Formulas and where they come from",
                "<p>Use the row that matches your board, university and scheme, and check your marksheet or transcript for the scheme name before converting.</p><table><thead><tr><th>Institution</th><th>Formula</th><th>Source</th></tr></thead><tbody><tr><td>CBSE Class 10 / DU</td><td>CGPA x 9.5</td><td>CBSE Circular 24/2010, indicative</td></tr><tr><td>Anna University</td><td>CGPA x 10</td><td>Regulations 2021, clause 15.5.3</td></tr><tr><td>VTU 2021/2022</td><td>CGPA x 10</td><td>2021 and 2022 scheme regulations</td></tr><tr><td>VTU 2015/2017/2018</td><td>(CGPA - 0.75) x 10</td><td>Older scheme regulations</td></tr><tr><td>JNTUH</td><td>(CGPA - 0.5) x 10</td><td>R22 regulations</td></tr><tr><td>AKTU</td><td>CGPA x 10</td><td>University conversion rule</td></tr></tbody></table>",
            ),
            (
                "Worked example: one CGPA, three answers",
                "<p>Take a CGPA of 8.4. Under the CBSE and DU rule, the percentage is 8.4 x 9.5, which equals 79.8 percent. Under Anna University, AKTU or the newer VTU schemes, it is 8.4 x 10, which equals 84 percent. Under JNTUH R22 it is (8.4 - 0.5) x 10, which equals 79 percent, and under the older VTU schemes it is (8.4 - 0.75) x 10, which equals 76.5 percent. None of these answers is wrong; each is right only for students of that institution and scheme.</p>",
            ),
            (
                "Common mistakes and tips",
                "<p>The biggest mistake is applying the CBSE 9.5 multiplier to a university CGPA, or the reverse, just because it is the formula most websites show first. A second trap is the 4.0-scale GPA used in the United States and some other countries: it is a different scale, so do not feed it into a 10-point formula or convert it directly with these presets. If a job or admission form asks for a percentage, use your institution&rsquo;s formula, keep the source handy, and check your marksheet for the scheme before you submit.</p>",
            ),
        ],
        "faq": [
            (
                "Is there one official GPA to percentage formula for all of India?",
                "No. There is no single national formula. CBSE, each university and some autonomous colleges publish their own conversion, and the results differ noticeably. Always use the formula issued by the board or university that awarded your CGPA, and mention that source if a form asks how you converted.",
            ),
            (
                "Why does CBSE multiply CGPA by 9.5?",
                "CBSE Circular 24/2010 set 9.5 as an indicative multiplier for Class 10, based on the average marks of candidates scoring that grade point in earlier years. It is an approximation for comparison purposes, which is why CBSE itself calls the resulting percentage indicative rather than exact.",
            ),
            (
                "Can I convert a 4.0-scale GPA with this tool?",
                "Not directly. A 4.0-scale GPA, common in the United States, is built from different grade points and cannot be turned into an Indian percentage by these 10-point formulas. If an institution needs a conversion, use the credential evaluation or conversion table that institution itself specifies.",
            ),
            (
                "How does the custom formula option work?",
                "Choose the custom preset and enter a multiplier and an offset. The tool then calculates percentage equals CGPA multiplied by your multiplier, plus your offset. For example, a multiplier of 10 and an offset of minus 5 reproduces the JNTUH style formula, since that equals (CGPA - 0.5) x 10.",
            ),
            (
                "Which formula should I use for a job application?",
                "Use the formula published by your own board or university for your scheme, because that is what an employer can verify against your marksheet or transcript. If the application form names a specific conversion, follow the form instead, and keep a note of which rule you applied.",
            ),
        ],
        "related": [
            "cgpa-to-percentage-calculator-vtu",
            "cgpa-to-percentage-calculator-anna-university",
            "percentage-calculator-for-exam-marks",
        ],
    },
    {
        "slug": "cgpa-to-percentage-calculator-vtu",
        "keyword": "cgpa to percentage calculator vtu",
        "category": "Student & exam tools",
        "title": "CGPA to Percentage Calculator VTU | ToolKaro",
        "meta": "Convert VTU CGPA to percentage with the right formula for your scheme: CGPA x 10 for 2021/2022, (CGPA - 0.75) x 10 for 2015, 2017 and 2018 schemes.",
        "h1": "CGPA to Percentage Calculator for VTU",
        "intro": "<p>VTU students run into two different conversion formulas online, and both are right, just for different schemes. Students under the final 2021 regulations and the 2022 scheme multiply CGPA by 10, while the 2015, 2017 and 2018 schemes use (CGPA - 0.75) x 10.</p><p>Check the scheme printed on your marksheet, select it below, and convert with the formula that actually applies to you.</p>",
        "tool_html": """<form class="tool" data-tool="vtu" novalidate>
<label class="field">CGPA (10-point scale)
<input class="input" type="number" name="cgpa" min="0" max="10" step="0.01">
</label>
<label class="field">VTU scheme
<select class="input" name="scheme">
<option value="new">2021 (final) / 2022 scheme — CGPA x 10</option>
<option value="old">2015 / 2017 / 2018 schemes — (CGPA - 0.75) x 10</option>
</select>
</label>
<button type="button" class="btn">Convert to percentage</button>
<div class="result" aria-live="polite"></div>
</form>""",
        "sections": [
            (
                "Which VTU formula applies to you",
                "<p>Secondary websites often present one VTU formula as if it covered every batch, which is where the confusion starts. The final 2021 regulations, clause 21OB13.2, and the 2022 regulations, clause 22OB6.7, state that CGPA x 10 may be used to arrive at the percentage. The older 2015, 2017 and 2018 schemes instead use (CGPA - 0.75) x 10. Your scheme is printed on your marksheet or grade card, so check that first; the admission year alone can mislead lateral-entry and backlog students.</p>",
            ),
            (
                "Conversion table for both schemes",
                "<p>The gap between the two formulas is a constant 7.5 percentage points, which is large enough to matter for placement cut-offs. Find your CGPA below, then read across to your scheme.</p><table><thead><tr><th>CGPA</th><th>2021/2022: x 10</th><th>2015/2017/2018: (CGPA - 0.75) x 10</th></tr></thead><tbody><tr><td>6.0</td><td>60%</td><td>52.5%</td></tr><tr><td>6.5</td><td>65%</td><td>57.5%</td></tr><tr><td>7.0</td><td>70%</td><td>62.5%</td></tr><tr><td>7.5</td><td>75%</td><td>67.5%</td></tr><tr><td>8.0</td><td>80%</td><td>72.5%</td></tr><tr><td>8.5</td><td>85%</td><td>77.5%</td></tr><tr><td>9.0</td><td>90%</td><td>82.5%</td></tr><tr><td>9.5</td><td>95%</td><td>87.5%</td></tr><tr><td>10.0</td><td>100%</td><td>92.5%</td></tr></tbody></table>",
            ),
            (
                "Worked example: CGPA 8.2",
                "<p>Suppose your final CGPA is 8.2. If you studied under the 2021 final or 2022 scheme, your percentage is 8.2 x 10, which equals 82 percent. If you studied under the 2015, 2017 or 2018 scheme, your percentage is (8.2 - 0.75) x 10, which equals 74.5 percent. Both calculations start from the same CGPA, yet they differ by 7.5 points. That difference can decide whether you clear a 75 percent placement criterion, which is why picking the scheme correctly matters more than the arithmetic.</p>",
            ),
            (
                "Common mistakes and tips",
                "<p>Do not borrow the CBSE 9.5 multiplier or the JNTUH minus 0.5 rule; neither is a VTU formula. Also avoid rounding your CGPA before converting, since 8.24 and 8.2 produce slightly different percentages and some forms expect two decimals. While you are checking requirements, remember that VTU&rsquo;s 2021 regulations require 75 percent attendance in each course, so a strong CGPA cannot rescue a course you were detained in. Our related bunk calculator helps you track how many classes you can still miss safely.</p>",
            ),
        ],
        "faq": [
            (
                "Which formula should a 2022 scheme student use?",
                "Use CGPA multiplied by 10. Clause 22OB6.7 of the 2022 regulations states that this conversion may be used to arrive at the percentage. The final 2021 regulations say the same in clause 21OB13.2, so both recent schemes share the simpler formula rather than the older minus 0.75 version.",
            ),
            (
                "I am from the 2018 scheme. Is (CGPA - 0.75) x 10 correct for me?",
                "Yes. The 2015, 2017 and 2018 schemes use (CGPA - 0.75) multiplied by 10. For example, a CGPA of 8.2 becomes 74.5 percent under your scheme, not 82 percent. Confirm the scheme printed on your marksheet, especially if you had backlogs or joined through lateral entry.",
            ),
            (
                "Why do different websites give different VTU formulas?",
                "Because both formulas exist, but for different schemes, and many secondary sites copy one version without naming the scheme it belongs to. The regulation clauses for the final 2021 and 2022 schemes support CGPA x 10, while older scheme documents support (CGPA - 0.75) x 10. Always match the formula to your scheme.",
            ),
            (
                "How do I know which scheme I belong to?",
                "Look at your marksheet or grade card, which prints the scheme year, and compare it with the regulation under which you were admitted. If you joined through lateral entry or cleared backlogs under a later scheme, ask your college office which scheme your final CGPA was computed under before converting.",
            ),
            (
                "Does VTU print the percentage on the marksheet?",
                "VTU grade cards primarily report SGPA and CGPA, so students often need to convert for placement or higher-study forms. When you do, state the formula and scheme you used, and keep the relevant regulation clause reference ready in case the employer or university asks how the percentage was derived.",
            ),
        ],
        "related": [
            "gpa-to-percentage-india",
            "how-many-classes-can-i-bunk-calculator",
            "cgpa-to-percentage-calculator-anna-university",
        ],
    },
    {
        "slug": "cgpa-to-percentage-calculator-anna-university",
        "keyword": "cgpa to percentage calculator anna university",
        "category": "Student & exam tools",
        "title": "CGPA to Percentage Calculator Anna University | ToolKaro",
        "meta": "Convert Anna University CGPA to percentage with the official formula, percentage = CGPA x 10, as stated in Regulations 2021 clause 15.5.3. Quick table too.",
        "h1": "CGPA to Percentage Calculator for Anna University",
        "intro": "<p>Anna University keeps this simple: your percentage is your CGPA multiplied by 10. The rule is stated in clause 15.5.3 of the Regulations 2021, and the university&rsquo;s Additional Controller of Examinations has confirmed the same conversion for the earlier R-2015, R-2018 and R-2019 regulations.</p><p>Enter your CGPA below to get the percentage, and check the table for common values at a glance.</p>",
        "tool_html": """<form class="tool" data-tool="anna" novalidate>
<label class="field">CGPA (10-point scale)
<input class="input" type="number" name="cgpa" min="0" max="10" step="0.01">
</label>
<button type="button" class="btn">Convert to percentage</button>
<div class="result" aria-live="polite"></div>
</form>""",
        "sections": [
            (
                "The official Anna University formula",
                "<p>Percentage equals CGPA multiplied by 10. That is the whole conversion, with nothing subtracted first. The formula appears in clause 15.5.3 of Anna University&rsquo;s Regulations 2021, and an Additional Controller of Examinations letter confirms the same rule for students under the R-2015, R-2018 and R-2019 regulations. So a CGPA of 7.85 becomes 78.5 percent, and a CGPA of 9.12 becomes 91.2 percent. If a form asks how you converted, citing the regulation clause is usually enough to settle the question.</p>",
            ),
            (
                "Quick conversion table",
                "<p>Because the multiplier is exactly 10, the percentage is just the CGPA with the decimal point shifted. The table below covers the range most students ask about, from a bare pass to a perfect score, in half-point steps for quick reference.</p><table><thead><tr><th>CGPA</th><th>Percentage</th></tr></thead><tbody><tr><td>5.0</td><td>50%</td></tr><tr><td>5.5</td><td>55%</td></tr><tr><td>6.0</td><td>60%</td></tr><tr><td>6.5</td><td>65%</td></tr><tr><td>7.0</td><td>70%</td></tr><tr><td>7.5</td><td>75%</td></tr><tr><td>8.0</td><td>80%</td></tr><tr><td>8.5</td><td>85%</td></tr><tr><td>9.0</td><td>90%</td></tr><tr><td>9.5</td><td>95%</td></tr><tr><td>10.0</td><td>100%</td></tr></tbody></table>",
            ),
            (
                "How your CGPA itself is calculated",
                "<p>Before conversion, the CGPA is a credit-weighted average of your semester grade points. For each course, multiply the grade point you earned by that course&rsquo;s credits, add those products across all courses and semesters, then divide by the total credits. A four-credit course therefore moves your CGPA twice as much as a two-credit course with the same grade. This is also why one poor grade in a high-credit subject hurts more than the same grade in a low-credit lab, and why later semesters can still pull the average up.</p>",
            ),
            (
                "Common mistakes and tips",
                "<p>The most common mistake is using (CGPA - 0.5) x 10, which is the JNTUH formula, not Anna University&rsquo;s; it understates your percentage by five points. The CBSE 9.5 multiplier is equally wrong here. Another caution: autonomous colleges affiliated to Anna University may follow their own regulations and conversion rules, so if your college is autonomous, check its rule book or examination section instead of assuming the university formula. Finally, convert from the CGPA printed on your marksheet or provisional certificate, not from a rounded figure you remember.</p>",
            ),
        ],
        "faq": [
            (
                "What is the Anna University CGPA to percentage formula?",
                "Percentage equals CGPA multiplied by 10, as stated in clause 15.5.3 of the Regulations 2021. Nothing is subtracted before multiplying. For example, a CGPA of 8.36 converts to 83.6 percent, and a CGPA of 6.75 converts to 67.5 percent, under this official university rule.",
            ),
            (
                "Does the same formula apply to R-2015, R-2018 and R-2019 students?",
                "Yes. Anna University&rsquo;s Additional Controller of Examinations has issued a letter confirming that percentage equals CGPA multiplied by 10 for the R-2015, R-2018 and R-2019 regulations as well. So older batches use the same conversion as Regulations 2021 students, with no subtraction or different multiplier.",
            ),
            (
                "Is (CGPA - 0.5) x 10 ever correct for Anna University?",
                "No. That formula belongs to JNTUH under its R22 regulations, and applying it to an Anna University CGPA understates your percentage by five points. Anna University&rsquo;s rule is simply CGPA multiplied by 10. If a website shows the minus 0.5 version for Anna University, it has copied the wrong university&rsquo;s formula.",
            ),
            (
                "I study in an autonomous college. Should I use this formula?",
                "Not automatically. Autonomous colleges frame their own regulations, including how CGPA converts to percentage, even though they are affiliated to Anna University. Check your college&rsquo;s regulation book or ask its examination section which conversion applies, and use that rule on placement and higher-study application forms.",
            ),
            (
                "How is CGPA calculated before converting to percentage?",
                "CGPA is the credit-weighted average of your grade points: multiply each course&rsquo;s grade point by its credits, sum those values over all courses, and divide by the total credits. Higher-credit courses influence the result more. Once you have that CGPA, multiply by 10 to get the Anna University percentage.",
            ),
        ],
        "related": [
            "gpa-to-percentage-india",
            "cgpa-to-percentage-calculator-vtu",
            "internal-marks-calculator",
        ],
    },
]
