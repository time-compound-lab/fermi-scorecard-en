"""Sample estimates, written BEFORE any statistic was opened, to show the method and the scoring.
Numbers, ranges, and formulas have not been changed since. (This file is frozen: see check_book.py.)

Rules, set before opening the statistics
1. No assumption, range, or formula is changed after the statistics are opened. Mistakes in a formula stay, and show up in the score.
2. The list is in order of priority. A question is dropped if its total cannot be checked against a published figure,
   or if two or more of its assumptions have no published figure (with only one missing, it is worked back from the rest).
   The first 50 questions left are used. None is picked or dropped for being right or wrong. Dropped questions are listed in actual.py (DROP).
3. A range means: "8 times out of 10, the real value should fall in here."
4. What was known when the sample was made is marked.
   seen: 2 = made knowing the total   1 = made knowing roughly how many digits it has   0 = made without knowing the total
   k:    1 = known figure   0 = judgment

q(key, question, unit, seen, [(assumption, value, low, high, unit, power (+1 multiply / -1 divide), k, reason), ...], constant)
"""
Q = {}


def q(key, title, unit, seen, fs, const=1.0):
    Q[key] = dict(title=title, unit=unit, seen=seen, const=const,
                  f=[dict(zip(("name", "v", "lo", "hi", "unit", "e", "k", "why"), x)) for x in fs])


POP = ("U.S. population", 3.4e8, 3.35e8, 3.45e8, "people", 1, 1, "about 340 million (known figure)")
HH = ("Households", 1.3e8, 1.2e8, 1.35e8, "households", 1, 0, "340 million people, 2.6 to a home")
CARS = ("Cars and light trucks", 2.7e8, 2.5e8, 2.9e8, "vehicles", 1, 1, "about 8 for every 10 people (known figure)")
ADULT = ("Adults", 2.6e8, 2.55e8, 2.7e8, "people", 1, 1, "340 million, less 80 million under 18")
ROAD = ("Miles of road", 4.2e6, 4.0e6, 4.3e6, "miles", 1, 1, "about 4 million (known figure)")
PUPIL = ("Public school students", 4.95e7, 4.8e7, 5.1e7, "students", 1, 1, "13 grades of 3.8 million (known figure)")

q("boxoffice", "What movie theaters take in at the box office in a year", "dollars", 2, [
    ("Screens", 4e4, 3.5e4, 4.5e4, "screens", 1, 1, "about 40,000 (known figure)"),
    ("Tickets per screen per day", 60, 30, 100, "tickets", 1, 0, "four showings, 15 people at each"),
    ("Price of a ticket", 11, 9, 13, "dollars", 1, 0, "$14 at night, less for matinees and kids")], 365)
q("newcar", "New cars and light trucks sold in a year", "vehicles", 2, [CARS,
    ("Years on the road", 15, 12, 20, "years", -1, 0, "few cars older than 15 in a parking lot")])
q("death", "Deaths in a year", "people", 2, [POP, ("Life expectancy", 78, 76, 80, "years", -1, 1, "men and women together (known figure)")])
q("marriage", "Marriages in a year", "marriages", 2, [
    ("People in one year of age", 4.5e6, 4.2e6, 4.8e6, "people", 1, 1, "around age 30 (known figure)"),
    ("Share who ever marry", .75, .6, .85, "", 1, 0, "one in four never does")], .5)
q("gs", "Gas stations", "stations", 2, [CARS,
    ("Gallons per vehicle per year", 500, 350, 700, "gallons", 1, 0, "a 12-gallon fill-up every nine days"),
    ("Gallons a station sells per day", 3000, 2000, 6000, "gallons", -1, 0, "300 cars at 10 gallons each")], 1 / 365)
q("coffee", "Coffee beans used in a year", "pounds", 1, [POP,
    ("Cups per person per day", 1.2, .7, 2, "cups", 1, 0, "half of us drink it, a bit over two cups each"),
    ("Coffee in one cup", .4, .3, .5, "oz", 1, 0, "two level tablespoons of grounds")], 365 / 16)
q("egg", "Eggs laid for eating in a year", "eggs", 1, [POP,
    ("Eggs per person per day", .75, .5, 1, "eggs", 1, 0, "not every morning, but baked goods count")], 365)
