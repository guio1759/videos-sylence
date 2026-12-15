# Empire Math #5 — formato B (como o dinheiro funciona) · qua 16/12/2026 21:00
# "Why Airlines Make More From Credit Cards Than Flying"
# Fontes: Delta Q4/FY2025 release (13/01/2026: Amex US$ 8,2 bi +11%, lucro operacional ajustado US$ 5,804 bi, receita ajustada US$ 58,3 bi,
# 200 mi clientes, >1 mi cartões novos, loyalty travel awards US$ 4,237 bi); Reuters/Investing.com 13/03/2026 (Delta ~14% da receita ajustada e
# ~1,4x o lucro operacional; American US$ 6,2 bi ~4x; IdeaWorks: "payback" caiu ~metade desde 2019; United 3 vs 6 milhas desde 02/04/2026);
# American 10-K 2025 (US$ 6,2 bi) e release FY2025 (lucro líquido US$ 111 mi); Fortune 03/04/2026 e View from the Wing (gasto ~1% do PIB dos EUA);
# One Mile at a Time 02/04/2019 (US$ 3,4 bi em 2018, renovação até 2029); Skift 15/06/2020 e Cranky Flier 23/06/2020 (United: empréstimo
# de US$ 5 bi garantido pelo MileagePlus, programa avaliado em ~US$ 22 bi; 2019: US$ 5,3 bi de receita, US$ 1,8 bi EBITDA, 71% de venda de
# milhas a terceiros); Delta IR 17/09/2020 (US$ 9 bi garantidos pelo SkyMiles); Nilson Report mar/2025 (US$ 187,2 bi em taxas, US$ 11,903 tri).
TITLE = "Why Airlines Make More From Credit Cards Than Flying"
CHNAME = {"c0": "", "c1": "THE SWIPE", "c2": "SELLING MILES", "c3": "THE COLLATERAL", "c4": "WHO REALLY PAYS", "c5": "THE BANK WITH WINGS"}
BGPH = ["plane", "cabin", "cards"]
MUSIC = {"Bass_Walker": "Bass Walker", "Opportunity_Walks": "Opportunity Walks", "Pamgaea": "Pamgaea", "Cut_and_Run": "Cut and Run",
         "Vibing_Over_Venus": "Vibing Over Venus", "Easy_Lemon": "Easy Lemon"}
PHOTOS = {k: k + ".jpg" for k in ("plane", "plane2", "cabin", "bastian", "cards", "terminal")}
SCENE_BG = {"AMERICAN EXPRESS PAYMENTS TO DELTA · 2025": "cards", "NOT TICKETS": "plane2", "1.4X": "plane",
            "DELTA OPERATING PROFIT · 2025 (ADJUSTED)": "plane", "~1% OF GDP": "cards", "THE SAME MILE": "cabin",
            "COLLATERAL": "plane2", "~$22B": "plane2", "$9B": "plane", "$41": "cabin", "YOU": "cards"}
HOOK0 = ("$8.2B", "NOT FROM FLYING")
END_Q = "Do you have an airline credit card? Tell us which one."
NEG = ("BUT", "NOT TICKETS", "WAIT", "THE CATCH", "HALF")

