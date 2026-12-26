"""Published figures used for scoring. Every source was opened and read on or before December 26, 2026.

A[question] = dict(
  total=actual total, tsrc=[source ids], defn=what the total counts, gapwhy=reason for the formula gap (if there is one),
  f=[(actual figure, kind, "source ids", note), ...], more=[(extra fact, "source ids"), ...])
kind:  s = published   c = computed from published figures
       r = worked back (no published figure was found for this assumption, so it is divided out of the actual total
           and the other actual figures; misses from everywhere else end up in it too)
"""
from sources import S

R = None  # worked back: score.py computes it
POP = (341_784_857, "s", "pop", "July 1, 2025")
HH = (134_790_000, "s", "hh1", "occupied homes, 2025")
CARS = (271_085_742, "s", "vm1", "registered in 2024, private and public")
ADULT = (269_763_509, "s", "pop18", "age 18 and over, July 1, 2025")
ROAD = (4_208_454, "s", "hm10", "public roads, 2024")
PUPIL = (49_387_403, "s", "nces_enroll", "fall 2024, prekindergarten included")
A = {}


def a(key, total, tsrc, defn, f, gapwhy="", more=()):
    A[key] = dict(total=total, tsrc=tsrc.split(), defn=defn, f=f, gapwhy=gapwhy, more=list(more))


a("newcar", 16_259_000, "ltot", "new cars and light trucks sold or leased in 2025, to people and to businesses, imports included", [
    CARS, (1 / .045, "c", "spg", "4.5% of vehicles are scrapped in a year, and 1 ÷ 0.045 = 22.2")],
  "The formula counts only replacements. More vehicles were sold than scrapped, so the number on the road grew. The scrappage rate comes from a source that counts 289 million vehicles, not 271 million",
  [("The average vehicle on the road is 12.8 years old. That is its age today, not how long it will last", "spg")])
a("death", 3_096_843, "db581", "deaths of U.S. residents registered in 2025", [
    POP, (79.3, "s", "db581", "at birth, men and women together, 2025")],
  "Population ÷ life expectancy works only if the population is not growing and every age up to that point is about equally common. The U.S. has grown for generations, so it is younger than that")
a("marriage", 2_128_446, "marr", "marriages registered in 2024, remarriages included", [
    (4_545_085, "s", "age", "people aged 30, July 1, 2024"), (.87, "c", "bgsu", "ages 50 to 64 in 2024: 12% of women and 14% of men had never married")],
  "The formula counts one marriage per person, and remarriages are left out",
  [("About a quarter of marriages in 2023 were remarriages", "ncfmr"), ("Younger people are marrying less: 25% of 40-year-olds had never married in 2021, up from 20% in 2010", "pew40")])
a("gs", 148_000, "nacs", "every place that sells motor fuel to the public, from convenience stores to warehouse clubs", [
    CARS, (460, "s", "vm1", "2024; some of it is diesel"), (2500, "s", "nacs", "average for one location")],
  "Cars and light trucks are not the only customers. The station count and the gallons per station come from the same page, so they are not independent",
  [("The Census Bureau counts 109,174 gasoline stations (2023), because it leaves out stores whose main business is something else and stations with no employees", "cbp")])
a("tire", 259_600_000, "ustma", "replacement tires shipped in 2025 for cars and light trucks; tires that come on new vehicles are not counted", [
    CARS, (10_787, "s", "vm1", "2024"), (R, "r", "", "")], "",
  [("California's energy agency says tires generally last 30,000 to 80,000 miles", "cec")])
a("vmt", 2_924_107_000_000, "vm1", "miles driven in 2024 by cars and light trucks on public roads", [
    CARS, (10_787, "c", "vm1", "the total ÷ the number of vehicles, so it is sure to fit")])
a("heater", 9_280_301, "ahri", "home water heaters with a tank, gas and electric, shipped in 2025; tankless ones are not counted", [
    HH, (.902, "c", "recs", "2020; shared building equipment counts as zero"), (15, "s", "doe", "average for heaters with a tank")],
  "The formula counts only replacements in occupied homes. New homes need heaters too")
