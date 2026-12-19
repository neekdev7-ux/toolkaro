"""Land unit and everyday converter pages for ToolKaro."""

PAGES = [
    {
        "slug": "cent-to-square-feet-converter-kerala",
        "keyword": "cent to square feet converter kerala",
        "category": "Land unit converters",
        "title": "Cent to Square Feet Converter Kerala | ToolKaro",
        "meta": "Convert cent to square feet, square metres, are and acre instantly. Made for Kerala plot sizes, with a length-by-width helper and ready reference table.",
        "h1": "Cent to Square Feet Converter for Kerala",
        "intro": "In Kerala, Tamil Nadu and Andhra Pradesh, house plots are usually quoted in cents, while builders and documents often use square feet. Enter a value in either unit below to convert it, or use the plot helper to turn a length and width in feet into cents.",
        "tool_html": """<form class="tool" data-tool="land" data-unit="cent" novalidate>
<label class="field">Value<input class="input" type="number" name="value" min="0" step="any" inputmode="decimal" placeholder="e.g. 10"></label>
<label class="field">From<select class="input" name="from"><option value="cent" selected>Cent</option><option value="sqft">Square feet</option><option value="sqm">Square metres</option><option value="are">Are</option><option value="acre">Acre</option></select></label>
<label class="field">To<select class="input" name="to"><option value="cent">Cent</option><option value="sqft" selected>Square feet</option><option value="sqm">Square metres</option><option value="are">Are</option><option value="acre">Acre</option></select></label>
<label class="field">Plot length in feet (optional)<input class="input" type="number" name="len" min="0" step="any" inputmode="decimal" placeholder="e.g. 60"></label>
<label class="field">Plot width in feet (optional)<input class="input" type="number" name="wid" min="0" step="any" inputmode="decimal" placeholder="e.g. 40"></label>
<button type="button" class="btn">Convert</button>
<div class="result" aria-live="polite"></div></form>""",
        "sections": [
            (
                "How cent conversion works",
                "<p>One cent is exactly one hundredth of an acre, so the maths is simple and fixed. One acre contains 43,560 square feet, which means <strong>1 cent = 435.6 square feet</strong>. To convert cents to square feet, multiply by 435.6; to go back, divide the square feet by 435.6. One cent is also about 40.47 square metres, and since one are is 100 square metres, a cent is roughly 0.4047 are. This converter applies those factors in both directions, so you can start from whichever unit your deed, listing or survey sketch already uses.</p>",
            ),
            (
                "Cent to square feet reference table",
                "<p>Keep this quick table handy when comparing Kerala plot listings, where prices are often quoted per cent. Values are rounded to two decimal places where needed. The same rows also help when a price is quoted per cent but a loan or registration document asks for the area in square metres instead.</p><table><thead><tr><th>Cent</th><th>Square feet</th><th>Square metres</th><th>Acre</th></tr></thead><tbody><tr><td>1</td><td>435.6</td><td>40.47</td><td>0.01</td></tr><tr><td>5</td><td>2,178</td><td>202.34</td><td>0.05</td></tr><tr><td>10</td><td>4,356</td><td>404.69</td><td>0.10</td></tr><tr><td>25</td><td>10,890</td><td>1,011.71</td><td>0.25</td></tr><tr><td>50</td><td>21,780</td><td>2,023.43</td><td>0.50</td></tr><tr><td>100</td><td>43,560</td><td>4,046.86</td><td>1.00</td></tr></tbody></table>",
            ),
            (
                "Worked example: a 10 cent plot",
                "<p>Suppose a seller offers a 10 cent residential plot near Kochi and you want to picture its size. Multiply 10 by 435.6 to get <strong>4,356 square feet</strong>, which is a tenth of an acre and about 404.69 square metres. Now check a rectangular plot measuring 60 feet by 40 feet: its area is 60 × 40 = 2,400 square feet. Divide 2,400 by 435.6 and you get about <strong>5.51 cent</strong>. The length and width fields above do this second calculation for you, which is handy when a broker gives only side measurements.</p>",
            ),
            (
                "Common mistakes and things to check",
                "<p>The same area is called a decimal or dismil in parts of east India, so a listing using those words is describing the same 435.6 square feet. Do not confuse cent with are: one are is about 2.47 cents, not one cent. Irregular plots also cannot be judged from one length and one width alone, because angled or curved boundaries change the true area. Before any deal, confirm the surveyed extent against the sale deed and local tehsil or village office records, and have the boundaries measured on the ground rather than trusting a rounded listing figure.</p>",
            ),
        ],
        "faq": [
            (
                "How many square feet are in 1 cent in Kerala?",
                "One cent equals 435.6 square feet everywhere, including Kerala, because it is defined as one hundredth of an acre of 43,560 square feet. It is also about 40.47 square metres. Multiply any cent value by 435.6 to get square feet.",
            ),
            (
                "Is cent the same as decimal or dismil?",
                "Yes. Cent, decimal and dismil all describe the same area of 435.6 square feet, or one hundredth of an acre. Cent is the common word in Kerala, Tamil Nadu and Andhra Pradesh, while decimal and dismil are used more in east India.",
            ),
            (
                "How do I convert a plot's length and width into cents?",
                "Multiply the length in feet by the width in feet to get the area in square feet, then divide by 435.6. For example, a 60 by 40 feet plot is 2,400 square feet, which works out to about 5.51 cent.",
            ),
            (
                "How many cents make one acre and one are?",
                "One acre contains exactly 100 cents, since each cent is a hundredth of an acre. One are is 100 square metres, which is about 2.47 cents. So 10 cents is a tenth of an acre, and 50 cents is half an acre.",
            ),
            (
                "Should I rely on this conversion for buying land?",
                "Use it for understanding sizes and comparing listings, but not as the final word in a purchase. Confirm the extent in the sale deed and revenue records, and get the plot surveyed, because boundaries, road access and recorded area decide what you actually own.",
            ),
        ],
        "related": [
            "guntha-to-square-feet-converter-maharashtra",
            "marla-to-square-feet-converter",
            "number-to-words-converter-rupees",
        ],
    },
    {
        "slug": "marla-to-square-feet-converter",
        "keyword": "marla to square feet converter",
        "category": "Land unit converters",
        "title": "Marla to Square Feet Converter | ToolKaro",
        "meta": "Convert marla to square feet, kanal, gaj, square metres and acre. Covers both the 272.25 and 225 square feet marla, with a quick reference table included.",
        "h1": "Marla to Square Feet Converter",
        "intro": "Marla and kanal are the everyday land units across Punjab, Haryana and nearby regions, but square feet is what most buyers compare. This converter handles both, and it also lets you choose which marla size your documents are using, because two different values are in circulation.",
        "tool_html": """<form class="tool" data-tool="land" data-unit="marla" novalidate>
<label class="field">Value<input class="input" type="number" name="value" min="0" step="any" inputmode="decimal" placeholder="e.g. 10"></label>
<label class="field">From<select class="input" name="from"><option value="marla" selected>Marla</option><option value="kanal">Kanal</option><option value="sqft">Square feet</option><option value="sqm">Square metres</option><option value="acre">Acre</option><option value="gaj">Square yard / gaj</option></select></label>
<label class="field">To<select class="input" name="to"><option value="marla">Marla</option><option value="kanal">Kanal</option><option value="sqft" selected>Square feet</option><option value="sqm">Square metres</option><option value="acre">Acre</option><option value="gaj">Square yard / gaj</option></select></label>
<label class="field">Marla type<select class="input" name="marlatype"><option value="revenue" selected>Revenue marla 272.25 sq ft (Punjab/Haryana records)</option><option value="society">Society marla 225 sq ft (some colonies / Pakistan usage)</option></select></label>
<button type="button" class="btn">Convert</button>
<div class="result" aria-live="polite"></div></form>""",
        "sections": [
            (
                "How marla conversion works",
                "<p>In revenue records in Punjab and Haryana, <strong>1 marla = 272.25 square feet</strong>, which is 30.25 square yards, since one square yard or gaj equals nine square feet. Twenty marla make one kanal, so one kanal is 5,445 square feet, and eight kanal make one acre of 43,560 square feet. To convert marla to square feet, multiply by 272.25; divide by 272.25 to go back. This tool chains those same factors to reach kanal, gaj, square metres and acres, so every result stays consistent with the marla type you select.</p>",
            ),
            (
                "Marla to square feet and kanal table",
                "<p>This table uses the revenue marla of 272.25 square feet, the value found in Punjab and Haryana land records. A 20 marla plot is exactly one kanal.</p><table><thead><tr><th>Marla</th><th>Square feet</th><th>Kanal</th></tr></thead><tbody><tr><td>1</td><td>272.25</td><td>0.05</td></tr><tr><td>5</td><td>1,361.25</td><td>0.25</td></tr><tr><td>10</td><td>2,722.5</td><td>0.50</td></tr><tr><td>20</td><td>5,445</td><td>1</td></tr><tr><td>40</td><td>10,890</td><td>2</td></tr></tbody></table><p>If your colony uses the 225 square feet marla, switch the marla type above instead of using this table.</p>",
            ),
            (
                "Worked example: a 10 marla plot",
                "<p>Imagine a 10 marla residential plot listed in a Punjab town and you want its size in square feet for comparing construction costs. Multiply 10 by 272.25 to get <strong>2,722.5 square feet</strong>. Because 20 marla make a kanal, this plot is exactly half a kanal, and in gaj it is 10 × 30.25 = 302.5 square yards. If the same plot were quoted in a colony using the smaller society marla, 10 marla would be only 2,250 square feet, a difference of over 470 square feet, which shows why the marla type matters.</p>",
            ),
            (
                "The 225 square feet marla warning",
                "<p>Not every marla is 272.25 square feet. Some housing colonies, and common usage in Pakistan, treat one marla as 225 square feet, a 15 by 15 feet square. That is about 17 percent smaller, so mixing the two quietly changes the real area and the fair price. Before paying an advance, read the sale deed and registry documents to see which marla is written there, and check whether dimensions in feet are given. When a seller quotes only marla, ask plainly which size they mean and get it recorded in the agreement.</p>",
            ),
        ],
        "faq": [
            (
                "How many square feet are in one marla?",
                "In Punjab and Haryana revenue records, one marla is 272.25 square feet, equal to 30.25 square yards or gaj. Some colonies and usage in Pakistan instead use a 225 square feet marla, so always check which value your sale deed follows.",
            ),
            (
                "How many marla make one kanal and one acre?",
                "Twenty marla make one kanal, which is 5,445 square feet using the revenue marla. Eight kanal make one acre, so one acre contains 160 marla. A 10 marla plot is therefore half a kanal and one sixteenth of an acre.",
            ),
            (
                "What is a gaj in relation to marla?",
                "A gaj is one square yard, equal to nine square feet. One revenue marla of 272.25 square feet contains 30.25 gaj. Many plot listings in north India quote gaj, so converting through marla helps you compare a gaj listing with a kanal listing.",
            ),
            (
                "Which marla should I select in this converter?",
                "Choose the revenue marla of 272.25 square feet for Punjab and Haryana records and most registries. Choose the society marla of 225 square feet only when your colony, builder or deed clearly uses that smaller size, as in some colonies and Pakistan usage.",
            ),
            (
                "How do I verify a marla plot before buying?",
                "Match the marla figure against the dimensions in feet in the sale deed, check the revenue record, and have the plot measured on site. If the deed gives square feet directly, trust that figure and confirm which marla size the seller used.",
            ),
        ],
        "related": [
            "cent-to-square-feet-converter-kerala",
            "guntha-to-square-feet-converter-maharashtra",
            "date-duration-calculator",
        ],
    },
    {
        "slug": "guntha-to-square-feet-converter-maharashtra",
        "keyword": "guntha to square feet converter maharashtra",
        "category": "Land unit converters",
        "title": "Guntha to Square Feet Converter Maharashtra | ToolKaro",
        "meta": "Convert guntha to square feet, square metres, are, hectare and acre for Maharashtra land. Includes a 7/12 hectare.are record helper and reference table.",
        "h1": "Guntha to Square Feet Converter for Maharashtra",
        "intro": "Guntha is how farmland and plots are commonly discussed in Maharashtra, Karnataka, Gujarat and Telangana, while the 7/12 extract records area in hectare and are. This converter moves between guntha, square feet and the record units, and can also read a hectare.are figure for you.",
        "tool_html": """<form class="tool" data-tool="land" data-unit="guntha" novalidate>
<label class="field">Value<input class="input" type="number" name="value" min="0" step="any" inputmode="decimal" placeholder="e.g. 10"></label>
<label class="field">From<select class="input" name="from"><option value="guntha" selected>Guntha</option><option value="sqft">Square feet</option><option value="sqm">Square metres</option><option value="are">Are</option><option value="hectare">Hectare</option><option value="acre">Acre</option></select></label>
<label class="field">To<select class="input" name="to"><option value="guntha">Guntha</option><option value="sqft" selected>Square feet</option><option value="sqm">Square metres</option><option value="are">Are</option><option value="hectare">Hectare</option><option value="acre">Acre</option></select></label>
<label class="field">7/12 record area (hectare.are.sq m, optional)<input class="input" type="text" name="record" inputmode="decimal" placeholder="e.g. 1.04.50"></label>
<button type="button" class="btn">Convert</button>
<div class="result" aria-live="polite"></div></form>""",
        "sections": [
            (
                "How guntha conversion works",
                "<p>One guntha is a square measuring 33 feet by 33 feet, so <strong>1 guntha = 1,089 square feet</strong>. That is also 121 square yards, about 101.17 square metres, and exactly one fortieth of an acre, since an acre of 43,560 square feet divided by 40 gives 1,089. To convert guntha to square feet, multiply by 1,089; divide square feet by 1,089 to return to guntha. Forty guntha therefore make one acre, which is the quickest sanity check when a seller quotes a large parcel in both units.</p>",
            ),
            (
                "Guntha to square feet reference table",
                "<p>Use this table to sense-check Maharashtra land listings quoted per guntha. Forty guntha is one full acre, and twenty guntha is half an acre. For larger parcels, divide the guntha figure by forty for acres, or check it against the hectare and are figures written in the revenue record.</p><table><thead><tr><th>Guntha</th><th>Square feet</th><th>Square metres</th><th>Acre</th></tr></thead><tbody><tr><td>1</td><td>1,089</td><td>101.17</td><td>0.025</td></tr><tr><td>5</td><td>5,445</td><td>505.86</td><td>0.125</td></tr><tr><td>10</td><td>10,890</td><td>1,011.71</td><td>0.25</td></tr><tr><td>20</td><td>21,780</td><td>2,023.43</td><td>0.50</td></tr><tr><td>40</td><td>43,560</td><td>4,046.86</td><td>1</td></tr></tbody></table>",
            ),
            (
                "Worked example: 10 guntha of land",
                "<p>Suppose a farmer near Nashik offers 10 guntha and you want the area in square feet and acres. Multiply 10 by 1,089 to get <strong>10,890 square feet</strong>. Since 40 guntha make an acre, 10 guntha is exactly a quarter acre, or about 1,011.71 square metres. In the record units used on a 7/12 extract, that is roughly 10.12 are, because one are is 100 square metres. So if the extract shows about 0.10.12 in hectare.are.sq m format, it matches the 10 guntha you were quoted.</p>",
            ),
            (
                "Reading the 7/12 record and common mistakes",
                "<p>Maharashtra's 7/12 extract writes area as hectare.are.sq m, so 1.04.50 means 1 hectare, 4 are and 50 square metres, totalling 10,450 square metres. The record field above reads that format and converts it for you, but always verify the result against the official extract itself, since a misread digit changes everything. Do not confuse are with acre: one are is only 100 square metres. Before any deal, confirm the recorded area and boundaries with the tehsil or talathi office and the sale deed, not just the seller's guntha figure.</p>",
            ),
        ],
        "faq": [
            (
                "How many square feet are in one guntha?",
                "One guntha equals 1,089 square feet, because it is a 33 by 33 feet square. It is also 121 square yards, about 101.17 square metres, and one fortieth of an acre, so forty guntha make one full acre of land.",
            ),
            (
                "Where is the guntha unit commonly used?",
                "Guntha is widely used for farmland and plots in Maharashtra, and also in parts of Karnataka, Gujarat and Telangana. Sellers there often quote rates per guntha even though official records use hectare and are, which is why converting between them matters.",
            ),
            (
                "What does 1.04.50 mean on a 7/12 extract?",
                "It is written in hectare.are.sq m format: 1 hectare, 4 are and 50 square metres. Since one hectare is 10,000 square metres and one are is 100, the total is 10,450 square metres. Enter it in the record field to see guntha and square feet.",
            ),
            (
                "How many guntha make an acre and a hectare?",
                "Forty guntha make one acre, since each guntha is one fortieth of an acre. A hectare is 10,000 square metres, which works out to about 98.84 guntha. So a hectare is a little under two and a half acres in area.",
            ),
            (
                "Should I trust a guntha figure when buying land?",
                "Treat it as a starting point for discussion, then verify. Check the 7/12 extract and sale deed for the recorded hectare.are area, confirm boundaries with the tehsil or talathi office, and get the land measured before paying, especially for irregularly shaped parcels.",
            ),
        ],
        "related": [
            "cent-to-square-feet-converter-kerala",
            "marla-to-square-feet-converter",
            "number-to-words-converter-rupees",
        ],
    },
    {
        "slug": "number-to-words-converter-rupees",
        "keyword": "number to words converter rupees",
        "category": "Everyday converters",
        "title": "Number to Words Converter Rupees | ToolKaro",
        "meta": "Convert any rupee amount into words in the Indian lakh and crore system or international million style, with paise and cheque-ready Rupees Only format.",
        "h1": "Number to Words Converter for Rupees",
        "intro": "Writing an amount in words is required on cheques, agreements and many forms, and a small spelling slip can cause a bank to question the document. Enter the amount below to get it in the Indian lakh-crore system or the international million-billion style, ready to copy.",
        "tool_html": """<form class="tool" data-tool="words" novalidate>
<label class="field">Amount in rupees<input class="input" type="number" name="amount" min="0" step="0.01" inputmode="decimal" placeholder="e.g. 125450.50"></label>
<label class="field">System<select class="input" name="system"><option value="indian" selected>Indian system (lakh, crore)</option><option value="intl">International (million, billion)</option></select></label>
<button type="button" class="btn">Convert to words</button>
<button type="button" class="btn ghost" data-copy-words>Copy words</button>
<div class="result" aria-live="polite"></div></form>""",
        "sections": [
            (
                "How the Indian number system works",
                "<p>Indian grouping places commas differently from the international system: after the first three digits, commas come every two digits. So one lakh is written 1,00,000 and one crore is 1,00,00,000, while internationally the same values are 100,000 and 10,000,000. The words follow the grouping, using thousand, lakh, crore and arab instead of million and billion. This converter reads your amount in the system you choose, spells each group in order, and adds the paise part separately when the amount has a decimal fraction, so the result matches how Indian banks and documents expect it.</p>",
            ),
            (
                "Lakh, crore and arab reference table",
                "<p>These are the milestone values in the Indian system, shown with their comma grouping. Notice how each step after thousand multiplies by one hundred, not one thousand.</p><table><thead><tr><th>Unit</th><th>Figures</th><th>In words</th></tr></thead><tbody><tr><td>Thousand</td><td>1,000</td><td>One thousand</td></tr><tr><td>Lakh</td><td>1,00,000</td><td>One lakh</td></tr><tr><td>Crore</td><td>1,00,00,000</td><td>One crore</td></tr><tr><td>Arab</td><td>1,00,00,00,000</td><td>One arab</td></tr></tbody></table><p>One lakh is one hundred thousand, and one crore is ten million in international terms.</p>",
            ),
            (
                "Worked example with paise",
                "<p>Take an amount of 125450.50 rupees. Group it the Indian way as 1,25,450.50: that is one lakh, twenty-five thousand, four hundred fifty rupees, with fifty paise after the decimal point. Written out it becomes <strong>One Lakh Twenty-Five Thousand Four Hundred Fifty Rupees and Fifty Paise Only</strong>, with Rupees placed before it on a cheque. The word Only at the end is standard cheque practice because it stops anyone adding extra words after your amount. Compound numbers like twenty-five are hyphenated, which is the usual convention in formal writing and keeps the amount easy to read at a glance.</p>",
            ),
            (
                "Cheque writing notes and common mistakes",
                "<p>On a cheque, the amount in words and the amount in figures must match. In common banking practice, if the two disagree, the amount written in words is generally taken as the intended one, so a careless spelling can change what is paid. Always re-read the words against the figures before signing, write Only after the amount, and draw a line through any blank space left on the line. Avoid overwriting or corrections, since altered cheques are often returned; if you make a mistake, cancel that leaf and write a fresh cheque instead.</p>",
            ),
        ],
        "faq": [
            (
                "How do I write one lakh and one crore in figures?",
                "One lakh is 1,00,000, which is one hundred thousand, and one crore is 1,00,00,000, which is ten million. Indian grouping puts the first comma after three digits and then every two digits, unlike the international groups of three digits throughout.",
            ),
            (
                "Why do cheques end the amount with the word Only?",
                "Writing Only after the amount in words, as in Rupees Five Thousand Only, closes the line so nobody can add extra words and raise the amount later. It is standard cheque practice in India, and this converter adds it to the result for you.",
            ),
            (
                "How are paise written in words?",
                "The decimal part is written separately after the rupees, for example Fifty Paise for .50, joined with the word and. Amounts are rounded to two decimal places because paise is the smallest unit, so enter the exact figure you intend to pay.",
            ),
            (
                "What happens if words and figures differ on a cheque?",
                "The cheque may be returned, and in common banking practice the amount in words is generally treated as the intended amount when the two disagree. That is why checking the spelling against the figures before signing matters more than neat handwriting alone.",
            ),
            (
                "Should I use the Indian or international system?",
                "Use the Indian lakh and crore system for cheques, agreements and documents within India, since that is what banks and offices expect. Choose the international million and billion style only when the document is meant for readers outside India who use that grouping.",
            ),
        ],
        "related": [
            "date-duration-calculator",
            "cooking-measurement-converter-cups-to-grams",
            "cent-to-square-feet-converter-kerala",
        ],
    },
    {
        "slug": "cooking-measurement-converter-cups-to-grams",
        "keyword": "cooking measurement converter cups to grams",
        "category": "Everyday converters",
        "title": "Cooking Measurement Converter: Cups to Grams | ToolKaro",
        "meta": "Convert cups to grams and grams to cups for flour, sugar, butter, rice, besan, rava and more. Pick the ingredient, since every cup weighs differently.",
        "h1": "Cooking Measurement Converter: Cups to Grams",
        "intro": "A cup measures volume and a gram measures weight, so the same cup of flour and sugar weigh very differently. Pick your ingredient below and type in either box: the converter fills in the other side using standard chart values for that ingredient.",
        "tool_html": """<form class="tool" data-tool="cups" novalidate>
<label class="field">Ingredient<select class="input" name="ingredient"><option value="120" selected>All-purpose flour (maida)</option><option value="120">Atta / whole wheat flour</option><option value="200">Granulated sugar</option><option value="220">Brown sugar (packed)</option><option value="120">Powdered sugar</option><option value="227">Butter</option><option value="185">Rice uncooked (long grain)</option><option value="158">Rice cooked</option><option value="90">Rolled oats</option><option value="85">Cocoa powder</option><option value="340">Honey</option><option value="245">Milk</option><option value="240">Water</option><option value="218">Cooking oil</option><option value="138">Cornmeal</option><option value="92">Besan (gram flour)</option><option value="167">Semolina (rava/sooji)</option><option value="85">Desiccated coconut</option><option value="120">Chopped nuts</option></select></label>
<label class="field">Cups<input class="input" type="number" name="cups" min="0" step="any" inputmode="decimal" placeholder="e.g. 2.5"></label>
<label class="field">Grams<input class="input" type="number" name="grams" min="0" step="any" inputmode="decimal" placeholder="e.g. 300"></label>
<button type="button" class="btn">Convert</button>
<div class="result" aria-live="polite"></div></form>""",
        "sections": [
            (
                "Why cups to grams depends on the ingredient",
                "<p>There is no single cups-to-grams conversion, because a cup is volume and a gram is weight, and ingredients have different densities. A cup of water weighs about 240 grams, a cup of maida only about 120 grams, and a cup of honey about 340 grams. The values here assume a cup of roughly 240 ml, close to the US cup of 236.6 ml; a metric cup is 250 ml, so metric-cup recipes run slightly heavier. Within one cup there are 16 tablespoons or 48 teaspoons, which helps when scaling small quantities up or down.</p>",
            ),
            (
                "Grams per cup for common ingredients",
                "<p>These standard chart values cover the ingredients home bakers convert most often. Values for besan, rava, desiccated coconut and chopped nuts are approximate common chart values, since brands and chopping size vary. Keep a printed copy near your scale until the main values for flour, sugar and butter become familiar.</p><table><thead><tr><th>Ingredient</th><th>Grams per cup</th></tr></thead><tbody><tr><td>Maida / atta</td><td>120</td></tr><tr><td>Granulated sugar</td><td>200</td></tr><tr><td>Butter</td><td>227</td></tr><tr><td>Uncooked rice</td><td>185</td></tr><tr><td>Besan</td><td>92</td></tr><tr><td>Rava / sooji</td><td>167</td></tr><tr><td>Honey</td><td>340</td></tr><tr><td>Milk</td><td>245</td></tr></tbody></table>",
            ),
            (
                "Worked example: 2.5 cups of flour",
                "<p>A cake recipe calling for 2.5 cups of all-purpose flour is easier to repeat by weight. One cup of maida is about 120 grams, so multiply 2.5 by 120 to get <strong>300 grams</strong>. Going the other way, if a recipe gives 150 grams of granulated sugar and you only have cups, divide 150 by 200 grams per cup to get 0.75 cup, or three quarters of a cup. Type into either box above and the converter does the same multiplication or division with the right value for your chosen ingredient.</p>",
            ),
            (
                "Measuring mistakes that change your recipe",
                "<p>How you fill the cup matters as much as the conversion. Spoon flour lightly into the cup and level it with a knife; scooping the cup straight into the bag packs the flour and can add up to about 20 percent extra weight, making cakes dense. Brown sugar is the opposite and should be packed firmly, as its chart value assumes. For baking, a kitchen scale beats cups every time because grams do not change with packing, humidity or cup size. Use cups for everyday cooking, but weigh flour, sugar and butter when a recipe's texture really matters.</p>",
            ),
        ],
        "faq": [
            (
                "Why is there no single cups to grams conversion?",
                "Because a cup measures volume while grams measure weight, and each ingredient packs differently. A cup of flour is about 120 grams, sugar about 200 grams and honey about 340 grams, so you must choose the ingredient before converting between the two.",
            ),
            (
                "Which cup size do these values use?",
                "The values assume a cup of about 240 ml, close to the US cup of 236.6 ml used in most online recipes. A metric cup is 250 ml, so ingredients measured in metric cups weigh a little more than the figures shown here.",
            ),
            (
                "How many tablespoons and teaspoons are in one cup?",
                "One cup contains 16 tablespoons, and each tablespoon contains 3 teaspoons, making 48 teaspoons in a cup. That makes half a cup equal to 8 tablespoons, which is useful when you need a small fraction of an ingredient without a scale.",
            ),
            (
                "Why did my flour weigh more than the chart says?",
                "Scooping the cup into the flour bag compresses it, adding up to roughly 20 percent extra weight compared with spooning flour in and levelling it off. Chart values assume the spoon-and-level method, so your technique changes the result more than the conversion does.",
            ),
            (
                "Are the besan and rava values exact?",
                "They are approximate common chart values: about 92 grams per cup for besan and 167 grams for rava or sooji. Grind size and packing shift the real weight, so treat them as good estimates and use a scale for recipes needing precision.",
            ),
        ],
        "related": [
            "number-to-words-converter-rupees",
            "date-duration-calculator",
            "percentage-calculator-for-exam-marks",
        ],
    },
    {
        "slug": "date-duration-calculator",
        "keyword": "date duration calculator",
        "category": "Everyday converters",
        "title": "Date Duration Calculator | ToolKaro",
        "meta": "Find the exact days, weeks, months and years between two dates, plus business days. Handles leap years, with an option to include the end date in count.",
        "h1": "Date Duration Calculator",
        "intro": "Counting days between two dates by hand goes wrong around month ends and leap years, whether you are planning a trip, a notice period or a project deadline. Pick a start and end date below to get the total days, the calendar breakdown and the business days between them.",
        "tool_html": """<form class="tool" data-tool="duration" novalidate>
<label class="field">Start date<input class="input" type="date" name="start"></label>
<label class="field">End date<input class="input" type="date" name="end"></label>
<label class="field"><input class="input" type="checkbox" name="include"> Include end date in count</label>
<button type="button" class="btn">Calculate duration</button>
<div class="result" aria-live="polite"></div></form>""",
        "sections": [
            (
                "How the duration is calculated",
                "<p>The calculator gives you two views of the same gap. The total days count is the plain difference between the dates, which is what deadlines and day-based rules usually need. The calendar breakdown expresses that gap as years, months and remaining days, the way you would state an age. It works by borrowing, like subtraction in school: if the end day is smaller than the start day, it borrows the days of the previous month, and if the end month is smaller, it borrows twelve months from the year. Leap years are handled automatically, since February has 29 days in those years.</p>",
            ),
            (
                "Days in each month",
                "<p>Month lengths are the main reason date counting trips people up. February is the only month that changes, gaining a twenty-ninth day in leap years such as 2024 and 2028. Knowing these lengths also helps you estimate a deadline quickly before checking the exact result with the calculator above.</p><table><thead><tr><th>Month</th><th>Days</th></tr></thead><tbody><tr><td>January</td><td>31</td></tr><tr><td>February</td><td>28 or 29</td></tr><tr><td>March</td><td>31</td></tr><tr><td>April</td><td>30</td></tr><tr><td>May</td><td>31</td></tr><tr><td>June</td><td>30</td></tr><tr><td>July</td><td>31</td></tr><tr><td>August</td><td>31</td></tr><tr><td>September</td><td>30</td></tr><tr><td>October</td><td>31</td></tr><tr><td>November</td><td>30</td></tr><tr><td>December</td><td>31</td></tr></tbody></table>",
            ),
            (
                "Worked example: January to December 2026",
                "<p>Take a start date of 1 January 2026 and an end date of 20 December 2026. The year 2026 is not a leap year, so February has 28 days and the year has 365 days in total. The 20th of December is the 354th day of that year, and subtracting the start day, day 1, gives a difference of <strong>353 days</strong>. In calendar terms that is 11 months and 19 days. If you tick the include-end-date option, the count becomes 354 days, which suits things like counting both the first and last day of a stay.</p>",
            ),
            (
                "Business days and common counting mistakes",
                "<p>Business days here exclude Saturdays and Sundays only; public holidays are not counted, because holiday lists differ by state, country and employer, so subtract those yourself for office deadlines. The most common mistake is off-by-one counting: the gap between Monday and Tuesday is one day, even though two calendar dates are involved. Use the include-end-date option only when both the first and last day should count, such as leave days or hotel nights booked by date. Also double-check that the end date is after the start date, since swapping them changes the sign of the result.</p>",
            ),
        ],
        "faq": [
            (
                "What is the difference between total days and the calendar breakdown?",
                "Total days is the plain number of days between the two dates, useful for deadlines and day-based rules. The calendar breakdown restates the same gap as years, months and remaining days, which reads naturally for ages, tenures and long projects spanning several months.",
            ),
            (
                "When should I include the end date in the count?",
                "Include it when both the first and last day should be counted, such as leave days, a course running from Monday to Friday, or counting dates in a stay. Leave it off for the standard difference, like nights between check-in and check-out dates.",
            ),
            (
                "How are leap years handled in the calculation?",
                "February is counted as 29 days in leap years and 28 days otherwise, so spans crossing 29 February include that extra day automatically. Years divisible by four are leap years, with century years needing divisibility by four hundred, as 2000 was but 1900 was not.",
            ),
            (
                "Do business days exclude public holidays?",
                "No, business days here exclude only Saturdays and Sundays. Public holidays vary by state, country and employer, so no single list fits everyone. For an office deadline, take the business day result and subtract any holidays that fall inside your date range.",
            ),
            (
                "Can I calculate a duration where the end date is earlier?",
                "Yes, the calculator still works if the end date falls before the start date, showing the gap in the reverse direction. This is handy for checking how long ago something happened, though for deadlines it usually signals the two dates were entered swapped.",
            ),
        ],
        "related": [
            "age-calculator-for-government-exam",
            "number-to-words-converter-rupees",
            "how-many-classes-can-i-bunk-calculator",
        ],
    },
]