q("beef", "Beef eaten in a year", "pounds", 1, [POP,
    ("Beef per person per week", 1.2, .8, 1.6, "pounds", 1, 0, "two burgers and a share of a steak or roast")], 52)
q("tobacco", "Cigarettes sold in a year", "cigarettes", 1, [ADULT,
    ("Share who smoke", .12, .10, .15, "", 1, 1, "a little over one in ten (known figure)"),
    ("Cigarettes a day", 13, 10, 18, "cigarettes", 1, 0, "a pack lasts a day and a half")], 365)
q("dentist", "Working dentists", "dentists", 2, [POP,
    ("Visits per person per year", 1.7, 1, 2.5, "visits", 1, 0, "two or more for regulars, none for a third"),
    ("Patients per dentist per day", 14, 9, 20, "patients", -1, 0, "one every 40 minutes, plus the hygienist's"),
    ("Days worked per year", 220, 190, 240, "days", -1, 0, "four or five days a week")])
q("bed", "Hospital beds", "beds", 2, [POP,
    ("Share in the hospital today", .002, .0015, .003, "", 1, 0, "one person in 500"),
    ("Share of beds filled", .7, .6, .8, "", -1, 0, "three in ten kept free")])
q("pharmacy", "Pharmacies", "pharmacies", 2, [POP,
    ("Prescriptions per person per year", 12, 8, 18, "prescriptions", 1, 0, "one a month: none for many, five for some"),
    ("Prescriptions a pharmacy fills per day", 200, 120, 350, "prescriptions", -1, 0, "20 an hour for 10 hours"),
    ("Days open per year", 330, 300, 360, "days", -1, 0, "most open weekends too")])
q("ems", "Ambulance and EMS calls in a year", "calls", 1, [
    ("Ambulances", 6e4, 4e4, 9e4, "ambulances", 1, 0, "one for every 5,000 to 6,000 people"),
    ("Calls per ambulance per day", 2, 1, 4, "calls", 1, 0, "many in cities, often none in the country")], 365)
q("fire", "Fires that fire departments answer in a year", "fires", 1, [HH,
    ("Homes per home fire, per year", 400, 200, 800, "homes", -1, 0, "one home in five over an 80-year life"),
    ("Share of fires that are in homes", .3, .2, .5, "", -1, 0, "the rest: brush, cars, trash, businesses")])
q("dog", "Pet dogs", "dogs", 2, [HH,
    ("Share of households with a dog", .4, .3, .5, "", 1, 0, "four homes in ten"),
    ("Dogs per dog household", 1.4, 1.2, 1.6, "dogs", 1, 0, "mostly one, some with two or three")])
q("football", "High school football players", "players", 2, [
    ("High schools", 2e4, 1.8e4, 2.7e4, "schools", 1, 1, "about 20,000 (known figure)"),
    ("Share with a football team", .7, .55, .8, "", 1, 0, "the smallest schools have none"),
    ("Players per school", 65, 45, 90, "players", 1, 0, "varsity, JV, and freshman squads")])
q("college", "College students, undergraduate and graduate", "students", 2, [
    ("18-year-olds", 4.2e6, 4.0e6, 4.5e6, "people", 1, 1, "a little over 4 million (known figure)"),
    ("Share who go to college", .62, .55, .7, "", 1, 1, "six in ten (known figure)"),
    ("Years enrolled", 5, 4, 6, "years", 1, 0, "two for some, six or more for others")])
q("doctor", "Doctors", "doctors", 2, [
    ("New doctors per year", 3.8e4, 3.3e4, 4.3e4, "doctors", 1, 1, "first-year residency places (known figure)"),
    ("Years worked", 33, 28, 40, "years", 1, 0, "from about 32 to 65")])
q("lawyer", "Lawyers", "lawyers", 2, [
    ("New lawyers per year", 3.6e4, 3.3e4, 4.2e4, "lawyers", 1, 1, "a year's law graduates (known figure)"),
    ("Years worked", 38, 30, 45, "years", 1, 0, "from about 27 to 65")])
q("school", "Public schools, kindergarten through grade 12", "schools", 2, [PUPIL,
    ("Students per school", 500, 400, 700, "students", -1, 0, "small grade schools, big high schools")])