a("house", 1_355_800, "nrc", "privately owned homes, apartments included, on which construction started in 2025; mobile homes are not counted", [
    (148_380_000, "s", "hvs", "occupied and vacant, July to September 2025"), (1 / .0031, "c", "nahb", "3.1 homes in 1,000 are lost in a year, and 1 ÷ 0.0031 = 323")],
  "The formula counts only homes that replace lost ones. Most new homes are added to the total",
  [("The source of the loss rate itself says that a 300-year life is not realistic. It is what the rate implies, not a life anyone has observed", "nahb"), ("The loss rate and the count of homes include mobile homes, which the total leaves out", "nahb hvs"), ("From summer 2025 to summer 2026 the number of homes grew by 1.43 million", "hvs")])
a("power", 1_519_151_000_000, "epm", "electricity sold to homes in 2025; power from a home's own solar panels is not counted", [
    HH, (874, "c", "e861m", "the total ÷ 144.8 million customer accounts ÷ 12 months")],
  "There are more accounts than households, because vacant and second homes have meters too")

a("dentist", 205_088, "ada_wf", "professionally active dentists in 2025, specialists included", [
    POP, (361_292_050 / 340_003_797, "c", "meps pop", "361 million visits reported by households in 2024"),
    (72.2 / 4, "c", "ada_sdp dentalpost", "72.2 patients a week, hygienist's included, over a four-day week"), (3429.5 / 72.2 * 4, "c", "ada_sdp dentalpost", "3,429.5 patients a year ÷ 72.2 a week = 47.5 weeks, times four days")],
  "Two surveys disagree. Dentists report about 700 million visits a year in all, and households report 361 million",
  [("The four-day week is the most common answer in a salary survey (56% of dentists), not an average", "dentalpost")])
a("bed", 907_216, "aha_rep", "staffed beds in all U.S. hospitals, 2024", [
    POP, (510_000 / 340_003_797, "c", "ucla pop", "about 510,000 patients on an average day"), (.753, "s", "ucla", "May 2023 to April 2024")],
  "The patients and the share filled come from a group of hospitals with 674,000 beds, not all 907,216",
  [("For all hospitals together, 65.5% of beds were filled in 2015", "hus89")])
a("pharmacy", 56_127, "pcma", "retail pharmacies in 2026, independents and chains; hospital and mail-order pharmacies are not counted", [
    POP, (11.55, "s", "kff", "2019, filled at retail pharmacies"), (191, "s", "ncpa_day", "average independent pharmacy, 2023"), (59_644 / 191, "c", "ncpa_day", "59,644 prescriptions a year ÷ 191 a day; independents only")],
  "The last two figures describe independent pharmacies. If chain stores fill more a day, fewer stores are needed")
a("ems", 60_298_684, "nemsis", "times a unit was sent out in 2024, by agencies that report to the national database; transfers between hospitals are included, and two units sent to one emergency count twice", [
    (59_079, "c", "zoll", "54,284 for 911 calls + 4,795 for transfers, 2020"), (42_583_534 / 59_079 / 365, "c", "zoll", "42.6 million responses in 2020")],
  "The total is from 2024 and the assumptions from 2020, when 42.6 million responses were counted. The two counts were not made the same way")
a("fire", 1_388_000, "nfpa", "fires that public fire departments answered in 2024, estimated from a survey", [
    (132_216_000, "s", "hh1", "2024"), (132_216_000 / 329_500, "c", "nfpa hh1", "329,500 home structure fires"), (329_500 / 1_388_000, "c", "nfpa", "home fires ÷ all fires, so it is sure to fit")],
  "", [("More than half of all fires were outdoors or in none of the main groups (706,000), and 211,500 were in vehicles", "nfpa")])
a("dog", 87_300_000, "avma", "pet dogs in U.S. households in 2025, from a survey", [
    HH, (.426, "s", "dvm", "2025"), (1.6, "s", "avma", "2025")],
  "The survey's own household count is not the Census Bureau's, and its averages are rounded",
  [("Another large survey puts the share of households with a dog at 53%", "appa_dog")])
a("football", 1_081_241, "nfhs_pr", "high school players of tackle football in the 2025–26 school year, boys and girls; flag football is not counted", [
    (19_952, "s", "nfhs_home", "members of the state associations"), (16_495 / 19_952, "c", "nfhs nfhs_home", "16,495 schools with a team"), (1_081_241 / 16_495, "c", "nfhs nfhs_pr", "the total ÷ schools with a team, so it is sure to fit")],
  "", [("The usual 11-player game averages 71.7 players a school. The 8-player game, played by small schools, averages 16.5", "nfhs"), ("A federal count of public and private high schools comes to about 27,000", "nces")])
