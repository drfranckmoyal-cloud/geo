# -*- coding: utf-8 -*-
"""Version anglaise des vidéos de la chaîne YouTube @drfranckmoyal (06/12/2026).

Fabrique, pour chaque vidéo : un fichier de sous-titres anglais minuté (.srt) calé sur les
sous-titres français publiés (ou sur le texte affiché à l'écran pour l'animation), et le
récapitulatif TEXTES-ANGLAIS.md (titres et descriptions anglais à déposer dans YouTube Studio,
onglet « Sous-titres » → « Ajouter une langue » → Anglais).

    python3 fabriquer.py
"""
from pathlib import Path

ICI = Path(__file__).parent

PIED = """Dr Franck Moyal — dentist (chirurgien-dentiste)
2 rue Hippolyte Lebas, 75009 Paris, France · +33 1 83 75 52 16
Cosmetic and adhesive dentistry · tooth wear and dental erosion · eating disorders
Website (in French): https://drfranckmoyal.fr

This video is for information only; it does not replace a consultation."""

S = "https://drfranckmoyal.fr"


def t(s):
    """« 1:07.5 » ou « 67.5 » → millisecondes."""
    if isinstance(s, (int, float)):
        return int(s)
    m, _, sec = s.rpartition(":")
    return int(round((int(m or 0) * 60 + float(sec)) * 1000))


