# config.py

TARGET_SOURCES = {
    "global_macro_regimes": [
        {"name": "Alfonso Peccatiello", "identifier": "themacrocompass", "endpoint": "https://themacrocompass.substack.com/feed"},
        {"name": "James van Geelen", "identifier": "citriniresearch", "endpoint": "https://citriniresearch.substack.com/feed"},
        {"name": "Barry Knapp", "identifier": "ironsidesmacro", "endpoint": "https://ironsidesmacro.substack.com/feed"},
        {"name": "Jesse Felder", "identifier": "thefelderreport", "endpoint": "https://thefelderreport.substack.com/feed"},
        {"name": "Cullen Roche", "identifier": "pragmaticcapitalism", "endpoint": "https://pragmaticcapitalism.substack.com/feed"},
        {"name": "Lev Borodovsky", "identifier": "thedailyshot", "endpoint": "https://thedailyshot.substack.com/feed"},
        {"name": "Michael Burry Archive", "identifier": "cassandraunchained", "endpoint": "https://cassandraunchained.substack.com/feed"},
        {"name": "Variant Perception", "identifier": "variantperception", "endpoint": "https://variantperception.substack.com/feed"},
        {"name": "PauloMacro", "identifier": "paulomacro", "endpoint": "https://paulomacro.substack.com/feed"},
        {"name": "Macro Mornings", "identifier": "macromornings", "endpoint": "https://macromornings.substack.com/feed"}
    ],
    "monetary_plumbing_liquidity": [
        {"name": "Michael Howell", "identifier": "capitalwars", "endpoint": "https://capitalwars.substack.com/feed"},
        {"name": "Joseph Wang", "identifier": "fedguy", "endpoint": "https://fedguy.com/feed"},
        {"name": "Marc Rubinstein", "identifier": "netinterest", "endpoint": "https://www.netinterest.co/feed"},
        {"name": "Concoda", "identifier": "concoda", "endpoint": "https://concoda.substack.com/feed"},
        {"name": "Steven Kelly", "identifier": "withoutwarning", "endpoint": "https://withoutwarning.substack.com/feed"},
        {"name": "Sam Haskell", "identifier": "fivepoints", "endpoint": "https://fivepoints.substack.com/feed"},
        {"name": "William J. Luther", "identifier": "fedagenda", "endpoint": "https://fedagenda.substack.com/feed"},
        {"name": "George Selgin", "identifier": "georgeselgin", "endpoint": "https://georgeselgin.substack.com/feed"},
        {"name": "Economic Forces", "identifier": "economicforces", "endpoint": "https://www.economicforces.biz/feed"},
        {"name": "Lord Fed Gazette", "identifier": "lordfed", "endpoint": "https://lordfed.substack.com/feed"}
    ],
    "energy_commodities_geopolitics": [
        {"name": "Doomberg", "identifier": "doomberg", "endpoint": "https://doomberg.substack.com/feed"},
        {"name": "Adam Tooze", "identifier": "chartbook", "endpoint": "https://adamtooze.substack.com/feed"},
        {"name": "Arjun Murti", "identifier": "superspiked", "endpoint": "https://superspiked.substack.com/feed"},
        {"name": "Jordan Schneider", "identifier": "chinatalk", "endpoint": "https://www.chinatalk.media/feed"},
        {"name": "Pippa Malmgren", "identifier": "drpippam", "endpoint": "https://drpippam.substack.com/feed"},
        {"name": "Josh Young", "identifier": "bisoninsights", "endpoint": "https://bisoninsights.substack.com/feed"},
        {"name": "Marin Katusa", "identifier": "katusaresearch", "endpoint": "https://katusaresearch.substack.com/feed"},
        {"name": "Michael Hochberg", "identifier": "longwalls", "endpoint": "https://longwalls.substack.com/feed"},
        {"name": "HFI Research", "identifier": "hfiresearch", "endpoint": "https://hfiresearch.substack.com/feed"},
        {"name": "Lykeion", "identifier": "thelykeion", "endpoint": "https://thelykeion.substack.com/feed"}
    ],
    "trade_labor_production": [
        {"name": "Matthew C. Klein", "identifier": "theovershoot", "endpoint": "https://www.theovershoot.co/feed"},
        {"name": "Joseph Politano", "identifier": "apricitas", "endpoint": "https://www.apricitas.io/feed"},
        {"name": "Noah Smith", "identifier": "noahpinion", "endpoint": "https://www.noahpinion.blog/feed"},
        {"name": "Claudia Sahm", "identifier": "stayathomemacro", "endpoint": "https://stayathomemacro.substack.com/feed"},
        {"name": "Matthew Yglesias", "identifier": "slowboring", "endpoint": "https://www.slowboring.com/feed"},
        {"name": "Brad DeLong", "identifier": "braddelong", "endpoint": "https://braddelong.substack.com/feed"},
        {"name": "Kyla Scanlon", "identifier": "kylascanlon", "endpoint": "https://kyla.substack.com/feed"},
        {"name": "James Pethokoukis", "identifier": "fasterplease", "endpoint": "https://www.fasterplease.com/feed"},
        {"name": "Stripe Economics", "identifier": "stripeeconomics", "endpoint": "https://stripeeconomics.substack.com/feed"},
        {"name": "Briefing Book", "identifier": "briefingbook", "endpoint": "https://www.briefingbook.info/feed"}
    ],
    "china_asiapacific_macro": [
        {"name": "Bill Bishop", "identifier": "sinocism", "endpoint": "https://sinocism.com/feed"},
        {"name": "Zichen Wang", "identifier": "pekingnology", "endpoint": "https://www.pekingnology.com/feed"},
        {"name": "Glenn Luk", "identifier": "glennluk", "endpoint": "https://glennluk.substack.com/feed"},
        {"name": "Matt Turpin", "identifier": "chinaarticles", "endpoint": "https://chinaarticles.substack.com/feed"},
        {"name": "Plenum China", "identifier": "plenum", "endpoint": "https://plenum.substack.com/feed"},
        {"name": "Trivium China", "identifier": "triviumchina", "endpoint": "https://triviumchina.substack.com/feed"},
        {"name": "MacroPolo", "identifier": "macropolochina", "endpoint": "https://macropolochina.substack.com/feed"},
        {"name": "Clyde Prestowitz", "identifier": "clydeprestowitz", "endpoint": "https://clydeprestowitz.substack.com/feed"},
        {"name": "Real Charts Asia", "identifier": "realcharts", "endpoint": "https://realcharts.substack.com/feed"}
    ],
    "technology_macro_cycles": [
        {"name": "SemiAnalysis (Dylan Patel)", "identifier": "semianalysis", "endpoint": "https://www.semianalysis.com/feed"},
        {"name": "Fabricated Knowledge", "identifier": "fabricatedknowledge", "endpoint": "https://www.fabricatedknowledge.com/feed"},
        {"name": "The Pragmatic Engineer", "identifier": "thepragmaticengineer", "endpoint": "https://thepragmaticengineer.com/feed"},
        {"name": "TMT Breakout", "identifier": "tmtbreakout", "endpoint": "https://tmtbreakout.substack.com/feed"},
        {"name": "Understanding AI (Tim Lee)", "identifier": "understandingai", "endpoint": "https://www.understandingai.org/feed"},
        {"name": "Data Gravity (Chris Zeoli)", "identifier": "datagravity", "endpoint": "https://datagravity.substack.com/feed"},
        {"name": "More Than Moore (Ian Cutress)", "identifier": "morethanmoore", "endpoint": "https://www.morethanmoore.com/feed"},
        {"name": "The Chip Letter", "identifier": "thechipletter", "endpoint": "https://thechipletter.substack.com/feed"},
        {"name": "Exponential View", "identifier": "exponentialview", "endpoint": "https://www.exponentialview.co/feed"},
        {"name": "FundaAI", "identifier": "fundaai", "endpoint": "https://fundaai.substack.com/feed"}
    ],
    "tactical_execution_structure": [
        {"name": "Shrubstack", "identifier": "shrubstack", "endpoint": "https://shrubstack.substack.com/feed"},
        {"name": "Edwin Dorsey", "identifier": "thebearcave", "endpoint": "https://thebearcave.substack.com/feed"},
        {"name": "Eliant Capital", "identifier": "eliantcapital", "endpoint": "https://eliantcapital.substack.com/feed"},
        {"name": "Idea Brunch", "identifier": "ideabrunch", "endpoint": "https://ideabrunch.substack.com/feed"},
        {"name": "10x Research", "identifier": "10xresearch", "endpoint": "https://10xresearch.substack.com/feed"}
    ]
}