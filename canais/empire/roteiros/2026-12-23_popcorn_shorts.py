# Empire Math — shorts cortados do longo "Why Movie Theater Popcorn Is So Expensive" (qua 23/12/2026).
# Fatos = os do longo (AMC 10-K FY2025 e Q3 2026; Cinemark Q4/FY2025; Fox Business 2017; Stanford GSB 2009; Smithsonian 2013; AMC 25/11/2025).
# Ângulo: produto físico na mão + "como ganham dinheiro"; 2 shorts "X vs Y" no título (MANUAL, "O que funciona" 21/12).
HEADER = "EMPIRE MATH · MOVIE POPCORN"
HOOKS = {"s1": ("20 CENTS", "OF EVERY SNACK $1"), "s3": ("BANNED", "THEN IT SAVED THEM"), "s5": ("HALF OFF", "WHY WOULD AMC?")}
TRACKS = [("Vibing_Over_Venus", 0), ("Easy_Lemon", 0), ("Opportunity_Walks", 0), ("Local_Forecast_-_Elevator", 0), ("Merry_Go", 0), ("Happy_Alley", 0)]
TNAME = {k: k.replace("_-_", " - ").replace("_", " ") for k, _ in TRACKS}
END = (("end",), "Full breakdown on the channel. What do you pay for a large?")
SHORTS = [
("s1", "2026-12-23T22:00:00", "Movie Popcorn: The Food Costs About 20 Cents a Dollar", "popcorn", [
 (("dollar", "EVERY $1 AT THE SNACK COUNTER", [("the theater keeps", 80, "gold"), ("the food itself", 20, "red")]),
  "Every time you spend a dollar at the movie theater snack counter, the food itself costs the theater about twenty cents."),
 (("receipt2", "AMC · FOOD & DRINK · 2025", [("SALES", "$1,671M"), ("COST OF THE FOOD", "-$327M"), ("COST PER $1", "19.6 CENTS")], "AMC ANNUAL REPORT · OUR MATH"),
  "That's straight from AMC's annual report. One point six seven billion dollars in food and drink sales. Three hundred twenty seven million in food costs."),
 (("vs", "AMC · FOOD COST", "19.6%", "CINEMARK U.S.", "18.9%", 0), "At Cinemark's American theaters, it was about nineteen cents. Two chains, the same answer."),
 (("scene", "kernels", ""), "Popcorn is the best example. Corn, oil and salt, puffed up with air."),
 (("big", "BUT", "the ticket is the real problem"), "So why is it so expensive? Because the theater barely keeps your ticket. The studio takes most of it. The popcorn is where the theater makes its money."),
 END]),
("s2", "2026-12-24T14:00:00", "Ticket vs Popcorn: Which Makes Theaters More?", "stand", [
 (("vs", "ONE TICKET · THEATER KEEPS", "~$4.42", "ONE SNACK ORDER · KEEPS", "~$6.73", 2),
  "Ticket versus popcorn. Which one makes a movie theater more money? It's not even close."),
 (("big", "$10.52", "average Cinemark ticket · U.S. · 2025"), "In twenty twenty five, the average Cinemark ticket in America cost ten dollars and fifty two cents."),
 (("dollar", "EVERY $1 OF A CINEMARK TICKET", [("film rentals & ads", 58, "red"), ("the theater keeps", 42, "gold")]),
  "But about fifty eight cents of every ticket dollar went to film rentals and advertising. The theater kept about four forty two."),
 (("count", 0, 8.30, "$", "", "CINEMARK · CONCESSIONS PER GUEST · U.S. · 2025", "gold"), "The average guest also spent eight dollars and thirty cents on snacks. And the food only costs about nineteen cents per dollar."),
 (("big", "+52%", "more kept from snacks than from tickets (our math)"), "So the theater keeps about six seventy three from the snacks. Fifty two percent more than from the movie itself."),
 END]),
("s3", "2026-12-24T22:00:00", "Movie Theaters Once Banned Popcorn. Then It Saved Them.", "vendor", [
 (("scene", "vendor", ""), "Movie theaters used to ban popcorn. Owners didn't want it ground into their fancy carpets."),
 (("big", "5 CENTS", "a bag of popcorn in the Depression"), "So vendors sold it outside, for five or ten cents a bag. In the Great Depression, almost anyone could afford that."),
 (("vs", "80 THEATERS · POPCORN", "PROFIT", "5 THEATERS · NO POPCORN", "IN THE RED", 1),
  "Then one Dallas chain put popcorn machines in eighty theaters. The five without one saw profits go into the red within two years."),
 (("big", "1945", "over half of America's popcorn eaten at the movies"), "By nineteen forty five, more than half of the popcorn eaten in America was eaten at the movies."),
 (("big", "40%", "of theater profits from concessions (Stanford, 2009)"), "Today, economists estimate concessions bring in about forty percent of theater profits. The snack they banned is what keeps them open."),
 END]),
("s4", "2026-12-25T14:00:00", "AMC vs Cinemark: The Same Popcorn Math", "amcext", [
 (("vs", "AMC · FOOD COST", "19.6%", "CINEMARK U.S. · SUPPLIES", "18.9%", 0), "AMC versus Cinemark. Two rival theater chains, two different annual reports, and the exact same popcorn math."),
 (("count", 0, 8.85, "$", "", "AMC · FOOD & DRINK PER GUEST · U.S. · Q3 2026", "gold"), "At AMC, the average American guest spent eight dollars and eighty five cents on food and drinks this summer."),
 (("count", 0, 8.30, "$", "", "CINEMARK · CONCESSIONS PER GUEST · U.S. · 2025", "gold"), "At Cinemark, the number was eight dollars and thirty cents per guest last year. Almost the same as a ticket."),
 (("chain", ["$1 AT THE COUNTER", "~20 CENTS OF FOOD", "~80 CENTS KEPT", "PAYS THE BILLS"], 4),
  "And at both, the food costs only about twenty cents of every dollar you spend. The rest stays with the theater."),
 (("big", "~55%", "typical studio share of ticket sales"), "Why? Because the studios usually take more than half of every ticket. The snack bar is the one place the theater keeps the money."),
 END]),
("s5", "2026-12-25T22:00:00", "Why Would AMC Sell Popcorn at Half Price?", "popcorn", [
 (("scene", "popcorn", ""), "AMC sells a pass that cuts its most profitable product in half. Here's why that makes sense."),
 (("doc", "AMC POPCORN PASS · NOV 2025", ["$29.99 a year", "50% off one large popcorn, every day", "AMC Stubs members", "Valid through December 31, 2026"], "HALF OFF"),
  "Twenty nine ninety nine a year. Half off one large popcorn, every day, through December thirty first."),
 (("chain", ["$29.99 UP FRONT", "MORE VISITS", "MORE TICKETS", "FULL-PRICE SODA"], 4),
  "Think about it. You pay up front, so you want to get your money's worth. That means more visits. And every visit is a ticket, a drink, maybe candy, at full price."),
 (("big", "~20 CENTS", "food cost per $1 of snacks (AMC 10-K)"), "And even at half price, a bucket of popcorn costs the theater very little to make. The pass isn't about popcorn. It's about getting you back in the building, again and again, all year long."),
 END]),
("s6", "2026-12-26T14:00:00", "AMC Snacks Rose 63%. Tickets Rose 39%.", "regular", [
 (("vs", "AMC TICKET · SINCE 2019", "+39%", "AMC SNACKS · SINCE 2019", "+63%", 2),
  "Since twenty nineteen, the average AMC ticket went up thirty nine percent. What people spend on snacks went up sixty three."),
 (("bars2", "AMC · FOOD & DRINK PER GUEST · Q3 ($)", [("2019", 4.82), ("2026", 7.87)], "$#", 1),
  "In the summer of twenty nineteen, the average AMC guest spent four eighty two on food and drinks. This summer, seven eighty seven."),
 (("receipt2", "MOVIE NIGHT FOR FOUR · AMC", [("4 TICKETS x $13.55", "$54.20"), ("4 x FOOD & DRINK $8.85", "$35.40"), ("TOTAL, BEFORE FEES", "$89.60")], "AMC AVERAGES, Q3 2026 · OUR MATH"),
  "So a family of four now spends about eighty nine sixty on an average night at an American AMC. Before booking fees."),
 (("big", "WHY?", "the theater keeps the snack money"), "Why did snacks climb faster? Because the studio takes a big share of every ticket. The snack money stays with the theater, so that's where prices move."),
 END]),
]
