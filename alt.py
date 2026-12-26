"""Actual figures for readers who split a question another way: the totals and assumptions divided by a different base (all computed).
ALT[question] = [(name of the yardstick, value, unit), ...]"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from score import ALL
from actual import POP, HH, CARS, ADULT, ROAD
B = {s["key"]: s for s in ALL}
T = {k: s["total"] for k, s in B.items()}
f = lambda k, i: B[k]["rows"][i]["act"]
POP, HH, CARS, ADULT, ROAD = POP[0], HH[0], CARS[0], ADULT[0], ROAD[0]
tickets = f("boxoffice", 0) * f("boxoffice", 1) * 365
GAL = 1.1011e12                               # gallons in a cubic mile
ALT = {
 "fire": [("People per fire", POP / T["fire"], "people"), ("Fires per day", T["fire"] / 365, "fires"), ("Home fires in a year", 329_500, "fires")],
 "boxoffice": [("Tickets per American per year (Canada's tickets are in there too)", tickets / POP, "trips"), ("Tickets per screen per year", tickets / f("boxoffice", 0), "tickets"), ("Ticket sales per day", T["boxoffice"] / 365, "dollars")],
 "mlb": [("Tickets per team per year", T["mlb"] / 30, "tickets"), ("Tickets per American per year", T["mlb"] / POP, "tickets")],
 "superior": [("Gallons in the lake", T["superior"] * GAL, "gallons"), ("Years of home water for the whole U.S.", T["superior"] * GAL / T["water"], "years")],
 "rain": [("Gallons per year", T["rain"] * GAL, "gallons"), ("Years to fill Lake Superior", T["superior"] / T["rain"], "years")],
 "school": [("People per school", POP / T["school"], "people"), ("Schools per state", T["school"] / 50, "schools")],
 "tobacco": [("Packs of 20 per year", T["tobacco"] / 20, "packs"), ("Cigarettes per adult per day", T["tobacco"] / ADULT / 365, "cigarettes"), ("Taxed cigarettes per smoker per day", T["tobacco"] / (ADULT * f("tobacco", 1)) / 365, "cigarettes")],
 "coffee": [("Green beans per person per year", T["coffee"] / POP, "pounds"), ("Per household per week", T["coffee"] / HH / 52, "pounds")],
 "dog": [("People per dog", POP / T["dog"], "people"), ("Dogs per household, all homes counted", T["dog"] / HH, "dogs")],
 "lunch": [("Lunches per student per year", T["lunch"] / f("lunch", 0), "lunches"), ("Lunches per American per year", T["lunch"] / POP, "lunches")],
 "mail": [("Pieces per person per year", T["mail"] / POP, "pieces"), ("Pieces per household per week", T["mail"] / HH / 52, "pieces")],
 "parcel": [("Packages per person per year", T["parcel"] / POP, "packages"), ("Packages per day", T["parcel"] / 365, "packages")],
 "power": [("Per person per day", T["power"] / POP / 365, "kWh"), ("Per household per day", T["power"] / HH / 365, "kWh"), ("Per household, averaged over the day, in watts", T["power"] * 1000 / HH / 8760, "watts")],
 "vmt": [("Miles per vehicle per day", T["vmt"] / CARS / 365, "miles"), ("Miles per person per day", T["vmt"] / POP / 365, "miles"), ("Miles per gallon", 10_787 / 460, "miles")],
 "waste": [("Per person per year", 4.9 * 365, "pounds"), ("Per household of 2.5 people per week", 4.9 * 7 * 2.5, "pounds")],
 "egg": [("Eggs per person per week", f("egg", 1) * 7, "eggs"), ("Dozens per household per year", T["egg"] / HH / 12, "dozen")],
 "beef": [("Beef per person per day", 59.2 / 365 * 16, "oz"), ("Beef per household per year", T["beef"] / HH, "pounds")],
 "noodle": [("Servings per person per year", T["noodle"] / POP, "servings"), ("Servings per household per month", T["noodle"] / HH / 12, "servings")],
 "banana": [("Pounds imported per person per year", T["banana"] / POP, "pounds"), ("Bananas per household per week", T["banana"] / f("banana", 2) / HH / 52, "bananas")],
 "water": [("Gallons per household of 2.5 people per day", 82 * 2.5, "gallons"), ("Gallons per person per year", 82 * 365, "gallons")],
 "newcar": [("People per new vehicle", POP / T["newcar"], "people"), ("Vehicles in use ÷ vehicles sold", CARS / T["newcar"], "years")],
 "tire": [("Tires per vehicle per year", T["tire"] / CARS, "tires"), ("People per tire", POP / T["tire"], "people")],
 "heater": [("Households per new heater", HH / T["heater"], "households"), ("Heaters in use ÷ heaters shipped", HH * f("heater", 1) / T["heater"], "years")],
 "house": [("Households per new home", HH / T["house"], "households"), ("People per new home", POP / T["house"], "people"), ("New homes per marriage", T["house"] / T["marriage"], "homes")],
 "death": [("Deaths per day", T["death"] / 365, "people"), ("People for each death", POP / T["death"], "people")],
 "doctor": [("People per doctor", POP / T["doctor"], "people"), ("Doctors per hospital bed", T["doctor"] / T["bed"], "doctors")],
 "lawyer": [("People per lawyer", POP / T["lawyer"], "people"), ("Lawyers per doctor", T["lawyer"] / T["doctor"], "lawyers")],
 "college": [("People per college student", POP / T["college"], "people"), ("Years' worth of 18-year-olds", T["college"] / f("college", 0), "years")],
 "marriage": [("Marriages per day", T["marriage"] / 365, "marriages"), ("People for each marriage", POP / T["marriage"], "people")],
 "ems": [("People per call", POP / T["ems"], "people"), ("Calls per day", T["ems"] / 365, "calls"), ("People per ambulance", POP / f("ems", 0), "people")],
 "hotel": [("Room-nights per person per year", T["hotel"] / POP, "nights"), ("Rooms filled on an average night", T["hotel"] / 365, "rooms")],
 "air": [("Flights per person per year", T["air"] / POP, "flights"), ("Passengers per day", T["air"] / 365, "passengers"), ("Passengers per flight", T["air"] / 8_335_263, "passengers")],
 "broadway": [("Tickets sold in a year", 14_577_322, "tickets"), ("Sales per show per week", T["broadway"] / 1703, "dollars")],
 "golf": [("Rounds per person per year", T["golf"] / POP, "rounds"), ("Rounds per course per year", T["golf"] / f("golf", 0), "rounds")],
 "canyon": [("Visits per day, year-round average", T["canyon"] / 365, "visits"), ("Visits per day in May", 508_642 / 31, "visits"), ("Visits per day in January", 191_862 / 31, "visits")],
 "library": [("Items per person per year", T["library"] / POP, "items"), ("People per library building", POP / f("library", 0), "people")],
 "dentist": [("People per dentist", POP / T["dentist"], "people"), ("Patients per dentist per year", 3429.5, "patients")],
 "gs": [("People per station", POP / T["gs"], "people"), ("Vehicles per station", CARS / T["gs"], "vehicles"), ("Miles of road per station", ROAD / T["gs"], "miles")],
 "bed": [("People per bed", POP / T["bed"], "people"), ("Patients on an average day", 510_000, "people")],
 "pharmacy": [("People per pharmacy", POP / T["pharmacy"], "people"), ("Prescriptions per pharmacy per year", 59_644, "prescriptions")],
 "blood": [("Donations per day", T["blood"] / 365, "donations"), ("Donations per 100 people", T["blood"] / POP * 100, "donations")],
 "football": [("Schools with a team", 16_495, "schools"), ("Players per state", T["football"] / 50, "players")],
 "twins": [("Twin babies per day", T["twins"] / 365, "babies"), ("Births for each twin baby", 1 / .0301, "babies")],
 "bridge": [("Miles of road per bridge", ROAD / T["bridge"], "miles"), ("People per bridge", POP / T["bridge"], "people")],
 "signal": [("Miles of road per signal", ROAD / T["signal"], "miles"), ("People per signal", POP / T["signal"], "people")],
 "mailbox": [("People per mailbox", POP / T["mailbox"], "people"), ("Mail per mailbox per day, if every piece went through one", T["mail"] / T["mailbox"] / 302, "pieces")],
 "crossing": [("Miles of track per crossing", f("crossing", 0) / T["crossing"], "miles"), ("Miles of road per crossing", ROAD / T["crossing"], "miles")],
 "corn": [("Share of the lower 48", T["corn"] / 640 / f("rain", 0), ""), ("Bushels per person", f("corn", 0) / POP, "bushels"), ("Square miles", T["corn"] / 640, "sq mi")],
 "inbound": [("Spending per visitor", T["inbound"] / f("inbound", 0), "dollars"), ("Visitors in the country on an average day", 816e6 / 365, "visitors")],
 "petfood": [("Spending per pet per year", T["petfood"] / f("petfood", 0), "dollars"), ("Spending per household per month", T["petfood"] / HH / 12, "dollars")],
}
if __name__ == "__main__":
    for k, v in ALT.items():
        print(k + ":", "; ".join(f"{a}, {x * 100:.3g}%" if not u else f"{a}, {x:,.0f} {u}" if x >= 1000 else f"{a}, {x:.3g} {u}" for a, x, u in v))