a("petfood", 68_300_000_000, "appa", "retail sales of pet food and treats in 2025; food for pets other than dogs and cats may be included", [
    (163_600_000, "s", "avma", "87.3 million dogs + 76.3 million cats, 2025"), (R, "r", "", "treats included")], "",
  [("Factories shipped $33.5 billion of dog and cat food in 2024", "aies")])
a("blood", 11_023_000, "nbcus", "donations of whole blood or red cells in 2023; donations of only platelets or plasma are not counted", [
    (272_927_639, "c", "pop_age", "residents 16 and over, July 1, 2023"), (6_540_000 / 272_927_639, "c", "nbcus pop_age", "6.54 million donors"), (11_023_000 / 6_540_000, "c", "nbcus", "the total ÷ donors, so it is sure to fit")])
a("twins", 109_195, "births", "live births in twin deliveries in 2024, counted as babies, not pairs", [
    (3_628_934, "s", "births", "2024"), (.0301, "s", "births", "30.1 per 1,000 births")], "",
  [("There were 135,336 twin babies in 2014", "estat")])

# The formula multiplies by ALL 18-year-olds, so the share must have all of them on the bottom (2026-12-26 reader review)
a("college", 19_400_000, "nsc", "undergraduate and graduate students of every age, enrolled in fall 2025", [
    (4_515_570, "s", "census_age", "July 1, 2025"), (3_222_000 * .628 / 4_447_882, "c", "nces_immediate census_age", "of all 18-year-olds in 2024: 3.22 million people finished high school that year, 62.8% of them were in college in October, and there were 4.45 million 18-year-olds"), (R, "r", "", "people who start college later in life end up here too")], "",
  [("The total is 16.2 million undergraduate and 3.2 million graduate students", "nsc"), ("Of people who finished high school in 2025, 65.3% were in college that December. That is a share of graduates, not of all 18-year-olds", "bls_college"),
   ("Among people who finished a degree in 2014–15, the average time enrolled was 5.1 years for a bachelor's and 3.3 for an associate degree", "nsc_time")])
a("doctor", 1_044_078, "aamc", "active M.D.s and D.O.s in 2025; residents still in training are not counted", [
    (38_354, "s", "nrmp", "first-year residency positions filled in 2026"), (R, "r", "", "shorter than a real career, because fewer doctors started each year in the past")], "",
  [("Doctors who stopped seeing patients from 2010 to 2014 did so at a median age of 65.1", "retire"), ("U.S. schools gave 8,314 M.D. degrees in 1969–70 and 20,265 in 2020–21", "nces_law")])
a("lawyer", 1_374_720, "aba25", "active lawyers in 2025, including people with a license who do not practice", [
    (36_340, "s", "accesslex", "law degrees awarded in 2025"), (R, "r", "", "")], "",
  [("Law degrees rose from 14,916 in 1969–70 to 35,647 in 1979–80 and 46,811 in 2012–13, then fell to 34,194 in 2019–20", "nces_law")])
a("school", 99_073, "ccd3", "public elementary and secondary schools open in 2024–25, charter schools included", [
    PUPIL, (512, "s", "nces_size", "2021–22")], "The average is from three years earlier, when enrollment was a little different",
  [("The student count includes about 1.5 million prekindergartners. Kindergarten through 12th grade alone is about 47.9 million", "nces_enroll"), ("Regular elementary schools averaged 438 students in 2024–25, middle schools 561, and high schools 825. There were 51,463 elementary and 17,640 high schools", "ccd4")])
a("lunch", 4_870_835_156, "fns_sum", "lunches served under the National School Lunch Program in fiscal 2025, private schools and U.S. territories included", [
    PUPIL, (29_988_459 / 49_387_403, "c", "fns_part nces_enroll", "30.0 million students taking part"), (180, "s", "sass", "2007–08, the newest national average found")],
  "The count of students taking part is adjusted for absences, so on a given day fewer are there to eat")
a("signal", 327_860, "noce", "traffic signals in 2018, estimated from a survey of agencies; one intersection counts as one", [ROAD, (R, "r", "", "")], "",
  [("A data company put its 240,000 signals at about three-quarters of the total in 2022, which comes to 320,000", "inrix22"), ("About 70% of road miles are rural", "hm10")])
