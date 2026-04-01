#!/usr/bin/env python3
"""Generate PDF biography of Professor Zaki El Haffaf."""

from fpdf import FPDF
import os

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
FONT_REGULAR = os.path.join(FONT_DIR, "DejaVuSans.ttf")
FONT_BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
# No italic variant available — use regular as fallback
F = "DejaVu"


class BiographiePDF(FPDF):
    def setup_fonts(self):
        self.add_font(F, "", FONT_REGULAR)
        self.add_font(F, "B", FONT_BOLD)
        self.add_font(F, "I", FONT_REGULAR)   # fallback
        self.add_font(F, "BI", FONT_BOLD)      # fallback

    def header(self):
        if self.page_no() > 1:
            self.set_font(F, "I", 7.5)
            self.set_text_color(100, 100, 100)
            self.cell(0, 8, "Biographie du Professeur Ahmed Zaki Anwar El Haffaf", align="C")
            self.ln(4)
            self.set_draw_color(0, 90, 140)
            self.set_line_width(0.3)
            self.line(10, self.get_y(), 200, self.get_y())
            self.ln(6)

    def footer(self):
        self.set_y(-15)
        self.set_font(F, "I", 7.5)
        self.set_text_color(100, 100, 100)
        self.cell(0, 10, f"Page {self.page_no()}/{{nb}}", align="C")

    def titre_section(self, titre):
        self.set_font(F, "B", 13)
        self.set_text_color(0, 90, 140)
        self.cell(0, 10, titre, new_x="LMARGIN", new_y="NEXT")
        self.set_draw_color(0, 90, 140)
        self.set_line_width(0.5)
        self.line(10, self.get_y(), 200, self.get_y())
        self.ln(4)

    def sous_titre(self, titre):
        self.set_font(F, "B", 10.5)
        self.set_text_color(0, 60, 100)
        self.cell(0, 8, titre, new_x="LMARGIN", new_y="NEXT")
        self.ln(1)

    def sous_sous_titre(self, titre):
        self.set_font(F, "BI", 9.5)
        self.set_text_color(60, 60, 60)
        self.cell(0, 7, titre, new_x="LMARGIN", new_y="NEXT")
        self.ln(1)

    def texte(self, txt):
        self.set_font(F, "", 9.5)
        self.set_text_color(30, 30, 30)
        self.multi_cell(0, 5.5, txt)
        self.ln(2)

    def puce(self, txt):
        self.set_font(F, "", 9.5)
        self.set_text_color(30, 30, 30)
        self.cell(6, 5.5, "\u2022")
        self.multi_cell(0, 5.5, txt)
        self.ln(1)

    def puce_gras(self, label, txt):
        self.set_font(F, "", 9.5)
        self.set_text_color(30, 30, 30)
        self.cell(6, 5.5, "\u2022")
        self.set_font(F, "B", 9.5)
        self.write(5.5, label)
        self.set_font(F, "", 9.5)
        self.write(5.5, txt)
        self.ln(6)


