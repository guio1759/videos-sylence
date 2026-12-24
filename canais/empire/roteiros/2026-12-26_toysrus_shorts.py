# Empire Math — shorts cortados do longo "Why Toys R Us Really Died (It Wasn't Amazon)" (sáb 26/12/2026).
# Fatos = os do longo (8-K 2005; release FY2016; Fox Business 2017; Fortune 2018; Amazon 2000; CBS/ABC 2009 e 2018; Retail TouchPoints 2026).
# Ângulo: "como ganham/perdem dinheiro" com número no título; 2 shorts "X vs Y" (MANUAL, "O que funciona" 21/12).
HEADER = "EMPIRE MATH · TOYS R US"
HOOKS = {"s3": ("1957", "THE TOY SUPERMARKET"), "s6": ("IT'S BACK", "160 STORES"), "s8": ("1948", "ONE MAN'S IDEA")}
TRACKS = [("Carpe_Diem", 0), ("Jazz_Brunch", 0), ("Adding_the_Sun", 0), ("Apero_Hour", 0), ("Rainbows", 0), ("Go_to_the_Picnic", 0), ("BossaBossa", 0), ("Ice_Cream_with_you", 0)]
TNAME = {k: k.replace("_-_", " - ").replace("_", " ") for k, _ in TRACKS}
END = (("end",), "Full breakdown on the channel. What was your favorite toy from there?")
SHORTS = [
("s1", "2026-12-26T22:00:00", "Toys R Us Made $460M. Interest Took $457M.", "store1", [
 (("vs", "OPERATING PROFIT · 2016", "$460M", "INTEREST PAID · 2016", "$457M", 2),
  "In its last full year before bankruptcy, Toys R Us made four hundred sixty million dollars in operating profit. Interest took four hundred fifty seven million."),
 (("receipt2", "TOYS \"R\" US · FISCAL 2016", [("NET SALES", "$11,540M"), ("OPERATING PROFIT", "$460M"), ("INTEREST EXPENSE", "-$457M"), ("NET LOSS", "-$36M")], "COMPANY RESULTS, MARCH 2017"),
  "Eleven and a half billion dollars in sales. A real profit from selling toys. And after interest, a loss."),
 (("dollar", "EVERY $1 OF OPERATING PROFIT · 2016", [("interest", 99, "red"), ("left", 1, "gold")]),
  "That's about ninety nine cents of every dollar of profit, gone to lenders. Our math, from the company's own numbers."),
 (("big", "$5.2B", "debt still on the books in 2017"), "Where did that debt come from? A six point six billion dollar buyout in twenty oh five, paid mostly with borrowed money that went on Toys R Us itself."),
 (("big", "WHY?", "nothing left for a bad Christmas"), "So when one bad Christmas came, there was nothing left to fall back on."),
 END]),
("s2", "2026-12-27T14:00:00", "Toys R Us vs Amazon: The Deal That Backfired", "store2", [
 (("big", "VS AMAZON", "the 10-year deal that backfired"),
  "Toys R Us versus Amazon. In two thousand, Toys R Us signed a ten year deal that let Amazon run its entire online store."),
 (("chain", ["TOYS R US PAYS", "AMAZON RUNS THE SITE", "AMAZON LEARNS TOYS", "AMAZON SELLS TOYS"], 4),
  "Toys R Us paid Amazon to handle the website, the warehouses and the shipping. And Amazon got to learn the toy business from the inside."),
 (("tl", [("2000", "Deal signed"), ("2004", "Lawsuits"), ("2006", "Deal ends"), ("2009", "Settled")], 2),
  "Then other sellers started offering toys on Amazon. Toys R Us sued in twenty oh four, and won the right to leave in twenty oh six."),
 (("vs", "TOYS R US ASKED FOR", "~$93M", "AMAZON PAID", "$51M", 2), "In twenty oh nine Amazon settled for fifty one million dollars. Toys R Us had asked for about ninety three."),
 (("big", "10 YEARS", "of online innovation to catch up on"), "Years later, its own tech chief said Toys R Us had to catch up on ten years of innovation. But even that isn't what finally killed it."),
 END]),
("s3", "2026-12-27T22:00:00", "How Toys R Us Invented the Toy Supermarket", "early", [
 (("scene", "early", ""), "This is an early Toys R Us, in the nineteen sixties. It changed how America bought toys."),
 (("chain", ["SELL A CRIB", "NEVER COME BACK", "SELL A TOY", "THEY COME BACK"], 4),
  "Founder Charles Lazarus started out selling baby furniture. He noticed a family buys a crib once, but toys break, and birthdays come every year."),
 (("tl", [("1948", "Baby furniture"), ("1957", "Toys R Us"), ("1973", "Geoffrey on TV"), ("1978", "Public")], 1),
  "So in nineteen fifty seven, he built a toy store that worked like a supermarket. Long aisles, carts, and thousands of toys."),
 (("scene", "carts", ""), "The trip itself became the product. A store so big that going there felt like an event."),
 (("big", "1,500+", "stores worldwide by 2005"), "By twenty oh five, there were more than fifteen hundred stores around the world. And then, one deal changed everything."),
 END]),
("s4", "2026-12-28T14:00:00", "The $6.6 Billion Deal That Doomed Toys R Us", "store1", [
 (("count", 0, 6.6, "$", "B", "TOYS \"R\" US BUYOUT · 2005", "gold"), "Six point six billion dollars. That's what Bain Capital, K K R and Vornado paid for Toys R Us in twenty oh five."),
 (("chain", ["BUYERS PUT IN CASH", "BORROW THE REST", "DEBT GOES ON THE COMPANY", "COMPANY PAYS IT"], 4),
  "It was a leveraged buyout. The buyers put in some cash and borrowed the rest. And the debt went on Toys R Us itself."),
 (("big", "$5.2B", "debt still on the books in 2017"), "Twelve years later, the company still owed about five point two billion dollars."),
 (("count", 0, 400, "$", "M", "INTEREST · PER YEAR (APPROX.)", "red"), "That meant about four hundred million dollars in interest, every single year."),
 (("chain", ["NO CASH", "TIRED STORES", "FEWER SHOPPERS", "LESS CASH"], 4),
  "Money that could have fixed the stores and the website went to the lenders instead. And in twenty seventeen, Toys R Us filed for bankruptcy."),
 END]),
("s5", "2026-12-28T22:00:00", "Why Toy Makers Stopped Shipping to Toys R Us", "store2", [
 (("big", "SEPT 2017", "bankruptcy rumors hit"), "September twenty seventeen. News reports say Toys R Us might go bankrupt. Right before Christmas."),
 (("chain", ["BANKRUPTCY RUMORS", "TOY MAKERS WORRY", "SHIPMENTS SLOW", "EMPTY SHELVES"], 4),
  "Toy makers get nervous. Will they get paid? Some start holding back shipments. Exactly when a toy store needs them most."),
 (("doc", "CHAPTER 11 · SEPTEMBER 18, 2017", ["Toys \"R\" Us files Chapter 11", "Debt: about $5 billion", "$2 billion+ to keep paying suppliers", "Goal: save the holidays"], "CHAPTER 11"),
  "So Toys R Us files for Chapter eleven, and borrows more than two billion dollars just to keep paying its suppliers."),
 (("big", "CLOSED", "a devastating holiday season"), "It wasn't enough. The company called that Christmas devastating. By March, it was shutting down its entire American business."),
 (("big", "33,000", "U.S. jobs lost in the liquidation"), "About seven hundred thirty five stores, and around thirty three thousand jobs."),
 END]),
("s6", "2026-12-29T14:00:00", "Toys R Us Died in 2018. Now It's Opening 120 Stores.", "denver", [
 (("scene", "denver", ""), "Toys R Us shut down every American store in twenty eighteen. This photo is from this summer."),
 (("big", "2021", "WHP Global buys the brand"), "In twenty twenty one, a brand company called WHP Global took control of the name. Not the old business. Just the name, the giraffe, and the memories."),
 (("big", "160", "U.S. standalone stores this holiday season"), "First came shops inside Macy's. Then this fall, a hundred twenty new standalone stores, for about one hundred sixty in total."),
 (("vs", "THE OLD TOYS R US", "$5B DEBT", "THE NEW TOYS R US", "A LICENSE", 2),
  "The difference? The new Toys R Us licenses its name to partners who run the stores. No five billion dollars of buyout debt on top."),
 (("big", "SAME NAME", "a very different business"), "Same name, same giraffe. A completely different way to make money."),
 END]),
("s7", "2026-12-29T22:00:00", "Toys R Us: $457M on Interest vs $252M on Stores", "tupelo", [
 (("vs", "INTEREST · 2016", "$457M", "STORES & TECH (CAPEX) · 2016", "$252M", 1),
  "Interest versus stores. In twenty sixteen, Toys R Us paid four hundred fifty seven million dollars in interest. It invested two hundred fifty two million in its stores and technology."),
 (("big", "1.8x", "more on interest than on investment (our math)"), "That's almost twice as much on old debt as on its own future."),
 (("chain", ["NO CASH", "TIRED STORES", "FEWER SHOPPERS", "LESS CASH"], 4),
  "And that becomes a loop. No cash means tired stores. Tired stores bring fewer shoppers. Fewer shoppers mean even less cash."),
 (("receipt2", "TOYS \"R\" US · FISCAL 2016", [("NET SALES", "$11,540M"), ("OPERATING PROFIT", "$460M"), ("INTEREST EXPENSE", "-$457M")], "COMPANY RESULTS, MARCH 2017"),
  "The crazy part? It was still selling eleven and a half billion dollars of toys a year, and making a profit before interest."),
 (("big", "WHO GETS PAID FIRST?", "the question behind every collapse"), "It didn't die because people stopped buying toys. It died because the lenders got paid first."),
 END]),
("s8", "2026-12-30T14:00:00", "The Founder Who Watched Toys R Us Close", "early", [
 (("scene", "early", ""), "In nineteen forty eight, a World War Two veteran named Charles Lazarus opened a baby furniture store in Washington."),
 (("tl", [("1948", "Baby furniture"), ("1957", "Toys R Us"), ("1978", "Public"), ("1994", "Steps down")], 1),
  "Nine years later, it became Toys R Us. He ran it for decades, until he stepped down as CEO in nineteen ninety four."),
 (("scene", "geoffrey", ""), "His stores, and Geoffrey the giraffe, became part of growing up in America."),
 (("count", 0, 6.6, "$", "B", "TOYS \"R\" US BUYOUT · 2005", "gold"), "In twenty oh five, the company was sold in a six point six billion dollar buyout, loaded with debt."),
 (("big", "MARCH 2018", "the U.S. business shuts down"), "In March twenty eighteen, Toys R Us announced it would close its American stores. About a week later, Charles Lazarus died. He was ninety four."),
 END]),
]