a("bridge", 624_939, "nbi26", "highway bridges more than 20 feet long, 2026; Puerto Rico and Guam are included", [ROAD, (R, "r", "", "")], "")
a("crossing", 199_741, "fra", "places where a road and a track meet at the same level, public and private, December 2026", [
    (134_000, "s", "aar", "freight network"), (R, "r", "", "")], "",
  [("Of these, 124,270 are on public roads and 75,471 on private ones. Another 37,814 crossings go over or under the track and are not counted", "fra")])
a("mailbox", 141_000, "box", "blue collection boxes, about early 2024", [
    (103_872, "c", "ua", "land in the 2,611 urban areas of the 2020 Census"), (R, "r", "", "boxes in small towns end up here too")], "",
  [("There were about 153,000 in fiscal 2016", "box17"), ("In 2020, 265 million people lived in urban areas", "ua_facts")])
a("mail", 105_074_000_000, "usps", "letters, ads, periodicals, and packages handled in fiscal 2026", [
    (172_106_971, "s", "usps", "September 30, 2026, post office boxes included"), (R, "r", "", ""), (302, "c", "usps", "days that were not Sundays or federal holidays")], "",
  [("The peak was 213 billion pieces in 2006", "usps_hist")])
a("parcel", 23_100_000_000, "pb", "packages shipped in 2025 by all carriers, business shipments included", [
    HH, (171 / 52, "c", "pb", "the source's 171 a year ÷ 52 weeks; business shipments are in it")],
  "Rounding, and a slightly different count of households",
  [("Volume was 22.4 billion in 2024", "pb")])

a("coffee", 3_208_708_141, "dcn_usda", "coffee of every kind used in the U.S., October 2025 to September 2026, as the weight of green beans before roasting", [
    POP, (507e6 / 341_784_857, "c", "dcn_nca pop", "507 million cups a day, drunk by adults, spread over everyone"), (R, "r", "", "in green beans, which weigh about a fifth more than the same beans roasted")], "",
  [("One standard recipe uses 55 grams of grounds per liter of water, about a third of an ounce for a 6-ounce cup", "sca_ratio"), ("66% of adults had coffee the day before, which is about 52% of everyone, children included. Coffee drinkers reported 2.8 cups a day", "dcn_nca pop_age"), ("1 pound of roasted coffee counts as 1.19 pounds of green beans", "ico")])
a("egg", 91_214_400_000, "wasde_egg", "hen's eggs produced in 2025, less those kept for hatching; exports and eggs used in processed food are included", [
    POP, (263.8 / 365, "c", "wasde_egg", "263.8 a year")], "Exports are in the total but not in what Americans ate")
a("beef", 59.2 * 341_784_857, "wasde_beef pop", "beef sold for eating in 2025, weighed as it is in the store; what gets thrown away is included", [
    POP, (59.2 / 52, "c", "wasde_beef", "59.2 pounds a year; the total comes from this same figure, so it is sure to fit")], "",
  [("Weighed as whole carcasses, bones and all, the total is 28.9 billion pounds", "wasde_beef")])
a("tobacco", 134_231_886_768, "ttb", "cigarettes taxed for sale in the U.S. in 2025; foreign-made and smuggled ones are not counted", [
    ADULT, (.0918, "c", "nhis25", "smoke every day or some days, 2025; tabulated from the survey's public data file"), (10.7, "c", "nhis25", "smokers' own answers, averaged over daily and occasional smokers")],
  "The survey answers add up to fewer cigarettes than were taxed. People tend to report smoking less than they do",
  [("The taxed total was 187 billion in 2022", "ttb"), ("The published figure for 2024 was 9.9% of adults", "hestat")])
a("banana", 10_400_000_000, "packer_imp", "bananas imported in 2024, peel included", [
    POP, (26.7 / 52 / .4, "c", "packer_pc fdc peel", "26.7 pounds a person in 2023 ÷ 52 weeks ÷ the weight of one"), (.4, "c", "fdc peel", "118 grams of fruit is about 65% of the weight; the rest is peel")],
  "Some imported bananas are shipped on to other countries or never reach a store")
a("noodle", 5_227_000_000, "wina", "instant noodles in bags and cups, 2025, estimated by the makers' association", [
    POP, (R, "r", "", "")], "",
  [("About one in four consumers eats instant noodles, according to one market survey", "sherwood")])
