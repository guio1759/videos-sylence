# Empire Math #2 — Gift cards / breakage (formato B, como o dinheiro funciona) · qua 09/12/2026 21:00
# CAPS: (id, trilha, offset, [(cena, texto)])
TITLE = "Starbucks Makes $200 Million a Year From Coffee Nobody Drinks"
CHNAME = {"c0": "", "c1": "THE DRAWER", "c2": "THE FREE LOAN", "c3": "BREAKAGE", "c4": "THE UPSELL", "c5": "THE REAL MATH"}
BGPH = ["mall", "g2", "sb", "g1"]
MUSIC = {"Hidden_Agenda": "Hidden Agenda", "Lightless_Dawn": "Lightless Dawn", "Spy_Glass": "Spy Glass", "Cool_Vibes": "Cool Vibes"}
PHOTOS = dict(g1="cc_05fdaff0.jpg", g2="cc_c9b0c849.jpg", g3="cc_6b37abc0.jpg", sb="cc_03bf1639.jpg", mall="cc_6202dcf9.jpg", drawer="cc_2d175e51.jpg")
END_Q = "What should we break down next?"
NEG = ("BUT", "NEVER", "BREAKAGE", "UNCLAIMED")

CAPS = [
("c0", "Hidden_Agenda", 0, [
 (("photo", "g1"), "Somewhere in your house, there's probably a pile like this one. A few gift cards. A little money left on each. Nothing anyone really thinks about."),
 (("count", 0, 222.4, "$", "M", "STARBUCKS · GIFT CARD BREAKAGE · FISCAL 2025", "gold"), "Last year, Starbucks turned that kind of forgotten money into two hundred twenty-two million dollars of revenue."),
 (("big", "$0", "of coffee brewed for it"), "No coffee brewed. No cup handed over. No barista paid to make anything."),
 (("gcard", "UNUSED BALANCE", 25, 25, "paid for, and never spent"), "Just money people paid for, and never came back to use."),
 (("count", 0, 29, "$", "B", "SPENT ON GIFT CARDS · ONE HOLIDAY SEASON (NRF)", "gold"), "This time of year, Americans spend close to thirty billion dollars on gift cards. It feels like the most harmless present in the world."),
 (("big", "WHO WINS?", "follow one $50 gift card"), "But follow a single fifty-dollar gift card, from the rack at the store to the day it's finally spent, or forgotten, and something strange shows up. The company that sold it can win in three different ways. And only one of them involves actually selling you something."),
 (("chain", ["THE FLOAT", "THE BREAKAGE", "THE UPSELL"], 3), "The float. The breakage. And the upsell. Let's follow the money."),
]),
("c1", "Lightless_Dawn", 0, [
 (("chap", "1", "THE DRAWER"), "Chapter one. The drawer."),
 (("people", 43, "U.S. ADULTS WITH AN UNUSED GIFT CARD, VOUCHER OR STORE CREDIT", "Bankrate / YouGov, 2024"), "Start with you. In a 2024 Bankrate survey, forty-three percent of American adults said they had at least one unused gift card, voucher, or store credit."),
 (("count", 0, 244, "$", "", "AVERAGE UNUSED BALANCE PER PERSON · 2024", "gold"), "The average amount sitting on them? Two hundred forty-four dollars per person."),
 (("bars2", "AVERAGE UNUSED BALANCE PER PERSON (BANKRATE)", [("2021", 116), ("2022", 175), ("2023", 187), ("2024", 244)], "$#", 3), "And that number keeps climbing. A hundred sixteen dollars in 2021. Then a hundred seventy-five. Then a hundred eighty-seven. Then two hundred forty-four."),
 (("receipt2", "HOW PEOPLE LOST IT", [("THE CARD EXPIRED", "20%"), ("THEY LOST THE CARD", "17%"), ("THE STORE CLOSED FIRST", "12%")], "34% HAVE LOST MONEY ON A GIFT CARD"), "About a third of people say they've already lost money on a gift card. Twenty percent let one expire. Seventeen percent simply lost the card. And twelve percent watched the store close before they could use it."),
 (("big", "57%", "held an unused card for over a year (Bankrate, 2020)"), "And these cards don't sit for a week. In an earlier Bankrate survey, fifty-seven percent of people with unused cards had been holding at least one for more than a year. Very often, it's a card for a store they simply never go to."),
 (("big", "$11B – $27B", "our estimate: money sitting in America's drawers"), "So how much money is out there? Here's our own back-of-the-envelope math. Forty-three percent of American adults is roughly a hundred and ten million people. Multiply by the typical balance of a hundred dollars, and you get around eleven billion dollars. Use the average instead, and it's closer to twenty-seven billion."),
 (("vs", "MEDIAN", "$100", "AVERAGE", "$244", 0), "Either way, that's billions of dollars of real money that has already left people's bank accounts."),
 (("big", "BUT", "the money didn't disappear"), "But here's the thing. That money didn't disappear. It's sitting somewhere. And to see where, we need to walk around to the other side of the counter."),
]),
("c2", "Spy_Glass", 0, [
 (("chap", "2", "THE FREE LOAN"), "Chapter two. The free loan."),
 (("gcard", "LOADED TODAY", 0, 50, "the store gets the cash right now"), "When you buy a fifty-dollar gift card, the store gets fifty dollars in cash. Immediately."),
 (("big", "$0", "of product delivered so far"), "But it hasn't sold anything yet. No sweater. No coffee. No video game. The real sale only happens later, when somebody redeems the card."),
 (("ledger", "WE OWE YOU", "REVENUE", 50, 0, "on the books: a debt, not a sale"), "So in accounting terms, that fifty dollars isn't revenue. It's a debt. The company owes you a product, and it records your card as a liability."),
 (("big", "0%", "interest on the loan you just gave them"), "Think about what that really means. You just lent a corporation fifty dollars. No interest. No collateral. And no due date that you control."),
 (("photo", "sb"), "Now scale that up. Starbucks runs one of the biggest stored-value programs on the planet. Gift cards, plus the money people preload into the Starbucks app to pay for their drinks."),
 (("gcard", "STORED VALUE", 50, 4.75, "reload a chunk, spend it down a drink at a time"), "People load money in chunks, then spend it down a few dollars per drink. Which means that at any given moment, a huge amount of customer money is just sitting there, waiting."),
 (("count", 0, 15.2, "$", "B", "LOADED ON STARBUCKS CARDS & APP · FISCAL 2025", "gold"), "In fiscal 2025, customers loaded about fifteen point two billion dollars onto Starbucks cards and the app."),
 (("count", 0, 1.75, "$", "B", "STILL UNSPENT · SEPTEMBER 28, 2025", "gold"), "And when that year closed, about one point seven five billion dollars of it was still sitting there. Money customers had already handed over, for coffee they hadn't ordered yet."),
 (("big", "$50M+", "a year, if that cash earned just 3% (our math)"), "That money costs Starbucks nothing to hold. Just for perspective, if a pile that size earned only three percent a year, that's more than fifty million dollars. That's our math, not a number Starbucks reports. But it shows why companies love money that shows up early."),
 (("chain", ["YOU PAY TODAY", "THEY HOLD THE CASH", "YOU SPEND IT LATER", "OR NEVER"], 4), "You pay today. They hold the cash. You spend it later. Or, sometimes, you never do."),
 (("big", "NEVER", "and that's where the real money is"), "And that last word, never, is where things get interesting."),
]),
("c3", "Hidden_Agenda", 60, [
 (("chap", "3", "BREAKAGE"), "Chapter three. Breakage."),
 (("big", "BREAKAGE", "the industry's word for money nobody spends"), "The industry has a name for gift card money that never gets spent. They call it breakage."),
 (("ledger", "WE OWE YOU", "REVENUE", 50, 50, "the debt quietly becomes income"), "Remember, an unused card sits on the books as a debt. But companies track, very carefully, how many cards never get fully used. And once they can reliably predict that a slice of that money is never coming back, accounting rules let them turn that slice of the debt into revenue."),
 (("quote", "Based on historical redemption rates, a portion of stored value cards is not expected to be redeemed.", "Starbucks, fiscal 2025 annual report (Form 10-K)"), "Starbucks says it plainly in its annual report. Based on historical redemption rates, a portion of stored value cards is not expected to be redeemed."),
 (("chain", ["WHEN THE CARD WAS LOADED", "HOW IT WAS LOADED", "WHICH MARKET", "HOW FAST CARDS GET USED"], 4), "And it isn't a random guess. The company says it estimates those rates market by market, based on when and how cards are activated and reloaded. Then it books the breakage gradually, in step with the cards that do get used."),
 (("bars2", "STARBUCKS BREAKAGE REVENUE ($ MILLIONS, FISCAL YEARS)", [("2022", 212), ("2023", 215), ("2024", 208), ("2025", 222)], "$#M", 3), "And the numbers are remarkably steady. About two hundred twelve million dollars in fiscal 2022. Two hundred fifteen in 2023. Two hundred eight in 2024. Two hundred twenty-two in 2025."),
 (("dollar", "OF EVERY $1 LOADED IN FISCAL 2025", [("REDEEMED", 98.5, "emer"), ("NEVER SPENT", 1.5, "gold")]), "Now here's the part that surprised us. Compared with the fifteen billion dollars customers loaded, breakage is tiny. Roughly one and a half cents of every dollar."),
 (("count", 0, 609, "$", "K", "PER DAY · FROM COFFEE NOBODY DRANK (OUR MATH)", "gold"), "But one and a half cents on fifteen billion dollars works out to more than six hundred thousand dollars a day. Or, in coffee math, more than forty million five-dollar drinks that were paid for, and never poured."),
 (("big", "NO COST", "no beans · no milk · no barista"), "And unlike a real latte, breakage comes with almost no cost attached. No beans. No milk. No barista's time. It's about as close to pure profit as revenue gets."),
 (("tl", [("2009", "CARD Act passes"), ("2010", "5-year minimum"), ("TODAY", "plus state laws")], 3), "Lawmakers did notice. Under the federal CARD Act of 2009, since August 2010, most gift cards can't expire for at least five years. And inactivity fees are only allowed after a full year without use, no more than one per month."),
 (("big", "UNCLAIMED", "in some states, the state gets a cut"), "Some states go further. Under unclaimed property laws, part of that forgotten money can be sent to the state instead of staying with the company. Starbucks even says its estimates account for payments to government agencies under those laws, where they apply."),
 (("big", "BUT", "breakage isn't even the best part"), "But for a lot of retailers, breakage isn't actually the best part of a gift card. The best part is what happens when you do use it."),
]),
("c4", "Cool_Vibes", 0, [
 (("chap", "4", "THE UPSELL"), "Chapter four. The upsell."),
 (("gcard", "BALANCE", 50, 50, "you walk in with $50 of 'free' money"), "Picture it. You walk into a store with a fifty-dollar gift card. It feels like free money. And free money changes how people shop."),
 (("receipt2", "YOUR CART", [("THE THING YOU CAME FOR", "$50.00"), ("THE ONE YOU ALSO LIKED", "$39.00"), ("SALES TAX", "$7.12"), ("GIFT CARD", "-$50.00")], "YOU PAY: $46.12"), "You find the thing you came for. Then you notice something else. The card covers fifty dollars, and you happily pay the rest yourself."),
 (("count", 0, 59, "$", "", "AVERAGE SPENT ABOVE THE CARD'S VALUE (FIRST DATA, 2018)", "gold"), "That isn't just a hunch. A 2018 study by the payments company First Data found that people spent, on average, fifty-nine dollars more than the value of the gift card they were using."),
 (("photo", "g2"), "Retailers know this. That's why gift cards sit right by the register in December, and why so many stores throw in a bonus card when you buy one."),
 (("chain", ["GIFT CARD", "NEW CUSTOMER", "BIGGER BASKET", "FULL-PRICE SALE"], 4), "For the store, that's the dream. The card brings in a customer who might never have walked in, and that customer walks out with a bigger basket than the card itself."),
 (("vs", "FACE VALUE", "$50", "RESALE", "$35–$40", 2), "And if you try to escape all this by selling the card? Resale sites typically pay somewhere around seventy to eighty cents on the dollar. Even the exit costs you money."),
 (("gcard", "LEFT OVER", 3.17, 3.17, "too small to bother, too big to throw away", "INTO THE DRAWER"), "Then there's the last little trick. Nobody designs it on purpose, but everybody selling gift cards benefits from it. The leftover balance. Three dollars and seventeen cents. Too small to go back for. Too big to throw away. So it goes into the drawer."),
 (("photo", "g1"), "And we're right back where we started."),
]),
("c5", "Lightless_Dawn", 40, [
 (("chap", "5", "THE REAL MATH"), "Chapter five. The real math."),
 (("receipt2", "ONE $50 GIFT CARD · HOW THE STORE WINS", [("THE FLOAT", "CASH EARLY"), ("THE BREAKAGE", "UNSPENT $"), ("THE UPSELL", "+$59 AVG"), ("THE RESALE", "-20 TO 30%")], "THE STORE CAN WIN EVEN IF IT SELLS NOTHING"), "So let's add it up. One fifty-dollar gift card can pay the company before it sells anything. It can turn into nearly pure revenue if it's forgotten. It can pull in a bigger purchase when it is used. And it loses value the moment you try to cash it out."),
 (("big", "NOT A SCAM", "legal, disclosed, and very good math for one side"), "None of this is a scam. It's legal. It's disclosed right there in the annual reports. And a gift card is still a perfectly nice thing to give someone you love."),
 (("big", "THE LESSON", "money you've already paid is money you've lent"), "But it's worth seeing the deal clearly. Every gift card is a small, interest-free loan to a company. And the company is quietly betting that some of it never comes back. Most of the time, that bet pays off."),
 (("big", "WHO HOLDS THE RISK?", "you do, from the moment you pay"), "And notice who carries the risk. If the store closes, your card can become worthless. If you lose it, the balance is usually gone. The company, meanwhile, already has the cash."),
 (("photo", "mall"), "This holiday season, Americans will load billions more dollars onto little plastic cards."),
 (("big", "THE DRAWER", "whatever's in there is still your money"), "So whatever is sitting in your drawer right now is still your money. The only question is who ends up keeping it."),
 (("big", "YOUR TURN", "what's the oldest gift card you still have?"), "Tell us in the comments. What's the oldest gift card you still have, and how much is left on it?"),
]),
]
