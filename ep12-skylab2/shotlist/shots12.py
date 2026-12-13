# Ep12 shot list: (narration prefix, seconds after that sentence starts, visual, source, on screen)
import json
J = json.load(open("/home/user/skylab2_video/script/timing.json")); SEN = J["sentences"]
F40, SS1 = "First 40 Days", "Space Station I"
SH = [
 # Part 1
 ("May 1973.", 0, "The Skylab Saturn V lifts off", f"{F40} 1:36–1:42 (film)", "MAY 1973"),
 ("America's first space", 0, "Skylab in orbit over the Earth", f"{F40} 0:16–0:22 (film)", "SKYLAB · AMERICA'S FIRST SPACE STATION"),
 ("And it's broken.", 0, "The damaged station from Skylab 2's fly-around, push-in", "sl2-04-248 (photo)", "BROKEN"),
 ("During the launch", 0, "1973 NASA animation of Skylab, our highlight where the shield and one panel should be", f"{F40} 2:40–2:48 (film + our graphic)", "SHIELD: GONE · 1 SOLAR PANEL: GONE"),
 ("The other panel is jammed", 0, "Close-up of the jammed solar array", "sl2-001-120 (photo)", "JAMMED"),
 ("Without that shield", 0, "The Sun, filmed from Skylab", f"{SS1} 12:52–12:57 (film)", "BAKING IN THE SUN"),
 ("As it heats up", 0, "The empty workshop interior", "S73-26776 (photo)", "RISK: TOXIC GASES IN THE AIR"),
 ("NASA has one option", 0, "Mission Control during the emergency", f"{F40} 2:08–2:12 (film)", "ONE OPTION LEFT"),
 ("Send three men up", 0, "The crew suiting up", f"{F40} 6:56–7:00 (film)", "3 MEN · FIX IT BY HAND"),
 ("Send three men up", 3.2, "Technicians sewing the sunshade", f"{F40} 4:16–4:22 (film)", "REPAIRS INVENTED WHILE THEY TRAINED"),
 ("And the man in charge", 0, "Pete Conrad suited up on launch day", "S73-25901 (photo)", "PETE CONRAD · THE $500 BET (EP11)"),
 ("May 25th, 1973.", 0, "The Saturn IB on Pad 39B during its countdown test", "S73-25696 (photo)", "PAD 39B · KENNEDY SPACE CENTER"),
 ("This is what it was like", 0, "Saturn IB liftoff", f"{F40} 7:52–7:58 (film)", "Title: WHAT IT WAS LIKE INSIDE SKYLAB 2"),
 ("(channel intro)", None, "4.8-second channel intro", "Channel intro", "—"),
 # Part 2
 ("Skylab was launched on", 0, "The Skylab Saturn V on the pad", f"{F40} 0:56–1:02 (film)", "MAY 14, 1973 · MODIFIED SATURN V"),
 ("Skylab was launched on", 4.8, "Skylab's liftoff", f"{SS1} 3:04–3:10 (film)", "SKYLAB LAUNCH"),
 ("Nobody was on board.", 0, "The Saturn V climbing away", f"{SS1} 3:36–3:40 (film)", "UNCREWED"),
 ("The first crew was supposed", 0, "The crew at Launch Complex 39, May 4, 1973", "S73-25902 (photo)", "PLANNED LAUNCH: MAY 15"),
 ("Instead, they waited", 0, "Engineers at Mission Control, our calendar card", f"{F40} 3:12–3:18 (film + our graphic)", "10 DAYS"),
 ("From the ground, controllers", 0, "Mission Control consoles", f"{F40} 3:36–3:44 (film + our graphic)", "AIR FLUSHED WITH NITROGEN ×4"),
 ("And America's secret spy", 0, "Card: a spy satellite photographing the station (schematic)", "Our graphic", "NATIONAL RECONNAISSANCE OFFICE · KH-8 GAMBIT 3"),
 ("The commander was Pete Conrad", 0, "Conrad interviewed for NASA's film", f"{SS1} 2:32–2:38 (film)", "PETE CONRAD · 42 · COMMANDER"),
 ("You met him last episode", 0, "Conrad at Surveyor 3 on the Moon, 1969", "AS12-48-7136 (photo)", "EP11 · APOLLO 12, 1969"),
 ("This would be his fourth", 0, "Conrad suited up, push-in", "S73-25901 (photo)", "4TH AND LAST SPACEFLIGHT"),
 ("The science pilot was", 0, "Kerwin interviewed for NASA's film", f"{SS1} 1:52–1:58 (film)", "JOE KERWIN · 41 · SCIENCE PILOT · NAVY FLIGHT SURGEON"),
 ("NASA put a doctor on board", 0, "A blood draw on board Skylab", f"{F40} 12:48–12:54 (film)", "A DOCTOR ON BOARD"),
 ("That made Kerwin America's", 0, "Kerwin suiting up on launch day", "S73-25900 (photo)", "AMERICA'S FIRST DOCTOR IN SPACE"),
 ("The very first was Soviet", 0, "Card: Episode 1 callback", "Our graphic", "BORIS YEGOROV · VOSKHOD 1 · 1964 (EP1)"),
 ("The pilot was Paul Weitz", 0, "Weitz interviewed for NASA's film", f"{SS1} 0:32–0:38 (film)", "PAUL WEITZ · 40 · PILOT · NAVY AVIATOR"),
 ("Just like on Apollo 12", 0, "The crew at Launch Complex 39", "S73-25902 (photo + our graphic)", "ALL NAVY"),
 ("Officially, this mission was", 0, "The Skylab program emblem, our numbering", "S73-23952 (photo + our graphic)", "STATION LAUNCH: \"SKYLAB 1\" · FIRST CREW: SKYLAB 2"),
 ("But thanks to a management", 0, "The first crew's patch", "S72-52630 (photo)", "THE PATCH SAYS: SKYLAB I"),
 ("The first crew, on the second", 0, "Patch, push-in on the numeral", "S72-52630 (photo + our graphic)", "1ST CREW · 2ND MISSION · PATCH SAYS 1"),
 ("Compared with the numbering", 0, "A NASA jet takes off", f"{F40} 6:32–6:40 (film)", "THE EASY PART"),
 ("On May 25th, they finally", 0, "The crew walks out to the van", f"{F40} 7:28–7:32 (film)", "MAY 25, 1973"),
 ("On May 25th, they finally", 2.2, "Saturn IB liftoff", f"{SS1} 4:56–5:02 (film)", "SATURN IB"),
 ("It was the first Saturn IB", 0, "SA-206 lifts off from Pad 39B", "7041152 (photo)", "FIRST SATURN IB LAUNCH IN ~5 YEARS"),
 ("Would you have volunteered", 0, "The Saturn IB climbing, our comment bubble", f"{F40} 8:00–8:08 (film + our graphic)", "Comment bubble: WOULD YOU HAVE VOLUNTEERED?"),
 # Part 3
 ("Number one.", 0, "Card over the fly-around film", f"{F40} 8:40 (film + our graphic)", "#1 YOUR STATION WAS BROKEN BEFORE YOU GOT THERE"),
 ("When they reached Skylab", 0, "The fly-around of the damaged station", f"{F40} 8:40–8:48 (film)", "FLY-AROUND · MAY 25, 1973"),
 ("The shield was gone.", 0, "Skylab from the approaching command module", "sl2-04-265 (photo)", "SHIELD: GONE"),
 ("One solar panel was gone.", 0, "The station cluster from Skylab 2", "S73-27182 (photo)", "SOLAR PANEL: GONE"),
 ("The other was pinned down", 0, "The jammed array, push-in on the debris", "sl2-001-120 (photo + our graphic)", "PINNED DOWN · SHORT OF POWER"),
 ("And the heat inside", 0, "The workshop interior on the first TV pictures", "S73-26776 (photo)", "FOOD + FILM AT RISK"),
 ("Number two.", 0, "Card over the fly-around film", f"{F40} 8:56 (film + our graphic)", "#2 YOU TRIED TO FIX IT WITH A HOOKED POLE"),
 ("At one point they even", 0, "The station seen from the command module", f"{F40} 9:04–9:10 (film)", "LUNCH BREAK: SOFT-DOCKED"),
 ("Paul Weitz opened the hatch", 0, "Card: Weitz in the open hatch with the 10-foot pole (schematic)", "Our graphic", "10-FOOT HOOKED POLE"),
 ("Joe Kerwin held onto his legs", 0, "(cont.), Kerwin holding his legs (schematic)", "Our graphic", "KERWIN HOLDING HIS LEGS"),
 ("A brand-new space station", 0, "The damaged station, our pole drawn on", "sl2-04-248 (photo + our graphic)", "THE REPAIR PLAN"),
 ("After forty minutes", 0, "Mission Control watching", f"{F40} 10:16–10:20 (film)", "40 MINUTES · NO LUCK"),
 ("It hadn't worked", 0, "(cont.), our fuel gauge dropping", f"{F40} 10:20–10:26 (film + our graphic)", "NITROGEN FUEL: A LOT USED"),
 ("Number three.", 0, "Card over the fly-around film", f"{F40} 9:12 (film + our graphic)", "#3 YOU COULDN'T EVEN DOCK"),
 ("Now they had to dock", 0, "Card: the docking probe and its capture latches (schematic)", "Our graphic", "CAPTURE LATCHES"),
 ("They tried again.", 0, "Mission Control, our attempt counter 1→8", f"{F40} 11:28–11:36 (film + our graphic)", "ATTEMPTS: 8 · FAILED"),
 ("So they put their pressure", 0, "Mission Control", f"{F40} 2:16–2:24 (film)", "SUITS ON · PROBE PARTLY TAKEN APART"),
 ("This time, it worked.", 0, "Mission Control", f"{F40} 11:36–11:40 (film)", "DOCKED"),
 ("By the time they were locked", 0, "Mission Control, our clock", f"{F40} 11:44–11:50 (film + our graphic)", "LAUNCH → DOCKED: 26 H 50 MIN"),
 ("Number four.", 0, "Card over the parasol deployment", "S73-26773 (photo + our graphic)", "#4 YOU PUT UP A PARASOL, FROM THE INSIDE"),
 ("Before they could fix anything", 0, "Workshop interior, our thermometer", "S73-26776 (photo + our graphic)", "COOL IT DOWN FIRST"),
 ("The answer came from an engineer", 0, "Jack Kinzler (right) in NASA's technical services shop, 1969", "S69-38766 (photo)", "JACK KINZLER · \"MR. FIX-IT\""),
 ("He designed a sunshade", 0, "The parasol unfolded for checkout", "s73-26401 (photo)", "FOLDS UP LIKE AN UMBRELLA"),
 ("Once they were inside", 0, "One of the workshop's scientific airlocks", "sl2-01-111 (photo)", "SCIENTIFIC AIRLOCK"),
 ("Once they were inside", 4.5, "NASA illustration of the parasol deploying", "0101902 (photo)", "PUSHED OUT · OPENED OUTSIDE"),
 ("It worked.", 0, "Skylab with the parasol in place", "7042380 (photo)", "TEMPERATURE: LIVABLE"),
 ("Kinzler was awarded", 0, "The parasol being built at JSC", "S73-26380 (photo)", "NASA DISTINGUISHED SERVICE MEDAL"),
 ("America's first space station had been", 0, "Overhead farewell view with the parasol", "sl2-07-651 (photo + our graphic)", "THE WORLD'S MOST EXPENSIVE BEACH UMBRELLA"),
 ("But the job was only half", 0, "The 1973 animation of the station", f"{F40} 2:56–3:04 (film + our graphic)", "POWER: STILL SHORT"),
 # Part 4
 ("Hey guys", 0, "Skylab over the Earth, our like/comment/share/subscribe animation", f"{F40} 16:48–16:56 (film + our graphic)", "LIKE · COMMENT · SHARE · SUBSCRIBE"),
 # Part 5
 ("Number five.", 0, "Card over the spacewalk film", f"{F40} 15:36 (film + our graphic)", "#5 YOU GOT FLUNG OFF THE STATION"),
 ("Without power from that", 0, "The solar telescope console", f"{F40} 13:28–13:34 (film)", "THE NEXT 2 CREWS NEED THIS POWER"),
 ("So on June 7th", 0, "Conrad and Kerwin outside, seen from inside the workshop", "sl2-100-799 (photo)", "JUNE 7, 1973 · CONRAD + KERWIN"),
 ("Back on the ground", 0, "The Neutral Buoyancy Simulator rehearsal", f"{F40} 15:20–15:30 (film)", "WATER TANK · MARSHALL SPACE FLIGHT CENTER"),
 ("When the panel finally broke", 0, "The solar-wing spacewalk", f"{F40} 15:44–15:52 (film)", "BOTH MEN THROWN OFF"),
 ("Their safety tethers held.", 0, "Kerwin on the spacewalk", "s73-27562 (photo)", "TETHERS HELD"),
 ("They made their way back", 0, "(cont.) spacewalk film", f"{F40} 16:04–16:12 (film)", "BACK TO WORK"),
 ("The spacewalk lasted", 0, "(cont.) spacewalk film", f"{F40} 16:12–16:18 (film)", "3 H 25 MIN"),
 ("Conrad had freed the panel", 0, "Conrad interviewed for NASA's film", f"{SS1} 4:16–4:22 (film)", "SHEER BRUTE FORCE"),
 ("Number six.", 0, "Card over the shower photo", "7042918 (photo + our graphic)", "#6 A SHOWER TOOK TWO AND A HALF HOURS"),
 ("Skylab had a shower", 0, "The shower unfolded for inspection (ground)", "7028737 (photo)", "PAUL WEITZ: FIRST TO USE IT"),
 ("Each shower used", 0, "The shower unfolded, our water counter", "7028737 (photo + our graphic)", "≈ 6 PINTS (2.8 L)"),
 ("Setting it up", 0, "A Skylab shower in use (crewman not identified)", f"{SS1} 18:38–18:43 (film)", "≈ 2½ HOURS"),
 ("Drying off in weightlessness", 0, "(cont.)", f"{SS1} 18:43–18:49 (film)", "DRY · VACUUM"),
 ("Weitz's review", 0, "Conrad after a shower, June 1973", "7042918 (photo)", "Quote card: \"…YOU COME OUT SMELLING GOOD\" — PAUL WEITZ"),
 ("The first crew showered", 0, "The shower unfolded, our calendar", "7028737 (photo + our graphic)", "1 SHOWER A WEEK"),
 ("Skylab started out with", 0, "Conrad after a shower, our towel counter", "7042918 (photo + our graphic)", "420 TOWELS"),
 ("Number seven.", 0, "Card over Skylab 2 in the wardroom", "s73-27081 (photo + our graphic)", "#7 EVEN PUTTING ON YOUR SOCKS WAS A WORKOUT"),
 ("In weightlessness, bending", 0, "The crew demonstrating weightlessness", "S73-27262 (photo)", "SOCKS · SHOELACES · STOMACH MUSCLES"),
 ("So did sitting.", 0, "Two Skylab 2 astronauts in the wardroom", "s73-27081 (photo)", "STOOD UP TO EAT"),
 ("The food was much better", 0, "A Skylab food tray", "7026024 (photo)", "BETTER THAN APOLLO · BLAND · REPETITIVE"),
 ("Forks, food containers", 0, "Orange juice in a beverage dispenser", "S73-27078 (photo)", "FLOATING FORKS"),
 ("And gas in the drinking water", 0, "The wardroom, our Ep11 callback card", "s73-27081 (photo + our graphic)", "FLATULENCE · AGAIN (EP11)"),
 ("The toilet, at least", 0, "Inside the workshop (a tape recorder), our label", f"{F40} 17:04–17:10 (film + our graphic)", "TOILET: SMALL · NOISY · COMPLIMENTED"),
 ("Then there was the to-do list", 0, "Teleprinter tape on Skylab 3", "sl3-111-1514 (photo)", "SKYLAB 3, 1973 · TELEPRINTER"),
 ("Some of them were up to", 0, "Teleprinter tape, our length ruler", "sl3-111-1514 (photo + our graphic)", "UP TO 15 M"),
 ("That's about fifty feet", 0, "(cont.)", "sl3-111-1514 (photo + our graphic)", "≈ 50 FEET OF HOMEWORK"),
 ("The day started at", 0, "Conrad on the exercise bike", "8888758 (photo)", "6 A.M. → 10 P.M."),
 ("Then each man slept", 0, "Kerwin in his sleep restraint", "sl2-x3-205 (photo)", "SLEEPING BAG · OWN COMPARTMENT"),
 ("The crew looked after each other", 0, "Weitz helps Kerwin with a blood pressure cuff", "7042747 (photo)", "LOOKING AFTER EACH OTHER"),
 ("Kerwin gave Conrad", 0, "Card over Skylab 2 interior film", f"{F40} 11:52–11:58 (film + our graphic)", "KERWIN → CONRAD: DENTAL EXAM · CONRAD → WEITZ: HAIRCUT"),
 ("In between the repairs", 0, "The solar telescope console", f"{F40} 13:28–13:36 (film)", "SCIENCE"),
 ("They took about twenty-nine", 0, "The Sun through the solar telescope", f"{SS1} 12:52–12:57 (film)", "≈ 29,000 FRAMES OF THE SUN"),
 ("They took about twenty-nine", 4.5, "Solar activity filmed from Skylab (not necessarily this flare)", f"{SS1} 13:04–13:12 (film)", "TRACKED: 2 MIN OF A LARGE FLARE"),
 ("For exercise, there was", 0, "Running laps in the workshop", f"{F40} 18:28–18:36 (film)", "LAPS AROUND THE WATER TANK"),
 ("To relax, there were", 0, "Weitz checks the off-duty equipment, January 1973", "S73-17859 (photo)", "DARTS · 36 BOOKS · MUSIC TAPES"),
 ("But the favorite way", 0, "The Earth from Skylab", f"{F40} 14:00–14:08 (film)", "THE VIEW"),
 ("Number eight.", 0, "Card over the parachutes", f"{F40} 20:32 (film + our graphic)", "#8 YOU CAME HOME WITH A RECORD"),
 ("On June 22nd", 0, "Parachutes and splashdown", f"{F40} 20:32–20:48 (film)", "JUNE 22, 1973 · PACIFIC"),
 ("On June 22nd", 4.0, "The command module and USS Ticonderoga", f"{F40} 21:04–21:12 (film)", "USS TICONDEROGA"),
 ("They had been in space", 0, "The crew arrives on the ship's deck", "S73-29141 (photo)", "28 DAYS"),
 ("That doubled the American", 0, "USS Ticonderoga, our record bars", f"{F40} 21:28–21:34 (film + our graphic)", "2× THE US RECORD · LONGEST EVER"),
 ("Conrad now had more time", 0, "The crew on deck", f"{F40} 21:36–21:42 (film)", "CONRAD: MOST TIME IN SPACE"),
 ("And they were the first crew", 0, "Ceremony on the deck", f"{F40} 21:44–21:52 (film)", "FIRST STATION CREW HOME SAFELY"),
 ("The only crew before them", 0, "Card: Soyuz 11 memorial", "Our graphic", "SOYUZ 11 · JUNE 1971"),
 ("Which would you rather", 0, "Ceremony on deck, our comment bubble", f"{F40} 21:52–22:00 (film + our graphic)", "Comment bubble: SPACEWALK OR SHOWER?"),
 # Part 6
 ("Skylab 2 turned a broken", 0, "Farewell view of the repaired station", "sl2-07-667 (photo)", "A WORKING STATION"),
 ("Two more crews lived", 0, "Skylab photographed by the Skylab 3 crew", "7045828 (photo)", "3 CREWS · 171 DAYS"),
 ("Pete Conrad retired", 0, "Conrad interviewed for NASA's film", f"{SS1} 2:36–2:45 (film)", "RETIRED 1973 · McDONNELL DOUGLAS"),
 ("In 1978, President Jimmy Carter", 0, "The crew on the recovery ship, our medal card", "S73-29141 (photo + our graphic)", "CONGRESSIONAL SPACE MEDAL OF HONOR · 1978"),
 ("He died in 1999", 0, "Conrad suited up, 1973", "S73-25901 (photo)", "PETE CONRAD · 1930–1999"),
 ("Joe Kerwin later ran", 0, "Kerwin's NASA portrait, 1971", "S71-52264 (photo)", "SPACE AND LIFE SCIENCES · JOHNSON SPACE CENTER"),
 ("And he helped invent SAFER", 0, "SAFER test flight on STS-64, 1994", "9412846 (photo)", "SAFER · CO-INVENTED BY KERWIN"),
 ("Considering he'd once", 0, "Kerwin on the 1973 spacewalk", "s73-27562 (photo)", "THAT SEEMS FAIR"),
 ("Paul Weitz flew again", 0, "STS-6 liftoff", "83pc0147 (photo)", "STS-6 · CHALLENGER'S FIRST FLIGHT · 1983"),
 ("He died in 2017", 0, "Weitz on board Challenger, STS-6", "s06-06-456 (photo)", "PAUL WEITZ · 1932–2017"),
 ("And Skylab itself?", 0, "Skylab over the Earth", f"{SS1} 23:44–23:48 (film)", "SKYLAB"),
 ("In July 1979", 0, "Card: debris streaks (our drawing)", "Our graphic", "JULY 11, 1979 · SKYLAB FALLS BACK TO EARTH"),
 ("People sold", 0, "Card: a spray can (our drawing)", "Our graphic", "\"SKYLAB REPELLENT\" · MONEY-BACK GUARANTEE"),
 ("A San Francisco newspaper", 0, "Card: prize notice (no real masthead)", "Our graphic", "$10,000 FOR THE FIRST PIECE"),
 ("NASA aimed it", 0, "Map: the aim point south-southeast of Cape Town", "Our graphic", "TARGET: 810 MI SSE OF CAPE TOWN"),
 ("But a four percent", 0, "Map: the track moves to Western Australia", "Our graphic", "4% ERROR → WESTERN AUSTRALIA"),
 ("The station broke up", 0, "Map: break-up altitude", "Our graphic", "BROKE UP 10 MILES UP"),
 ("Nobody was hurt.", 0, "(cont.)", "Our graphic", "NOBODY HURT"),
 ("The Shire of Esperance", 0, "Card: littering notice (generic)", "Our graphic", "LITTERING FINE: A$400"),
 ("Thirty years later", 0, "(cont.), our PAID stamp", "Our graphic", "PAID · 2009"),
 ("So: a shield torn off", 0, "Recap montage: fly-around, pole card, docking probe, parasol, spacewalk, fine card", "sl2-04-248, F40 10:32, 7042380, F40 15:44 + our graphics", "Recap list"),
 ("Next time: March 1966.", 0, "Armstrong and Scott leave the transfer van", "104-KSC-66C-1867 (photo)", "NEXT: GEMINI 8 · MARCH 1966"),
 ("Three years before the Moon", 0, "The Agena target seen from Gemini 8", "S66-25781 (photo)", "THE FIRST DOCKING IN ORBIT, EVER"),
 ("Then his spacecraft starts", 0, "(cont.), our slow spin", "S66-25781 (photo + our effect)", "EFFECT ADDED · THEN IT STARTS TO SPIN"),
 ("Subscribe so you don't", 0, "Skylab over the Earth, end screen", f"{F40} 22:08–22:24 (film + end screen)", "End screen"),
]
def find(p):
    for s in SEN:
        if s["text"].startswith(p): return s
    raise SystemExit("not found: " + p)