VIDEOS = [
    # ------------------------------------------------------------------ Shorts du site
    dict(
        id="TImX-UABq0A", slug="composite-bonding",
        titre="Composite bonding: do your teeth need to be filed down? How long does it last?",
        description=f"""Composite bonding is a resin applied directly to the teeth to change their shape and color, usually without filing them down. Dr Franck Moyal, a dentist in Paris (9th arrondissement), explains it in one minute.

In this video:
• What is composite bonding? A resin applied to the teeth to change their shape and color, for a more harmonious smile.
• Do the teeth need to be filed down? No, in most cases: that is its big advantage over veneers.
• How long does it last? Several years: less than veneers, but with far less intervention on the tooth, and it can be repaired.
• What happens during the session? A very technical procedure, from one hour to sometimes three hours for several teeth, painless and with very few after-effects.
• What results can you expect? A very natural result: peg-shaped teeth can be corrected, or the appearance of a whole smile.

Learn more (in French):
▶ The video and its full transcript: {S}/videos/composite-bonding/
▶ All about composite bonding: {S}/composite-bonding-paris/
▶ Veneers or composite: how to choose: {S}/facettes-ou-composite/
▶ Book an appointment: {S}/contact/

{PIED}

#compositebonding #cosmeticdentistry #smile""",
        cues=[
            (0, 1920, "Here is everything you need to know about composite bonding."),
            (1920, 5440, "Composite bonding means applying a resin to the teeth, which allows us"),
            (5440, 9800, "to change their shape and/or color for a more harmonious smile."),
            (9800, 13280, "Do the teeth need to be filed down for composite? No: in most cases,"),
            (13280, 16520, "the teeth are left untouched, which is a big advantage over veneers."),
            (16520, 21040, "How long does it last? Between 6 and 10 years. It lasts less than veneers,"),
            (21040, 22600, "but it is much more conservative."),
            (22600, 26040, "What happens during a session? It is a very technical procedure:"),
            (26040, 29240, "sessions last from one hour up to three hours for several teeth."),
            (29240, 33560, "It is painless, with very few after-effects."),
            (33560, 37160, "What results can you expect? We can achieve very,"),
            (37160, 40360, "very natural results with today's composites."),
            (40360, 44960, "We can change certain shapes, for example peg-shaped teeth,"),
            (44960, 49040, "or sometimes transform a whole smile, as you can see in the video."),
        ],
    ),
    dict(
        id="VfHcs9WMk6g", slug="anorexie-dents",
        titre="Anorexia and teeth: dental erosion, even without vomiting",
        description=f"""Anorexia can damage the teeth, with or without vomiting: the main risk is dental erosion, a loss of enamel caused by acid, which long goes unnoticed. Dr Franck Moyal, a dentist in Paris and attached practitioner at the CMME (eating disorders unit) of Sainte-Anne Hospital, explains why it should be detected early.

In this video:
• Does anorexia damage the teeth? Yes, with or without vomiting: the main risk is dental erosion.
• What is dental erosion? The breakdown of enamel, without decay, caused by acid in the mouth.
• Is it easy to see? No: it progresses slowly and is hard to spot in its early stages. It takes a trained eye to detect it.
• What should you do? Detect it early and put preventive measures in place so that it does not progress: talk to your dentist.

Learn more (in French):
▶ The video and its full transcript: {S}/videos/anorexie-dents/
▶ Eating disorders and teeth: {S}/tca-dents/
▶ Anorexia without vomiting: why teeth erode: {S}/anorexie-erosion-dentaire-sans-vomissements/
▶ Book an appointment: {S}/contact/

{PIED}

#anorexia #eatingdisorders #dentalerosion""",
        cues=[
            (0, 4280, "How anorexia affects your teeth. In anorexia, with or without vomiting,"),
            (4280, 6800, "there is a risk to your teeth: dental erosion."),
            (6800, 10960, "Dental erosion is the breakdown of your tooth enamel, without decay,"),
            (10960, 15280, "caused by acid in the mouth. This loss of enamel is very gradual,"),
            (15280, 17920, "and sometimes hard to see in its early stages."),
            (17920, 22600, "It needs to be detected, and preventive measures put in place"),
            (22600, 28120, "to stop the erosion from progressing. To detect it or treat it early,"),
            (28120, 31440, "I strongly encourage you to see your dentist and talk to them about it."),
        ],
    ),
    dict(
        id="PR0tkROnciU", slug="erosion-dentaire",
        titre="What is dental erosion? Signs, consequences and prevention",
        description=f"""Dental erosion is the gradual dissolution of enamel by acid, without decay: teeth become shorter, molars become hollowed out, sensitivity appears. Dr Franck Moyal, a dentist in Paris, explains how to recognize it and protect yourself.

In this video:
• What is dental erosion? The gradual breakdown of enamel through a non-carious process: the enamel dissolves under the effect of acid.
• What does it cause? Teeth that become shorter, difficulty eating when the teeth no longer meet properly, sometimes sensitivity.
• How do you recognize it? Shortened incisors, molars hollowed out by acid.
• How can you protect yourself? Have it detected as early as possible by a dentist, who recognizes early lesions and advises on brushing, toothpaste and the measures to take, with or without vomiting.

Learn more (in French):
▶ The video and its full transcript: {S}/videos/erosion-dentaire/
▶ All about tooth wear: {S}/usures-dentaires/
▶ Dental erosion: causes, detection, prevention: {S}/erosion-dentaire/
▶ Book an appointment: {S}/contact/

{PIED}

#dentalerosion #toothwear #teeth""",
        cues=[
            (0, 3880, "What is dental erosion? It is the gradual breakdown of tooth enamel"),
            (3880, 8720, "through a process unrelated to decay: the enamel slowly dissolves because of acid."),
            (8720, 13240, "Erosion can spoil the look of your teeth, which may become shorter,"),
            (13240, 18520, "make eating difficult because the teeth no longer meet properly, or sometimes cause sensitivity."),
            (18520, 22080, "What does it look like? In the photo in the video, you can see"),
            (22080, 27160, "central incisors that have become shorter through erosive wear, and back teeth,"),
            (27160, 30080, "molars, hollowed out by acid erosion."),
            (30080, 34600, "How can you protect yourself? The key is to detect it as early as possible."),
            (34600, 38440, "So see a dentist, who can recognize the early lesions"),
            (38440, 43160, "and treat them if needed. Your dentist can also advise you"),
            (43160, 48200, "on brushing, on which toothpaste to use, and on what to do"),
            (48200, 52200, "if you vomit, or even if you don't, to protect your teeth as well as possible."),
        ],
    ),
    dict(
        id="dnsQiOYJ0Rw", slug="grossesse-erosion-dentaire",
        titre="Pregnancy and dental erosion: reflux, nausea and how to protect your teeth",
        description=f"""During pregnancy, reflux, nausea and vomiting expose the teeth to stomach acid, and therefore to dental erosion. Dr Franck Moyal, a dentist in Paris, explains the risks, hyperemesis gravidarum and what protects the enamel.

In this video:
• What is dental erosion? The breakdown of enamel by acid attack: during pregnancy, these acids are more often present in the mouth.
• What are the main risk factors? Reflux and nausea, which expose the teeth to stomach acid.
• What is hyperemesis gravidarum? Very frequent nausea and vomiting, which can last for much of the pregnancy and clearly increase the risk of erosion.
• What should you do if you have reflux or frequent nausea? See your dentist, ideally during pregnancy: they will give you the right advice to protect yourself.
• How can you protect your teeth? Small treatments applied to the teeth to limit erosion, and hygiene advice: brushing and choice of toothpaste.

Learn more (in French):
▶ The video and its full transcript: {S}/videos/grossesse-erosion-dentaire/
▶ Dental erosion: causes, detection, prevention: {S}/erosion-dentaire/
▶ Book an appointment: {S}/contact/

{PIED}

#pregnancy #dentalerosion #pregnant""",
        cues=[
            (0, 3400, "If you are pregnant, you are at risk of dental erosion."),
            (3400, 7560, "Dental erosion is the breakdown of enamel by acid attack, by the acids present in the mouth."),
            (7560, 11800, "During pregnancy, two main risk factors can expose you"),
            (11800, 17360, "to erosion: reflux and nausea. Some women even develop what is called"),
            (17360, 22880, "hyperemesis gravidarum: nausea that lasts throughout the nine months of pregnancy,"),
            (22880, 26680, "very frequent, and that significantly increases the risk of dental erosion."),
            (26680, 31240, "If you suffer from reflux or frequent nausea during your pregnancy,"),
            (31240, 34800, "you should ideally see your dentist, who can"),
            (34800, 39120, "advise you on how to protect yourself, such as small topical treatments to limit"),
            (39120, 43680, "dental erosion, and advice on hygiene, brushing and the use of certain toothpastes."),
        ],
    ),
    dict(
        id="3WR644vdf8g", slug="premiere-consultation-esthetique",
        titre="Your first cosmetic dental consultation: what happens?",
        description=f"""Listening to what you want, examination, photographs, 3D digital impression and planning: Dr Franck Moyal, a dentist in Paris (9th arrondissement), takes you through a first cosmetic dental consultation.

In this video:
• How does the consultation begin? By listening: what bothers you and what you would like to change, in order to suggest the most appropriate solutions.
• What does the examination include? A methodical examination of the mouth, then a complete set of photographs to document and study the case.
• Why a digital impression? A scanner camera records the teeth in three dimensions; the case is then planned in planning software.
• How is the treatment chosen? Planning is done together with you, to propose the treatment.

Learn more (in French):
▶ The video and its full transcript: {S}/videos/premiere-consultation-esthetique/
▶ The personalized cosmetic assessment: {S}/bilan-esthetique-personnalise/
▶ Cosmetic dentistry in Paris: {S}/dentisterie-esthetique-paris/
▶ Book an appointment: {S}/contact/

{PIED}

#cosmeticdentistry #smiledesign #smile""",
        cues=[
            (0, 1560, "Come with me and I'll show you"),
            (1560, 4200, "how a cosmetic consultation at the dentist's works."),
            (4200, 8160, "We start by welcoming the patient, asking several questions and listening"),
            (8160, 11960, "to what they would like to change. They can tell us what bothers them,"),
            (11960, 15840, "and we listen carefully so that we can then offer them the best solutions."),
            (15840, 19880, "Next, I carry out a methodical examination of the patient's mouth. After this,"),
            (19880, 25920, "I take a complete set of photographs, to document the case and study it afterwards."),
            (25920, 30040, "After the photographs, we take digital impressions of the patient's teeth"),
            (30040, 34560, "with a scanner camera, so that we can plan the case in our planning software."),
            (34560, 38400, "Once all this information has been gathered, we sit down with the patient"),
            (38400, 42280, "and plan together, to propose the best treatment."),
        ],
    ),
    dict(
        id="0g4ieKl6l0A", slug="sourire-gingival",
        titre="Gummy smile: how can it be corrected? Gingivectomy, before and after",
        description=f"""A gummy smile shows too much gum and not enough teeth. When the gum covers part of the teeth, a gingivectomy, a minor procedure under local anesthesia, restores their length without touching them. Dr Franck Moyal, a dentist in Paris, explains it, with the before and the after two weeks later.

In this video:
• What is a gummy smile? A smile that shows too much gum and not enough teeth: too much pink, not enough white.
• Why do the teeth look short? Because the gum covers part of them: the gum is what needs correcting.
• How is it treated? With a gingivectomy: a minor procedure that removes the excess gum and uncovers the teeth.
• Is the procedure painful? It is done under local anesthesia and causes relatively little pain; brushing and hygiene need extra care the following week.
• What results can you expect? Often impressive results, without touching the teeth or placing veneers: the video shows the before and after, two weeks after surgery.

Learn more (in French):
▶ The video and its full transcript: {S}/videos/sourire-gingival/
▶ Cosmetic dentistry in Paris: {S}/dentisterie-esthetique-paris/
▶ Book an appointment: {S}/contact/

{PIED}

#gummysmile #gingivectomy #smile""",
        cues=[
            (0, 2640, "Let me explain how a gummy smile is treated."),
            (2640, 6880, "What is a gummy smile? It is a smile that shows too much gum"),
            (6880, 12520, "and not enough teeth. In short, there is too much pink and not enough white,"),
            (12520, 15840, "and that is something we want to correct to improve the appearance."),
            (15840, 19880, "In the patient shown in the video, you can see a lot of gum,"),
            (19880, 22520, "and in the end this makes the teeth look"),
            (22520, 27800, "rather short. The idea of a gingivectomy is therefore to show more tooth:"),
            (27800, 32280, "we remove some gum tissue with a minor surgical procedure."),
            (32280, 36520, "To treat this type of case, we can perform a surgical procedure called"),
            (36520, 41480, "a gingivectomy. It increases the visible part of the teeth and reduces"),
            (41480, 47400, "the visible gum. It is done under local anesthesia, and it causes"),
            (47400, 51600, "relatively little pain afterwards. You just need to be a little careful"),
            (51600, 54920, "with brushing and some hygiene measures during the following week."),
            (54920, 58160, "What results can you expect? The results can be very impressive,"),
            (58160, 61880, "with a technique that is in fact minimally invasive, because the teeth are not touched,"),
            (61880, 65920, "with no veneers or anything else. The video shows the before and after, two weeks"),
            (65920, 70920, "after surgery: healing is complete, much less gum shows,"),
            (70920, 73600, "and the teeth are far more visible and much longer."),
        ],
    ),
    # ------------------------------------------------------------------ Animation (sans voix)
    dict(
        id="RstMrs8MsMo", slug="animation-erosion-dentaire",
        titre="Dental erosion animated: how acid dissolves tooth enamel",
        description="""How does acid wear teeth down? This animation shows, step by step, what happens at the surface of the enamel: the pH drop, demineralization, saliva that repairs, fluoride that protects, and why too-frequent acid attacks end up wearing the teeth down. By Dr Franck Moyal, a dentist in Paris. The on-screen text is in French: turn on English subtitles to read it in English.

In this video:
• Enamel, the hardest tissue in the body: 96% minerals, hydroxyapatite crystals.
• Where does the acid come from? Acidic foods and drinks, but also the stomach: vomiting, reflux.
• Below pH 5.5, enamel starts to dissolve: it softens and loses its calcium and phosphate.
• Saliva neutralizes the acid and hardens the surface again, but lost enamel does not grow back.
• Fluoride forms fluorapatite, which is more resistant to acid.
• When attacks are too frequent, the balance tips: that is tooth wear.

All about dental erosion (in French): https://drfranckmoyal.fr/erosion-dentaire/
Eating disorders and oral health (in French): https://tca-dents.fr/

#dentalerosion #enamel #teeth""",
        # Calé sur le texte affiché à l'écran, relevé image par image toutes les 0,5 s.
        cues=[
            (t("0.5"), t("5.0"), "DENTAL EROSION"),
            (t("5.5"), t("7.5"), "TOOTH ENAMEL\nEnamel · Dentin · Pulp"),
            (t("7.5"), t("11.0"), "TOOTH ENAMEL\nThe hardest tissue in the body"),
            (t("11.0"), t("14.0"), "TOOTH ENAMEL\n96% minerals"),
            (t("14.0"), t("18.0"), "TOOTH ENAMEL\nHydroxyapatite crystals"),
            (t("18.5"), t("21.5"), "ACIDITY"),
            (t("21.5"), t("25.0"), "ACIDITY\nAcidic foods and drinks"),
            (t("25.0"), t("28.5"), "ACIDITY\nVomiting, reflux"),
            (t("29.0"), t("32.5"), "pH DROP"),
            (t("32.5"), t("37.0"), "pH DROP\nCritical threshold: pH 5.5"),
            (t("38.0"), t("41.0"), "DEMINERALIZATION"),
            (t("41.0"), t("44.5"), "DEMINERALIZATION\nThe bonds break"),
            (t("44.5"), t("48.0"), "DEMINERALIZATION\nThe surface softens"),
            (t("48.0"), t("50.5"), "DEMINERALIZATION\nCalcium ions Ca²⁺"),
            (t("50.5"), t("53.0"), "DEMINERALIZATION\nPhosphate ions PO₄³⁻"),
            (t("53.0"), t("56.0"), "DEMINERALIZATION\nThe enamel gets thinner"),
            (t("56.5"), t("58.0"), "SALIVA"),
            (t("58.0"), t("1:02.0"), "SALIVA\nIts bicarbonates neutralize the acid"),
            (t("1:02.0"), t("1:06.5"), "SALIVA\nCalcium and phosphate return"),
            (t("1:07.0"), t("1:11.5"), "REMINERALIZATION\nLost enamel does not grow back"),
            (t("1:11.5"), t("1:15.0"), "REMINERALIZATION\nFluoride + enamel = fluorapatite"),
            (t("1:15.0"), t("1:19.5"), "REMINERALIZATION\nResists down to pH 4.5"),
            (t("1:20.0"), t("1:21.5"), "BALANCE"),
            (t("1:21.5"), t("1:27.0"), "BALANCE\nAttack ⇄ repair"),
            (t("1:27.0"), t("1:32.5"), "BALANCE\nToo-frequent attacks = tooth wear"),
            (t("1:32.5"), t("1:35.5"), "DENTAL EROSION\nToo-frequent attacks = tooth wear"),
            (t("1:36.5"), t("1:42.0"), "Save · Share\nDr Franck Moyal, dentist — more on Instagram (drfranckmoyal) and TikTok (Dr Franck)"),
        ],
    ),
    # ------------------------------------------------------------------ Interviews
    dict(
        id="WUrRNsbK4HA", slug="adf-2026-fibre-de-verre-everstick",
        titre="everStick glass fiber: fiber-reinforced splints and post-free core build-ups (ADF 2026)",
        description="""At the ADF 2026 congress (French Dental Association, Paris), on the GC stand, Dr Franck Moyal, a dentist in Paris (9th arrondissement), presents the clinical uses of everStick glass fiber:
• fiber-reinforced splinting, orthodontic or periodontal;
• post-free core build-ups of root-filled teeth.

The video and its transcript on the website (in French): https://drfranckmoyal.fr/videos/adf-2026-fibre-de-verre-everstick/
Media and interviews (in French): https://drfranckmoyal.fr/medias-interviews/

#fiberreinforcedcomposite #everStick #glassfiber #ADF2026 #adhesivedentistry""",
        cues=[
            (200, 1550, "My name is Franck Moyal,"),
            (1600, 3150, "I'm a dentist in Paris."),
            (3200, 6550, "I have a private practice in the 9th arrondissement"),
            (6600, 9950, "dedicated to smile aesthetics and the treatment of severe tooth wear."),
            (10000, 12750, "Today we're going to talk about glass fiber"),
            (12800, 14550, "and its clinical applications:"),
            (14600, 16350, "fiber-reinforced splints,"),
            (16400, 19750, "which can be orthodontic or periodontal,"),
            (19800, 24350, "and the use of fiber in other clinical situations, such as"),
            (24400, 26750, "post-free core build-ups."),
            (26800, 28350, "Because they're the best products:"),
            (28400, 30550, "we have this fiber,"),
            (30600, 32750, "which is a really versatile product"),
            (32800, 35150, "that I use very, very often in my clinical practice,"),
            (35200, 37550, "and composites, which are"),
            (37600, 39750, "great assets, especially for this type of restoration."),
        ],
    ),
    dict(
        id="ijekCHCldjY", slug="upcare-sante-mentale-tca",
        titre="Dentists' mental health and eating disorders: Dr Franck Moyal's interview with Upcare",
        description="""Interviewed by Upcare, Dr Franck Moyal, a dentist in Paris, hospital practitioner at Pitié-Salpêtrière Hospital and attached to the CMME (eating disorders unit) of Sainte-Anne Hospital, answers two questions:
• Do dentists have good mental health?
• Why specialize in tooth wear and eating disorders?

The video and its transcript on the website (in French): https://drfranckmoyal.fr/videos/upcare-sante-mentale-tca/
Eating disorders and teeth (in French): https://drfranckmoyal.fr/tca-dents/

#mentalhealth #dentist #eatingdisorders #bulimia #toothwear""",
        cues=[
            (0, 3200, "My name is Franck Moyal, I've been a dentist in Paris since 2008."),
            (3250, 5200, "I work both in private practice and in hospitals:"),
            (5250, 8950, "I'm a hospital practitioner at the Salpêtrière and attached to Sainte-Anne Hospital,"),
            (9000, 11950, "at the CMME, treating eating disorders."),
            (12000, 15450, "And in my private practice, I treat patients"),
            (15500, 17450, "with a special focus on tooth wear."),
            (17500, 22200, "Do dentists have good mental health?"),
            (22250, 24950, "Well, dentists do not have good mental health."),
            (25000, 27700, "I don't know whether they're aware of it or not, but"),
            (27750, 33200, "dentistry is known to be a profession at real risk for mental health:"),
            (33250, 38200, "we're regularly on the podium for suicide rates in France,"),
            (38250, 41200, "across all professions. In our practice,"),
            (41250, 46200, "we face a particular problem: we work on patients who arrive anxious,"),
            (46250, 49200, "and that's well known: going to the dentist makes people anxious."),
            (49250, 51700, "We work in their mouths, in a tiny space,"),
            (51750, 53450, "with procedures that aren't always pleasant."),
            (53500, 56700, "So in the end, all the patient's anxiety rubs off a little,"),
            (56750, 59700, "and the dentist becomes a bit of a sponge for it."),
            (59750, 62200, "As the day goes on, it builds up, and over the years too."),
            (62250, 67950, "So if you struggle to process it, it can cause quite a few problems."),
            (68000, 71200, "Why specialize in tooth wear and eating disorders?"),
            (71250, 75950, "As an anecdote, I think of the very first patient I treated,"),
            (76000, 77700, "several years ago now,"),
            (77750, 82700, "who for many years had an eating disorder:"),
            (82750, 85200, "bulimia, with a lot of vomiting."),
            (85250, 89200, "This patient had very, very severe dental damage."),
            (89250, 93950, "When I first saw her, she had been treated and was doing much better,"),
            (94000, 97950, "but these visible dental scars remained,"),
            (98000, 102700, "and they kept her from truly putting her illness behind her."),
            (102750, 107200, "At that time, I wasn't yet specialized in tooth wear."),
            (107250, 112200, "And it really made me aware of eating disorders."),
            (112250, 114450, "It touched me deeply, and we worked together."),
            (114500, 117450, "For her, it meant erasing those scars,"),
            (117500, 118950, "and today she is doing much, much better."),
            (119000, 123700, "And for me, it was a real turning point in my practice."),
            (123750, 127200, "It's a huge problem, and it's very poorly managed today."),
            (127250, 131450, "A few years later, it's the main part of my work,"),
            (131500, 133950, "and I'm very happy about that. I hope to"),
            (134000, 136450, "expand it, train others,"),
            (136500, 143850, "and really raise my colleagues' awareness of these problems."),
        ],
    ),
    # ------------------------------------------------------------------ Vidéos plus anciennes
    dict(
        id="RYt9Nq_wCc8", slug="tca-attention-a-tes-dents",
        titre="Eating disorders: watch out for your teeth!",
        description="""Eating disorders: watch out for your teeth!

When you suffer from an eating disorder, one effect that is still little known (by patients AND dentists!) is dental erosion.

In eating disorders, acidity in the mouth can cause early tooth wear that may progress quickly (to the point of causing a lot of damage).

This acidity wears the teeth down, despite brushing that is often very thorough, and causes wear, sensitivity and pain; over time it almost always ends up affecting appearance (shortened front teeth that look "broken").

It is important to see your dentist regularly (or, even better, a dentist who knows about eating disorders) and to put measures in place to prevent erosion.

Ask your questions in the comments or by message.

Coming soon: how best to protect yourself from dental erosion

#dentist #mentalhealth #edrecovery #awareness""",
        # Pas de sous-titres français publiés : minutage d'après les sous-titres automatiques.
        cues=[
            (5200, 8000, "When you have an eating disorder, you are at risk of tooth wear,"),
            (8000, 10650, "wear caused by what we call dental erosion."),
            (10679, 14000, "Dental erosion is an acid attack on the enamel covering the teeth,"),
            (14040, 17400, "which gradually dissolves it."),
            (17439, 21250, "It is caused by excess acidity in the mouth, which is very, very common in eating disorders."),
            (21279, 24100, "These disorders are difficult to treat"),
            (24119, 28200, "and need to be taken care of as early as possible."),
            (29679, 33000, "Even without vomiting, there is excess acidity"),
            (33040, 40400, "in all types of eating disorders, with or without vomiting."),
            (40680, 44300, "So you can have very early erosion:"),
            (44360, 47900, "thinning of the enamel, as you can see in this photo,"),
            (47960, 52900, "or more severe damage, where the enamel is completely destroyed in places,"),
            (52960, 56100, "so it is no longer there, and you may notice"),
            (56120, 61000, "some yellowish areas on your teeth, often on the back teeth, the molars,"),
            (61039, 63100, "as you can see in this photo."),
            (63160, 67850, "At a certain point, the upper front teeth may start to look affected,"),
            (67880, 72900, "with shorter incisors, caused by excess intrinsic acidity,"),
            (72900, 76200, "meaning acid that comes from inside your body."),
            (76240, 78900, "So what should you do? See your dentist:"),
            (78960, 83800, "your own dentist, or a dentist who has some knowledge"),
            (83840, 88400, "of eating disorders."),
            (88439, 92700, "If you would like more content on teeth and eating disorders,"),
            (92720, 95400, "on prevention and how to protect yourself,"),
            (95439, 99400, "or if you have questions, feel free to ask them in the comments"),
            (99439, 103500, "or send them to me in a message. I'll be happy to answer."),
            (103520, 108100, "And if there is content you would like to see"),
            (108159, 112500, "to learn more about this, feel free to send me your suggestions."),
        ],
    ),
    dict(
        id="EBJUnspb26E", slug="bilan-photographique",
        titre="Dental photography assessment in a cosmetic dentistry consultation",
        description=f"""Before proposing any cosmetic treatment, a precise analysis of the smile is essential.

In this video, I show you how a dental photography assessment is carried out, a key step in my cosmetic dentistry consultation.

Photographs of the face, the smile and the teeth make it possible to analyze tooth proportions, shapes and shades, the relationship between the teeth and the lips, and how the smile fits the face.

This assessment is the working basis for a cosmetic diagnosis, for discussing the different treatment options and for planning treatment: ceramic veneers, composite bonding, tooth whitening or restoration of worn teeth.

It also makes communication easier with the patient and with the dental technician.

In cosmetic dentistry, a beautiful result always starts with a rigorous analysis.

Learn more (in French):
▶ {S}
▶ Cosmetic dentistry in Paris: {S}/dentisterie-esthetique-paris/
▶ Book an appointment: {S}/contact/

{PIED}

#CosmeticDentistry #DentalPhotography #SmileDesign #DentalVeneers #CompositeBonding #DentistParis""",
        cues=[],  # vidéo sans parole
    ),
    dict(
        id="tigW3IFJVKU", slug="composite-stratification",
        titre="Composite layering on tooth 11 (upper central incisor) – full video",
        description="""Full video of a composite layering (stratification) on tooth 11, the upper right central incisor.

Removal of the old restoration
Composite used: Filtek Supreme (3M – Solventum)""",
        cues=[],  # musique seule
    ),
]