q("lunch", "School lunches served in a year", "lunches", 1, [PUPIL,
    ("Share who take the school lunch", .55, .45, .7, "", 1, 0, "a little over half; the rest bring one"),
    ("Lunch days per year", 170, 160, 180, "days", 1, 0, "180 school days, less half days")])
q("hotel", "Hotel room-nights sold in a year", "room-nights", 2, [
    ("Hotel rooms", 5.5e6, 5e6, 6e6, "rooms", 1, 1, "between 5 and 6 million (known figure)"),
    ("Share filled", .65, .55, .7, "", 1, 1, "about two-thirds (known figure)")], 365)
q("inbound", "What foreign visitors spend in the U.S. in a year", "dollars", 2, [
    ("Visitors per year", 7.2e7, 6.5e7, 8e7, "visitors", 1, 1, "a little over 70 million (known figure)"),
    ("Nights per visit", 8, 5, 14, "nights", 1, 0, "a few for neighbors, two weeks from overseas"),
    ("Spending per night", 250, 150, 400, "dollars", 1, 0, "half a hotel room, plus meals and shopping")])
q("petfood", "What Americans pay for dog and cat food in a year", "dollars", 2, [
    ("Dogs and cats", 1.6e8, 1.4e8, 1.8e8, "pets", 1, 1, "about 160 million together (known figure)"),
    ("Food per pet per month", 30, 20, 50, "dollars", 1, 0, "a big bag, or cans, and some treats")], 12)
q("broadway", "What Broadway shows take in at the box office in a year", "dollars", 2, [
    ("Shows running", 30, 25, 38, "shows", 1, 1, "41 theaters, some of them dark"),
    ("Performances per show per year", 416, 416, 416, "performances", 1, 1, "eight a week, 52 weeks"),
    ("Tickets sold per performance", 1000, 800, 1200, "tickets", 1, 0, "1,200 seats, most of them filled"),
    ("Price of a ticket", 120, 100, 140, "dollars", 1, 0, "hits cost more, discounts pull it down")])
q("air", "Passengers on domestic flights in a year", "passengers", 2, [
    ("Flights per day", 23000, 18000, 28000, "flights", 1, 0, "30 big airports with 800 each, or near it"),
    ("Seats per flight", 130, 110, 160, "seats", 1, 0, "single-aisle jets and regional jets"),
    ("Share of seats filled", .83, .78, .87, "", 1, 1, "more than eight in ten (known figure)")], 365)
q("golf", "Rounds of golf played in a year", "rounds", 2, [
    ("Golf courses", 16000, 14000, 17000, "courses", 1, 1, "about 16,000 (known figure)"),
    ("Rounds per course per day", 110, 60, 160, "rounds", 1, 0, "room for 250; most days are emptier"),
    ("Days open per year", 280, 220, 330, "days", 1, 0, "all year in the South, not in the North")])
q("canyon", "Visits to Grand Canyon National Park in a year", "visits", 2, [
    ("Cars per day", 4000, 2500, 7000, "cars", 1, 0, "400 an hour for 10 hours"),
    ("People per car", 2.8, 2.3, 3.3, "people", 1, 0, "couples and families")], 365)
q("mlb", "Tickets sold for Major League Baseball games in a season", "tickets", 2, [
    ("Games", 2430, 2430, 2430, "games", 1, 1, "30 teams, 162 games, two teams per game"),
    ("Tickets per game", 29000, 25000, 33000, "tickets", 1, 0, "a 42,000-seat park, 70% full")])
q("mail", "Pieces of mail the Postal Service handles in a year", "pieces", 2, [
    ("Delivery addresses", 1.65e8, 1.5e8, 1.75e8, "addresses", 1, 1, "homes and businesses (known figure)"),
    ("Pieces per address per day", 2.5, 1.5, 4, "pieces", 1, 0, "a bill, a flyer, some days nothing"),
    ("Delivery days per year", 302, 302, 303, "days", 1, 1, "six days a week, less holidays")])
q("parcel", "Packages shipped in the U.S. in a year", "packages", 2, [HH,
    ("Packages per household per week", 3, 1.5, 5, "packages", 1, 0, "a delivery every two or three days")], 52)
