"""Shop, payment and gaming-name pages for ToolKaro."""

PAGES = [
    {
        "slug": "bgmi-stylish-name-generator",
        "keyword": "bgmi stylish name generator",
        "category": "Gaming name generators",
        "title": "BGMI Stylish Name Generator (14 Characters) | ToolKaro",
        "meta": "Create BGMI stylish names that fit the reported 14-character limit, with small caps, symbols and clan-tag styles. Free, instant and no sign-up needed.",
        "h1": "BGMI Stylish Name Generator",
        "intro": "Type your name and get stylish BGMI nickname ideas in small caps, bold letters and symbol frames. Keep the fit filter on and every suggestion is designed around the reported 14-character limit, so you spend less time guessing on the rename screen.",
        "tool_html": """<form class="tool" data-tool="namegen" data-limit="14" novalidate>
<label class="field">Your name
<input class="input" type="text" name="base" maxlength="20" placeholder="e.g. Viper" autocomplete="off">
</label>
<label class="field"><input type="checkbox" name="fitonly" checked> Show only names that fit 14 characters</label>
<button type="button" class="btn">Generate stylish names</button>
<div class="result" aria-live="polite"></div>
<div class="name-list" aria-live="polite"></div>
</form>""",
        "sections": [
            (
                "How this BGMI name generator works",
                "<p>Enter a short base name, ideally one word, and the generator restyles it with Unicode letters and decorative symbols you can copy and paste into the game. Styles include small caps, mathematical bold, circled letters and symbol frames around your name. Because BGMI and PUBG Mobile names are reported to allow 14 characters including symbols and any clan tag, the fit filter hides longer ideas by default. One guide reports 16 characters, but Krafton has not published an official limit, so designing for 14 is the safer choice.</p>",
            ),
            (
                "Style types and their character cost",
                "<p>Not every fancy letter costs the same space, so check this table before adding a clan tag or frame.</p>"
                "<table><thead><tr><th>Style</th><th>Example</th><th>Character cost</th><th>Note</th></tr></thead><tbody>"
                "<tr><td>Small caps</td><td>ᴠɪᴘᴇʀ</td><td>1 per letter</td><td>Compact and readable</td></tr>"
                "<tr><td>Math bold</td><td>𝐕𝐢𝐩𝐞𝐫</td><td>Reported to count double in some builds</td><td>Test before renaming</td></tr>"
                "<tr><td>Circled letters</td><td>Ⓥⓘⓟⓔⓡ</td><td>1 per letter</td><td>Wide on screen</td></tr>"
                "<tr><td>Symbol frame</td><td>꧁Viper꧂</td><td>2 extra characters</td><td>One symbol each side</td></tr>"
                "<tr><td>Invisible space</td><td>Viperㅤ</td><td>1 character (U+3164)</td><td>Creates a blank gap</td></tr>"
                "</tbody></table>"
                "<p>Plain letters plus a light frame usually leave the most room for a tag.</p>",
            ),
            (
                "Worked example: fitting a clan tag",
                "<p>Suppose your base name is Viper and your clan tag is ABC. The framed version ꧁Viper꧂ uses seven characters: two frame symbols plus five letters. Adding the tag as ABC ꧁Viper꧂ takes the total to eleven, because the tag and the space after it use four more characters, so it still fits within fourteen. A small-caps version, ABC ᴠɪᴘᴇʀ, uses only nine characters and leaves room for a symbol or two. Count the tag, spaces and frame together, not just the name itself.</p>",
            ),
            (
                "Mistakes to avoid before you rename",
                "<p>Changing an existing BGMI nickname needs a Rename Card, so paste your chosen name and check it carefully before confirming. Some Unicode characters are stripped or blocked by the game filter, which can leave gaps or a rejected name; if that happens, pick a simpler style rather than forcing the same symbols. The invisible space character U+3164 can create a blank-looking gap, but it still uses one character. Avoid copying a famous player's exact name. ToolKaro is not affiliated with Krafton, BGMI or PUBG Mobile.</p>",
            ),
        ],
        "faq": [
            (
                "How many characters can a BGMI name have?",
                "BGMI and PUBG Mobile names are widely reported to allow 14 characters, including symbols, spaces and any clan tag. One guide reports 16, and Krafton has not published an official limit, so design for 14 and confirm the count on the rename screen before you confirm.",
            ),
            (
                "Do I need a Rename Card to change my BGMI name?",
                "Yes, changing an existing nickname normally requires a Rename Card in your inventory. New accounts choose a name during setup, but later changes use the card. Check that your final name fits and displays correctly before confirming, because the card is consumed once the rename goes through.",
            ),
            (
                "Why did the game reject or change my stylish name?",
                "Some Unicode letters and symbols are stripped or blocked by the game filter, even when they display correctly in your browser or chat apps. If a name is rejected or looks broken, remove the frame symbols first, then try small caps or plain letters, which are usually accepted more reliably.",
            ),
            (
                "What is the invisible space in BGMI names?",
                "The invisible space is the Unicode character U+3164, which looks blank but still counts as one character in your name. Players use it to separate a clan tag or create a clean gap. Because it is invisible, count it carefully so your total stays within the limit.",
            ),
            (
                "Can I add my clan tag to a generated name?",
                "Yes. Type the tag together with your name, or add it after copying a generated style. Remember that the tag, any space or brackets, frame symbols and the name itself all count towards the reported 14-character limit, so shorter base names work best with longer clan tags.",
            ),
        ],
        "related": [
            "stylish-name-generator-free-fire",
            "qr-code-generator-for-whatsapp-link",
            "upi-payment-link-generator",
        ],
    },
    {
        "slug": "stylish-name-generator-free-fire",
        "keyword": "stylish name generator free fire",
        "category": "Gaming name generators",
        "title": "Free Fire Stylish Name Generator - 12 Characters | ToolKaro",
        "meta": "Generate stylish Free Fire names within the 3 to 12 character nickname limit, with symbols, frames and small caps. Copy your favourite name free, instantly.",
        "h1": "Stylish Name Generator for Free Fire",
        "intro": "Enter your name to get stylish Free Fire nickname ideas with symbols, frames and fancy letters. With the fit filter switched on, suggestions stay within the reported 12-character maximum, so your favourite style has a better chance of being accepted in game.",
        "tool_html": """<form class="tool" data-tool="namegen" data-limit="12" novalidate>
<label class="field">Your name
<input class="input" type="text" name="base" maxlength="20" placeholder="e.g. Rahul" autocomplete="off">
</label>
<label class="field"><input type="checkbox" name="fitonly" checked> Show only names that fit 12 characters</label>
<button type="button" class="btn">Generate stylish names</button>
<div class="result" aria-live="polite"></div>
<div class="name-list" aria-live="polite"></div>
</form>""",
        "sections": [
            (
                "How this Free Fire name generator works",
                "<p>Type a short base name and the generator produces copy-ready variations using small caps, bold Unicode letters, circled characters and decorative frames. Free Fire nicknames are widely reported to allow 3 to 12 characters including symbols; Garena's guild screen shows a 3-12 range, and the nickname limit is reported the same way, so confirm it in game before renaming. The fit filter keeps suggestions at twelve characters or fewer, which matters because a frame and a clan tag can use up the budget quickly.</p>",
            ),
            (
                "Style types and their character cost",
                "<p>With only twelve characters available, every symbol counts. Use this table to plan a name that fits first time.</p>"
                "<table><thead><tr><th>Style</th><th>Example</th><th>Character cost</th><th>Best for</th></tr></thead><tbody>"
                "<tr><td>Small caps</td><td>ʀᴀʜᴜʟ</td><td>1 per letter</td><td>Longer names</td></tr>"
                "<tr><td>Math bold</td><td>𝐑𝐚𝐡𝐮𝐥</td><td>1 per letter, reported</td><td>Short names</td></tr>"
                "<tr><td>Frame ꧁ ꧂</td><td>꧁Rahul꧂</td><td>2 extra characters</td><td>Classic FF look</td></tr>"
                "<tr><td>Star symbols</td><td>★Rahul★</td><td>2 extra characters</td><td>Simple decoration</td></tr>"
                "<tr><td>Invisible space</td><td>Rahulㅤ</td><td>1 character (U+3164)</td><td>Blank-looking gap</td></tr>"
                "</tbody></table>"
                "<p>Frames such as ꧁ and ꧂ cost two characters in total, one on each side.</p>",
            ),
            (
                "Worked example: building a 12-character name",
                "<p>Take the base name Rahul, which uses five characters. Adding the popular frame gives ꧁Rahul꧂ at seven characters, comfortably inside the limit. If your guild tag is OP, writing OP꧁Rahul꧂ uses nine characters, and OP ꧁Rahul꧂ with a space uses ten. That still leaves two characters for a star or a number, such as OP ꧁Rahul꧂7 at eleven. Count the tag, space, frame and name together before copying, because the twelve-character limit covers everything, not just the letters.</p>",
            ),
            (
                "Rename costs and mistakes to avoid",
                "<p>Renaming in Free Fire costs diamonds or a Name Change Card; the diamond price is reported as 390 diamonds, but Garena can change prices, so check the rename screen for the current cost. Paste your name and preview it before paying, since a name that is too long or contains blocked symbols wastes the attempt. Avoid impersonating well-known players or using offensive words, which can draw reports. ToolKaro is not affiliated with Garena or Free Fire, and this generator only creates text for you to copy.</p>",
            ),
        ],
        "faq": [
            (
                "How many characters can a Free Fire nickname have?",
                "Free Fire nicknames are widely reported to allow between 3 and 12 characters, including symbols, spaces and frame characters. Garena's guild screen shows a 3-12 range, which matches the reported nickname limit. Always confirm the count on the in-game rename screen before you pay to change.",
            ),
            (
                "How much does it cost to rename in Free Fire?",
                "Renaming usually costs diamonds or a Name Change Card from your inventory. The diamond price is reported as 390 diamonds, but Garena may change it during events or updates. Check the exact cost shown on the rename screen, and preview your new name carefully before confirming the change.",
            ),
            (
                "Why do frame symbols use up my character limit?",
                "Frame characters such as ꧁ and ꧂ are real Unicode characters, so each one counts towards the twelve-character limit even though it is only decoration. A pair of frame symbols costs two characters in total. Shorter base names leave more room for frames, tags and extra symbols.",
            ),
            (
                "Why was my stylish Free Fire name rejected?",
                "A name can be rejected if it is longer than twelve characters, shorter than three, already taken, or contains symbols the game filter blocks. Try removing the frame first, then switch to small caps or plain letters. Checking the length here before renaming saves diamonds and repeated attempts.",
            ),
            (
                "Can I use spaces in a Free Fire name?",
                "Regular spaces may not be accepted, so many players use the invisible space character U+3164, which looks blank in the nickname. It still counts as one of your twelve characters. Use it to separate a guild tag from your name while keeping the total length within the limit.",
            ),
        ],
        "related": [
            "bgmi-stylish-name-generator",
            "qr-code-generator-for-whatsapp-link",
            "upi-payment-link-generator",
        ],
    },
    {
        "slug": "upi-payment-link-generator",
        "keyword": "upi payment link generator with amount",
        "category": "Shop & payment tools",
        "title": "UPI Payment Link Generator with Amount | ToolKaro",
        "meta": "Create a free UPI payment link and QR code with a fixed amount and note for your shop. Works with GPay, PhonePe, Paytm and other UPI apps. No sign-up.",
        "h1": "UPI Payment Link Generator with Amount",
        "intro": "Enter your UPI ID, name and amount to create a payment link and QR code you can share on WhatsApp, Instagram or your shop counter. Customers tap the link or scan the code and pay you in their own UPI app, without typing your ID.",
        "tool_html": """<form class="tool" data-tool="upi" novalidate>
<label class="field">Your UPI ID
<input class="input" type="text" name="vpa" placeholder="name@bank" autocomplete="off">
</label>
<label class="field">Payee name
<input class="input" type="text" name="pname" placeholder="e.g. Sharma General Store" autocomplete="off">
</label>
<label class="field">Amount in rupees (optional)
<input class="input" type="number" name="amount" step="0.01" min="0" inputmode="decimal" placeholder="e.g. 250">
</label>
<label class="field">Payment note (optional)
<input class="input" type="text" name="note" placeholder="e.g. Order 123" autocomplete="off">
</label>
<button type="button" class="btn">Generate payment link and QR</button>
<div class="result" aria-live="polite"></div>
<div class="qr-box"></div>
<button type="button" class="btn ghost" data-copy-link>Copy payment link</button>
<button type="button" class="btn ghost" data-download-qr>Download QR PNG</button>
</form>""",
        "sections": [
            (
                "How a UPI payment link works",
                "<p>A UPI payment link is a standard address in the format upi://pay?pa=&amp;pn=&amp;am=&amp;cu=INR&amp;tn=, with your details filled into each parameter. When a customer taps it on a phone, their UPI app such as Google Pay, PhonePe or Paytm opens with your ID, name and amount already filled in, and they approve the payment with their PIN. The QR code contains exactly the same link, so it suits printed counters and posters. This tool runs in your browser and never sees or collects your UPI ID.</p>",
            ),
            (
                "What each link parameter means",
                "<p>Every part of the link has a job. This table explains the five parameters the generator fills in for you.</p>"
                "<table><thead><tr><th>Parameter</th><th>Meaning</th><th>Example</th></tr></thead><tbody>"
                "<tr><td>pa</td><td>Payee address, your UPI ID (VPA)</td><td>shop@okbank</td></tr>"
                "<tr><td>pn</td><td>Payee name shown to the customer</td><td>Example Shop</td></tr>"
                "<tr><td>am</td><td>Amount in rupees, if fixed</td><td>250.00</td></tr>"
                "<tr><td>cu</td><td>Currency, always INR for UPI</td><td>INR</td></tr>"
                "<tr><td>tn</td><td>Transaction note, such as an order number</td><td>Order 123</td></tr>"
                "</tbody></table>"
                "<p>Leave the amount empty if customers should type their own amount each time.</p>",
            ),
            (
                "Worked example: anatomy of a payment link",
                "<p>Using a clearly fake example UPI ID, a link for a 250 rupee order looks like this: upi://pay?pa=shop@okbank&amp;pn=Example%20Shop&amp;am=250.00&amp;cu=INR&amp;tn=Order%20123. The pa part sends money to shop@okbank, pn shows the name Example Shop, and am fixes the amount at 250.00 rupees. Spaces become %20 so apps can read the link correctly. The amount is fixed in the link, but the payer can usually edit it in their app, so a link is a request, not a guarantee of payment.</p>",
            ),
            (
                "Safety rules every shopkeeper should know",
                "<p>You never need to scan a QR code or enter your UPI PIN to receive money; entering your PIN only sends money out of your account. If a supposed customer asks you to scan a code or enter a PIN to accept a payment, it is a scam, so stop immediately. Before printing a QR code, test your link with a 1 rupee payment from another phone and confirm the money reaches your account and your correct name is displayed. Share links only from your own number or page.</p>",
            ),
        ],
        "faq": [
            (
                "Does the amount stay fixed when a customer opens the link?",
                "The amount is fixed in the link and appears prefilled in the customer's UPI app, but the payer can usually edit it before approving. Treat the link as a convenient payment request, not a guarantee of payment, and always confirm the received amount in your own account or app.",
            ),
            (
                "Which UPI apps can open this payment link?",
                "The link uses the standard UPI format, so it works with Google Pay, PhonePe, Paytm, BHIM and most bank UPI apps on Android and iPhone. On a computer without a UPI app, the link may not open, which is why the QR code is included for scanning with a phone.",
            ),
            (
                "Is it safe to share my UPI payment link publicly?",
                "Sharing a payment link or QR code only lets people send money to your UPI ID; it does not give them access to your account. The danger is the opposite direction: never scan a stranger's QR code or enter your PIN to supposedly receive money, because that sends money away.",
            ),
            (
                "Does this tool store my UPI ID or payment details?",
                "No. The link and QR code are generated entirely in your browser, and this tool never sees, sends or collects your UPI ID, name, amount or note. Nothing is uploaded to a server, so you can create links for your shop without creating an account or sharing details.",
            ),
            (
                "Why should I test the link with 1 rupee first?",
                "A 1 rupee test confirms that the UPI ID is typed correctly, your name displays as expected and the money lands in the right account. Catching a typing mistake this way is far cheaper than printing posters or sending links to customers with a wrong ID attached.",
            ),
        ],
        "related": [
            "qr-code-generator-for-whatsapp-link",
            "number-to-words-converter-rupees",
            "cooking-measurement-converter-cups-to-grams",
        ],
    },
    {
        "slug": "qr-code-generator-for-whatsapp-link",
        "keyword": "qr code generator for whatsapp link",
        "category": "Shop & payment tools",
        "title": "QR Code Generator for WhatsApp Link | ToolKaro",
        "meta": "Create a free WhatsApp QR code and wa.me link with a prefilled message for your shop, bio or visiting card. Customers tap or scan to start chatting instantly.",
        "h1": "QR Code Generator for WhatsApp Link",
        "intro": "Turn your WhatsApp number into a tappable link and a printable QR code, with an optional message already typed for the customer. Put it on your shop counter, Instagram bio or visiting card so people can start a chat without saving your number first.",
        "tool_html": """<form class="tool" data-tool="whatsapp" novalidate>
<label class="field">Country code
<input class="input" type="text" name="cc" value="91" inputmode="numeric" autocomplete="off">
</label>
<label class="field">WhatsApp number
<input class="input" type="tel" name="phone" placeholder="e.g. 9876543210" autocomplete="off">
</label>
<label class="field">Prefilled message (optional)
<textarea class="input" name="message" rows="3" placeholder="e.g. Hi, I want to place an order"></textarea>
</label>
<button type="button" class="btn">Generate WhatsApp link and QR</button>
<div class="result" aria-live="polite"></div>
<div class="qr-box"></div>
<button type="button" class="btn ghost" data-copy-link>Copy WhatsApp link</button>
<button type="button" class="btn ghost" data-download-qr>Download QR PNG</button>
</form>""",
        "sections": [
            (
                "How a WhatsApp QR code and link work",
                "<p>WhatsApp click-to-chat is an official WhatsApp feature that opens a chat with a number through a link in the format wa.me/&lt;countrycode+number&gt;?text=URL-encoded message. The number must contain digits only, with the country code first and no plus sign, spaces or dashes. This generator builds that link for you, encodes your prefilled message safely, and turns the same link into a QR code. Scanning the code or tapping the link opens WhatsApp with the chat ready, even if the customer has not saved your number.</p>",
            ),
            (
                "Best places to use your WhatsApp QR code",
                "<p>A WhatsApp QR code works anywhere customers already look. These are the most common uses for shops and small businesses.</p>"
                "<table><thead><tr><th>Use case</th><th>Where to place it</th><th>Suggested prefilled message</th></tr></thead><tbody>"
                "<tr><td>Shop orders</td><td>Counter, packaging, menu</td><td>Hi, I want to place an order</td></tr>"
                "<tr><td>Instagram sales</td><td>Bio link and story highlights</td><td>Hi, I saw your post and want details</td></tr>"
                "<tr><td>Visiting card</td><td>Back of the printed card</td><td>Hello, I got your card</td></tr>"
                "<tr><td>Delivery and support</td><td>Invoice, parcel label</td><td>Hi, I need help with my order</td></tr>"
                "</tbody></table>"
                "<p>A short, specific message tells you where each enquiry came from.</p>",
            ),
            (
                "Worked example with a sample number",
                "<p>Using the fake example number 919876543210, made from country code 91 and the sample mobile number 9876543210, the link becomes https://wa.me/919876543210?text=Hi%2C%20I%20want%20to%20order. The comma and spaces in the message are URL-encoded as %2C and %20 so WhatsApp reads them correctly. When a customer opens this link, the chat shows the message already typed in the box. It is only prefilled, not auto-sent; the customer can edit it and must press send themselves.</p>",
            ),
            (
                "Mistakes to avoid and a quick disclaimer",
                "<p>The most common mistake is adding a plus sign, spaces or a leading zero to the number, which breaks the wa.me link; use the country code followed directly by the mobile number, digits only. Test the QR code with a second phone before printing it on packaging or a signboard, and generate a fresh code if you change your WhatsApp number, because old printed codes keep pointing to the old number. ToolKaro is not affiliated with WhatsApp or Meta; this tool simply builds a standard click-to-chat link.</p>",
            ),
        ],
        "faq": [
            (
                "Does the customer need to save my number first?",
                "No. WhatsApp click-to-chat opens a conversation directly from the link or QR code, so customers can message you without saving your number in their contacts. This is why the code works well on shop counters, packaging and visiting cards where people will not stop to add a contact.",
            ),
            (
                "Is the prefilled message sent automatically?",
                "No, the message is only prefilled in the customer's typing box when the chat opens. The customer can read it, edit it or delete it, and nothing is sent until they press the send button themselves. This keeps the first message fully under the customer's control at all times.",
            ),
            (
                "What format should my WhatsApp number be in?",
                "Use your country code followed by your mobile number, digits only, with no plus sign, spaces, dashes or leading zero. For India that means 91 followed by the ten-digit number. The generator joins the country code and number for you and removes common formatting mistakes before building the link.",
            ),
            (
                "Does a WhatsApp QR code expire?",
                "The QR code itself does not expire, because it simply contains your wa.me link. It keeps working as long as the phone number stays active on WhatsApp. If you change your number, generate a new QR code and replace printed copies, since old codes still point to the previous number.",
            ),
            (
                "Can I use different messages for different places?",
                "Yes, and it is a smart way to track enquiries. Create one link with a counter message for your shop, another mentioning Instagram for your bio, and a third for visiting cards. When a customer sends the prefilled text, you immediately know which place they found you from.",
            ),
        ],
        "related": [
            "upi-payment-link-generator",
            "number-to-words-converter-rupees",
            "cooking-measurement-converter-cups-to-grams",
        ],
    },
]
