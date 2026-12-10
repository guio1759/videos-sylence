# Empire Math — PILOTO v2 (09/12/2026): "Why Costco Will Never Raise the Price of This Hot Dog" (formato A+B: a decisão + como o dinheiro funciona)
# Fontes: Costco FY2025 press release (25/09/2025) e 10-K; Digital Commerce 360 e Investing.com (Q4 FY2025: 81,0 mi membros, 92,3%/89,8%);
# Fortune (01/06/2024, citação Sinegal/Jelinek); NPR (03/06/2024, ~200 mi combos FY2023, US$ 4,40 corrigido); Wikipedia "Costco hot dog"
# (preço desde 1984, Pepsi 2013, Sam's Club US$ 1,38 em 2022, Galanti); CBS/ABC (taxa US$ 60 -> 65 e 120 -> 130 em 01/09/2024).
TITLE = "Why Costco Will Never Raise the Price of This Hot Dog"
CHNAME = {"c0": "", "c1": "THE $1.50 RULE", "c2": "THE THIN MARGIN", "c3b": "THE CHICKEN", "c3": "THE REAL PRODUCT", "c4": "THE HOT DOG MATH", "c5": "THE LESSON"}
BGPH = ["ext", "inside", "foodcourt", "chicken", "cart"]
MUSIC = {"Sneaky_Snitch": "Sneaky Snitch", "Airport_Lounge": "Airport Lounge", "Backbay_Lounge": "Backbay Lounge", "Inspired": "Inspired", "Sneaky_Adventure": "Sneaky Adventure", "Lobby_Time": "Lobby Time"}
PHOTOS = {k: k + ".jpg" for k in ("hotdog", "hotdog2", "foodcourt", "sinegal", "inside", "card", "chicken", "ext", "cart")}
# fundo de cada cena big/count: SÓ foto que combina com a frase (sem rodízio aleatório); chave = texto principal (big) ou rótulo (count)
SCENE_BG = {"HOT DOG & SODA COMBOS SOLD · FISCAL 2023 (NPR)": "cart", "MLB": "foodcourt",
            "NOT THE HOT DOG": "inside", "1984": "cart", "NOT A LOT": "foodcourt",
            "GROSS MARGIN COSTCO SAID IT WOULD GIVE UP · PER YEAR (2015)": "chicken", "THE BACK": "inside", "SAME TRICK": "chicken",
            "COSTCO NET SALES · FISCAL 2025": "inside", "PAID COSTCO MEMBERSHIPS · END OF FISCAL 2025": "ext", "MEMBERSHIP FEES · FISCAL 2025": "card",
            "EXECUTIVE MEMBERSHIPS · FISCAL 2025": "card", "9 IN 10": "ext", "BUT WHY": "ext",
            "A SYMBOL": "cart", "FREE ADS": "cart", "NEVER": "cart", "THE DOOR": "ext", "$1.50": "cart"}
HOOK0 = ("$1.50", "SINCE 1984")
END_Q = "Would you pay $65 a year for Costco? Tell us why."
NEG = ("NEVER", "BUT", "LOSS", "NO")