q("library", "Items checked out of public libraries in a year", "items", 1, [
    ("Library buildings", 17000, 15000, 18000, "libraries", 1, 1, "branches included (known figure)"),
    ("Checkouts per library per day", 350, 150, 700, "items", 1, 0, "100 people with three or four items each"),
    ("Days open per year", 300, 270, 320, "days", 1, 0, "closed Sundays and holidays")])
q("signal", "Traffic signals", "signals", 2, [ROAD,
    ("Signals per mile of road", .08, .04, .2, "signals", 1, 0, "one every 12 miles, back roads included")])
q("bridge", "Highway bridges", "bridges", 2, [ROAD,
    ("Bridges per mile of road", .15, .08, .3, "bridges", 1, 0, "one every six or seven miles")])
q("crossing", "Places where a road crosses a railroad track", "crossings", 2, [
    ("Miles of railroad", 1.4e5, 1.3e5, 1.6e5, "miles", 1, 1, "about 140,000 (known figure)"),
    ("Crossings per mile", 1.5, .8, 2.5, "crossings", 1, 0, "many in a town, few on the plains")])
q("mailbox", "Blue mailboxes on the street", "mailboxes", 2, [
    ("Urban land", 1e5, 7.5e4, 1.2e5, "sq mi", 1, 1, "3% of 3.5 million square miles"),
    ("Mailboxes per square mile", 1.5, .7, 3, "mailboxes", 1, 0, "a few downtown, fewer in the suburbs")])
q("rain", "Rain and snow that fall on the lower 48 states in a year", "cubic miles", 1, [
    ("Area of the lower 48", 3.1e6, 3.0e6, 3.15e6, "sq mi", 1, 1, "about 3 million (known figure)"),
    ("Rain and snow per year", 30, 27, 33, "inches", 1, 1, "about 30 inches (known figure)")], 1 / 12 / 5280)
q("superior", "Water in Lake Superior", "cubic miles", 2, [
    ("Area of the lake", 32000, 30000, 33000, "sq mi", 1, 1, "about the size of Maine or South Carolina"),
    ("Average depth", 500, 350, 650, "feet", 1, 0, "1,300 feet at the deepest; average under half")], 1 / 5280)
q("corn", "Land used to grow corn for grain", "acres", 2, [
    ("Corn per year", 1.5e10, 1.4e10, 1.7e10, "bushels", 1, 1, "about 15 billion (known figure)"),
    ("Corn per acre", 180, 170, 190, "bushels", -1, 1, "about 180 (known figure)")])
q("heater", "Home water heaters shipped in a year", "water heaters", 1, [HH,
    ("Water heaters per household", 1, .9, 1.05, "water heaters", 1, 0, "one per home; some apartments share"),
    ("Years one lasts", 12, 9, 15, "years", -1, 0, "until the tank leaks")])
q("tire", "Replacement tires for cars and light trucks in a year", "tires", 1, [CARS,
    ("Miles per vehicle per year", 12000, 10000, 14000, "miles", 1, 1, "about 1,000 a month (known figure)"),
    ("Miles a tire lasts", 45000, 35000, 60000, "miles", -1, 0, "a little under the warranty")], 4)
q("phone", "Smartphones sold in a year", "phones", 1, [POP,
    ("Share who have one", .8, .7, .9, "", 1, 0, "nearly every adult and most teens"),
    ("Years one is kept", 3, 2.5, 4, "years", -1, 0, "until the battery fades")])
q("house", "New homes started in a year", "homes", 2, [
    ("Homes", 1.45e8, 1.4e8, 1.5e8, "homes", 1, 1, "about 145 million, vacant ones too"),
    ("Years from building to demolition", 80, 50, 120, "years", -1, 0, "prewar homes are common, but not the rule")])
q("waste", "Trash thrown out in a year (homes, stores, and offices)", "tons", 2, [POP,
    ("Trash per person per day", 4.5, 3.5, 6, "pounds", 1, 1, "4 to 5 pounds (known figure)")], 365 / 2000)
q("vmt", "Miles driven by cars and light trucks in a year", "miles", 2, [CARS,
    ("Miles per vehicle per year", 12000, 10000, 14000, "miles", 1, 1, "about 1,000 a month (known figure)")])
