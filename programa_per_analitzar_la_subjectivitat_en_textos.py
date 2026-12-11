!pip install -U spacy
!python -m spacy download ca_core_news_lg
!pip install gradio

import spacy
import gradio as gr
nlp = spacy.load("ca_core_news_lg")

adj_valoratius = ["afectuós", "afortunat", "alegre", "animat", "apassionat", "assossegat", "beneficiós", "bo","normal", "bonic", "calmat", "captivador", "complagut", "content", "convençut", "correcte", "càlid", "destre", "dolç","dolent", "encertat", "enginyós", "entusiasta", "estimulant", "excel·lent", "expert", "fascinant", "favorable", "feliç", "fervent", "honrat", "hàbil", "ideal", "idoni", "just", "magnífic", "optimista", "plàcid", "positiu", "prometedor", "proper", "recte", "satisfet", "seductor", "serè", "superior", "tendre", "tranquil", "triomfador", "triomfant", "útil", "abatut", "afligit", "agreujat", "alarmat", "alterat", "angoixat", "apesarat", "aterrit", "atroç", "avar", "avergonyit", "aïrat", "calamitós", "colèric", "cruel", "cínic", "decaigut", "deprimit", "desacreditat", "desagradable", "desanimat", "desassossegat", "desconsolat", "descoratjador", "desesperançat", "deshonrat", "desil·lusionat", "desmoralitzat", "destructiu", "difícil", "disgustat", "dolgut", "dolorit", "dolorós", "empipat", "emprenyat", "enfadat", "enrabiat", "entristit", "enutjat", "esfereïdor", "esgarrifós", "esglaiat", "espantat", "espantós", "estremidor", "exasperant", "fart", "fastiguejat", "fastigós", "fatal", "furibund", "furiós", "horrible", "horroritzat", "horrorós", "indignant", "indignat", "inoportú", "inquiet", "insatisfet", "insegur", "insuficient", "intolerable", "intranquil", "irascible", "irat", "irritant", "irritat", "lamentable", "lúgubre", "maliciós", "maligne", "malvat", "malèfic", "malèvol", "miserable", "molest", "monstruós", "nerviós", "obscur", "ofenós", "penós", "perjudicial", "pesarós", "pesat", "pessimista", "preocupat", "rabiós", "repugnant", "repulsiu", "temerós", "temible", "terrible", "terrorífic", "trist", "vergonyós", "altruista", "apacible", "benèvol", "esperançador", "satisfactori", "sortós", "culpable", "desolador", "devastador", "equívoc", "impropi", "acollidor", "afable", "agradós", "animós", "atractiu", "avantatjós", "bell", "benigne", "cèlebre", "destacable", "encantador", "esplèndid", "estupend", "famós", "fenomenal", "genial", "gloriós", "harmoniós", "meravellós", "possible", "impossible", "millor", "modèlic", "notable", "pacífic", "preciós", "preferent", "respectable", "saludable", "òptim", "incorrecte", "probable", "injust", "desafortunat", "desencertat", "inexpert", "inadequat", "inútil", "desfavorable", "infeliç", "dishonrat", "inhàbil", "inideal", "inidoni", "insatisfactori", "inbeneficiós", "desestimulant", "impropi", "desfavorable"]
adv_valoratius = ["afortunadament", "desgraciadament", "lamentablement", "tristament", "admirablement", "correctament", "justificadament", "injustificadament","normalment","habitualment", "honorablement", "deshonrosament", "sincerament", "hipòcritament", "malament", "bé", "perfectament", "imperfectament", "adequadament", "inadequadament", "incorrectament", "clarament", "fàcilment", "angoixosament", "ansiosament", "excessivament", "fastigosament", "gelosament", "colèricament", "desagradablement", "desassossegadament", "desesperadament", "dolorosament", "frenèticament", "furiosament", "lòbregament", "lúgubrement", "fredament", "tontament", "voluntàriament", "desafortunadament", "generosament", "desigualment", "enganyosament", "fal·laçment", "desconfiadament", "moralment", "criminalment", "desanimadament", "deshonestament", "estúpidament", "excessivament", "impròpiament", "inelegantment", "inexcusablement", "patèticament", "atzarosament", "decisivament", "emocionalment", "estratègicament", "filosòficament", "jocosament", "segur", "sincerament", "socialment", "veritablement", "vivament", "amenaçadorament", "bruscament", "catastròficament", "contingudament", "delirantment", "descortesament", "descuidadament", "desordenadament", "escassament", "glacialment", "grollerament", "inexpresivament", "inquietament", "insospitadament", "involuntàriament", "irreverentment", "lentament", "lleugerament", "melodramàticament", "mortalment", "persistentment", "sarcàsticament", "simptomàticament", "barroerament", "expressament", "animadament", "confortablement", "copiosament", "escrupolosament", "extra", "inconclusivament", "intemperadament", "operacionalment", "pesadament", "resoltament", "sensualment", "significativament", "sòlidament", "temperamentalment", "curiosament", "desconsoladament", "desembaraçadament", "desoladament", "destructivament", "dissolutament", "immediatament", "evidentment", "ferventment", "ferotgement", "il·limitadament", "impetuosament", "impulsivament", "incansablement", "incompetentment", "inconscientment", "injustament", "inquisitivament", "instantàniament", "intensament", "lliurement", "malvadament", "mesquinament", "òbviament", "patentment", "penetrantment", "perniciosament", "pràcticament", "repetidament", "sospitosament", "tranquil·lament", "universalment", "probablement", "considerablement", "notablement", "especialment", "sorprenentment", "dramàticament", "tràgicament", "vilment"]
verbs_valoratius = ["afirmar", "assegurar", "considerar", "creure", "defensar", "entendre", "estimar", "interpretar", "jutjar", "negar", "objectar", "opinar", "pensar", "reconèixer", "sostenir", "suposar", "valorar", "apreciar", "criticar", "justificar", "proposar", "recomanar", "suggerir", "admetre", "assumir", "deduir", "dubtar","normalitzar"]