def generate_pdf():
    pdf = BiographiePDF()
    pdf.setup_fonts()
    pdf.alias_nb_pages()
    pdf.set_auto_page_break(auto=True, margin=20)

    # =========================================================
    # PAGE DE COUVERTURE
    # =========================================================
    pdf.add_page()

    # Bandeau superieur
    pdf.set_fill_color(0, 90, 140)
    pdf.rect(0, 0, 210, 50, "F")

    pdf.set_font(F, "B", 26)
    pdf.set_text_color(255, 255, 255)
    pdf.set_y(12)
    pdf.cell(0, 12, "BIOGRAPHIE", align="C")
    pdf.ln(12)
    pdf.set_font(F, "", 13)
    pdf.cell(0, 8, "Professeur Ahmed Zaki Anwar El Haffaf", align="C")

    # Photo placeholder
    photo_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "photo_elhaffaf.jpg")
    photo_png = os.path.join(os.path.dirname(os.path.abspath(__file__)), "photo_elhaffaf.png")
    photo_y = 60
    photo_found = False
    for pp in [photo_path, photo_png]:
        if os.path.exists(pp):
            pdf.image(pp, x=65, y=photo_y, w=80)
            photo_found = True
            break

    if not photo_found:
        pdf.set_draw_color(0, 90, 140)
        pdf.set_line_width(0.8)
        pdf.rect(65, photo_y, 80, 90)
        pdf.set_font(F, "I", 9)
        pdf.set_text_color(120, 120, 120)
        pdf.set_y(photo_y + 38)
        pdf.cell(0, 6, "[Emplacement photo]", align="C")
        pdf.set_y(photo_y + 46)
        pdf.set_font(F, "I", 7.5)
        pdf.cell(0, 5, "Placer photo_elhaffaf.jpg dans le", align="C")
        pdf.ln(4)
        pdf.cell(0, 5, "m\u00eame dossier et relancer le script", align="C")

    photo_bottom = photo_y + 90

    pdf.set_y(photo_bottom + 10)
    pdf.set_font(F, "", 10)
    pdf.set_text_color(30, 30, 30)
    pdf.multi_cell(0, 7,
        "M\u00e9decin g\u00e9n\u00e9ticien  |  Onco-g\u00e9n\u00e9ticien  |  Chercheur investigateur\n"
        "Professeur agr\u00e9g\u00e9 de clinique, Universit\u00e9 de Montr\u00e9al\n"
        "Centre hospitalier de l'Universit\u00e9 de Montr\u00e9al (CHUM)",
        align="C")

    pdf.ln(8)
    pdf.set_draw_color(0, 90, 140)
    pdf.set_line_width(0.3)
    pdf.line(60, pdf.get_y(), 150, pdf.get_y())
    pdf.ln(8)

    pdf.set_font(F, "I", 9.5)
    pdf.set_text_color(80, 80, 80)
    pdf.multi_cell(0, 6,
        "Petit-fils de Cheikh H'mida Kateb (1905-1964)\n"
        "Gardien du patrimoine musical arabo-andalou",
        align="C")

    pdf.ln(10)
    pdf.set_font(F, "I", 9)
    pdf.set_text_color(0, 90, 140)
    pdf.cell(0, 6, "Montr\u00e9al, Canada", align="C")

    # =========================================================
    # VOLET MEDICAL
    # =========================================================
    pdf.add_page()

    pdf.titre_section("VOLET M\u00c9DICAL ET SCIENTIFIQUE")

    pdf.sous_titre("Formation acad\u00e9mique")
    formations = [
        ("1984", "Doctorat en m\u00e9decine, Universit\u00e9 de M\u00e9decine d'Alger, Alg\u00e9rie"),
        ("1989", "Doctorat en p\u00e9diatrie, Universit\u00e9 de M\u00e9decine d'Alger, Alg\u00e9rie"),
        ("1998", "Sp\u00e9cialisation en oncologie p\u00e9diatrique, Universit\u00e9 de Paris Sud, France"),
        ("2005", "Licence du Coll\u00e8ge des m\u00e9decins du Canada"),
        ("2011", "Dipl\u00f4me de m\u00e9decin sp\u00e9cialiste en g\u00e9n\u00e9tique m\u00e9dicale, Universit\u00e9 de Montr\u00e9al"),
        ("2011", "Certifications du Coll\u00e8ge des m\u00e9decins du Qu\u00e9bec, du Coll\u00e8ge royal des m\u00e9decins et chirurgiens sp\u00e9cialistes du Canada, et du Coll\u00e8ge canadien des m\u00e9decins g\u00e9n\u00e9ticiens"),
    ]
    for annee, desc in formations:
        pdf.puce_gras(f"{annee} \u2014 ", desc)

    pdf.sous_titre("Parcours professionnel")
    pdf.texte(
        "Avant son installation au Qu\u00e9bec en 2004, le Dr El Haffaf exer\u00e7ait comme p\u00e9diatre et "
        "oncologue p\u00e9diatre \u00e0 la Facult\u00e9 de m\u00e9decine de l'Universit\u00e9 d'Alger. Sa triple formation "
        "(Alg\u00e9rie, France, Canada) lui a permis de d\u00e9velopper une expertise internationale unique "
        "en g\u00e9n\u00e9tique m\u00e9dicale."
    )

    pdf.sous_titre("Postes et responsabilit\u00e9s actuels")
    postes = [
        "Directeur de la clinique d'oncog\u00e9n\u00e9tique du CHUM (depuis 2011)",
        "Chef du service de m\u00e9decine g\u00e9nique au CHUM",
        "Professeur agr\u00e9g\u00e9 de clinique, Facult\u00e9 de m\u00e9decine \u2013 D\u00e9partement de m\u00e9decine, Universit\u00e9 de Montr\u00e9al",
        "Chercheur investigateur au CRCHUM",
        "Directeur et initiateur du projet de d\u00e9veloppement du r\u00e9seau G\u00e9n\u00e9tique Adulte pour le CHUM",
        "Co-fondateur du Centre d'expertise en neurofibromatose du CHUM (inaugur\u00e9 en 2021), aux c\u00f4t\u00e9s de la Dre Sarah Lapointe et du Dr Moujahed Labidi \u2013 la seule clinique au Qu\u00e9bec et dans l'est du Canada assurant une prise en charge compl\u00e8te des patients atteints de neurofibromatose",
    ]
    for p in postes:
        pdf.puce(p)

    pdf.sous_titre("Domaines d'expertise et de recherche")
    domaines = [
        ("Oncog\u00e9n\u00e9tique : ", "pr\u00e9disposition h\u00e9r\u00e9ditaire au cancer, identification et caract\u00e9risation des g\u00e8nes \u00e9mergents de pr\u00e9disposition aux cancers"),
        ("Neurog\u00e9n\u00e9tique : ", "corr\u00e9lation g\u00e9notype-ph\u00e9notype dans la neurofibromatose de type 1 et 2"),
        ("Cardiog\u00e9n\u00e9tique : ", "aortopathies h\u00e9r\u00e9ditaires, amylo\u00efdose h\u00e9r\u00e9ditaire"),
        ("M\u00e9decine personnalis\u00e9e : ", "diab\u00e8te et \u00e9tablissement de scores polyg\u00e9niques"),
        ("Intelligence artificielle en sant\u00e9 : ", "implication aupr\u00e8s de l'\u00c9cole de l'intelligence artificielle en sant\u00e9 (EIAS) du CHUM"),
    ]
    for label, desc in domaines:
        pdf.puce_gras(label, desc)

    pdf.sous_titre("Contributions cliniques majeures")
    contributions = [
        "\u00c9largissement de l'investigation g\u00e9n\u00e9tique multig\u00e8ne pour les patients et leurs familles en oncog\u00e9n\u00e9tique",
        "Mise en place au CHUM de consultations sp\u00e9cialis\u00e9es en cardiog\u00e9n\u00e9tique, fertilit\u00e9, pr\u00e9natal et g\u00e9n\u00e9tique g\u00e9n\u00e9rale",
        "D\u00e9veloppement d'un r\u00e9seau provincial qu\u00e9b\u00e9cois multidisciplinaire d\u00e9di\u00e9 \u00e0 la personnalisation des soins en oncog\u00e9n\u00e9tique",
        "Projet d'un r\u00e9seau national d'information o\u00f9 les m\u00e9decins de famille sont form\u00e9s par des sp\u00e9cialistes en g\u00e9n\u00e9tique pour am\u00e9liorer le partage de l'information g\u00e9n\u00e9tique",
    ]
    for c in contributions:
        pdf.puce(c)

    pdf.sous_titre("Publications et recherche notables")
    publications = [
        "\u00c9tude sur le g\u00e8ne FANCI comme g\u00e8ne candidat de risque de cancer ovarien familial dans une population fondatrice nord-am\u00e9ricaine d'ascendance europ\u00e9enne",
        "Travaux sur les ph\u00e9ochromocytomes et paragangliomes li\u00e9s \u00e0 des variants pathog\u00e8nes germinaux SDHC, avec un probable effet fondateur canadien-fran\u00e7ais",
        "Recherche sur l'aldost\u00e9ronisme primaire familial et l'analyse g\u00e9n\u00e9tique germinale chez les patients hypertendus jeunes",
        "\u00c9tude sur la pr\u00e9vention des maladies g\u00e9n\u00e9tiques publi\u00e9e dans la revue \u00c9pid\u00e9miologie et sant\u00e9",
    ]
    for p in publications:
        pdf.puce(p)

    pdf.sous_titre("Financements de recherche")
    pdf.texte(
        "Projets financ\u00e9s par G\u00e9nome Canada, le CRSH (Conseil de recherches en sciences humaines "
        "du Canada) et la Fondation du cancer du sein du Qu\u00e9bec (2015-2019)."
    )

    # =========================================================
    # VOLET CULTUREL
    # =========================================================
    pdf.add_page()

    pdf.titre_section("VOLET CULTUREL ET COMMUNAUTAIRE")

    pdf.sous_titre("H\u00e9ritage familial et devoir de m\u00e9moire")
    pdf.texte(
        "Zaki El Haffaf est le petit-fils de Cheikh H'mida Kateb (1905\u20131964), figure majeure "
        "de la sauvegarde du patrimoine musical arabo-andalou alg\u00e9rois. H'mida Kateb fut notamment "
        "\u00e0 l'origine de la refondation de l'association El-Mossilia (1932), corrigea et vocalisa les "
        "noubate d'Edmond Nathan Yafil, et entreprit en 1960 un ouvrage monumental r\u00e9unissant "
        "l'ensemble du patrimoine andalou \u2014 travail qui servit de base aux trois tomes "
        "\"Patrimoine musical, textes de chants, les mouwachahate et les azdjal\" \u00e9dit\u00e9s par "
        "l'Institut National de Musique."
    )
    pdf.texte(
        "Le Pr El Haffaf a consacr\u00e9 un ouvrage \u00e0 la m\u00e9moire de son grand-p\u00e8re, prolongeant ainsi "
        "par l'\u00e9crit le travail de transmission culturelle qu'il m\u00e8ne par la musique au sein de "
        "l'Association Mezghena."
    )
    pdf.texte(
        "Il a \u00e9galement anim\u00e9 une ka\u00e2da-conf\u00e9rence en hommage \u00e0 H'mida Kateb le 16 novembre 2024 "
        "\u00e0 Montr\u00e9al, aux c\u00f4t\u00e9s de la grande artiste Beihdja Rahal (\u00ab Madame Nouba \u00bb)."
    )

    pdf.sous_titre("La musique andalouse : une passion enracin\u00e9e")
    pdf.texte(
        "Au-del\u00e0 de sa carri\u00e8re m\u00e9dicale exceptionnelle, le Pr Zaki El Haffaf est un passionn\u00e9 "
        "de musique arabo-andalouse, cet art s\u00e9culaire h\u00e9rit\u00e9 de la prestigieuse pr\u00e9sence "
        "arabo-musulmane en Andalousie et pr\u00e9serv\u00e9 dans les grandes villes du Maghreb. Cette "
        "passion, h\u00e9rit\u00e9e de son grand-p\u00e8re H'mida Kateb et enracin\u00e9e dans ses origines alg\u00e9roises, "
        "l'a conduit \u00e0 devenir un acteur majeur de la promotion de ce patrimoine au Canada."
    )

    pdf.sous_titre("L'Association Mezghena de Montr\u00e9al")

    pdf.sous_sous_titre("R\u00f4le et engagement")
    pdf.texte(
        "Zaki El Haffaf est pr\u00e9sident puis vice-pr\u00e9sident de l'Association de Musique Andalouse "
        "Mezghena de Montr\u00e9al. Il a particip\u00e9 activement \u00e0 la naissance et \u00e0 l'essor de cette "
        "association, qu'il d\u00e9crit avec passion comme n\u00e9e \u00ab d'un d\u00e9sir profond : faire "
        "conna\u00eetre la musique andalouse et la culture qui l'accompagne au Qu\u00e9bec \u00bb."
    )

    pdf.sous_sous_titre("Origine du nom \u00ab Mezghena \u00bb")
    pdf.texte(
        "Le nom Mezghena est l'ancienne d\u00e9nomination d'Alger, capitale de l'Alg\u00e9rie. Ce choix "
        "symbolique ancre l'association dans la m\u00e9moire musicale et culturelle alg\u00e9roise, tout "
        "en cr\u00e9ant un pont entre l'Andalousie historique et Montr\u00e9al."
    )

    pdf.sous_sous_titre("Historique de l'association")
    historique = [
        "2014 \u2014 Fondation de l'\u00c9cole Mezghena par Sidali Mohandarab (\u00e9l\u00e8ve des ma\u00eetres Kamel "
        "Belkhoudja et Anis M'hamsadji, form\u00e9 au conservatoire de Bir Mourad Ra\u00efs \u00e0 Alger et ancien "
        "membre de l'association Mezghena d'Alger).",
        "Ao\u00fbt 2016 \u2014 Naissance officielle de l'association, annonc\u00e9e au Centre de Loisirs "
        "Communautaires Lajeunesse. Membres fondateurs : Nadia Chettouh, Hadjira Preure, Moumen "
        "Agoulemine, Sidali Mohandarab, Nacima Chettouh, Amina Nechadi et Nadia Khaled.",
        "L'association compte aujourd'hui une cinquantaine de musiciens \u00e2g\u00e9s de 15 \u00e0 80 ans, issus "
        "de la diversit\u00e9 ethnoculturelle montr\u00e9alaise.",
    ]
    for h in historique:
        pdf.puce(h)

    pdf.sous_sous_titre("Mission et vision")
    missions = [
        "Enrichissement de l'espace culturel qu\u00e9b\u00e9cois \u00e0 travers le partage du patrimoine ancestral andalou",
        "Cr\u00e9ation d'un espace de rencontres et d'\u00e9changes artistiques entre musiciens, po\u00e8tes et chercheurs curieux de la musique classique arabo-andalouse",
        "Promotion d'une culture inclusive, accessible et profond\u00e9ment humaine",
        "Incarnation du vivre-ensemble et du dialogue interculturel",
    ]
    for m in missions:
        pdf.puce(m)
    pdf.texte(
        "L'association est aussi une \u00e9cole de musique o\u00f9 les enseignements sont donn\u00e9s "
        "\u00ab avec g\u00e9n\u00e9rosit\u00e9, s\u00e9rieux et professionnalisme \u00bb."
    )

    pdf.sous_titre("\u00c9v\u00e9nements et spectacles marquants")

    pdf.sous_sous_titre("Le Medley du Coeur (mai 2025)")
    pdf.texte(
        "Concert caritatif ayant mobilis\u00e9 340 personnes au profit de l'aide alimentaire du Patro "
        "Villeray. Les fonds r\u00e9colt\u00e9s ont permis d'offrir plus de 2 500 repas \u00e0 des personnes en "
        "situation de pr\u00e9carit\u00e9."
    )

    pdf.sous_sous_titre("Raconte-moi Mezghena, de l'Andalousie \u00e0 Montr\u00e9al (23 mai 2026)")
    pdf.texte(
        "Spectacle \u00e0 la Salle D\u00e9silets \u00e0 Montr\u00e9al \u2014 plus qu'un concert, c'est une travers\u00e9e "
        "culturelle o\u00f9 la musique andalouse dialogue avec le th\u00e9\u00e2tre et le conte, port\u00e9e par la "
        "com\u00e9dienne et conteuse Aouatef Krikrou (d'origine alg\u00e9rienne, qui a red\u00e9couvert la musique "
        "andalouse gr\u00e2ce \u00e0 Mezghena)."
    )

    pdf.sous_titre("Pr\u00e9sence m\u00e9diatique")
    pdf.texte(
        "Le Pr El Haffaf a \u00e9t\u00e9 invit\u00e9 sur Canal Alg\u00e9rie dans l'\u00e9mission Notre Alg\u00e9rie, sp\u00e9ciale "
        "A\u00efd El-Fitr, o\u00f9 il a pr\u00e9sent\u00e9 l'association Mezghena et partag\u00e9 sa vision de la "
        "transmission culturelle. D\u00e8s 2017, il \u00e9crivait sur Mezghena, d\u00e9crivant l'enrichissement "
        "de l'espace culturel qu\u00e9b\u00e9cois par cette musique d\u00e9di\u00e9e au patrimoine arabo-andalou."
    )

    pdf.sous_titre("Distinctions")
    distinctions = [
        "Palme d'Or 2020 de la Fondation Club Avenir, r\u00e9compensant \u00ab le caract\u00e8re exceptionnel "
        "des contributions d'une personne issue des communaut\u00e9s originaires d'Alg\u00e9rie ou du Maghreb \u00bb",
        "Prix Opus Montr\u00e9al \u2013 Inclusion et diversit\u00e9 (8 f\u00e9vrier 2026), d\u00e9cern\u00e9 par le Conseil "
        "des arts de Montr\u00e9al et le Conseil qu\u00e9b\u00e9cois de la musique \u00e0 l'Association Mezghena pour "
        "le projet Le Medley du coeur, assorti d'une bourse de 10 000 $",
    ]
    for d in distinctions:
        pdf.puce(d)

    # =========================================================
    # SOURCES
    # =========================================================
    pdf.ln(6)
    pdf.set_draw_color(0, 90, 140)
    pdf.set_line_width(0.3)
    pdf.line(10, pdf.get_y(), 200, pdf.get_y())
    pdf.ln(4)

    pdf.set_font(F, "B", 8.5)
    pdf.set_text_color(0, 90, 140)
    pdf.cell(0, 6, "Sources", new_x="LMARGIN", new_y="NEXT")

    sources = [
        "Fondation Club Avenir \u2014 clubavenir.com",
        "Universit\u00e9 de Montr\u00e9al \u2014 recherche.umontreal.ca",
        "CHUM \u2014 chumontreal.qc.ca",
        "\u00c9cole de l'IA en sant\u00e9 du CHUM \u2014 eiaschum.ca",
        "L'initiative \u2014 linitiative.ca (Hommage H'mida Kateb, nov. 2024)",
        "Blog Saadane Benbabaali \u2014 adabarabiqadim.blogspot.com",
        "La M\u00e9tropole \u2014 lametropole.com (Raconte-moi Mezghena)",
        "Conseil des arts de Montr\u00e9al \u2014 artsmontreal.org (Prix Opus)",
        "RCI \u2014 rcinet.ca (Laur\u00e9ats Club Avenir 2020)",
        "Wikipedia \u2014 Mohammed El-Ghazali Ben El-Haffaf",
    ]
    pdf.set_font(F, "", 7)
    pdf.set_text_color(80, 80, 80)
    for s in sources:
        pdf.cell(0, 4.5, f"\u2022 {s}", new_x="LMARGIN", new_y="NEXT")

    # Sauvegarde
    output_path = "/home/user/curriculum/Biographie_Pr_Zaki_El_Haffaf.pdf"
    pdf.output(output_path)
    print(f"PDF g\u00e9n\u00e9r\u00e9 : {output_path}")


if __name__ == "__main__":
    generate_pdf()
