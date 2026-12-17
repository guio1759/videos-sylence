# Empire Math — shorts cortados do longo "How The Children's Place Went From $2 Billion to $31 Million" (sáb 19/12/2026).
# Fatos = os do longo (TCP 10-K/8-K FY2018, FY2021, FY2022; CNBC 2019; Retail Dive 2017 e 07/12/2026; Licensing International 2017; Target 10/2026;
# Bloomberg Law e Retail TouchPoints 15/02/2024; Octus/petição Chapter 11; SEC NT 10-Q 14/12/2026; NorthJersey/Yahoo 09/12/2026 e Yahoo 17/12/2026).
# Ângulo de todos: como a empresa ganhou/perdeu dinheiro, com número no título (MANUAL, "O que funciona" 14/12).
HEADER = "EMPIRE MATH · THE CHILDREN'S PLACE"
HOOK0 = ("$92.9M", "ON ITS OWN STOCK")
HOOKS = {
    "s4": ("$1.8B", "THEN $76M"),
    "s7": ("+19 STORES", "THEN BANKRUPT"),
}
TRACKS = [("Mining_by_Moonlight", 0), ("Five_Card_Shuffle", 0), ("Investigations", 0), ("Wholesome", 0), ("Clenched_Teeth", 0),
          ("Spy_Glass", 0), ("Dreamer", 0), ("Heavy_Interlude", 0)]
