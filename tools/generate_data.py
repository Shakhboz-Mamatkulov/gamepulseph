#!/usr/bin/env python3
"""Generates articles.json and reviews.json for GamePulse PH."""
import json, random, datetime

random.seed(42)

CATEGORIES = ["pc", "console", "mobile", "esports", "hardware", "reviews", "releases", "events", "community", "news"]
CATEGORY_LABELS = {
    "pc": "PC Gaming", "console": "Console Gaming", "mobile": "Mobile Gaming",
    "esports": "Esports", "hardware": "Hardware", "reviews": "Reviews",
    "releases": "Game Releases", "events": "Gaming Events", "community": "Community",
    "news": "Video Game News"
}
AUTHORS = [
    "Miguel Santos", "Andrea Reyes", "Kevin Dela Cruz", "Patricia Lim",
    "Josh Villanueva", "Rafael Uy", "Camille Torres", "Ben Aquino",
    "Ella Mendoza", "Carlo Bautista"
]

ARTICLES_RAW = [
 ("news","Riot Games Confirms New Valorant Agent Arriving Next Patch","A stealth-focused controller is set to shake up competitive lineups when the next update lands, with early testers praising the kit's map control potential."),
 ("pc","Steam Deck 2 Rumors Intensify After Leaked Valve Job Postings","Job listings referencing 'next-gen handheld silicon' have fans speculating about a successor, though Valve has stayed characteristically silent."),
 ("console","PlayStation Reveals Redesigned DualSense with Longer Battery Life","Sony's refreshed controller promises up to 40% more playtime per charge alongside subtle ergonomic tweaks praised in early hands-on impressions."),
 ("mobile","Mobile Legends: Bang Bang Announces Manila Regional Finals Venue","The Philippine Arena will host thousands of fans as the region's top squads battle for a spot at the world championship."),
 ("esports","Blacklist International Qualifies for MSC After Dominant Group Stage","The Filipino MLBB powerhouse dropped just one game across group play, cementing their reputation as one of the region's most consistent rosters."),
 ("hardware","NVIDIA's Next Mid-Range GPU Leak Points to Big Ray Tracing Gains","Benchmarks allegedly sourced from an internal build show ray-tracing performance nearly doubling over the previous generation's equivalent card."),
 ("reviews","Starforge Horizon Review: An Ambitious Space Epic With Rough Edges","This open-world space opera nails its sense of scale but stumbles on technical performance that undercuts an otherwise gripping campaign."),
 ("releases","Twilight Reverie Gets Official Release Date and Collector's Edition","The long-awaited narrative RPG finally has a release window, alongside a collector's edition featuring an art book and vinyl soundtrack."),
 ("events","Manila Games Festival Returns This November with Bigger Show Floor","Organizers promise double the exhibitor space and a dedicated indie showcase hall for this year's edition of the country's biggest gaming expo."),
 ("community","Filipino Modding Community Spotlight: The Team Behind Rizal's Republic","A small volunteer team has spent two years building a total conversion mod set during the Philippine revolution, and it's finally nearing release."),
 ("news","Xbox Confirms Several First-Party Titles Coming to PS5 Next Year","In a strategy shift, Microsoft says select single-player exclusives will launch on rival platforms roughly a year after their original release."),
 ("pc","GOG Launches Preservation Program for Classic PC Titles","The storefront is partnering with publishers to restore dozens of aging PC classics for compatibility with modern operating systems."),
 ("console","Nintendo Direct Set for Next Month, Fans Speculate on New Mainline Entry","Rumors point to a showcase focused on the console's back half of the year, with a possible reveal of a long-rumored sequel."),
 ("mobile","Genshin Impact's Next Region Reveals Combat Mechanic Overhaul","The upcoming expansion introduces a new elemental interaction system that developers say took over a year to balance."),
 ("esports","ONIC Esports Extends Winning Streak to 12 Matches in MPL Indonesia","The dominant roster continues to top the standings, with analysts crediting a reshuffled drafting strategy for their recent surge."),
 ("hardware","AMD's New Handheld Chip Targets 15-Watt Efficiency Sweet Spot","The chipmaker's latest APU is designed specifically for handheld gaming PCs, promising better battery life without sacrificing frame rates."),
 ("reviews","Ironclad Tactics Review: A Turn-Based Strategy Gem Worth Your Time","Sharp encounter design and a surprisingly emotional campaign make this indie strategy title one of the year's pleasant surprises."),
 ("releases","Neon Undercity Delayed to Early Next Year for 'Additional Polish'","The cyberpunk detective game's studio cited a need for more optimization time, pushing the release past the original holiday window."),
 ("events","EVO Manila Announces Fighting Game Lineup for Regional Qualifiers","Six titles will feature in this year's qualifier bracket, including two community-voted additions new to the roster."),
 ("community","How One Cebu Guild Built a 5,000-Member MMO Community From Scratch","What started as a small Discord server has grown into one of the region's most active in-game communities, with its own charity events."),
 ("news","Ubisoft Restructures Live Service Division After Underwhelming Launch","The publisher says it will consolidate several teams following disappointing sales figures for its latest online shooter."),
 ("pc","Modders Restore Cut Content in Decade-Old RPG Classic","A dedicated fan team has reconstructed several abandoned quest lines using files found in the original game's development archive."),
 ("console","Xbox Series Firmware Update Adds Long-Requested Quick Resume Fixes","The patch addresses a long-standing bug where suspended games would occasionally fail to restore properly after a system update."),
 ("mobile","Honor of Kings Announces Philippine Localization and Server Launch","The MOBA giant is entering the local market with full Filipino voice options and a dedicated regional server for lower latency."),
 ("esports","Philippine Valorant Scene Gets Boost With New Regional League","A newly announced domestic league aims to give local talent a consistent competitive pathway ahead of international qualifiers."),
 ("hardware","Budget 1440p Monitors Are Finally Good, Here's What Changed","Panel manufacturing improvements have pushed high refresh 1440p displays into genuinely affordable territory this year."),
 ("reviews","Wraithbound Review: Gorgeous Metroidvania Held Back by Padding","Stunning hand-drawn art and tight combat can't quite make up for a back half that overstays its welcome with repetitive backtracking."),
 ("releases","Skyline Drift Confirms Cross-Play Across All Major Platforms","The upcoming racer will let friends compete regardless of platform, developers confirmed in a recent community update stream."),
 ("events","Cosplay Contest Returns to Manila Games Festival With Bigger Prize Pool","Organizers have tripled the prize fund for this year's cosplay competition following record turnout at last year's event."),
 ("community","Fan-Made Tagalog Localization Patch for Classic RPG Goes Viral","A hobbyist translator's fan patch has racked up thousands of downloads, reigniting conversation about local-language game support."),
 ("news","Valve Confirms Steam Deck Sales Have Crossed a New Milestone","The handheld's continued momentum has reportedly influenced several publishers to prioritize day-one Deck compatibility."),
 ("pc","Linux Gaming Compatibility Layer Gets Major Performance Update","The latest release closes much of the remaining performance gap for several popular titles running outside native Windows."),
 ("console","PS5 Pro Firmware Adds New Performance Profile for Select Titles","Several developers have already announced patches taking advantage of the console's expanded thermal headroom."),
 ("mobile","Call of Duty Mobile's Newest Season Brings Returning Fan-Favorite Map","The remastered map has been rebuilt from the ground up with updated lighting and revised sightlines for competitive play."),
 ("esports","Filipino Dota 2 Squad Books Ticket to Upcoming Major", "A tense five-game series secured the roster's spot at the next Valve-sponsored Major, their first appearance in over a year."),
 ("hardware","Mechanical Keyboard Brands Are Quietly Solving the Wireless Latency Problem","New dongle protocols now claim wired-level input latency, a longstanding sticking point for competitive keyboard players."),
 ("reviews","Emberfall Chronicles Review: A Cozy RPG With Real Teeth","Beneath its warm art style sits a surprisingly demanding tactics layer that rewards careful party planning over brute force."),
 ("releases","Rogue Frequency Reveals Release Trailer Ahead of Spring Launch","The stealth-roguelike's latest trailer showcases procedurally generated corporate compounds and a new hacking minigame."),
 ("events","Regional LAN Event Returns to Davao After Three-Year Hiatus","Local organizers say ticket demand has already exceeded last-held-event numbers weeks ahead of the scheduled date."),
 ("community","Indie Devs From Iloilo Ship Debut Game After Four-Year Development","A three-person studio has finally released their debut title, funded almost entirely through local crowdfunding and part-time jobs."),
]

