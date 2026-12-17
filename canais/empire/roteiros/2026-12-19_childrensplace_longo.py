# Empire Math #6 — formato A (ascensão e queda) · sáb 19/12/2026 21:00
# "How The Children's Place Went From $2 Billion to $31 Million"
# Fontes: TCP FY2018 release (US$ 1,938 bi, 972 lojas); Retail Dive 2017 (1.027 lojas, Gymboree/Bain US$ 1,8 bi, ~US$ 1 bi de dívida);
# TCP release 20/03/2018 (~US$ 870 mi recomprados desde 2009 + ASR US$ 125 mi); TCP FY2021 8-K (US$ 1,915 bi, EPS 12,59 recorde, 672 lojas,
# US$ 85,8 mi recompra; Elfers "double-digit ... new baseline"); TCP FY2022 8-K + 10-K (US$ 1,708 bi, prejuízo US$ 1,1 mi, caixa US$ 16,7 mi,
# revolver US$ 287 mi, recompra US$ 92,9 mi / 2,0 mi de ações); CNBC 02/03/2019 (Gymboree IP US$ 76 mi, 800 lojas fechadas, 2ª falência);
# Licensing International 16/08/2017 e Fortune 22/08/2018 (Cat & Jack US$ 2 bi no 1º ano); Target 07/10/2026 (Cat & Jack ~US$ 3 bi, ~300 mi itens/ano);
# Retail TouchPoints 15/02/2024 (liquidez ~US$ 45 mi, Mithaq >= US$ 80 mi em 3 pregões) e Bloomberg Law 15/02/2024 (54%, +162%);
# Wikipedia/NJBIZ (empréstimo US$ 78,6 mi sem juros; Elfers saiu em 20/05/2024 com US$ 3,75 mi); Octus case summary + petição (US$ 881,3 mi de dívidas,
# US$ 742,3 mi de ativos, Mithaq 61,1% e US$ 151,1 mi em empréstimos, reservas de US$ 60 mi out-nov/2026, vendas FY2024 US$ 1,386 bi e FY2025
# US$ 1,209 bi); Q2 2026 release 14/09/2026 (US$ 241,8 mi, -18,9%, 514 lojas, 19 abertas); SEC NT 10-Q 14/12/2026 (Chapter 11 em 08/11/2026,
# lance Mithaq US$ 31 mi); NorthJersey/Yahoo 09/12/2026 (ação US$ 149 em out/2018 -> US$ 0,31 em 06/11/2026; 732 empregos em NJ; credores);
# Retail Dive 07/12/2026 (credores: "the wrong buyer"); Yahoo 17/12/2026 (512 lojas, liquidação até 28/02/2027, vale-presente até 12/12).
TITLE = "How The Children's Place Went From $2 Billion to $31 Million"
CHNAME = {"c0": "", "c1": "THE MALL MACHINE", "c2": "THE DECISION", "c3": "NO CUSHION", "c4": "WHAT'S LEFT", "c5": "THE LESSON"}
BGPH = []
MUSIC = {k: k.replace("_", " ") for k in ("Covert_Affair", "Sneaky_Adventure", "Hard_Boiled", "Nerves", "Lost_Frontier", "Lasting_Hope")}
PHOTOS = {k: k + ".jpg" for k in ("store", "store2", "crazy8", "target", "deadmall", "mall", "disney")}
SCENE_BG = {"CLOSED": "deadmall", "1969": "store2", "DISNEY STORES RUN BY THE CHILDREN'S PLACE · 2004": "disney", "CHILDREN'S PLACE BUYS THE GYMBOREE BRAND · 2019": "crazy8",
            "THE TRAP": "target", "57 YEARS": "store2", "THE WINNER": "mall", "GYMBOREE": "crazy8"}
HOOK0 = ("$2B TO $31M", "THE CHILDREN'S PLACE")
END_Q = "Did you ever shop at The Children's Place? Tell us what you bought."
NEG = ("BUT", "WAIT", "NO CUSHION", "ZERO", "CLOSED")