adj_similars = nlp(" ".join(adj_valoratius))
adv_similars = nlp(" ".join(adv_valoratius))

def analitzar_subjectivitat(text):

  doc = nlp(text)

  pts_subj = 0
  paraules_totals = 0
  motius = []

  for token in doc:
    if token.is_space:
      continue

    if not token.is_punct:
      paraules_totals += 1

    lexema = token.lemma_.lower()

    if token.pos_ == "ADJ":
      if lexema in adj_valoratius:
        pts_subj += 2
        motius.append(f"Adjectiu: '{token.text}' (+2)")
      elif token.has_vector:
        for adj_similar in adj_similars:
          if adj_similar.has_vector:

           similitud = token.similarity(adj_similar)

           if similitud >= 0.70:
            pts_subj += 2
            motius.append(f"Adjectiu: '{token.text}' (+2)")
            break

    if token.pos_ == "ADV":
      if lexema in adv_valoratius:
        pts_subj += 1
        motius.append(f"Adverbi: '{token.text}' (+1)")
      elif token.has_vector:
        for adv_similar in adv_similars:
          if adv_similar.has_vector:

           similitud = token.similarity(adv_similar)

           if similitud >= 0.90:
            pts_subj += 1
            motius.append(f"Adverbi: '{token.text}' (+1)")
            break

    if token.pos_ == "VERB":
      if lexema in verbs_valoratius:
        pts_subj += 2
        motius.append(f"Verb: '{token.text}' (+2)")

    if "Person=1" in token.morph:
      pts_subj += 3
      motius.append(f"1a persona: '{token.text}' (+3)")

    if "Person=2" in token.morph:
      pts_subj += 3
      motius.append(f"2a persona: '{token.text}' (+3)")

    if token.text in ["!", "?"]:
      pts_subj += 2
      motius.append(f"Signe expressiu: '{token.text}' (+2)")

  if paraules_totals > 0:
    ratio = pts_subj / paraules_totals
  else:
    ratio = 0

  if ratio < 0.1:
    categoria = "Aparentment objectiu"
  elif ratio < 0.45:
    categoria = "Lleugerament subjectiu"
  elif ratio < 0.8:
    categoria = "Mitjanament subjectiu"
  else:
    categoria = "Molt subjectiu"

  return pts_subj, paraules_totals, ratio, categoria, motius

text="Introdueix aquí el teu text"

def mostrar_analisi(text):

    pts_subj, paraules_totals, ratio, categoria, motius = analitzar_subjectivitat(text)

    descripcio_motius = ""
    for motiu in motius:
        descripcio_motius += f"- {motiu}\n"

    return (
        f"Paraules analitzades: {paraules_totals}\n"
        f"Puntuatge total de subjectivitat: {pts_subj}\n"
        f"Ràtio de subjectivitat: {ratio:.2f} punts per paraula\n"
        f"Classificació: {categoria}\n\n"
        f"Motius dels elements detectats:\n{descripcio_motius}"
    )
demo = gr.Interface(
    fn=mostrar_analisi,
    inputs=gr.Textbox(lines=6, value=text, label="Text"),
    outputs=gr.Textbox(lines=12, label="Resultat"),
    examples=[
        ["Considerem que l'assassí probablement era un home hàbil."],
        ["Lamentablement, allò no va ser just."],
        ["El testimoni va declarar sincerament."],
        ["Habitualment, el tren arriba a l'estació a les sis de la tarda."],
    ],
    title="Programa per analitzar la subjectivitat en textos",
    description="Introdueix un text en català i prem el botó \"submit\" per veure la seva puntuació de subjectivitat, la ràtio i els motius detectats."
)
demo.launch()