TNAME = {k: k.replace("_-_", " - ").replace("_", " ") for k, _ in TRACKS}
END = (("end",), "Full breakdown on the channel. Did you ever shop there?")
SHORTS = [
("s1", "2026-12-19T22:00:00", "It Lost Money, Then Spent $92.9M on Its Own Stock", "store", [
 (("count", 0, 92.9, "$", "M", "THE CHILDREN'S PLACE · BUYBACKS · FISCAL 2022", "red"), "In twenty twenty two, The Children's Place spent ninety two point nine million dollars buying back its own stock."),
 (("chain", ["COTTON UP", "FREIGHT UP", "SALES DOWN 10.8%", "A LOSS"], 4), "The same year, cotton and shipping got expensive, sales fell almost eleven percent, and the company lost money."),
 (("receipt2", "FISCAL 2022 · YEAR END", [("SPENT ON BUYBACKS", "-$92.9M"), ("CASH LEFT", "$16.7M"), ("OWED ON CREDIT LINE", "-$287M")], "10-K + Q4 RELEASE"), "At year end it had just sixteen point seven million dollars in cash left, and it owed two hundred eighty seven million on its credit line. Two years earlier it had record profits."),
 (("big", "5.5X", "buybacks vs. cash left (our math)"), "That's five and a half times more on buybacks than the cash it had left."),
 (("chain", ["BOOM YEAR", "BUY BACK STOCK", "BAD YEAR", "NO CUSHION"], 4), "A buyback doesn't kill a company by itself. It spends the cushion. Four years later, The Children's Place filed for bankruptcy."),
 END]),
("s2", "2026-12-20T14:00:00", "Target's Kids Brand Sold $2B in Year One", "target", [
 (("count", 0, 2, "$", "B", "TARGET'S CAT & JACK · FIRST-YEAR SALES", "red"), "In its first year, Target's kids brand Cat and Jack sold about two billion dollars. Double what Target expected."),
 (("vs", "CAT & JACK · YEAR ONE", "~$2B", "THE CHILDREN'S PLACE · 2018", "$1.94B", 0), "That's about what The Children's Place sold in a whole year, with its entire company and almost a thousand stores."),
 (("big", "THE TRAP", "Target doesn't need kids' clothes to make money"), "But here's the real problem. Target doesn't need those clothes to be very profitable. Parents come in for a shirt and leave with groceries."),
 (("big", "~$3B", "Cat & Jack today, per Target (2026)"), "Today, Target says Cat and Jack is close to a three billion dollar brand."),
 (("big", "CLOSED", "every Children's Place store"), "And The Children's Place, where kids' clothes were the whole business, is closing every store it has."),
 END]),
("s3", "2026-12-20T22:00:00", "$1.9B in Sales. Then a $31M Offer for the Brand.", "store", [
 (("count", 0, 1.915, "$", "B", "THE CHILDREN'S PLACE · SALES · FISCAL 2021", "gold"), "In twenty twenty one, The Children's Place sold almost two billion dollars of kids' clothes, with record profit per share."),
 (("count", 0, 31, "$", "M", "OPENING BID FOR THE BRANDS · 2026", "red"), "Five years later, in bankruptcy, the opening bid for its brand names was thirty one million dollars."),
 (("big", "1.6%", "the bid vs. fiscal 2021 sales (our math)"), "That's about one point six percent of what it sold in that one good year."),
 (("big", "NOT THE STORES", "just the names, including Gymboree"), "And the bid, from its own controlling shareholder, wasn't for the stores. Just the names, including Gymboree. Every store is closing."),
 (("chain", ["BOOM YEAR", "BUY BACK STOCK", "BAD YEAR", "NO CUSHION"], 4), "Its mistake? Treating a boom year as the new normal, and spending the cash it needed for a bad one."),
 END]),
("s4", "2026-12-21T14:00:00", "Gymboree Sold for $1.8B. Then Its Name Went for $76M.", "crazy8", [
 (("photo", "crazy8"), "In twenty ten, private equity firm Bain Capital bought Gymboree for one point eight billion dollars."),
 (("big", "~$1B", "of debt loaded on after the buyout"), "The deal left the kids' retailer with almost a billion dollars of debt. Seven years after the buyout, it filed for bankruptcy."),
 (("big", "2 BANKRUPTCIES", "in less than two years"), "Gymboree went bankrupt twice in less than two years and closed around eight hundred stores."),
 (("count", 0, 76, "$", "M", "THE CHILDREN'S PLACE BUYS GYMBOREE & CRAZY 8 · 2019", "gold"), "In twenty nineteen, The Children's Place bought the Gymboree and Crazy 8 names for seventy six million dollars."),
 (("big", "$31M", "2026 bid for Gymboree AND The Children's Place"), "Now The Children's Place is bankrupt too. And the opening bid for both brands together was thirty one million."),
 END]),
("s5", "2026-12-21T22:00:00", "From $149 a Share to 31 Cents", "store", [
 (("vs", "OCT 2018", "$149", "NOV 2026", "$0.31", 2), "In twenty eighteen, The Children's Place stock traded at a hundred forty nine dollars. This November, thirty one cents."),
 (("big", "~$870M", "stock bought back, 2009 to early 2018"), "For years, Wall Street loved it. It bought back about eight hundred seventy million dollars of its own shares."),
 (("chain", ["FEWER SHARES", "HIGHER EPS", "HIGHER STOCK", "HAPPY INVESTORS"], 4), "Fewer shares means the same profit split fewer ways. Earnings per share go up, and usually the stock does too."),
 (("big", "THE CATCH", "the cash is gone when the bad year comes"), "The catch? That cash is gone when the bad year arrives. And in twenty twenty two, the bad year came. It spent ninety two point nine million on buybacks anyway."),
 (("vs", "WHAT IT OWED", "$881M", "WHAT IT OWNED", "$742M", 1), "By August twenty twenty six, it owed eight hundred eighty one million dollars, more than everything it owned. Three months later, it filed for bankruptcy."),
 END]),
("s6", "2026-12-22T14:00:00", "A Saudi Firm Bought 54% of a U.S. Kids Store in 3 Days", "store2", [
 (("count", 0, 54, "", "%", "SHARES OWNED BY MITHAQ CAPITAL · FEB 2024", "red"), "In February twenty twenty four, a Saudi family investment firm revealed it owned fifty four percent of The Children's Place."),
 (("big", "3 DAYS", "most of it bought in three trading sessions"), "It bought most of it in just three trading sessions, spending at least eighty million dollars."),
 (("big", "~$45M", "the company's total liquidity at the time"), "The timing wasn't random. The company was down to about forty five million dollars of liquidity."),
 (("count", 0, 78.6, "$", "M", "INTEREST-FREE LOAN FROM MITHAQ · 2024", "gold"), "The new owner lent it seventy eight point six million dollars, interest free. It became the owner and the lender."),
 (("big", "CHAPTER 11", "November 8, 2026"), "It wasn't enough. Sales kept falling, from one point nine billion to one point two. And in November twenty twenty six, the company filed for bankruptcy."),
 END]),
("s7", "2026-12-22T22:00:00", "It Opened 19 Stores. Months Later, It Filed Bankruptcy.", "store", [
 (("photo", "store"), "In the summer of twenty twenty six, The Children's Place opened nineteen new stores."),
 (("big", "-18.9%", "sales that same quarter"), "That same quarter, its sales fell almost nineteen percent, and it lost thirty one million dollars."),
 (("vs", "WHAT IT OWED", "$881M", "WHAT IT OWNED", "$742M", 1), "It owed eight hundred eighty one million dollars. More than everything it owned."),
 (("chain", ["NO CUSHION", "LENDERS TIGHTEN", "$60M RESERVES", "CHAPTER 11"], 4), "Then its lenders held back sixty million dollars of borrowing room. With no cushion left, it filed for Chapter eleven on November eighth."),
 (("big", "~500 STORES", "all closing by February 2027"), "Now all of its roughly five hundred stores are closing. Including the nineteen new ones it had just opened."),
 END]),
("s8", "2026-12-23T14:00:00", "Children's Place Gift Cards Stopped Working on Dec 12", "store", [
 (("big", "DEC 12", "the last day gift cards were accepted"), "If you have a Children's Place gift card, it stopped working on December twelfth."),
 (("big", "CHAPTER 11", "filed November 8, 2026"), "The company filed for bankruptcy in November, and every one of its roughly five hundred stores is closing by the end of February."),
 (("chain", ["YOU BUY A CARD", "THE STORE GETS CASH", "THE CARD SITS", "THE STORE CLOSES"], 4), "Here's the math of a gift card. The store gets your cash the day you buy it. You get a promise. If the store fails, the promise fails with it."),
 (("big", "ONLY AS GOOD", "as the store behind it"), "A gift card is only as good as the store behind it. And this store ran out of cushion long before it ran out of customers."),
 (("big", "$31M", "the opening bid for the brand names"), "And the brand that sold almost two billion dollars a year? Its opening bid was thirty one million."),
 END]),
]