rows = []; n = 0
for p, dt, vis, src, ons in SH:
    n += 1
    if dt is None: t = J["cut"]; nar = "(channel intro)"
    else:
        s = find(p); t = s["start"] + dt
        nar = "(cont.)" if dt else (s["text"] if len(s["text"]) <= 62 else s["text"][:60].rsplit(" ", 1)[0] + "…")
    rows.append((n, t, nar, vis, src, ons, p))
json.dump(rows, open("/home/user/skylab2_video/shotlist/rows.json", "w"))
def fmt(t): t = round(t, 1); return f"{int(t // 60)}:{t % 60:04.1f}"   # round first, so 59.96 s prints as 1:00.0, not 0:60.0
parts = {"1–2": [], "3–4": [], "5–6": []}
for r in rows:
    pt = next(s["part"] for s in SEN if s["text"].startswith(r[6])) if r[2] != "(channel intro)" else 1
    key = "1–2" if pt <= 2 else ("3–4" if pt <= 4 else "5–6")
    parts[key].append(f"| {r[0]} | {fmt(r[1])} | {r[2].replace('|', '/')} | {r[3]} | {r[4]} | {r[5]} |")
for k, v in parts.items():
    open(f"/home/user/skylab2_video/shotlist/table_{k[0]}.md", "w").write("| # | Time | Narration (starts) | Visual | Source | On screen |\n| --- | --- | --- | --- | --- | --- |\n" + "\n".join(v))
    print(k, len(v))
# footage share
film = sum(1 for r in rows if "(film" in r[4] or "(photo" in r[4]); gr = sum(1 for r in rows if r[4] == "Our graphic"); ai = sum(1 for r in rows if "Higgsfield" in r[4])
dur = {}
for i, r in enumerate(rows):
    end = rows[i + 1][1] if i + 1 < len(rows) else J["vo_end"] + 12
    dur[r[0]] = end - r[1]
arch = sum(dur[r[0]] for r in rows if "(film" in r[4] or "(photo" in r[4] or "F40" in r[4]); tot = sum(dur.values())
print("shots", len(rows), "archive", film, "graphic-only", gr, "AI", ai, f"archive time {arch/tot*100:.0f}%", f"AI time {sum(dur[r[0]] for r in rows if 'Higgsfield' in r[4]):.1f}s", "total", round(tot, 1))