a("water", 26_600e6 * 365, "usgs15", "water used in and around homes in 2015, from public systems and private wells; 2015 is the latest national total found", [
    POP, (82, "s", "usgs15", "2015")], "The total is from 2015, when there were fewer people",
  [("About 70% of home water is used indoors", "epa_how"), ("It was 88 gallons a person a day in 2010", "usgs15")])
a("waste", 292_400_000, "epa", "trash from homes, stores, and offices in 2018, before recycling; construction debris is not counted, and 2018 is the latest year published", [
    POP, (4.9, "s", "epa", "2018")], "The total is from 2018, when there were fewer people",
  [("About a third of it (32.1%) was recycled or composted", "epa"), ("The figure for 2017 was 4.5 pounds a person a day. Most of the change comes from a new way of counting wasted food", "epa")])
a("corn", 90_900_000, "wasde_corn", "acres of corn harvested for grain, 2025 crop", [
    (16_964_000_000, "s", "wasde_corn", "2025 crop"), (186.5, "s", "wasde_corn", "per harvested acre")], "",
  [("Another 7.8 million acres were planted with corn but not harvested for grain", "wasde_corn"), ("The 2024 crop was 14.9 billion bushels", "wasde_corn")])

a("boxoffice", 8_716_065_103, "numbers", "tickets sold at theaters in the U.S. and Canada in 2025; popcorn is not counted, and no U.S.-only total was found", [
    (37_731, "s", "wis", "U.S. and Canada, 2025"), (728_767_983 / 37_731 / 365, "c", "numbers wis", "729 million tickets ÷ screens ÷ 365 days. The Numbers gets its ticket count by dividing sales by its average price, so the three figures are sure to match the total"), (11.96, "s", "numbers", "average over all tickets, 2025")],
  "",
  [("Other trackers have other totals for 2025. A projection by Comscore at the end of the year was $8.87 billion", "screendaily"), ("Ticket counts for 2025 range from 651 million to 780 million, depending on who counts", "ppc particle"), ("In 2019 the count was 1.23 billion", "numbers"), ("The U.S. alone had 38,400 screens at the end of 2023", "nato")])
a("mlb", 71_752_722, "score", "tickets sold for the 2026 regular season, all 30 teams, the one in Toronto included", [
    (2430, "s", "wikimlb", "30 teams × 162 games ÷ 2"), (29_589, "s", "score", "average per game, 2026")], "", [("Teams report tickets sold, not people who came through the gate", "mpr")])
a("superior", 2_900, "epa_lakes", "water in the whole lake, the Canadian part included, measured at low water", [
    (31_700, "s", "epa_lakes", "U.S. and Canadian parts together"), (483, "s", "epa_lakes", "")], "",
  [("The deepest point is 1,332 feet down. The average depth is 36% of that", "epa_lakes"), ("Lake Superior holds more than half the water in the Great Lakes", "epa_lakes")])
a("rain", 1_430, "usgs", "rain and melted snow in an average year on the 48 states that touch one another", [
    (2_954_841, "c", "census", "land only; with lakes and coastal water it is 3.12 million"), (31.3, "s", "ncei", "average for 1991 to 2020")],
  "The published total uses a round 30 inches",
  [("The average for the whole 20th century was 29.92 inches", "ncei25")])
a("hotel", 1_300_000_000, "ahla", "nights sold in U.S. hotels in a year, one room for one night counting as one; the trade group rounds the figure", [
    (5_700_000, "s", "ahla", ""), (.623, "s", "costar", "2025")], "",
  [("The trade group's page calls them \"guest nights.\" Rooms × 365 days × share filled also comes to 1.3 billion, so they are taken here as room-nights", "ahla costar")])
a("inbound", 139_609_000_000, "ntto", "goods and services that foreign travelers bought in the U.S. in 2025; airfare, tuition, and medical care are not counted", [
    (68_290_000, "s", "ffacts", "stays of at least one night, 2025"), (816 / 68.29, "c", "siat fam caland mxland ffacts", "about 816 million nights; visitors by land are from 2024"), (96.9e9 / 816e6, "c", "siat fam caland mxland", "what travelers told surveys they spent, $96.9 billion")],
  "Travelers' own answers add up to $96.9 billion. The government's trade accounts say $139.6 billion",
  [("The headline figure, $248.8 billion, also counts airfare, tuition, medical care, and the spending of short-term workers", "ntto"), ("Overseas visitors alone stayed 16.9 nights and spent $1,829 each", "siat")])
