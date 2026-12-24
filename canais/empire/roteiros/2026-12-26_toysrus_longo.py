# Empire Math #8 — formato A (ascensão e queda) · sáb 26/12/2026 21:00
# "Why Toys R Us Really Died (It Wasn't Amazon)"
# Fontes: Toys"R"Us 8-K 21/07/2005 (US$ 6,6 bi, Bain/KKR/Vornado em partes iguais, 677 lojas EUA + 620 intl + 220 Babies);
# Fox Business 20/09/2017 e Fortune 09/03/2018 (dívida US$ 5,2 bi, ~US$ 400 mi/ano de juros, Chapter 11, fornecedores seguraram entregas, >US$ 2 bi para pagar fornecedores);
# Toys"R"Us FY2016 release (PR Newswire, 03/2017): vendas US$ 11,54 bi, lucro operacional US$ 460 mi, juros US$ 457 mi, prejuízo US$ 36 mi, capex US$ 252 mi;
# Amazon press release 10/08/2000 (acordo de 10 anos; Amazon recebe pagamentos fixos + por unidade + % de um dígito); CNN Money 02/03/2006; CBS/ABC 06/2009
# (acordo de US$ 51 mi, Toys pedia ~US$ 93 mi; processo em 2004); Quartz 18/09/2017 (CTO: "catch up on 10 years of innovation");
# CBS 15/03/2018 (735 lojas, ~33.000 empregos) + ABC7 22/03/2018 (740 lojas, >30.000; morte de Lazarus); History.com + Wikipedia (1948, 1957, Geoffrey, IPO 1978);
# Retail TouchPoints 17/09/2026 + Gray News 22/09/2026 (120 lojas novas, 160 no total, WHP Global desde 2021, Go! Retail Group, lojas no Macy's).
TITLE = "Why Toys R Us Really Died (It Wasn't Amazon)"
CHNAME = {"c0": "", "c1": "THE TOY SUPERMARKET", "c2": "THE AMAZON DEAL", "c3": "THE $6.6 BILLION DECISION", "c4": "THE LAST CHRISTMAS", "c5": "BACK FROM THE DEAD"}
BGPH = []
MUSIC = {k: k.replace("_-_", " - ").replace("_", " ") for k in ("Dream_Culture", "Sweet_Sun", "Leopard_Print_Elevator", "Infinite_Perspective", "Reawakening", "Blue_Skies")}
PHOTOS = {k: k + ".jpg" for k in ("adios", "early", "denver", "store1", "store2", "carts", "geoffrey", "hagers", "closed19", "tupelo", "label", "hq", "vienna", "mascot")}
SCENE_BG = {"$11.5 BILLION": "carts", "1,500+": "store1", "33,000": "closed19", "160": "denver"}
HOOK0 = ("$457M", "OF $460M. GONE.")
VOICE2 = "Kore"
END_Q = "What do you remember most about Toys R Us? Tell us below."
NEG = ("BUT", "WAIT", "BUT WHY?")