CAPS = [
("c0", "Bass_Walker", 0, [
 (("photo", "plane"), "This is a Delta Air Lines jet. Last year, Delta flew more than two hundred million people."),
 (("count", 0, 8.2, "$", "B", "AMERICAN EXPRESS PAYMENTS TO DELTA · 2025", "gold"), "And last year, one company that doesn't fly a single plane paid Delta eight point two billion dollars."),
 (("count", 0, 5.8, "$", "B", "DELTA OPERATING PROFIT · 2025 (ADJUSTED)", "emer"), "Now look at what Delta actually earned from running the whole airline. About five point eight billion dollars in operating profit."),
 (("vs", "THE CREDIT CARD", "$8.2B", "THE AIRLINE'S PROFIT", "$5.8B", 1), "So the cash from a credit card partner was bigger than the profit from flying planes. About one point four times bigger."),
 (("big", "~14%", "of Delta's adjusted revenue came from Amex (2025)"), "That single partnership was worth about fourteen percent of all the revenue Delta brought in for the year. From a company whose name isn't even on the plane."),
 (("big", "NOT TICKETS", "the money isn't in the seat you bought"), "And Delta isn't some strange exception. Across America, the biggest airlines have quietly become something else."),
 (("big", "A BANK", "with wings"), "They still fly planes. But a huge part of the money comes from your wallet, every time you buy groceries, gas, or a coffee."),
 (("chain", ["THE SWIPE", "THE MILES", "THE COLLATERAL", "WHO PAYS"], 4), "So let's follow one swipe of a card, and see who earns every cent. Because the most surprising part isn't who gets paid. It's who pays."),
]),
("c1", "Opportunity_Walks", 0, [
 (("chap", "1", "THE SWIPE"), "Chapter one. The swipe."),
 (("photo", "cards"), "Imagine you buy a hundred dollars of groceries with an airline credit card."),
 (("receipt2", "WHERE YOUR $100 SWIPE GOES", [("THE GROCERY STORE", "$98.43"), ("CARD & BANK FEES", "$1.57"), ("YOU PAY", "$100.00")], "AVERAGE U.S. FEE 2024 · NILSON REPORT (OUR MATH)"), "You pay a hundred dollars. But the store doesn't keep a hundred. On average, about a dollar and a half disappears in card fees before the store sees the money."),
 (("count", 0, 187.2, "$", "B", "FEES PAID BY U.S. MERCHANTS · 2024 (NILSON)", "red"), "Add that up across the country, and American merchants paid more than one hundred eighty seven billion dollars in card processing fees in twenty twenty four."),
 (("chain", ["THE STORE PAYS", "THE BANK EARNS", "THE BANK BUYS MILES", "THE AIRLINE GETS CASH"], 4), "A big slice of those fees goes to the bank that issued your card. And when the card has an airline logo on it, the bank uses part of that money to buy something from the airline. Miles."),
 (("big", "MILES", "the airline prints them, the bank buys them"), "Here's the trick. A mile is something the airline creates out of thin air. It costs almost nothing to make. And the banks buy billions of them, with real cash, to reward you for swiping."),
 (("tl", [("2018", "$3.4B"), ("2023", "~$7B GOAL"), ("2025", "$8.2B")], 3), "In twenty eighteen, Delta's partnership with American Express was worth about three point four billion dollars. When they renewed the deal through twenty twenty nine, Delta hoped to roughly double it. By twenty twenty five, it was eight point two billion."),
 (("big", "~1% OF GDP", "spent on Delta Amex cards, per Ed Bastian"), "Delta's CEO, Ed Bastian, has said that spending on Delta's Amex cards is close to one percent of the entire U.S. economy."),
 (("photo", "bastian"), "And it keeps growing. Delta signed up more than a million new cardholders in twenty twenty five, for the fourth year in a row."),
 (("big", "BUT", "why would a bank pay that much?"), "But why would a bank hand billions of dollars to an airline, just for points? Because for the bank, it's a great deal too. And for the airline, it's even better."),

]),
("c2", "Pamgaea", 0, [
 (("chap", "2", "SELLING MILES"), "Chapter two. Selling miles."),
 (("photo", "cards"), "For the bank, the airline logo is the best salesperson it has. People who love an airline will put everything on that card. Rent, groceries, vacations."),
 (("chain", ["MORE SPENDING", "MORE FEES", "ANNUAL FEES", "INTEREST"], 4), "More spending means more fees from stores. Many of these cards also charge an annual fee. And when people carry a balance, the bank earns interest on top."),
 (("big", "THE AIRLINE", "sells the same thing twice"), "Now look at it from the airline's side. It sells miles to the bank for cash today. And it only has to deliver something when you finally redeem them, often years later."),
 (("receipt2", "A HYPOTHETICAL BATCH OF MILES", [("MILES SOLD TO THE BANK", "100,000"), ("PRICE PER MILE (ASSUMED)", "1.5 CENTS"), ("CASH TO THE AIRLINE TODAY", "$1,500")], "AIRLINES DON'T PUBLISH THE REAL PRICE · OUR EXAMPLE"), "Let's use a simple example. Airlines don't publish what banks pay per mile, so imagine a bank buys one hundred thousand miles at one and a half cents each. That's fifteen hundred dollars, in cash, today."),
 (("chain", ["CASH TODAY", "MILES SIT IN ACCOUNTS", "SOME EXPIRE OR GO UNUSED", "THE REST BECOME SEATS"], 4), "Those miles then sit in people's accounts for months or years. Some are never used at all. And the ones that are used usually turn into seats on flights that weren't full."),
 (("count", 0, 5.3, "$", "B", "UNITED MILEAGEPLUS REVENUE · 2019", "gold"), "In twenty twenty, United did something airlines almost never do. It opened up its loyalty program's numbers. In twenty nineteen, MileagePlus brought in five point three billion dollars."),
 (("dollar", "WHERE UNITED'S MILEAGEPLUS CASH CAME FROM · 2019", [("SOLD TO PARTNERS", 71, "gold"), ("FROM UNITED FLIGHTS", 29, "grey")]), "Seventy one percent of that cash came from selling miles to outside partners, mostly the credit card bank. Not from people flying."),
 (("big", "71%", "of the program's cash came from outside partners"), "Read that again. Most of the money in an airline's loyalty program doesn't come from flying. It comes from people who are shopping on the ground."),
 (("count", 0, 1.8, "$", "B", "MILEAGEPLUS PROFIT (EBITDA) · 2019", "emer"), "And the program alone made about one point eight billion dollars in profit, before interest, taxes and depreciation."),
 (("big", "THE SAME MILE", "is cash today, an empty seat tomorrow"), "When you finally use those miles, the airline usually puts you in a seat that might have flown empty anyway. The seat was going to take off either way."),
 (("count", 0, 4.2, "$", "B", "DELTA REVENUE FROM AWARD TRAVEL · 2025", "gold"), "And it still counts as revenue. In twenty twenty five, Delta booked about four point two billion dollars of passenger revenue from award travel alone."),
 (("big", "WAIT", "how much is a loyalty program worth?"), "So how much is a machine like that actually worth? In twenty twenty, during the worst crisis in airline history, we found out."),
]),
("c3", "Cut_and_Run", 0, [
 (("chap", "3", "THE COLLATERAL"), "Chapter three. The collateral."),
 (("photo", "plane2"), "In the spring of twenty twenty, planes were parked across the country. Airlines were burning millions of dollars every single day. They needed cash, and fast."),
 (("big", "COLLATERAL", "what do you pledge when planes are worthless?"), "To borrow money, you need to pledge something valuable. But who wants parked airplanes in the middle of a pandemic?"),
 (("chain", ["NO PASSENGERS", "NO TICKET CASH", "STILL SWIPING", "STILL BUYING MILES"], 4), "But one part of the business never stopped. Passengers disappeared, ticket sales collapsed, but people at home were still using their cards. And every swipe still meant miles, bought with real money."),
 (("count", 0, 5, "$", "B", "UNITED LOAN BACKED BY MILEAGEPLUS · JUNE 2020", "red"), "United's answer was its frequent flyer program. It borrowed five billion dollars, using MileagePlus as collateral."),
 (("big", "~$22B", "what United said MileagePlus was worth"), "And United said the program on its own was worth nearly twenty two billion dollars."),
 (("count", 0, 9, "$", "B", "DELTA DEBT BACKED BY SKYMILES · SEPT 2020", "red"), "A few months later, Delta did the same thing with SkyMiles, and raised nine billion dollars. It was one of the biggest debt deals in airline history."),
 (("vs", "THE PLANES", "PARKED", "THE MILES", "$9B", 2), "Think about that. In the middle of the crisis, with the planes parked, lenders were happy to lend billions against the points."),
 (("big", "THE LESSON", "the program kept the airline alive"), "Because even with no one flying, people kept swiping. And the banks kept buying miles. The loyalty program kept paying when the airline couldn't."),
 (("big", "BUT", "someone has to pay for all of this"), "But all of this money has to come from somewhere. And this is the part almost nobody notices."),
]),
("c4", "Vibing_Over_Venus", 0, [
 (("chap", "4", "WHO REALLY PAYS"), "Chapter four. Who really pays."),
 (("photo", "cards"), "Remember the fee the store pays when you swipe? The store doesn't just eat that cost."),
 (("chain", ["SWIPE FEES", "HIGHER SHELF PRICES", "EVERYONE PAYS", "EVEN CASH BUYERS"], 4), "It builds it into its prices. For everyone. The person paying with cash or a basic debit card pays the same shelf price as the person earning miles."),
 (("big", "YOU", "may be funding someone else's flight"), "So in a quiet way, people without rewards cards help pay for the free flights of people who have them."),
 (("big", "THE CATCH", "miles are worth less every year"), "And the people who do collect miles have their own problem. The airline controls the price of a mile, and it can change that price whenever it wants."),
 (("big", "HALF", "the reward payback, vs. 2019 (IdeaWorks)"), "The consulting firm IdeaWorks found that the value travelers get back from airline rewards has fallen by about half since twenty nineteen."),
 (("vs", "NO CARD", "3 MILES", "CARDHOLDER", "6+ MILES", 2), "And the rules keep pushing you toward the card. Since April twenty twenty six, United members without its credit card earn three miles per dollar on most tickets. Cardholders earn at least six."),
 (("big", "NO INTEREST", "miles sitting in your account earn nothing"), "And while your miles sit there waiting, they don't earn interest. The airline already has the cash. You have a promise, and the airline decides what that promise is worth."),
 (("count", 0, 6.2, "$", "B", "AMERICAN AIRLINES · CASH FROM CARD & PARTNERS · 2025", "gold"), "American Airlines shows how important this has become. In twenty twenty five, it received about six point two billion dollars from its credit card and other partners."),
 (("count", 0, 111, "$", "M", "AMERICAN AIRLINES NET INCOME · 2025", "red"), "Its net income for the entire year was one hundred eleven million dollars. Without the card money, the airline business on its own would look very different."),
 (("big", "BUT", "is it a bad deal for you?"), "So is all of this a scam? Not exactly. And this is where it gets interesting."),
]),
("c5", "Easy_Lemon", 0, [
 (("chap", "5", "THE BANK WITH WINGS"), "Chapter five. The bank with wings."),
 (("chain", ["PRINT MILES", "SELL TO BANK", "YOU SPEND", "YOU COME BACK"], 4), "Here's the whole machine. The airline prints miles. The bank buys them. You spend to earn them. And then you keep choosing that airline, because that's where your miles are."),
 (("count", 0, 22.5, "$", "M", "AMEX PAYMENTS TO DELTA · PER DAY · 2025 (OUR MATH)", "gold"), "For Delta, that works out to roughly twenty two million dollars a day from American Express. Every day of the year. Rain, storms, or cancellations."),
 (("big", "$41", "Amex cash per Delta customer, 2025 (our math)"), "Spread across more than two hundred million customers, that's about forty one dollars per passenger. Before anyone buys a ticket."),
 (("photo", "cabin"), "That steady money is why airlines can survive fuel spikes and price wars that would sink most businesses. The planes are where the costs are. The cards are where the margin is."),
 (("vs", "YOU GET", "MILES & PERKS", "THE AIRLINE GETS", "CASH NOW", 0), "For travelers, it can still be worth it. You get miles and perks. The airline gets cash today, and a customer who keeps coming back."),
 (("vs", "CASH PRICE", "$300", "MILES NEEDED", "25,000", 0), "If you're curious, there's a simple way to see what a mile is worth to you. Take the cash price of a flight and divide it by the miles it costs. A three hundred dollar flight that costs twenty five thousand miles values each mile at about one point two cents. Every flight is different, and that's exactly the point."),
 (("big", "WATCH THIS", "how much is your mile worth today?"), "But next time an airline changes its rewards rules, or a card offer shows up at thirty thousand feet, you'll know what's really going on. You're not just a passenger. You're part of the business model."),
 (("photo", "plane"), "Airlines used to make money moving people from one city to another. Today, a lot of it comes from moving money from your wallet to a bank, and from the bank to the airline."),
 (("big", "YOUR TURN", "do you have an airline credit card?"), "So tell us in the comments. Do you have an airline credit card? And has it ever actually paid off for you?"),
]),
]

if __name__ == "__main__":
    import re
    n = sum(len(re.findall(r"[A-Za-z']+", t)) for _, _, _, ss in CAPS for _, t in ss)
    print("palavras", n)