a("broadway", 1_910_903_835, "bl", "ticket sales for all Broadway shows in New York, the 52 weeks from May 26, 2025, to May 24, 2026; touring shows are not counted", [
    (1703 / 52, "c", "bl", "1,703 weeks played, all shows together, ÷ 52"), (13_416 / 1703 * 52, "c", "bl", "7.88 performances a week"), (14_577_322 / 13_416, "c", "bl", "attendance of 14.6 million ÷ 13,416 performances"), (131.09, "s", "bww", "")], "",
  [("90.8% of available seats were filled", "bl")])
a("air", 841_401_129, "btsp", "passengers on scheduled flights within the U.S. in 2025; someone who changes planes counts twice", [
    (8_335_263 / 365, "c", "btsf", "8.34 million flights"), (1_066_506_009 / 8_335_263, "c", "t100", "seats flown ÷ flights"), (.817, "s", "btsl", "weighted by miles flown")],
  "The published share is weighted by miles, and long flights are fuller. Counting every seat once, it is 79.3%")
a("golf", 540_000_000, "turf", "rounds played on U.S. courses in 2025; driving ranges and simulators are not counted", [
    (16_000, "s", "ngf", "nine-hole courses count as one each"), (R, "r", "", ""), (268, "s", "wbill", "days with weather good enough to play, from an older study; not a count of days open")], "",
  [("Playable days average 297 in the South and West and 226 in the Northeast and Midwest", "wbill")])
a("canyon", 4_430_653, "grca", "recreation visits in 2025; a person who enters twice counts twice", [
    (1_458_547 / 365, "c", "irmatc", "1.46 million vehicles counted at the entrances"), (4_162_559 / 1_458_547, "c", "irmaci irmatc", "the park's own multipliers, 2.2 to 3.5 depending on the month and entrance")],
  "Visitors who come by bus, train, or river are added separately",
  [("A fire closed the North Rim in 2025. There were 4.92 million visits in 2024", "grca"), ("The busiest month was May (508,642 visits) and the quietest January (191,862)", "irma")])
a("library", 1_963_131_254, "pls23", "items checked out in fiscal 2023, renewals and e-books included; school and college libraries are not counted", [
    (16_859, "c", "pls23", "9,067 central libraries + 7,792 branches"), (R, "r", "", "e-books are in it, although no one checks them out at a building"), (300, "c", "osm pls23", "posted opening hours of 4,836 libraries, holidays not subtracted")], "",
  [("E-books and other electronic items were 28% of the total", "pls23")])

DROP = {
 "phone": "No full-year count of smartphones sold could be confirmed. The first half of 2025 was published, but the yearly figures found disagreed and gave no source.",
}
DROPNAME = {"phone": "Smartphones sold in a year"}


