# Empire Math #7 — formato B (como o dinheiro funciona) · qua 23/12/2026 21:00
# "Why Movie Theater Popcorn Is So Expensive"
# Fontes: AMC Q3 2026 (StockTitan 06/11/2026 + DCNF/BizPac Review 19/11/2026, ambos das SEC filings): ticket médio EUA US$ 13,55, comida/bebida
# por pessoa EUA US$ 8,85, lucro líquido US$ 109,3 mi, receita recorde US$ 1,711 bi, Aron "finally ... recovered"; AMC 10-K FY2025: F&B US$ 1.671,3 mi,
# custo F&B US$ 327,0 mi (19,6%), prejuízo US$ 632,4 mi, motivos do F&B por pessoa (preço, mais gente comprando; Stubs vindo mais);
# Cinemark Q4/FY2025 (release 8-K ex. 99.1) EUA: ticket US$ 10,52, concessões por pessoa US$ 8,30, film rentals & advertising 58,0% da bilheteria,
# concession supplies 18,9% (cálculo a partir dos valores); Cinemark 10-K FY2025: sliding scale; Fox Business/WSJ 2017 (Last Jedi ~65%, 4 semanas,
# típico ~55%, hits ~60%); Stanford GSB 2009 (Hartmann & Gil: ~20% da receita, ~40% do lucro; die-hards); Smithsonian 2013 + AOL (Depressão 5–10 cents,
# proibição por causa do carpete, rede de Dallas 80 x 5 cinemas, 1945 > metade da pipoca, 90 mi/semana em 1930); AMC press release 25/11/2025 (Popcorn Pass).
TITLE = "Why Movie Theater Popcorn Is So Expensive"
CHNAME = {"c0": "", "c1": "WHERE YOUR TICKET GOES", "c2": "THE 20-CENT BUCKET", "c3": "HOW POPCORN SAVED THE MOVIES", "c4": "THE REAL CUSTOMER", "c5": "THE POPCORN PASS"}
BGPH = []
MUSIC = {k: k.replace("_-_", " - ").replace("_", " ") for k in ("Daily_Beetle", "Funky_Chunk", "Groove_Grove", "Hep_Cats", "Off_to_Osaka", "Pamgaea")}
PHOTOS = {k: k + ".jpg" for k in ("popcorn", "stand", "empty", "butter", "amcext", "machine", "kernels", "vendor", "audit", "regular")}
SCENE_BG = {"AMC · FOOD & DRINK PER GUEST · U.S. · Q3 2026": "regular", "90 MILLION": "audit", "WITHOUT IT?": "empty", "AMC · FOOD & DRINK SALES · 2025": "amcext"}
HOOK0 = ("20 CENTS", "OF EVERY SNACK DOLLAR")
VOICE2 = "Kore"
END_Q = "What's the most you've ever paid for movie popcorn? Tell us below."
NEG = ("BUT", "WAIT", "BUT WHY?")