def horodatage(ms):
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def srt(cues):
    lignes = []
    for i, (debut, fin, texte) in enumerate(cues, 1):
        assert fin > debut, (debut, fin, texte)
        if i < len(cues):
            assert fin <= cues[i][0] + 1, ("chevauchement", texte)
        lignes += [str(i), f"{horodatage(debut)} --> {horodatage(fin)}", texte, ""]
    return "\n".join(lignes)


def main():
    md = ["# Vidéos YouTube — version anglaise", "",
          "Déposée et vérifiée dans YouTube Studio le 06/12/2026 à la demande de Franck (« fais toutes les vidéos ») : titre, description et, quand la",
          "vidéo parle ou affiche du texte, sous-titres anglais. Dans YouTube Studio : vidéo → Sous-titres → Anglais.",
          "Les liens mènent au site, qui est en français : chaque lien le signale (« in French »).", ""]
    for v in VIDEOS:
        assert len(v["titre"]) <= 100, v["titre"]
        assert len(v["description"]) <= 5000
        assert "<" not in v["description"] and ">" not in v["description"]
        md += [f"## {v['titre']}", "", f"https://www.youtube.com/watch?v={v['id']} · `{v['slug']}`", "",
               "```", v["description"], "```", ""]
        if v["cues"]:
            nom = f"{v['slug']}.en.srt"
            (ICI / nom).write_text(srt(v["cues"]), encoding="utf-8")
            md += [f"Sous-titres : `{nom}` ({len(v['cues'])} lignes).", ""]
        else:
            md += ["Pas de sous-titres anglais : la vidéo n’a pas de parole.", ""]
    (ICI / "TEXTES-ANGLAIS.md").write_text("\n".join(md), encoding="utf-8")
    print(len(VIDEOS), "vidéos,", sum(1 for v in VIDEOS if v["cues"]), "fichiers de sous-titres")


if __name__ == "__main__":
    main()