def BENCH(BY, P):
    """Appendix A: (heading, [(name, value, unit), ...])"""
    act = lambda k, i: BY[k]["rows"][i]["act"]
    tot = lambda k: BY[k]["total"]
    return [
     ("People and homes", [("Population", P, "people"), ("Adults", ADULT[0], "people"), ("Households", HH[0], "households"), ("People per household", 2.5, "people"), ("People in one year of age", act("marriage", 0), "people"),
        ("Homes, vacant ones included", act("house", 0), "homes"), ("Births in a year", act("twins", 0), "babies"), ("Deaths in a year", tot("death"), "people"), ("Marriages in a year", tot("marriage"), "marriages"), ("Life expectancy", 79.3, "years")]),
     ("One person's share", [("Electricity per home account per month", act("power", 1), "kWh"), ("Water per person per day", 82, "gallons"), ("Trash per person per day", 4.9, "pounds"), ("Eggs per person per year", 263.8, "eggs"),
        ("Beef per person per year", 59.2, "pounds"), ("Coffee beans per person per year", tot("coffee") / P, "pounds"), ("Bananas available to eat, per person per year", 26.7, "pounds"), ("Mail per person per year", tot("mail") / P, "pieces"), ("Packages per person per year", tot("parcel") / P, "packages")]),
     ("Cars and roads", [("Cars and light trucks", CARS[0], "vehicles"), ("Miles per vehicle per year", 10_787, "miles"), ("Gallons per vehicle per year", 460, "gallons"), ("Miles of road", ROAD[0], "miles"), ("Gas stations", tot("gs"), "stations"),
        ("Traffic signals", tot("signal"), "signals"), ("Highway bridges", tot("bridge"), "bridges"), ("Miles of railroad", 134_000, "miles"), ("New vehicles sold in a year", tot("newcar"), "vehicles")]),
     ("Schools and work", [("Public school students", PUPIL[0], "students"), ("Public schools", tot("school"), "schools"), ("Students per public school", 512, "students"), ("High schools", 19_952, "schools"), ("College students", tot("college"), "students"),
        ("Doctors", tot("doctor"), "doctors"), ("Lawyers", tot("lawyer"), "lawyers"), ("Dentists", tot("dentist"), "dentists")]),
     ("Places people go", [("Hospital beds", tot("bed"), "beds"), ("Pharmacies", tot("pharmacy"), "pharmacies"), ("Public library buildings", act("library", 0), "libraries"), ("Hotel rooms", act("hotel", 0), "rooms"), ("Hotel rooms filled", .623, ""),
        ("Movie screens (with Canada)", act("boxoffice", 0), "screens"), ("Golf courses", 16_000, "courses"), ("Seats on a domestic flight", act("air", 1), "seats"), ("Domestic flights per day", act("air", 0), "flights")]),
     ("Shares", [("Adults who smoke", .0918, ""), ("Households with a dog", .426, ""), ("People 16 and over who give blood in a year", act("blood", 1), ""), ("Students who take the school lunch", act("lunch", 1), ""), ("Fires that are in homes", act("fire", 2), ""), ("Babies who are twins", .0301, "")]),
     ("Land and water", [("Lower 48 states, land", act("rain", 0), "sq mi"), ("Urban land", act("mailbox", 0), "sq mi"), ("Corn land", tot("corn"), "acres"), ("Rain and snow in a year", 31.3, "inches"), ("Lake Superior, water", 2_900, "cubic miles")]),
    ]


# Appendix A, "Roughly": chosen by hand to be easy to multiply in your head and to agree with the text (2026-12-26 reader review:
# rounding every figure to one digit made the population and the adults both 300 million). appendix.py stops if one is more than 7% off.
ROUGH = {
 "Population": 340_000_000,
 "Adults": 270_000_000,
 "Households": 135_000_000,
 "People per household": 2.5,
 "People in one year of age": 4_500_000,
 "Homes, vacant ones included": 150_000_000,
 "Births in a year": 3_600_000,
 "Deaths in a year": 3_000_000,
 "Marriages in a year": 2_100_000,
 "Life expectancy": 80,
 "Electricity per home account per month": 900,
 "Water per person per day": 80,
 "Trash per person per day": 5,
 "Eggs per person per year": 260,
 "Beef per person per year": 60,
 "Coffee beans per person per year": 9.4,
 "Bananas available to eat, per person per year": 27,
 "Mail per person per year": 300,
 "Packages per person per year": 70,
 "Cars and light trucks": 270_000_000,
 "Miles per vehicle per year": 11_000,
 "Gallons per vehicle per year": 450,
 "Miles of road": 4_200_000,
 "Gas stations": 150_000,
 "Traffic signals": 330_000,
 "Highway bridges": 620_000,
 "Miles of railroad": 135_000,
 "New vehicles sold in a year": 16_000_000,
 "Public school students": 50_000_000,
 "Public schools": 100_000,
 "Students per public school": 500,
 "High schools": 20_000,
 "College students": 19_000_000,
 "Doctors": 1_000_000,
 "Lawyers": 1_400_000,
 "Dentists": 200_000,
 "Hospital beds": 900_000,
 "Pharmacies": 56_000,
 "Public library buildings": 17_000,
 "Hotel rooms": 5_700_000,
 "Hotel rooms filled": "6 in 10",
 "Movie screens (with Canada)": 38_000,
 "Golf courses": 16_000,
 "Seats on a domestic flight": 130,
 "Domestic flights per day": 23_000,
 "Adults who smoke": "1 in 11",
 "Households with a dog": "4 in 10",
 "People 16 and over who give blood in a year": "1 in 40",
 "Students who take the school lunch": "6 in 10",
 "Fires that are in homes": "1 in 4",
 "Babies who are twins": "3 in 100",
 "Lower 48 states, land": 3_000_000,
 "Urban land": 100_000,
 "Corn land": 90_000_000,
 "Rain and snow in a year": 30,
 "Lake Superior, water": 2_900
}
