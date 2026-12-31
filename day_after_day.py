"""Usage : python day_after_day.py 2027-01-01 [police.ttf]   (pip install pillow)"""
import sys, datetime as dt
from PIL import Image, ImageDraw, ImageFont

date = dt.date.fromisoformat(sys.argv[1] if len(sys.argv) > 1 else "2027-01-01")
FONT = sys.argv[2] if len(sys.argv) > 2 else str(__import__("pathlib").Path(__file__).with_name("texgyreheros-bold.otf"))
start = dt.date(date.year, 1, 1)
days = (dt.date(date.year + 1, 1, 1) - start).days
t = (date - start).days / days          # 0 le 1er janvier

font = ImageFont.truetype(FONT, 340)
W = 1080
slot = max(font.getlength(d) for d in "0123456789")
top, bottom = font.getbbox("0")[1], font.getbbox("0")[3]
h = bottom - top
step = int(h * 1.15)                    # course d'un chiffre

for name, H in (("post", 1350), ("story", 1920)):
    img = Image.new("RGB", (W, H), "#000000")
    x = (W - 4 * slot) / 2
    for a, b in zip(str(date.year), str(date.year + 1)):
        cell = Image.new("RGB", (int(slot), h), "#000000")
        d = ImageDraw.Draw(cell)
        off = round(t * step) if a != b else 0
        for ch, y in ((a, off), (b, off - step)):   # l'ancien descend, le nouveau arrive d'en haut
            d.text(((slot - font.getlength(ch)) / 2, y - top), ch, font=font, fill="#F5F5F7")
        img.paste(cell, (round(x), (H - h) // 2))
        x += slot
    img.save(f"{date}_{name}.jpg", quality=95)

# Description : journées de l'ONU 2027 (MM-JJ puis les #, sans le symbole)
JOURS = """
01-01 GlobalFamilyDay
01-04 WorldBrailleDay
01-24 DayOfEducation
01-26 CleanEnergyDay
01-27 HolocaustRemembranceDay
01-28 PeacefulCoexistenceDay
02-02 WorldWetlandsDay
02-04 HumanFraternityDay
02-06 EndFGM
02-10 WorldPulsesDay ArabianLeopardDay
02-11 WomenInScience
02-12 PreventViolentExtremism
02-13 WorldRadioDay
02-17 TourismResilienceDay
02-20 SocialJusticeDay
02-21 MotherLanguageDay
03-01 ZeroDiscriminationDay WorldSeagrassDay
03-03 WorldWildlifeDay
03-05 DisarmamentAwarenessDay
03-08 InternationalWomensDay
03-10 WomenJudgesDay
03-15 CombatIslamophobiaDay
03-20 DayOfHappiness FrenchLanguageDay
03-21 ForestDay WorldPoetryDay FightRacism WorldDownSyndromeDay WorldDayForGlaciers Nowruz
03-22 WorldWaterDay
03-23 WorldMetDay
03-24 WorldTBDay RightToTruthDay
03-25 RememberSlavery DetainedStaffSolidarity
03-30 ZeroWasteDay
04-02 AutismAwarenessDay
04-04 MineAwarenessDay
04-05 DayOfConscience
04-06 SportDay
04-07 WorldHealthDay RwandaGenocideReflection
04-12 HumanSpaceFlightDay
04-14 ChagasDiseaseDay
04-15 WellnessDay
04-20 ChineseLanguageDay
04-21 CreativityDay
04-22 MotherEarthDay GreeningThePlanet GirlsInICT
04-23 WorldBookDay EnglishLanguageDay SpanishLanguageDay
04-24 MultilateralismDay
04-25 WorldMalariaDay DelegatesDay
04-26 WorldIPDay ChernobylRemembranceDay
04-28 SafetyAtWorkDay
04-29 EarthquakeVictimsDay
04-30 JazzDay
05-02 WorldTunaDay
05-03 WorldPressFreedomDay
05-05 PortugueseLanguageDay
05-08 WorldMigratoryBirdDay WW2Remembrance
05-10 ArganiaDay
05-12 PlantHealthDay
05-15 DayOfFamilies
05-16 DayOfLight LivingTogetherInPeace
05-17 TelecommunicationDay
05-19 WorldFairPlayDay
05-20 WorldBeeDay Vesak
05-21 TeaDay CulturalDiversityDay
05-22 BiodiversityDay
05-23 EndFistula
05-24 MarkhorDay
05-25 WorldFootballDay
05-29 PeacekeepersDay
05-30 PotatoDay
05-31 WorldNoTobaccoDay
06-01 GlobalDayOfParents
06-03 WorldBicycleDay
06-04 ChildVictimsOfAggression
06-05 WorldEnvironmentDay EndIllegalFishing
06-06 RussianLanguageDay
06-07 FoodSafetyDay
06-08 WorldOceansDay
06-10 DialogueAmongCivilizations
06-11 DayOfPlay
06-12 EndChildLabour
06-13 AlbinismAwarenessDay
06-14 WorldBloodDonorDay
06-15 ElderAbuseAwarenessDay
06-16 FamilyRemittancesDay
06-17 DesertificationAndDroughtDay
06-18 SustainableGastronomyDay NoToHate
06-19 EndRapeInWar
06-20 WorldRefugeeDay
06-21 YogaDay SolsticeDay
06-23 PublicServiceDay WidowsDay
06-24 WomenInDiplomacy
06-25 DayOfTheSeafarer
06-26 WorldDrugDay SupportVictimsOfTorture
06-27 DeafblindnessDay MSMEDay
06-29 DayOfTheTropics
06-30 AsteroidDay ParliamentarismDay
07-03 CoopsDay
07-06 RuralDevelopmentDay
07-07 KiswahiliDay
07-11 WorldPopulationDay WorldHorseDay SrebrenicaRemembrance
07-12 HopeDay SandAndDustStorms
07-15 WorldYouthSkillsDay
07-18 MandelaDay
07-20 WorldChessDay MoonDay
07-25 DrowningPrevention AfricanDescentWomen JudicialWellbeing
07-28 WorldHepatitisDay
07-30 FriendshipDay EndHumanTrafficking
08-06 LandlockedCountries
08-09 IndigenousPeoplesDay
08-11 SteelpanDay
08-12 YouthDay
08-19 WorldHumanitarianDay
08-21 VictimsOfTerrorism
08-22 ReligiousViolenceVictims
08-23 RememberSlaveTrade
08-27 WorldLakeDay
08-29 EndNuclearTests
08-30 EnforcedDisappearances
08-31 AfricanDescent SafeAI
09-05 DayOfCharity IndigenousWomen
09-07 CleanAirDay PoliceCooperation DuchenneAwarenessDay
09-08 LiteracyDay
09-09 ProtectEducation
09-12 SouthSouthCooperation
09-15 DemocracyDay
09-16 OzoneDay ScienceForTheSouth InterventionalCardiology
09-17 PatientSafetyDay
09-18 EqualPayDay
09-20 WorldCleanupDay
09-21 PeaceDay
09-23 SignLanguagesDay
09-26 NuclearDisarmament
09-27 WorldTourismDay
09-28 AccessToInformationDay
09-29 FoodLossAndWaste
09-30 TranslationDay WorldMaritimeDay
10-01 CoffeeDay OlderPersonsDay
10-02 DayOfNonViolence
10-04 WorldHabitatDay
10-05 WorldTeachersDay
10-07 WorldCottonDay
10-09 WorldPostDay WorldMigratoryBirdDay
10-10 WorldMentalHealthDay
10-11 DayOfTheGirl
10-13 DisasterRiskReductionDay
10-15 RuralWomenDay
10-16 WorldFoodDay
10-17 EndPoverty
10-23 SnowLeopardDay
10-24 UNDay DevelopmentInformationDay
10-27 AudiovisualHeritageDay
10-29 CareAndSupportDay
10-31 WorldCitiesDay
11-02 EndImpunity
11-05 EnvironmentInWar
11-09 WorldScienceDay
11-10 WorldDiabetesDay
11-14 EndOrganizedCrime
11-16 ToleranceDay MediterraneanDiet
11-18 WorldPhilosophyDay EndChildAbuse
11-19 WorldToiletDay
11-20 WorldChildrensDay AfricaIndustrializationDay
11-21 RoadTrafficVictims WorldTelevisionDay
11-24 ConjoinedTwinsDay
11-25 EndViolenceAgainstWomen
11-26 SustainableTransportDay
11-27 EndChildMarriage
11-29 PalestinianSolidarityDay
11-30 ChemicalWarfareVictims
12-01 WorldAIDSDay
12-02 AbolitionOfSlavery
12-03 DayOfPersonsWithDisabilities
12-04 DayOfBanks UnilateralCoerciveMeasures
12-05 VolunteerDay WorldSoilDay
12-07 CivilAviationDay
12-09 AntiCorruptionDay GenocidePrevention
12-10 HumanRightsDay
12-11 MountainDay
12-12 NeutralityDay UHCDay
12-14 AgainstColonialism
12-15 TurkicLanguageDay
12-18 MigrantsDay ArabicLanguageDay
12-19 WomenSearchers
12-20 HumanSolidarityDay
12-21 WorldMeditationDay WorldBasketballDay
12-24 AntiCybercrimeDay
12-27 EpidemicPreparednessDay
"""
JOURNEES = {l.split()[0]: l.split()[1:] for l in JOURS.strip().splitlines()}
# Instagram limite à 5 # : 4 journées au maximum + #DayAfterDay
noms = JOURNEES.get(f"{date:%m-%d}", []) if date.year == 2027 else []
tags = " ".join("#" + n for n in noms[:4] + ["DayAfterDay"])
with open(f"{date}_description.txt", "w", encoding="utf-8") as fichier:
    fichier.write(f"{(date - start).days + 1:03d}/{days}\n{tags}\n")
