# Empire Math — shorts cortados do longo "Why Airlines Make More From Credit Cards Than Flying" (qua 16/12/2026).
# Fatos = os do longo (Delta FY2025 release, Reuters 13/03/2026, American 10-K/release FY2025, Nilson 2024, United/Cranky Flier 2020, Delta IR 2020, IdeaWorks via Reuters).
HEADER = "EMPIRE MATH · AIRLINE MONEY"
HOOK0 = ("$8.2B", "NOT FROM FLYING")
HOOKS = {
    "s1": ("$8.2B", "FROM A CARD"),
    "s4": ("$14B", "BORROWED ON MILES"),
}
TRACKS = [("Hep_Cats", 0), ("Local_Forecast_-_Elevator", 0), ("Wallpaper", 0), ("Carefree", 0), ("Life_of_Riley", 0), ("Breaktime", 0)]
TNAME = {k: k.replace("_-_", " - ").replace("_", " ") for k, _ in TRACKS}
END = (("end",), "Full breakdown on the channel. Do you have an airline credit card?")
SHORTS = [
("s1", "2026-12-16T22:00:00", "Amex Paid Delta $8.2 Billion Last Year. Here's Why.", "plane", [
 (("photo", "plane"), "Last year, a company that doesn't fly a single plane paid Delta eight point two billion dollars."),
 (("vs", "THE CREDIT CARD", "$8.2B", "THE AIRLINE'S PROFIT", "$5.8B", 1), "That's more than Delta's entire operating profit from flying, about five point eight billion."),
 (("chain", ["YOU SWIPE", "THE BANK EARNS", "THE BANK BUYS MILES", "DELTA GETS CASH"], 4), "Every time someone swipes a Delta Amex card, American Express buys miles from Delta. With real cash."),
 (("big", "MILES", "the airline prints them, the bank buys them"), "And a mile costs Delta almost nothing to create."),
 (("count", 0, 22.5, "$", "M", "AMEX PAYMENTS TO DELTA · PER DAY (OUR MATH)", "gold"), "That's about twenty two million dollars a day. Every day of the year."),
 (("big", "~14%", "of Delta's adjusted revenue, from one card partner"), "That one partnership was worth about fourteen percent of everything Delta brought in. Airlines still fly planes. But the real money machine is in your wallet."),
 END]),
("s2", "2026-12-17T14:00:00", "Every $100 You Swipe Quietly Pays an Airline", "cards", [
 (("receipt2", "WHERE YOUR $100 SWIPE GOES", [("THE STORE", "$98.43"), ("CARD & BANK FEES", "$1.57"), ("YOU PAY", "$100.00")], "AVERAGE U.S. FEE 2024 · NILSON (OUR MATH)"), "You buy a hundred dollars of groceries with a card. The store only keeps about ninety eight forty three."),
 (("count", 0, 187.2, "$", "B", "FEES PAID BY U.S. MERCHANTS · 2024 (NILSON)", "red"), "Across America, stores paid one hundred eighty seven billion dollars in card fees in twenty twenty four."),
 (("chain", ["THE STORE PAYS", "THE BANK EARNS", "THE BANK BUYS MILES", "THE AIRLINE GETS CASH"], 4), "A big slice goes to the bank that issued your card. If it's an airline card, the bank uses that money to buy miles from the airline."),
 (("chain", ["SWIPE FEES", "HIGHER SHELF PRICES", "EVERYONE PAYS", "EVEN CASH BUYERS"], 4), "And the store builds those fees into its prices. So even people paying cash help fund someone else's free flight."),
 (("big", "~1% OF GDP", "spent on Delta Amex cards, per Delta's CEO"), "How big is this? Delta's CEO says spending on its Amex cards is close to one percent of the entire U.S. economy. That's a lot of groceries turning into miles."),
 END]),
("s3", "2026-12-17T22:00:00", "71% of United's Miles Money Didn't Come From Flying", "cards", [
 (("count", 0, 5.3, "$", "B", "UNITED MILEAGEPLUS REVENUE · 2019", "gold"), "In twenty nineteen, United's MileagePlus program brought in five point three billion dollars."),
 (("dollar", "WHERE THE CASH CAME FROM · 2019", [("SOLD TO PARTNERS", 71, "gold"), ("FROM UNITED FLIGHTS", 29, "grey")]), "Seventy one percent of that cash came from selling miles to partners, mostly the credit card bank."),
 (("count", 0, 1.8, "$", "B", "MILEAGEPLUS PROFIT (EBITDA) · 2019", "emer"), "And the program made about one point eight billion dollars in profit, before interest, taxes and depreciation."),
 (("big", "THE SAME MILE", "is cash today, an empty seat tomorrow"), "The bank pays cash today. And when you redeem, you often fill a seat that might have flown empty anyway."),
 (("count", 0, 4.2, "$", "B", "DELTA REVENUE FROM AWARD TRAVEL · 2025", "gold"), "And it still counts as revenue. In twenty twenty five, Delta booked about four point two billion dollars from award travel alone. Sold once to the bank, counted again in the sky."),
 END]),
("s4", "2026-12-18T14:00:00", "Airlines Borrowed $14 Billion Against Your Miles", "plane2", [
 (("photo", "plane2"), "In twenty twenty, planes were parked and airlines were running out of cash."),
 (("count", 0, 5, "$", "B", "UNITED LOAN BACKED BY MILEAGEPLUS · 2020", "red"), "United borrowed five billion dollars. Not against its planes. Against its frequent flyer program."),
 (("count", 0, 9, "$", "B", "DELTA DEBT BACKED BY SKYMILES · 2020", "red"), "Then Delta raised nine billion dollars, backed by SkyMiles."),
 (("vs", "THE PLANES", "PARKED", "THE MILES", "$9B", 2), "Why? Because even with nobody flying, people kept swiping their cards, and banks kept buying miles."),
 (("big", "~$22B", "what United said MileagePlus was worth"), "United said its program alone was worth nearly twenty two billion dollars."),
 (("big", "THE LESSON", "the miles kept paying when the planes couldn't"), "In the worst crisis in airline history, the most valuable thing an airline owned wasn't a plane. It was your points."),
 END]),
("s5", "2026-12-18T22:00:00", "Airline Rewards Now Pay Back Half What They Did in 2019", "cabin", [
 (("big", "HALF", "the reward payback, vs. 2019 (IdeaWorks)"), "The value travelers get back from airline rewards has fallen by about half since twenty nineteen, according to IdeaWorks."),
 (("big", "THE CATCH", "the airline sets the price of a mile"), "Here's why. The airline creates the miles, and the airline decides what they're worth. It can change the price anytime."),
 (("vs", "NO CARD", "3 MILES", "CARDHOLDER", "6+ MILES", 2), "And the rules keep pushing you to the card. Since April, United members without its card earn three miles per dollar. Cardholders earn at least six."),
 (("vs", "CASH PRICE", "$300", "MILES NEEDED", "25,000", 0), "Want to see what a mile is worth? Divide the cash price by the miles. Three hundred dollars for twenty five thousand miles is about one point two cents a mile."),
 (("big", "NO INTEREST", "miles sitting in your account earn nothing"), "And while your miles wait, they earn nothing. The airline already has the cash."),
 END]),
("s6", "2026-12-19T14:00:00", "American Airlines Made $111M. Its Cards Brought In $6.2B.", "plane", [
 (("count", 0, 111, "$", "M", "AMERICAN AIRLINES NET INCOME · 2025", "red"), "American Airlines made one hundred eleven million dollars in net income last year."),
 (("count", 0, 6.2, "$", "B", "AMERICAN · CASH FROM CARD & PARTNERS · 2025", "gold"), "In the same year, it received about six point two billion dollars from its credit card and other partners."),
 (("vs", "CARD & PARTNER CASH", "$6.2B", "NET INCOME", "$111M", 1), "That's more than fifty times its profit for the entire year."),
 (("big", "A BANK", "with wings"), "Big U.S. airlines still fly planes. But a huge part of the money now comes from your wallet, every time you swipe."),
 (("vs", "THE CREDIT CARD", "$8.2B", "THE AIRLINE'S PROFIT", "$5.8B", 1), "Delta is the same story. Last year, American Express paid it eight point two billion dollars. Its operating profit from the whole airline was about five point eight."),
 END]),
]
