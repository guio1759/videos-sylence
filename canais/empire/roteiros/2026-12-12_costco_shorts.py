# Empire Math — shorts cortados do longo Costco (sáb 12/12/2026). s1 = piloto já agendado (sáb 22:00); s2–s8 feitos em 10/12/2026.
# Fatos = os do longo (Costco 10-K/press FY2025, NPR 2024, Fortune 2024, Wikipedia "Costco hot dog", CBS/ABC 2024, Fox Business/WTOP 2019).
HEADER = "EMPIRE MATH · COSTCO"
HOOK0 = ("$1.50", "SINCE 1984")
HOOKS = {
    "s1": ("$1.50", "SINCE 1984"),
    "s2": ("$4.99", "SINCE 2009"),
    "s6": ("$1 LOSS", "PER HOT DOG?"),
}
TRACKS = [("Sneaky_Snitch", 8), ("Thinking_Music", 0), ("Fretless", 0), ("Daily_Beetle", 0), ("Bossa_Antigua", 0), ("Funky_Chunk", 0), ("Groove_Grove", 0), ("Off_to_Osaka", 0)]
TNAME = {k: k.replace("_", " ") for k, _ in TRACKS}
END = (("end",), "Full breakdown on the channel. Would you pay sixty five dollars a year?")
SHORTS = [
("s1", "2026-12-12T22:00:00", "Costco Will Never Raise This Hot Dog. Here's Why.", "hotdog", [
 (("photo", "hotdog"), "Costco has sold this hot dog and soda for a dollar fifty since nineteen eighty four."),
 (("count", 1.50, 4.40, "$", "", "THE SAME COMBO, ADJUSTED FOR INFLATION", "red"), "With inflation, it should cost about four dollars and forty cents."),
 (("photo", "sinegal"), "When a CEO suggested raising it, co-founder Jim Sinegal had one answer."),
 (("quote", "If you raise the effing hot dog, I will kill you. Figure it out.", "Jim Sinegal, as recalled by Craig Jelinek"), "If you raise the effing hot dog, I will kill you. Figure it out."),
 (("count", 0, 5.3, "$", "B", "COSTCO MEMBERSHIP FEES · FISCAL 2025", "gold"), "Because Costco doesn't really make its money on food. Last year it collected five point three billion dollars in membership fees."),
 (("big", "~2/3", "of Costco's entire profit (our math)"), "That's about two thirds of its entire profit, before anyone buys a thing."),
 (("big", "THE DOOR", "the hot dog sells the membership"), "The hot dog isn't the product. It's the reason the door feels like a bargain."),
 END]),
("s2", "2026-12-13T14:00:00", "Costco Loses Millions on This $4.99 Chicken. On Purpose.", "chicken", [
 (("photo", "chicken"), "This rotisserie chicken has cost four ninety nine at Costco since two thousand nine."),
 (("count", 0, 40, "$", "M", "MARGIN COSTCO SAID IT WOULD GIVE UP · PER YEAR (2015)", "red"), "In twenty fifteen, Costco said it was willing to give up thirty to forty million dollars a year in margin, just to keep that price."),
 (("big", "THE BACK", "where Costco puts the chickens"), "And look where the chickens are. At the very back of the store."),
 (("chain", ["ENTRANCE", "TVS & JEWELRY", "SNACKS & BULK", "THE CHICKEN"], 4), "To grab a five dollar chicken, you walk past TVs, jewelry and giant bags of snacks."),
 (("big", "SAME TRICK", "as the $1.50 hot dog"), "It's the same trick as the dollar fifty hot dog. A famous price that never moves."),
 (("count", 0, 5.3, "$", "B", "MEMBERSHIP FEES · FISCAL 2025", "gold"), "Because the real money is the card you show at the door. Five point three billion dollars a year in fees."),
 END]),
("s3", "2026-12-13T22:00:00", "Costco Keeps Just 3 Cents of Every Dollar You Spend", "hotdog", [
 (("big", "3 CENTS", "Costco profit per $1 of sales (our math)"), "Spend a hundred dollars at Costco, and the company keeps about three dollars."),
 (("count", 0, 269.9, "$", "B", "COSTCO NET SALES · FISCAL 2025", "gold"), "In fiscal twenty twenty five, Costco sold almost two hundred seventy billion dollars of merchandise."),
 (("count", 0, 8.1, "$", "B", "NET INCOME · FISCAL 2025", "emer"), "Its profit for the whole year? About eight point one billion."),
 (("dollar", "EVERY $1 COSTCO SELLS · FY2025", [("COSTS & TAXES", 97, "grey"), ("PROFIT", 3, "gold")]), "That's roughly three cents of profit per dollar. Razor thin."),
 (("big", "SO WHERE", "does the money come from?"), "So where does Costco actually make its money?"),
 (("bars2", "FISCAL 2025 ($ BILLIONS)", [("MEMBERSHIP FEES", 5.3), ("NET INCOME", 8.1)], "$#B", 0), "Membership fees. Five point three billion dollars, equal to about two thirds of its profit."),
 (("big", "THE CARD", "the real product is in your wallet"), "So the real product isn't on the shelves. It's the plastic card in your wallet."),
 END]),
("s4", "2026-12-14T14:00:00", "81 Million People Pay Costco Just to Walk In", "hotdog", [
 (("count", 0, 81, "", "M", "PAID COSTCO MEMBERSHIPS · END OF FISCAL 2025", "gold"), "Eighty one million memberships. People paying Costco for the right to go shopping."),
 (("big", "$65", "basic Costco membership · per year (since Sept 2024)"), "The basic card costs sixty five dollars a year. Just to get in."),
 (("people", 92, "MEMBERS IN THE U.S. & CANADA WHO RENEW", "Costco, fiscal 2025"), "And in the U.S. and Canada, about ninety two percent of them renew every year."),
 (("count", 0, 38.7, "", "M", "EXECUTIVE MEMBERSHIPS · FISCAL 2025", "gold"), "Almost half, thirty eight point seven million, pay for the pricier executive tier."),
 (("big", "ALMOST PURE", "a fee has no product attached"), "And a fee is almost pure money. No product, no truck, no shelf."),
 (("big", "~2/3", "of Costco's entire profit (our math)"), "Five point three billion dollars a year. About two thirds of Costco's entire profit."),
 (("big", "THE DOOR", "Costco sells the right to walk in"), "Costco isn't really selling you groceries. It's selling you the door."),
 END]),
("s5", "2026-12-14T22:00:00", "Costco vs Sam's Club: The Great Hot Dog Price War", "hotdog", [
 (("vs", "COSTCO", "$1.50", "SAM'S CLUB", "$1.38", 0), "In twenty twenty two, Sam's Club cut its hot dog combo to a dollar thirty eight. Twelve cents under Costco."),
 (("photo", "hotdog"), "Costco didn't move. Its combo has been a dollar fifty since nineteen eighty four."),
 (("chain", ["KEEP THE PRICE", "CUT THE COST", "SWITCH THE SODA", "BUILD THE FACTORY"], 4), "Instead of raising the price, Costco attacked the cost. It switched its soda to Pepsi in twenty thirteen."),
 (("tl", [("LATE 2000s", "makes its own hot dogs"), ("2011", "Tracy, California"), ("2018", "Morris, Illinois")], 3), "And it started making its own hot dogs, with plants in California and Illinois."),
 (("big", "NOT A LOT", "or any profit, per former CFO Richard Galanti"), "Its former finance chief said Costco isn't making a lot, or any, profit on the food court."),
 (("big", "WHY FIGHT?", "a price war over a hot dog"), "So why fight a price war over a hot dog? Because it was never really about the hot dog."),
 END]),
("s6", "2026-12-15T14:00:00", "Even Losing $1 per Hot Dog, Costco Would Still Win", "foodcourt", [
 (("photo", "foodcourt"), "What if Costco lost a full dollar on every hot dog it sells? Let's do the math."),
 (("count", 0, 200, "", "M", "HOT DOG & SODA COMBOS SOLD · FISCAL 2023 (NPR)", "gold"), "Costco sells close to two hundred million hot dog combos a year."),
 (("count", 0, 200, "$", "M", "HYPOTHETICAL COST · $1 × ~200M COMBOS (OUR MATH)", "red"), "Costco doesn't publish the real cost. But a one dollar loss on each would be about two hundred million dollars."),
 (("dollar", "LOSS VS. FEES (OUR MATH)", [("MEMBERSHIP FEES", 96, "gold"), ("HOT DOG", 4, "red")]), "Next to five point three billion dollars in membership fees, that's under four percent."),
 (("vs", "HOT DOG 'LOSS'", "$2.50", "FEE INCREASE", "$5.00", 2), "Per member, that's about two fifty a year. The twenty twenty four fee increase alone brought in five dollars per basic member."),
 (("big", "CHEAP ADS", "every meme is free marketing"), "So the hot dog isn't really a cost. It might be the cheapest ad Costco has."),
 END]),
("s7", "2026-12-15T22:00:00", "Costco Raised One Price in 2024. Members Barely Blinked.", "hotdog", [
 (("vs", "BEFORE", "$60", "SEPT 2024", "$65", 2), "In September twenty twenty four, Costco raised its basic membership from sixty to sixty five dollars."),
 (("vs", "BEFORE", "$120", "SEPT 2024", "$130", 2), "The executive tier went from a hundred twenty to a hundred thirty. The first increase since twenty seventeen."),
 (("photo", "hotdog"), "Meanwhile, the hot dog stayed at a dollar fifty. Exactly where it's been since nineteen eighty four."),
 (("big", "+14%", "membership fee income · fiscal 2025"), "Did members leave? No. Membership fee income grew fourteen percent in fiscal twenty twenty five."),
 (("people", 90, "MEMBERS WORLDWIDE WHO RENEW (89.8%)", "Costco, fiscal 2025"), "Worldwide, close to ninety percent still renew."),
 (("big", "THE TRADE", "raise the fee, never the hot dog"), "That's the trade. Raise the price of the door. Never the price of the symbol."),
 END]),
("s8", "2026-12-16T14:00:00", "Costco Sells More Hot Dogs Than Every MLB Ballpark", "foodcourt", [
 (("count", 0, 200, "", "M", "HOT DOG & SODA COMBOS SOLD · FISCAL 2023 (NPR)", "gold"), "Costco sells close to two hundred million hot dog combos in a single year."),
 (("big", "MLB", "more hot dogs than every ballpark combined (2018)"), "Back in twenty eighteen, it was already selling more hot dogs than every Major League Baseball stadium combined."),
 (("photo", "foodcourt"), "And it does that at a price that hasn't changed since nineteen eighty four. A dollar fifty, with a drink."),
 (("chain", ["$1.50 HOT DOG", "\"COSTCO IS CHEAP\"", "MORE TRIPS", "MEMBER RENEWS"], 4), "Every dollar fifty sign sends one message. Costco doesn't take advantage of you. And that's what makes people renew."),
 (("big", "FREE ADS", "every meme about the $1.50 hot dog"), "Every meme about it is advertising Costco never had to pay for."),
 (("big", "NOT ON HIS WATCH", "Ron Vachris, Costco CEO, 2024"), "In twenty twenty four, CEO Ron Vachris said raising that price won't happen on his watch."),
 END]),
]