CAPS = [
("c0", "Dream_Culture", 0, [
 (("scene", "adios", ""), "In the spring of twenty eighteen, every Toys R Us in America put up the same kind of sign. Everything must go."),
 (("big", "33,000", "U.S. jobs lost in the liquidation"), "About seven hundred thirty five stores closed. Around thirty three thousand people lost their jobs. A seventy year old company, gone in a few months."),
 (("vs", "OPERATING PROFIT · 2016", "$460M", "INTEREST PAID · 2016", "$457M", 2),
  "And here's the part most people never hear. In its last full year before bankruptcy, Toys R Us made four hundred sixty million dollars in operating profit. Four hundred fifty seven million of it went straight to interest."),
 (("big", "BUT WHY?", "who was it paying?"), "So who was Toys R Us paying? And why?"),
 (("chain", ["THE TOY SUPERMARKET", "THE AMAZON DEAL", "THE $6.6B BUYOUT", "THE LAST CHRISTMAS"], 4),
  "Everyone says Amazon killed Toys R Us. Amazon hurt. But the real story starts with one deal signed in twenty oh five. And it's the reason the company that's opening a hundred twenty new stores this Christmas isn't really the same company at all."),
]),
("c1", "Sweet_Sun", 0, [
 (("chap", "1", "THE TOY SUPERMARKET"), "Chapter one. The toy supermarket."),
 (("tl", [("1948", "Baby furniture"), ("1957", "Toys R Us"), ("1973", "Geoffrey on TV"), ("1978", "Public company")], 2),
  "In nineteen forty eight, a young World War Two veteran named Charles Lazarus opened a baby furniture store in Washington, D C."),
 (("chain", ["SELL A CRIB", "NEVER COME BACK", "SELL A TOY", "THEY COME BACK"], 4),
  "He noticed a problem. A family buys a crib once. But toys break, kids grow, and birthdays come every year. Toy customers kept coming back."),
 (("scene", "early", ""), "So in nineteen fifty seven he went all in on toys, and built something nobody had seen before. A toy store that worked like a supermarket. Huge floors, long aisles, carts, and thousands of toys stacked to the ceiling."),
 (("scene", "geoffrey", ""), "It had a mascot, a giraffe that started out in ads as Doctor G. Raffe, and later became Geoffrey. From nineteen seventy three, he was on TV. And every kid in America knew the jingle."),
 (("scene", "carts", ""), "For millions of American families, the yearly trip to Toys R Us was a ritual. Parents pushed the cart. Kids pointed at everything. And the store was built to make that trip feel bigger than any other shopping trip of the year."),
 (("big", "1,500+", "stores worldwide by 2005"), "The company went public in nineteen seventy eight and kept growing. By twenty oh five it had more than fifteen hundred stores around the world."),
 (("chain", ["HUGE CHOICE", "LOW PRICES", "DESTINATION", "CHRISTMAS RUSH"], 4),
  "The business model was simple. Have every toy, at a fair price, in a store so big that a trip there felt like an event. Then win Christmas. Toy stores make a huge share of their money in the last weeks of the year."),
 (("big", "BUT", "the world was about to change"), "But by the late nineteen nineties, two things were coming for that model. Big discount stores that sold toys as a side business. And the internet."),
]),
("c2", "Leopard_Print_Elevator", 0, [
 (("chap", "2", "THE AMAZON DEAL"), "Chapter two. The Amazon deal."),
 (("big", "1999", "a rough first Christmas online"), "In nineteen ninety nine, Toys R Us had a rough first holiday season selling online. Running a web store, it turned out, was a completely different business."),
 (("doc", "AMAZON.COM · PRESS RELEASE · AUG 10, 2000", ["Ten-year strategic alliance", "Amazon: website, warehouses, shipping", "Toysrus.com: picks and buys the toys", "Amazon gets fees + a cut of sales"], "10 YEARS"),
  "[V2] Amazon and Toys R Us announce a ten year strategic alliance. Amazon will build the site, store the inventory, ship the orders and handle customer service. Toys R Us will choose and buy the toys."),
 (("chain", ["TOYS R US PAYS", "AMAZON RUNS THE SITE", "AMAZON LEARNS TOYS", "AMAZON SELLS TOYS"], 4),
  "On paper, it was smart. Toys R Us got the best online store in the world. But think about who was learning what. Toys R Us paid Amazon to run its online business. And Amazon was learning the toy business."),
 (("big", "6 YEARS", "toysrus.com ran on Amazon"), "For six years, if you went to toysrus dot com, you ended up shopping on Amazon. Amazon saw the customers, the searches, and what sold. Toys R Us got a check and a partner. It didn't get a website of its own."),
 (("tl", [("2000", "Deal signed"), ("2004", "Lawsuits"), ("2006", "Deal ends"), ("2009", "Settled")], 2),
  "Toys R Us believed it had an exclusive deal. Then other sellers started offering toys on Amazon. In twenty oh four, Toys R Us sued. Amazon sued back."),
 (("vs", "TOYS R US ASKED FOR", "~$93M", "AMAZON PAID", "$51M", 2),
  "Toys R Us won the right to leave in twenty oh six. In twenty oh nine, Amazon settled for fifty one million dollars. Toys R Us had asked for about ninety three."),
 (("doc", "QUARTZ · SEPTEMBER 18, 2017", ["New tech chief, hired in 2016:", "\"In a year to two years,", "we have to catch up on", "10 years of innovation.\""], "LOST DECADE"),
  "[V2] In a year to two years, we have to catch up on ten years of innovation."),
 (("big", "WAIT", "this didn't kill it"), "That was Toys R Us's own technology chief, in twenty seventeen. It lost a decade online. But wait. Losing a decade online hurts. It doesn't, on its own, wipe out a company with eleven billion dollars in sales. Something else did."),
]),
("c3", "Infinite_Perspective", 0, [
 (("chap", "3", "THE $6.6 BILLION DECISION"), "Chapter three. The six point six billion dollar decision."),
 (("doc", "TOYS \"R\" US · 8-K · JULY 21, 2005", ["Acquisition completed: $6.6 billion", "Buyers: Bain Capital, KKR, Vornado", "Each owns an equal stake", "Company is now private"], "SOLD"),
  "[V2] Toys R Us has completed its sale to Bain Capital, K K R and Vornado Realty Trust for six point six billion dollars. Each owns an equal stake."),
 (("count", 0, 6.6, "$", "B", "TOYS \"R\" US BUYOUT · 2005", "gold"), "This was a leveraged buyout. And that one word, leveraged, is the whole story."),
 (("chain", ["BUYERS PUT IN CASH", "BORROW THE REST", "DEBT GOES ON THE COMPANY", "COMPANY PAYS IT"], 4),
  "Here's how it works. The buyers put in some of their own money and borrow the rest. But the debt doesn't sit on the buyers. It goes on the company they just bought. Toys R Us itself had to pay it back."),
 (("vs", "IF IT WORKS", "BIG RETURNS", "IF IT DOESN'T", "THE COMPANY PAYS", 0),
  "For the buyers, that's the appeal. If the plan works, they earn a big return on a fairly small amount of their own money. If it doesn't, the company carries most of the damage. And a toy store lives or dies on one season a year."),
 (("big", "$5.2B", "debt still on the books in 2017"), "Twelve years later, Toys R Us still had about five point two billion dollars of debt."),
 (("count", 0, 400, "$", "M", "INTEREST · PER YEAR (APPROX.)", "red"), "And it was paying about four hundred million dollars in interest. Every single year."),
 (("receipt2", "TOYS \"R\" US · FISCAL 2016", [("NET SALES", "$11,540M"), ("OPERATING PROFIT", "$460M"), ("INTEREST EXPENSE", "-$457M"), ("NET LOSS", "-$36M")], "COMPANY RESULTS, MARCH 2017"),
  "Look at its last full year before bankruptcy. Eleven and a half billion dollars in sales. Four hundred sixty million in operating profit. Then four hundred fifty seven million in interest. And a net loss."),
 (("dollar", "EVERY $1 OF OPERATING PROFIT · 2016", [("interest", 99, "red"), ("left", 1, "gold")]),
  "Out of every dollar Toys R Us earned from actually selling toys, about ninety nine cents went to interest. That's our math from the company's own numbers."),
 (("big", "BUT", "it was still a profitable business"), "Read that again. This wasn't a dying business that couldn't sell toys. Before interest, it was profitable. Its customers still came. The problem was who got the money first."),
 (("vs", "INTEREST · 2016", "$457M", "STORES & TECH (CAPEX) · 2016", "$252M", 1),
  "And it spent almost twice as much on interest as it invested in its stores and technology. Two hundred fifty two million dollars, against four hundred fifty seven."),
 (("chain", ["NO CASH", "TIRED STORES", "FEWER SHOPPERS", "LESS CASH"], 4),
  "That's the trap. The stores needed new floors, new staff, a new website. But the cash went to the lenders. Older stores bring fewer shoppers. Fewer shoppers mean even less cash."),
 (("big", "BUT", "one bad season would be enough"), "The company could survive like this, just barely, as long as nothing went wrong. But in retail, something always goes wrong."),
]),
("c4", "Reawakening", 0, [
 (("chap", "4", "THE LAST CHRISTMAS"), "Chapter four. The last Christmas."),
 (("big", "SEPT 2017", "seven months of failed talks"), "By twenty seventeen, the debt was closing in. For seven months, Toys R Us tried to get relief from its lenders."),
 (("chain", ["BANKRUPTCY RUMORS", "TOY MAKERS WORRY", "SHIPMENTS SLOW", "EMPTY SHELVES"], 4),
  "In early September, news reports said it might file for bankruptcy. Toy makers got nervous. Would they get paid? Some started holding back shipments. Right before Christmas."),
 (("doc", "CHAPTER 11 · SEPTEMBER 18, 2017", ["Toys \"R\" Us files Chapter 11", "Debt: about $5 billion", "$2 billion+ to keep paying suppliers", "Goal: save the holidays"], "CHAPTER 11"),
  "[V2] On September eighteenth, twenty seventeen, Toys R Us files for Chapter eleven bankruptcy protection, and asks the court to approve more than two billion dollars of financing to keep paying its suppliers."),
 (("scene", "store2", ""), "The plan was to fix the debt and keep the stores open. But it all depended on one thing. A good Christmas."),
 (("chain", ["STORE IN BANKRUPTCY", "SHOPPERS WORRY", "GIFT CARDS? RETURNS?", "THEY GO ELSEWHERE"], 4),
  "But a store in bankruptcy has a problem at Christmas. Shoppers start to wonder. Will my gift card still work? Can I return this in January? And when they wonder, many of them just go somewhere else."),
 (("big", "CLOSED", "the holiday season was a disaster"), "It wasn't. The company later called the twenty seventeen holiday season devastating. In January, it said about one hundred eighty stores would close."),
 (("tl", [("SEP", "Chapter 11"), ("JAN", "~180 closures"), ("MAR", "Liquidation"), ("JUN", "Last day")], 3),
  "Then in March twenty eighteen, with no buyer and no deal with the lenders, Toys R Us gave up on its American business. Everything would be sold off."),
 (("scene", "closed19", ""), "On June twenty ninth, twenty eighteen, the last American stores closed. A week after the liquidation was announced, the founder, Charles Lazarus, died at ninety four."),
 (("chain", ["THE BUYOUT", "THE DEBT", "NO INVESTMENT", "NO SAFETY NET"], 4),
  "So Amazon and Walmart were real pressure. But plenty of stores face pressure. Toys R Us faced it with no money left over, because every year the profit went to the debt. When the bad Christmas came, there was nothing to fall back on."),
]),
("c5", "Blue_Skies", 0, [
 (("chap", "5", "BACK FROM THE DEAD"), "Chapter five. Back from the dead."),
 (("big", "2021", "WHP Global buys the brand"), "Here's the twist. The name never really died. In twenty twenty one, a brand management company called WHP Global took control of Toys R Us."),
 (("chain", ["THE NAME", "THE GIRAFFE", "THE MEMORIES", "LICENSED OUT"], 4),
  "But it didn't buy the old business. It bought the name, the giraffe, and the memories. Then it licensed them out. First to shops inside Macy's. Then to airports and outlet malls."),
 (("scene", "denver", ""), "This is a Toys R Us at an outlet mall in Denver, photographed this summer."),
 (("big", "160", "U.S. standalone stores this holiday season"), "And this fall, the company announced a hundred twenty new standalone stores, run with a partner called Go Retail Group. That makes about one hundred sixty in time for Christmas."),
 (("big", "37", "countries with Toys R Us stores, the owner says"), "Its owner says the brand now does more than two billion dollars a year in retail sales, in thirty seven countries. Not bad for a name that was liquidated eight years ago."),
 (("vs", "THE OLD TOYS R US", "$5B DEBT", "THE NEW TOYS R US", "A LICENSE", 2),
  "So why can it work now, when it couldn't then? Because the new Toys R Us is a different kind of business. Smaller stores, partners who run them, and no five billion dollars of buyout debt sitting on top."),
 (("big", "THE LESSON", "profit isn't the same as cash you keep"),
  "And that's the lesson. Toys R Us didn't die because nobody wanted toys. It was making money right up to the end. It died because the money was already spoken for, before a single toy was sold."),
 (("big", "ASK WHO GETS PAID FIRST", "the question to ask about any business"),
  "So when you look at any company, don't just ask how much it earns. Ask who gets paid first. For Toys R Us, it was never the kids, and it was never the stores. It was the lenders."),
]),
]

if __name__ == "__main__":
    import re
    n = sum(len(re.findall(r"[A-Za-z0-9']+", s[5:] if s.startswith("[V2] ") else s)) for _, _, _, ss in CAPS for _, s in ss)
    print("palavras", n)