CAPS = [
("c0", "Covert_Affair", 0, [
 (("photo", "store"), "This is The Children's Place. For decades, it was where America bought its kids' clothes."),
 (("count", 0, 1.915, "$", "B", "THE CHILDREN'S PLACE · SALES · FISCAL 2021", "gold"), "In twenty twenty one, The Children's Place sold almost two billion dollars of kids' clothes. It was one of the best years in its history."),
 (("big", "RECORD", "record margins, record earnings per share"), "Record margins. Record profit per share. The CEO told investors that double digit margins were the new baseline."),
 (("count", 0, 31, "$", "M", "WHAT ITS OWNER OFFERED FOR THE BRANDS · 2026", "red"), "Five years later, the company is in bankruptcy. And the best offer on the table for its brand names is thirty one million dollars."),
 (("vs", "OCT 2018", "$149", "NOV 2026", "$0.31", 2), "The stock that once traded at a hundred forty nine dollars a share fell to thirty one cents."),
 (("big", "CLOSED", "every store in the U.S. and Canada"), "Now every single store is closing. Around five hundred of them, in malls all across North America."),
 (("big", "NOT AMAZON", "at least, not only"), "The easy story is that the internet killed another mall store. And that's part of it. But it's not the part that decided how this ended."),
 (("count", 0, 92.9, "$", "M", "SPENT BUYING ITS OWN STOCK · FISCAL 2022 (10-K)", "red"), "Because in twenty twenty two, in a year when sales fell and the company lost money, The Children's Place spent ninety two point nine million dollars buying back its own shares."),
 (("chain", ["THE BOOM", "THE BUYBACK", "NO CUSHION", "THE END"], 4), "This is the story of that decision. Why it looked smart, why it wasn't, and how a single bad year turned into the end of a fifty seven year old company."),
]),
("c1", "Sneaky_Adventure", 0, [
 (("chap", "1", "THE MALL MACHINE"), "Chapter one. The mall machine."),
 (("big", "1969", "founded in Hartford, Connecticut"), "The Children's Place opened in nineteen sixty nine, in Hartford, Connecticut. The idea was simple. Cute, cheap clothes for kids, sold in its own stores, under its own name."),
 (("chain", ["KIDS GROW", "PARENTS RETURN", "EVERY SEASON", "NEW SIZES"], 4), "And kids' clothes are a great business. Children outgrow everything. So parents come back every season, whether they want to or not."),
 (("count", 0, 335, "", "", "DISNEY STORES RUN BY THE CHILDREN'S PLACE · 2004", "gold"), "It had already survived one near death experience. In two thousand four, it took over three hundred thirty five Disney Stores, promising to spend a hundred million dollars fixing them up."),
 (("big", "2008", "the Disney Stores unit files for bankruptcy"), "Four years later, that unit filed for bankruptcy and the stores went back to Disney. The core business survived. And under a new CEO, Jane Elfers, who arrived in twenty ten, it became a cash machine."),
 (("count", 0, 1027, "", "", "CHILDREN'S PLACE STORES · OCT 2017 (RETAIL DIVE)", "gold"), "By twenty seventeen, the chain had more than a thousand stores. Almost every American mall had one."),
 (("count", 0, 1.938, "$", "B", "NET SALES · FISCAL 2018", "gold"), "In fiscal twenty eighteen, sales hit one point nine four billion dollars."),
 (("big", "$870M", "stock bought back, 2009 to early 2018"), "And the company used its cash in a way Wall Street loved. Between two thousand nine and early twenty eighteen, it bought back about eight hundred seventy million dollars of its own stock. Then it announced another hundred twenty five million."),
 (("chain", ["FEWER SHARES", "HIGHER EPS", "HIGHER STOCK", "HAPPY INVESTORS"], 4), "Here's how a buyback works. The company buys its own shares and retires them. Fewer shares means the same profit gets split fewer ways. So earnings per share go up, and usually, so does the stock."),
 (("big", "$149", "share price at the peak, October 2018"), "In October twenty eighteen, the stock peaked at about a hundred forty nine dollars a share."),
 (("count", 0, 1.8, "$", "B", "BAIN CAPITAL BUYS GYMBOREE · 2010", "red"), "Meanwhile, its biggest rival was falling apart. In twenty ten, the private equity firm Bain Capital bought Gymboree for one point eight billion dollars, loading it with almost a billion dollars of debt."),
 (("count", 0, 76, "$", "M", "CHILDREN'S PLACE BUYS THE GYMBOREE BRAND · 2019", "gold"), "Gymboree went bankrupt twice in less than two years and closed around eight hundred stores. In twenty nineteen, The Children's Place bought the Gymboree and Crazy 8 names for seventy six million dollars."),
 (("big", "THE WINNER", "or so it looked"), "Its rival was gone. Its own sales were close to two billion dollars a year. The Children's Place looked like the last kids' store standing."),
 (("big", "BUT", "a new rival was already here"), "But the real threat wasn't in the mall. It was in a big red store down the road."),
]),
("c2", "Hard_Boiled", 0, [
 (("chap", "2", "THE DECISION"), "Chapter two. The decision."),
 (("count", 0, 2, "$", "B", "TARGET'S CAT & JACK · FIRST-YEAR SALES", "red"), "In twenty sixteen, Target launched its own kids' brand, Cat and Jack. In its first year, it sold about two billion dollars. Double what Target expected."),
 (("vs", "CAT & JACK · YEAR ONE", "~$2B", "THE CHILDREN'S PLACE · 2018", "$1.94B", 0), "Think about that. One private label inside one store sold about as much as The Children's Place sold with its entire company."),
 (("big", "THE TRAP", "Target doesn't need kids' clothes to make money"), "And Target didn't need those clothes to be very profitable. Parents come in for a toddler's shirt and leave with groceries and detergent. For The Children's Place, kids' clothes were the whole business."),
 (("chain", ["CLOSE MALL STORES", "SELL ONLINE", "FEWER LEASES", "HIGHER MARGINS"], 4), "So the company made a smart move. It closed hundreds of mall stores and pushed customers online, where it didn't pay rent."),
 (("bars2", "NET SALES BY FISCAL YEAR ($ BILLIONS)", [("2018", 1.94), ("2020", 1.52), ("2021", 1.92), ("2022", 1.71)], "$#B", 2), "Then came the pandemic. Sales dropped to one point five billion. And then, in twenty twenty one, as families came back to the stores, sales shot right back up to one point nine billion."),
 (("big", "$12.59", "earnings per share, fiscal 2021 · a record"), "Earnings per share hit a record twelve dollars and fifty nine cents. And that's when the company made the decision this video is about."),
 (("big", "9% TO 23%", "online share of sales, 2010 to 2017 (Retail Dive)"), "On paper, the online pivot was working. Online sales went from about nine percent of the business when Elfers arrived to about a quarter. Profits were up. The stock was up."),
 (("big", "THE BASELINE", "management called double-digit margins the new normal"), "Management treated the boom as the new normal. Double digit operating margins, it said, would be the baseline for twenty twenty two and beyond."),
 (("bars2", "STOCK BUYBACKS ($ MILLIONS)", [("FY2021", 85.8), ("FY2022", 92.9)], "$#M", 1), "It had already spent about eighty six million dollars on buybacks in fiscal twenty twenty one. In fiscal twenty twenty two, it spent another ninety two point nine million."),
 (("chain", ["COTTON UP", "FREIGHT UP", "SALES DOWN 10.8%", "A LOSS"], 4), "But twenty twenty two was nothing like the year before. Cotton got expensive. Shipping got expensive. Inflation squeezed parents. Sales fell almost eleven percent, and the company swung to a loss."),
 (("receipt2", "FISCAL 2022 · THE YEAR-END CHECK", [("SPENT ON BUYBACKS", "-$92.9M"), ("CASH LEFT AT YEAR END", "$16.7M"), ("BORROWED ON ITS CREDIT LINE", "-$287M")], "10-K + Q4 RELEASE · FISCAL YEAR ENDED JAN 28, 2023"), "At the end of that year, it had just sixteen point seven million dollars in cash. And it owed two hundred eighty seven million on its credit line."),
 (("big", "5.5X", "buybacks vs. cash left at year end (our math)"), "Our math: the money spent on buybacks that year was about five and a half times the cash it had left at the end of it."),
 (("big", "BUT", "a buyback doesn't kill a company by itself"), "Now, a buyback doesn't kill a company by itself. What it does is quieter. It spends the cushion. And the very next year, The Children's Place needed one."),
]),
("c3", "Nerves", 0, [
 (("chap", "3", "NO CUSHION"), "Chapter three. No cushion."),
 (("big", "~$45M", "total liquidity, early February 2024"), "By early twenty twenty four, the company told investors its total liquidity was down to about forty five million dollars. For a business with roughly five hundred stores, that's almost nothing."),
 (("count", 0, 54, "", "%", "SHARES OWNED BY MITHAQ CAPITAL · FEB 2024", "red"), "Then something strange happened. A Saudi family investment firm, Mithaq Capital, revealed it had bought fifty four percent of the company, mostly in just three trading sessions."),
 (("big", "+162%", "the stock's intraday jump, Feb 15, 2024"), "The stock jumped as much as one hundred sixty two percent in a single day. Mithaq became the controlling shareholder, and soon, the lender."),
 (("count", 0, 78.6, "$", "M", "INTEREST-FREE LOAN FROM MITHAQ · FEB 2024", "gold"), "It gave the company a seventy eight point six million dollar loan, interest free. Without a cushion of its own, the company now depended on its new owner."),
 (("big", "MAY 2024", "the CEO of 14 years leaves"), "In May twenty twenty four, the CEO who had run the company for fourteen years stepped down. The new leadership, creditors later argued in court, had no retail experience."),
 (("big", "GYMBOREE", "the brand bought in 2019 comes back to malls"), "The new owners also tried to bring Gymboree back. In November twenty twenty four, the first new Gymboree store opened in Paramus, New Jersey. More stores, more rent, at the exact moment the company had the least room for error."),
 (("bars2", "NET SALES BY FISCAL YEAR ($ BILLIONS)", [("2021", 1.92), ("2022", 1.71), ("2024", 1.39), ("2025", 1.21)], "$#B", 3), "Sales kept sliding. One point three nine billion in fiscal twenty twenty four. One point two one billion the year after."),
 (("chain", ["WEAKER PARENTS", "TARIFFS", "CHEAPER RIVALS", "FALLING SALES"], 4), "Families had less to spend. Tariffs made imported clothes more expensive. And rivals like Target, Walmart and online sellers were cheaper, or closer, or both."),
 (("big", "+19", "new stores opened in one summer quarter, 2026"), "And yet, in the summer of twenty twenty six, the company opened nineteen new stores. Sales that quarter were down almost nineteen percent."),
 (("vs", "WHAT IT OWED", "$881M", "WHAT IT OWNED", "$742M", 1), "By August, it owed eight hundred eighty one million dollars. Its assets were worth seven hundred forty two million."),
 (("chain", ["NO CUSHION", "LENDERS TIGHTEN", "$60M RESERVES", "CHAPTER 11"], 4), "In October and early November, its lenders tightened the screws, holding back sixty million dollars of borrowing room. A company with a cushion can survive that. This one couldn't. On November eighth, twenty twenty six, The Children's Place filed for Chapter eleven."),
 (("big", "WAIT", "who buys what's left?"), "But the strangest part is who showed up to buy what was left."),
]),
("c4", "Lost_Frontier", 0, [
 (("chap", "4", "WHAT'S LEFT"), "Chapter four. What's left."),
 (("count", 0, 31, "$", "M", "MITHAQ'S OPENING BID FOR THE BRANDS (SEC FILING)", "red"), "The first bidder for the brands was Mithaq itself, the controlling shareholder. It offered thirty one million dollars for the names, including Gymboree. Not the stores. Just the brands."),
 (("big", "\"WRONG BUYER\"", "the unsecured creditors' objection"), "The unsecured creditors objected. In court, they called Mithaq the wrong buyer for this business. The auction has been pushed back more than once."),
 (("tl", [("2017", "1,027"), ("2018", "972"), ("2021", "672"), ("2026", "~500"), ("2027", "0")], 4), "Meanwhile, the stores are going dark. More than a thousand in twenty seventeen. About five hundred this fall. And by the end of February twenty twenty seven, zero."),
 (("big", "DEC 12", "the last day gift cards were accepted"), "Gift cards stopped working on December twelfth. If you still had one in a drawer, it's now worth nothing at the register."),
 (("big", "732", "New Jersey jobs at risk, early 2027"), "In New Jersey alone, where the company is based, seven hundred thirty two people are expected to lose their jobs."),
 (("vs", "GYMBOREE · 2010", "$1.8B", "BOTH BRANDS · 2026 BID", "$31M", 2), "And look at the price tags. Gymboree alone once sold for one point eight billion dollars. Today, Gymboree and The Children's Place together drew a first offer of thirty one million."),
 (("big", "1.6%", "the $31M bid vs. fiscal 2021 sales (our math)"), "Our math: that bid is about one point six percent of what the company sold in a single year, just five years ago."),
 (("big", "1/3", "the bid vs. one year of buybacks (our math)"), "And it's about one third of what the company spent buying back its own stock in twenty twenty two alone."),
 (("big", "SO WHAT", "was the real mistake?"), "So what was the real mistake? It wasn't the clothes. And it wasn't only the internet."),
]),
("c5", "Lasting_Hope", 0, [
 (("chap", "5", "THE LESSON"), "Chapter five. The lesson."),
 (("big", "THE PEAK", "the most dangerous year to spend your cushion"), "The Children's Place made its biggest bets at the top. It treated its best year ever as the new normal, and spent the cash it would need for a bad one."),
 (("chain", ["BOOM YEAR", "BUY BACK STOCK", "BAD YEAR", "NO CUSHION"], 4), "That's the whole chain. A boom year. A buyback. A bad year. And no cushion left to survive it."),
 (("vs", "CASH IN A GOOD YEAR", "A BUYBACK", "CASH IN A BAD YEAR", "SURVIVAL", 2), "In a good year, extra cash looks like a waste. In a bad year, it's the difference between a tough quarter and a bankruptcy."),
 (("big", "WATCH THIS", "buybacks in a year when sales are falling"), "So next time you see a company buying back its own stock while its sales are falling, now you know what to look at. Not the earnings per share. The cash."),
 (("big", "57 YEARS", "1969 to 2027"), "Fifty seven years of first day of school outfits, holiday pajamas, and tiny jeans. Gone in about four years."),
 (("big", "YOUR TURN", "did you ever shop there?"), "So tell us in the comments. Did you ever shop at The Children's Place? And what did you buy there?"),
]),
]

if __name__ == "__main__":
    import re
    n = sum(len(re.findall(r"[A-Za-z']+", t)) for _, _, _, ss in CAPS for _, t in ss)
    print("palavras", n)