CAPS = [
("c0", "Daily_Beetle", 0, [
 (("scene", "popcorn", ""), "This is a large popcorn at an AMC theater. And it might be the most profitable thing in the entire building."),
 (("count", 0, 8.85, "$", "", "AMC · FOOD & DRINK PER GUEST · U.S. · Q3 2026", "gold"), "This summer, the average AMC guest in America spent eight dollars and eighty five cents on food and drinks. Every single visit."),
 (("receipt2", "MOVIE NIGHT FOR FOUR · AMC", [("4 TICKETS x $13.55", "$54.20"), ("4 x FOOD & DRINK $8.85", "$35.40"), ("TOTAL, BEFORE FEES", "$89.60")], "AMC AVERAGES, Q3 2026 · OUR MATH"),
  "Add the average ticket, thirteen dollars and fifty five cents, and a night at the movies for a family of four comes to about eighty nine dollars and sixty cents. Before booking fees."),
 (("dollar", "EVERY $1 AT THE SNACK COUNTER", [("the theater keeps", 80, "gold"), ("the food itself", 20, "red")]),
  "Now here's the strange part. Out of every dollar you spend at that counter, the food itself costs the theater only about twenty cents."),
 (("big", "BUT WHY?", "the real answer starts with the ticket"), "So why is it so expensive? The easy answer is greed. But the real answer starts with the ticket. Because the theater barely gets to keep it."),
 (("chain", ["THE TICKET", "THE STUDIO'S CUT", "THE POPCORN", "THE PROFIT"], 4),
  "This is the money behind every movie night. Who gets each cent of your ticket, why popcorn pays the bills, and how this one snack has kept movie theaters alive for almost a hundred years."),
]),
("c1", "Funky_Chunk", 0, [
 (("chap", "1", "WHERE YOUR TICKET GOES"), "Chapter one. Where your ticket goes."),
 (("big", "$10.52", "average Cinemark ticket · U.S. · 2025"), "Let's start with a real ticket. In twenty twenty five, the average ticket at Cinemark, one of the biggest chains in America, cost ten dollars and fifty two cents."),
 (("dollar", "EVERY $1 OF A CINEMARK TICKET · U.S. · 2025", [("film rentals & ads", 58, "red"), ("the theater keeps", 42, "gold")]),
  "But most of that money never stays with the theater. Cinemark paid about fifty eight cents of every ticket dollar in America for film rentals and advertising. The theater kept about forty two."),
 (("big", "~$4.42", "what the theater keeps from that ticket (our math)"), "So from a ten dollar ticket, the theater keeps about four dollars and forty two cents. And out of that, it still has to pay for the building, the screens, the staff and the electricity."),
 (("doc", "REPORTED TERMS · STAR WARS: THE LAST JEDI · 2017", ["Studio's share of ticket sales: about 65%", "Minimum run: four weeks", "In the theater's biggest auditorium", "Break a rule: +5% to the studio"], "65%"),
  "[V2] For Star Wars, The Last Jedi, Disney reportedly asked theaters for about sixty five percent of ticket sales, and at least four weeks in their biggest auditorium."),
 (("vs", "TYPICAL RELEASE", "~55%", "BIG HIT", "~60%", 0), "That was extreme. But the pattern is normal. Studios typically take around fifty five percent of ticket sales. For the biggest hits, closer to sixty."),
 (("chain", ["OPENING WEEKEND", "STUDIO TAKES MORE", "LATER WEEKS", "THEATER TAKES MORE"], 4),
  "And the split usually slides. Most deals follow a sliding scale agreed before the movie opens. The studio's share is biggest when the crowds are biggest. The theater's share grows later, when the seats are emptier."),
 (("big", "BUT", "there's one thing the studio never touches"), "But there's one thing in that building the studio never gets a single cent of."),
]),
("c2", "Groove_Grove", 0, [
 (("chap", "2", "THE 20-CENT BUCKET"), "Chapter two. The twenty cent bucket."),
 (("scene", "stand", ""), "The snack counter. Every dollar you spend here stays with the theater."),
 (("count", 0, 8.30, "$", "", "CINEMARK · CONCESSIONS PER GUEST · U.S. · 2025", "gold"), "At Cinemark, the average American guest spent eight dollars and thirty cents on concessions in twenty twenty five. Not much less than the ticket."),
 (("bars2", "AMC · FOOD & DRINK PER GUEST · Q3 ($)", [("2019", 4.82), ("2026", 7.87)], "$#", 1),
  "And that number has been climbing fast. In the summer of twenty nineteen, the average AMC guest spent four dollars and eighty two cents on food and drinks. This summer, seven eighty seven. Up about sixty three percent."),
 (("vs", "AMC TICKET · SINCE 2019", "+39%", "AMC SNACKS · SINCE 2019", "+63%", 2),
  "Over the same years, the average AMC ticket went up about thirty nine percent. And U.S. consumer prices, about thirty one. The snack counter is where prices moved the most."),
 (("receipt2", "AMC · FOOD & DRINK · 2025 (10-K)", [("SALES", "$1,671M"), ("COST OF THE FOOD", "-$327M"), ("COST PER $1", "19.6 CENTS")], "OUR MATH FROM THE ANNUAL REPORT"),
  "And the food is cheap. AMC spent three hundred twenty seven million dollars on food and drink costs, against one point six seven billion in sales. About twenty cents per dollar."),
 (("vs", "AMC · FOOD COST", "19.6%", "CINEMARK U.S. · SUPPLIES", "18.9%", 0),
  "At Cinemark's American theaters, the supplies came to about nineteen cents. Two different chains, the same answer."),
 (("scene", "kernels", ""), "Popcorn is the purest version of this. It's corn, oil and salt, puffed up with air. Cheap to store, quick to make, and it smells like the movies."),
 (("scene", "butter", ""), "It's so cheap that AMC Stubs members get a free refill on a large popcorn. A second bucket barely costs the theater anything. The first one already paid for it."),
 (("vs", "ONE TICKET · THEATER KEEPS", "~$4.42", "ONE SNACK ORDER · KEEPS", "~$6.73", 2),
  "Now put the two side by side. From the average ticket, Cinemark keeps about four dollars forty two. From the average snack order, after paying for the food, it keeps about six seventy three."),
 (("big", "+52%", "more kept from snacks than from tickets (our math)"), "That's about fifty two percent more money from the snacks than from the movie itself. The guest spends less at the counter, and the theater keeps more."),
 (("doc", "STANFORD GRADUATE SCHOOL OF BUSINESS · 2009", ["Concessions: about 20% of gross revenue", "...but about 40% of theaters' profits", "Ticket revenue: shared with distributors", "Concession revenue: kept by the theater"], "40%"),
  "[V2] Concessions are about twenty percent of gross revenue, but about forty percent of theaters' profits. Ticket money is shared with the distributors. Snack money is not."),
 (("big", "WAIT", "is the movie just the bait?"), "Wait. So is a movie theater really in the movie business? Or is it a snack bar with a very big screen?"),
 (("big", "1930s", "theaters didn't even want popcorn"), "To answer that, you have to go back to the Great Depression. Because back then, movie theaters didn't even want popcorn."),
]),
("c3", "Hep_Cats", 0, [
 (("chap", "3", "HOW POPCORN SAVED THE MOVIES"), "Chapter three. How popcorn saved the movies."),
 (("big", "90 MILLION", "Americans at the movies every week · 1930"), "By nineteen thirty, with sound in the movies, about ninety million Americans were going to the movies every single week, according to the Smithsonian."),
 (("big", "NO FOOD", "the movie palaces banned snacks"), "But the grand movie palaces of that era did not want food inside. Owners didn't want popcorn ground into their expensive carpets."),
 (("scene", "vendor", ""), "So vendors set up their carts outside, and sold popcorn to people on their way in."),
 (("big", "5 CENTS", "a bag of popcorn in the Depression"), "A bag cost five or ten cents. In the middle of the Depression, it was a treat almost anyone could still afford."),
 (("chain", ["DEPRESSION", "TICKETS FALL", "POPCORN SELLS", "THEATERS SURVIVE"], 4),
  "And when the movie business started to sink in the mid nineteen thirties, the theaters that started serving popcorn and snacks were the ones that survived."),
 (("vs", "80 THEATERS · POPCORN", "PROFIT", "5 THEATERS · NO POPCORN", "IN THE RED", 1),
  "One Dallas chain put popcorn machines in eighty of its theaters. The five that didn't get one saw their profits go into the red within two years."),
 (("big", "1945", "over half of America's popcorn eaten at the movies"), "Then World War Two rationed sugar, so candy got scarce. By nineteen forty five, more than half of all the popcorn eaten in America was eaten at the movies."),
 (("big", "1957", "\"Let's All Go to the Lobby\""), "In nineteen fifty seven, theaters started playing a forty second cartoon that told the whole audience to get up and go buy snacks. It was called Let's All Go to the Lobby. Today it's in the National Film Registry."),
 (("chain", ["1950s: TV", "AUDIENCES STAY HOME", "1970s: MICROWAVE", "POPCORN GOES HOME"], 4),
  "Then television arrived, and audiences started staying home. By the nineteen seventies, the microwave brought popcorn home too. But the theaters never let go of it. It was too good a business."),
 (("scene", "machine", ""), "The snack bar became the theater's real engine. And eighty years later, it still is."),
 (("big", "BUT", "cheap food doesn't have to be expensive"), "But cheap ingredients don't explain the price. Cheap food doesn't have to be expensive. So why is it?"),
]),
("c4", "Off_to_Osaka", 0, [
 (("chap", "4", "THE REAL CUSTOMER"), "Chapter four. The real customer."),
 (("big", "2009", "two economists open the books of a theater chain"), "In two thousand nine, two economists, Wesley Hartmann of Stanford and Ricard Gil of UC Santa Cruz, studied real sales data from a chain of movie theaters in Spain."),
 (("chain", ["BAD MOVIE WEEK", "FEWER GUESTS", "SNACKS STILL SELL", "THE DIE-HARDS"], 4),
  "They noticed something. In weeks when attendance was low, snack sales were proportionally higher. The people who show up even for a bad movie are the same people who buy the big popcorn."),
 (("chain", ["BUYS ONLINE", "COMES IN A GROUP", "BUYS MORE SNACKS", "PAYS MORE"], 4),
  "They found other patterns too. People who bought their tickets online bought more snacks than people who paid at the door. So did groups, like families and teenagers. The planners and the crowds are the best customers at the counter."),
 (("vs", "RAISE EVERY TICKET", "FEWER PEOPLE", "PRICEY POPCORN", "FANS PAY MORE", 2),
  "So the theater has a choice. It could raise every ticket, and push the casual moviegoer to stay home. Or it can keep tickets lower, and charge the big fans through the popcorn."),
 (("big", "THE FILTER", "the snack price sorts the audience"),
  "Economists call this price discrimination. The popcorn price works like a filter. The guest who wants the full experience pays more. The guest who just wants the movie skips the counter. And both of them still buy a ticket."),
 (("vs", "CHEAP PRINTER", "PRICEY INK", "CHEAP-ISH TICKET", "PRICEY POPCORN", 0),
  "It's the same trick as a cheap printer with expensive ink. Get people through the door with a price that feels fair, and earn the real money on what they buy once they're inside. And inside a theater, there's no grocery store next door."),
 (("count", 0, 1.67, "$", "B", "AMC · FOOD & DRINK SALES · 2025", "gold"), "For the biggest theater chain in the world, this isn't a side business. In twenty twenty five, AMC sold one point six seven billion dollars of food and drinks."),
 (("count", 0, 632, "$", "M", "AMC · NET LOSS · 2025", "red"), "And AMC still lost six hundred thirty two million dollars that year."),
 (("big", "WITHOUT IT?", "the losses would be far bigger"), "After paying for the food itself, the counter left AMC more than one point three billion dollars to cover everything else. Without it, the losses would have been far, far bigger."),
 (("count", 0, 109.3, "$", "M", "AMC · NET EARNINGS · Q3 2026", "gold"),
  "This fall, on record revenue, AMC finally reported a real profit. A hundred nine million dollars in one quarter. Its CEO said, today, we can finally say that AMC has recovered."),
]),
("c5", "Pamgaea", 0, [
 (("chap", "5", "THE POPCORN PASS"), "Chapter five. The popcorn pass."),
 (("doc", "AMC THEATRES · PRESS RELEASE · NOV 25, 2025", ["AMC Popcorn Pass: $29.99 a year", "50% off one large popcorn, every day", "For AMC Stubs members", "Valid through December 31, 2026"], "ENDS DEC 31"),
  "[V2] AMC Popcorn Pass. Twenty nine ninety nine a year. Half off one large popcorn, every day, for AMC Stubs members. Valid through December thirty first, twenty twenty six."),
 (("big", "HALF OFF?", "its most profitable product"), "That pass runs out at the end of this month. So why would a theater cut its most profitable product in half?"),
 (("chain", ["$29.99 UP FRONT", "MORE VISITS", "MORE TICKETS", "FULL-PRICE SODA"], 4),
  "Because the pass isn't really about the popcorn. You pay up front, so you want to use it. That means more visits. And every visit is a ticket, a drink, maybe some candy, at full price."),
 (("receipt2", "THE PASS MATH · EXAMPLE", [("PASS, ONE YEAR", "$29.99"), ("LARGE AT $10, HALF OFF", "-$5 EACH"), ("BREAK EVEN", "6 VISITS")], "PRICES VARY BY THEATER · NOT ADVICE"),
  "The math for the customer is simple. If a large popcorn costs ten dollars at your theater, half off saves five, and the pass pays for itself on the sixth visit. Prices vary by theater, so it's your own math to do. But for AMC, the real value is in the visits."),
 (("big", "MORE VISITS", "AMC's 10-K: Stubs members come more often"),
  "AMC's own annual report shows the trade off. Spending per guest went up, thanks to higher prices and more people buying. It was held back a little by Stubs members coming more often, and buying fewer items each time."),
 (("chain", ["CHEAP TICKET", "FULL THEATER", "BUSY COUNTER", "THE PROFIT"], 4),
  "So the next time you see a discount ticket night, you'll know what's going on. The ticket gets you in the door. The counter is where the theater makes its money."),
 (("big", "THE LESSON", "ask where the business keeps its money"),
  "And that lesson goes way beyond the movies. When something is surprisingly cheap, ask where the business keeps its money. At the movies, it was never really the movie. It was always the popcorn."),
]),
]

if __name__ == "__main__":
    import re
    n = sum(len(re.findall(r"[A-Za-z0-9']+", s[5:] if s.startswith("[V2] ") else s)) for _, _, _, ss in CAPS for _, s in ss)
    print("palavras", n)