q("blood", "Blood donations in a year", "donations", 2, [
    ("People old enough to give", 2.6e8, 2.5e8, 2.8e8, "people", 1, 0, "16 and up, three-quarters of us"),
    ("Share who give in a year", .035, .02, .05, "", 1, 0, "about one in 30"),
    ("Donations per donor", 1.7, 1.4, 2.2, "donations", 1, 0, "one-timers and regulars together")])
q("noodle", "Servings of instant noodles eaten in a year", "servings", 2, [POP,
    ("Servings per person per week", .3, .15, .6, "servings", 1, 0, "a cup every three weeks or so")], 52)
q("banana", "Bananas imported in a year", "pounds", 1, [POP,
    ("Bananas per person per week", 1.5, .8, 2.5, "bananas", 1, 0, "a bunch of six for a family of four"),
    ("Weight of one, peel and all", .4, .3, .5, "pounds", 1, 0, "between two and three to a pound")], 52)
q("twins", "Babies born as twins in a year", "babies", 1, [
    ("Births", 3.6e6, 3.5e6, 3.7e6, "babies", 1, 1, "about 3.6 million (known figure)"),
    ("Share of babies who are twins", .03, .025, .035, "", 1, 1, "about 3 in 100 (known figure)")])
q("power", "Electricity used by homes in a year", "kWh", 2, [HH,
    ("Electricity per household per month", 900, 700, 1100, "kWh", 1, 1, "about 900 (known figure)")], 12)
q("water", "Water used at home in a year", "gallons", 1, [POP,
    ("Water per person per day", 80, 60, 100, "gallons", 1, 1, "80 to 100 gallons (known figure)")], 365)
q("bus", "School buses", "buses", 2, [PUPIL,
    ("Share who ride the bus", .5, .35, .6, "", 1, 0, "half; the rest walk or get a ride"),
    ("Students carried per bus", 50, 35, 75, "students", -1, 0, "one full load, or two short runs")])
q("bottle", "Bottled water drunk in a year", "gallons", 1, [POP,
    ("Bottles per person per day", 1, .5, 1.5, "bottles", 1, 0, "none for many, two or three for some"),
    ("Size of a bottle", 16.9, 16.9, 16.9, "fl oz", 1, 1, "the usual half-liter bottle")], 365 / 128)
q("cow", "Dairy cows", "cows", 2, [POP,
    ("Milk per person per year", 650, 500, 750, "pounds", 1, 0, "mostly as cheese; 10 pounds of milk make one"),
    ("Milk per cow per year", 23000, 20000, 25000, "pounds", -1, 1, "about 7 gallons a day (known figure)")])
q("union", "Union members", "members", 2, [
    ("People on a payroll", 1.45e8, 1.4e8, 1.55e8, "workers", 1, 1, "about 145 million (known figure)"),
    ("Share in a union", .1, .09, .11, "", 1, 1, "one in ten (known figure)")])
q("vets", "Military veterans", "veterans", 2, [ADULT,
    ("Share who served", .065, .05, .08, "", 1, 0, "one adult in 15")])
q("icecream", "Ice cream made in a year", "gallons", 1, [POP,
    ("Ice cream per person per year", 3.5, 2, 6, "gallons", 1, 0, "a scoop or two a week")])
q("beer", "Beer sold in a year", "barrels", 1, [
    ("People 21 and over", 2.5e8, 2.4e8, 2.55e8, "people", 1, 1, "three-quarters of us"),
    ("Beers per person per week", 3.5, 2, 6, "beers", 1, 0, "none for many, a six-pack for some")], 52 * 12 / 128 / 31)
q("poll", "Polling places in a presidential election", "places", 1, [
    ("People who vote in person that day", 6e7, 5e7, 8e7, "people", 1, 0, "150 million voters, less early and mail"),
    ("Voters per polling place", 600, 400, 1000, "voters", -1, 0, "50 an hour for 12 hours")])
q("xmas", "Real Christmas trees bought in a year", "trees", 2, [HH,
    ("Share who buy a real tree", .18, .1, .25, "", 1, 0, "fewer than one home in five")])


def est(x):
    v = x["const"]
    for f in x["f"]:
        v *= f["v"] ** f["e"]
    return v


if __name__ == "__main__":
    for i, (k, x) in enumerate(Q.items(), 1):
        print(f"{i:2d} {k:10s} {est(x):14.4g} {x['unit']}  {x['title']}")
    print(len(Q))