def slugify(title):
    keep = "".join(c.lower() if c.isalnum() or c==" " else "" for c in title)
    return "-".join(keep.split())[:60]

def make_articles():
    articles = []
    base_date = datetime.date(2026, 7, 27)
    for i, (cat, title, summary) in enumerate(ARTICLES_RAW):
        d = base_date - datetime.timedelta(days=i)
        articles.append({
            "id": f"a{i+1:03d}",
            "slug": slugify(title),
            "title": title,
            "summary": summary,
            "category": cat,
            "categoryLabel": CATEGORY_LABELS[cat],
            "author": AUTHORS[i % len(AUTHORS)],
            "date": d.isoformat(),
            "readingTime": random.choice([3,4,5,6,7,8]),
            "image": f"assets/img/articles/a{i+1:03d}.svg",
            "featured": i < 6,
            "trending": i % 5 == 0,
        })
    return articles

REVIEWS_RAW = [
 ("Starforge Horizon", 8.4, "PC, PS5, Xbox Series", "2026-06-12",
  ["Breathtaking scale and star system variety","Combat systems that reward experimentation","One of the best original soundtracks this year"],
  ["Frame pacing issues on base consoles","Mid-game pacing sags for several hours","Crafting UI is needlessly cluttered"]),
 ("Ironclad Tactics", 9.0, "PC, Switch", "2026-05-30",
  ["Every mission has a distinct tactical puzzle","Excellent difficulty curve","Gorgeous unit animation work"],
  ["Story takes a backseat to mechanics","No multiplayer mode at launch"]),
 ("Wraithbound", 7.6, "PC, PS5, Xbox Series, Switch","2026-05-02",
  ["Stunning hand-drawn art direction","Tight, responsive combat","Memorable boss encounters"],
  ["Excessive backtracking in the back half","Map can be confusing to navigate","Overstays its welcome by a few hours"]),
 ("Emberfall Chronicles", 8.8, "PC, PS5","2026-04-18",
  ["Deceptively deep tactics layer","Charming character writing","Generous accessibility options"],
  ["Slow opening hours","Some difficulty spikes feel unfair"]),
 ("Skyline Drift", 8.1, "PC, PS5, Xbox Series","2026-03-22",
  ["Excellent sense of speed and drift physics","Strong cross-play implementation","Deep livery customization"],
  ["Career mode structure feels dated","Server stability issues at launch"]),
 ("Neon Undercity", 7.2, "PC, PS5, Xbox Series","2026-02-14",
  ["Atmospheric cyberpunk world design","Strong voice acting throughout","Interesting branching dialogue system"],
  ["Noticeable performance dips in dense districts","Side content repeats too often","Ending feels rushed"]),
]

def make_reviews():
    reviews = []
    for i, (game, score, platforms, date, pros, cons) in enumerate(REVIEWS_RAW):
        reviews.append({
            "id": f"r{i+1:03d}",
            "slug": slugify(game) + "-review",
            "game": game,
            "score": score,
            "platforms": platforms,
            "releaseDate": date,
            "pros": pros,
            "cons": cons,
            "image": f"assets/img/reviews/r{i+1:03d}.svg",
            "reviewer": AUTHORS[i % len(AUTHORS)],
        })
    return reviews

if __name__ == "__main__":
    articles = make_articles()
    reviews = make_reviews()
    with open("/home/claude/gamepulse/data_articles.json", "w") as f:
        json.dump(articles, f, indent=2)
    with open("/home/claude/gamepulse/data_reviews.json", "w") as f:
        json.dump(reviews, f, indent=2)
    print(f"Generated {len(articles)} articles, {len(reviews)} reviews")