CAPS = [
("c0", "Sneaky_Snitch", 0, [
 (("photo", "hotdog"), "This is a hot dog and a soda from Costco. It costs a dollar fifty."),
 (("tl", [("1984", "$1.50"), ("2000", "$1.50"), ("2013", "$1.50"), ("TODAY", "$1.50")], 4), "It cost a dollar fifty in nineteen eighty four. It cost a dollar fifty in two thousand. And it still costs a dollar fifty today."),
 (("count", 1.50, 4.40, "$", "", "THE SAME COMBO, ADJUSTED FOR INFLATION (2024)", "red"), "If the price had simply kept up with inflation, that combo would cost around four dollars and forty cents."),
 (("count", 0, 200, "", "M", "HOT DOG & SODA COMBOS SOLD · FISCAL 2023 (NPR)", "gold"), "And Costco sells a lot of them. Close to two hundred million combos in a single year."),
 (("big", "MLB", "Costco sold more hot dogs than every ballpark combined (2018)"), "Back in twenty eighteen, Costco was already selling more hot dogs than every Major League Baseball stadium combined."),
 (("photo", "sinegal"), "When a Costco CEO once suggested raising the price, he went to the company's co-founder, Jim Sinegal. The answer became legendary."),
 (("quote", "If you raise the effing hot dog, I will kill you. Figure it out.", "Jim Sinegal, Costco co-founder, as recalled by former CEO Craig Jelinek"), "If you raise the effing hot dog, I will kill you. Figure it out."),
 (("big", "WHY?", "protect a product that barely makes money"), "So why would one of the most disciplined companies in America protect a product that, by its own executives' account, makes little or no money?"),
 (("big", "NOT THE HOT DOG", "Costco isn't really selling food"), "Because Costco isn't really in the business of selling hot dogs. Or groceries. Or televisions. It sells something else. And once you see the math, the dollar fifty hot dog makes perfect sense."),
]),
("c1", "Airport_Lounge", 0, [
 (("chap", "1", "THE $1.50 RULE"), "Chapter one. The dollar fifty rule."),
 (("photo", "ext"), "Costco opened its first warehouse in Seattle in nineteen eighty three. The hot dog arrived in the food court a year later. One dollar fifty, with a drink."),
 (("big", "1984", "the last time the price changed"), "Since then, the price hasn't moved once in the United States. Not through recessions. Not through the inflation of the last few years."),
 (("vs", "THE IDEA", "$1.75", "THE ANSWER", "NO", 2), "Around twenty thirteen, then CEO Craig Jelinek went to the founder, Jim Sinegal, with a modest idea. Raise it to a dollar seventy five. You already heard the answer."),
 (("chain", ["KEEP THE PRICE", "CUT THE COST", "SWITCH THE SODA", "BUILD THE FACTORY"], 4), "So Costco did figure it out. Instead of raising the price, it attacked the cost. It switched its soda supplier to Pepsi in twenty thirteen to save money."),
 (("tl", [("LATE 2000s", "makes its own hot dogs"), ("2011", "Tracy, California"), ("2018", "Morris, Illinois")], 3), "And it started making its own hot dogs. By the end of the two thousands, Costco was producing them itself, and it later opened hot dog plants in Tracy, California, and Morris, Illinois."),
 (("big", "NOT A LOT", "or any profit, per former CFO Richard Galanti"), "Even so, the former finance chief, Richard Galanti, said the company isn't making a lot, or any, profit on food court items."),
 (("vs", "COSTCO", "$1.50", "SAM'S CLUB", "$1.38", 1), "And the rivals noticed. In twenty twenty two, Sam's Club cut its own hot dog combo to a dollar thirty eight. A price war, over hot dogs."),
 (("big", "BUT", "the hot dog isn't the strange part"), "But the hot dog isn't the strangest part of Costco's pricing. It's just the most famous example of it."),
]),
("c3b", "Backbay_Lounge", 0, [
 (("chap", "2", "THE CHICKEN"), "Chapter two. The chicken."),
 (("photo", "chicken"), "The hot dog has a famous partner. The rotisserie chicken."),
 (("tl", [("2009", "$4.99"), ("2015", "$4.99"), ("2020", "$4.99"), ("TODAY", "$4.99")], 4), "A whole rotisserie chicken at Costco has cost four ninety nine since two thousand nine."),
 (("count", 0, 40, "$", "M", "GROSS MARGIN COSTCO SAID IT WOULD GIVE UP · PER YEAR (2015)", "red"), "In twenty fifteen, when chicken prices went up, Richard Galanti said Costco was willing to give up thirty to forty million dollars a year in gross margin, just to keep it at four ninety nine."),
 (("big", "THE BACK", "where Costco puts the chickens"), "And look at where the chickens are. At the very back of the store."),
 (("chain", ["ENTRANCE", "TVS & JEWELRY", "SNACKS & BULK", "THE CHICKEN"], 4), "To grab a five dollar chicken, you walk past televisions, jewelry, giant bags of nuts, and everything else that might end up in your cart."),
 (("photo", "inside"), "Costco even built its own poultry complex in Fremont, Nebraska, a project worth hundreds of millions of dollars, to keep control of the cost."),
 (("big", "SAME TRICK", "a famous price that never moves"), "It's the same trick as the hot dog. A famous price that never moves, protected at almost any cost."),
 (("big", "BUT", "why spend millions to lose money?"), "But why spend millions of dollars, every year, just to avoid making money on chicken? To understand that, you need to see what Costco is really selling."),
]),
("c2", "Airport_Lounge", 60, [
 (("chap", "3", "THE THIN MARGIN"), "Chapter three. The thin margin."),
 (("photo", "inside"), "Walk into any Costco and the whole store is built around one idea. Low prices, on big boxes, in a warehouse with no decoration."),
 (("count", 0, 269.9, "$", "B", "COSTCO NET SALES · FISCAL 2025", "gold"), "In fiscal twenty twenty five, Costco sold almost two hundred seventy billion dollars of merchandise."),
 (("count", 0, 8.1, "$", "B", "NET INCOME · FISCAL 2025", "emer"), "Its profit for the whole year was about eight point one billion dollars."),
 (("dollar", "OF EVERY $1 COSTCO SELLS (FISCAL 2025, OUR MATH)", [("COSTS & TAXES", 97, "grey"), ("PROFIT", 3, "gold")]), "Do the math, and that's roughly three cents of profit for every dollar of sales. For a company this size, that is razor thin."),
 (("big", "3¢", "profit per dollar of sales"), "Three cents. On a hundred dollar cart, about three dollars left over for Costco, after paying for everything."),
 (("big", "SO WHERE", "does the money come from?"), "So if Costco barely makes money on the things it sells, where does the money actually come from?"),
 (("photo", "card"), "The answer is in your wallet. That little plastic card you show at the door."),
]),
("c3", "Inspired", 0, [
 (("chap", "4", "THE REAL PRODUCT"), "Chapter four. The real product."),
 (("count", 0, 81, "", "M", "PAID COSTCO MEMBERSHIPS · END OF FISCAL 2025", "gold"), "At the end of fiscal twenty twenty five, Costco had eighty one million paid memberships."),
 (("count", 0, 5.3, "$", "B", "MEMBERSHIP FEES · FISCAL 2025", "gold"), "Together, they paid about five point three billion dollars in membership fees. Before buying a single thing."),
 (("bars2", "FISCAL 2025 ($ BILLIONS)", [("MEMBERSHIP FEES", 5.3), ("NET INCOME", 8.1)], "$#B", 0), "Now put that next to the profit. Membership fees, five point three billion. Total profit, eight point one billion."),
 (("big", "~66%", "fees as a share of profit (our math)"), "Membership fees are equal to about two thirds of Costco's entire annual profit. That's our math, but the numbers come straight from Costco."),
 (("big", "ALMOST PURE", "a fee has no product attached"), "And a membership fee is almost pure money. There's no product to buy, no truck to send, no shelf to stock."),
 (("people", 92, "MEMBERS IN THE U.S. & CANADA WHO RENEW", "Costco, fiscal 2025"), "Here's what makes it powerful. In the U.S. and Canada, about ninety two percent of members renew every year. Worldwide, close to ninety percent."),
 (("count", 0, 38.7, "", "M", "EXECUTIVE MEMBERSHIPS · FISCAL 2025", "gold"), "And almost half of those members, thirty eight point seven million, pay for the more expensive executive tier."),
 (("big", "2X", "the executive fee vs. the basic one"), "That tier costs twice as much as the basic card. Millions of people are choosing to pay Costco more, for the right to shop there."),
 (("big", "9 IN 10", "customers coming back, every single year"), "To put that in perspective, a store that keeps nine out of ten customers every year, while they pay just to get in, is extremely rare."),
 (("vs", "BEFORE", "$60", "SEPT 2024", "$65", 1), "And in September twenty twenty four, Costco raised the basic fee from sixty to sixty five dollars, and the executive tier from a hundred twenty to a hundred thirty. The first increase since twenty seventeen."),
 (("big", "+14%", "membership fee income · fiscal 2025"), "The members barely blinked. Membership fee income grew fourteen percent in fiscal twenty twenty five."),
 (("big", "BUT WHY", "do people keep paying?"), "But why would eighty one million people keep paying for the right to go shopping?"),
]),
("c4", "Sneaky_Adventure", 0, [
 (("chap", "5", "THE HOT DOG MATH"), "Chapter five. The hot dog math."),
 (("photo", "foodcourt"), "This is where the hot dog comes back."),
 (("chain", ["$1.50 HOT DOG", "\"COSTCO IS CHEAP\"", "MORE TRIPS", "MEMBER RENEWS"], 4), "Every time someone sees that dollar fifty sign, it sends one message. Costco doesn't take advantage of you. And that feeling is exactly what makes people renew."),
 (("big", "A SYMBOL", "the cheapest ad Costco runs"), "The hot dog isn't a product. It's a symbol. Probably the cheapest advertising Costco has."),
 (("big", "FREE ADS", "every meme about the $1.50 hot dog"), "Every viral video and every meme about the dollar fifty hot dog is marketing that Costco never had to pay for."),
 (("big", "$1 LOSS?", "a hypothetical, not Costco's number"), "Let's test that with some rough math. Costco doesn't publish what each hot dog really costs. So imagine, just as a hypothetical, that it lost a full dollar on every combo."),
 (("count", 0, 200, "$", "M", "HYPOTHETICAL COST · $1 × ~200M COMBOS (OUR MATH)", "red"), "With around two hundred million combos a year, that's about two hundred million dollars."),
 (("dollar", "THAT HYPOTHETICAL LOSS VS. MEMBERSHIP FEES (OUR MATH)", [("MEMBERSHIP FEES", 96, "gold"), ("HOT DOG", 4, "red")]), "Compared with five point three billion dollars in membership fees, that's under four percent. And that's in our worst case."),
 (("big", "2.5", "combos per member, per year (our math)"), "Now flip it around. Two hundred million combos, eighty one million memberships. That's about two and a half combos per member, per year."),
 (("vs", "HOT DOG 'LOSS'", "$2.50", "FEE INCREASE", "$5.00", 1), "So even in our worst case, the hot dog would cost Costco about two dollars and fifty cents per member, per year. The twenty twenty four fee increase alone brought in five dollars per basic member. In other words, the fee increase alone would cover that worst case twice."),
 (("big", "NEVER", "raising it would cost more than it saves"), "Raising the hot dog to two dollars might save a little money. But it would break the one promise everyone remembers. That's why Costco keeps saying it won't."),
 (("big", "NOT ON HIS WATCH", "Ron Vachris, Costco CEO, 2024"), "In twenty twenty four, the current CEO, Ron Vachris, said Costco has gone to great lengths to hold those prices. And that raising them won't happen on his watch."),
]),
("c5", "Lobby_Time", 0, [
 (("chap", "6", "THE LESSON"), "Chapter six. The lesson."),
 (("chain", ["SELL AT COST", "EARN TRUST", "CHARGE FOR ACCESS", "REPEAT EVERY YEAR"], 4), "So here's how Costco really works. Sell almost everything close to cost. Earn people's trust. Then charge them for access, and do it again every year."),
 (("big", "THE DOOR", "Costco sells the right to walk in"), "Costco isn't selling you products. It's selling you the door. The hot dog just makes the door feel like a bargain."),
 (("chain", ["PAY UP FRONT", "FEEL COMMITTED", "COME BACK", "SPEND MORE"], 4), "It's the same psychology behind every membership you've ever paid for. Once you've paid up front, you want to get your money's worth. So you come back. And you spend."),
 (("photo", "cart"), "And that's the part most companies never figure out. A price can be a product. A promise can be worth more than a margin."),
 (("vs", "YOU GET", "LOW PRICES", "COSTCO GETS", "A STEADY FEE", 1), "And it works because both sides of the deal feel fair. You get low prices. Costco gets a steady fee, every year, from people who are happy to pay it."),
 (("photo", "hotdog"), "So the next time you see that dollar fifty sign, you're not really looking at a menu. You're looking at Costco's best marketing department."),
 (("big", "$1.50", "the most profitable loss in retail"), "The dollar fifty hot dog might be the most profitable money loser in American retail."),
 (("big", "YOUR TURN", "would you pay $65 a year?"), "So tell us in the comments. Would you pay sixty five dollars a year for Costco? And is it the hot dog that keeps you coming back?"),
]),
]
