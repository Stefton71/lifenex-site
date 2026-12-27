#!/usr/bin/env python3
"""Generate LifeNex site pages IT/EN/FR/DE with screenshot captions."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

SHOTS = {
    "it": [
        ("Metriche e Spotlight", "Una sola visione su recupero, HRV, attività, VO₂ max e FC a riposo — filtrabile per Sport, Corpo e Movimento."),
        ("Analizza ogni allenamento", "Durata, distanza, passo, FC, zone, kcal, dislivello e mappa GPS: tutto ciò che serve per capire la sessione."),
        ("Confronta le prestazioni", "Due uscite affiancate: durata, distanza, passo, FC, energia, dislivello e carico — vedi cosa è cambiato."),
        ("Carico di allenamento", "Durata, intensità, volume e carico nel tempo: una lettura più completa del tuo allenamento."),
        ("Analisi intelligente", "Gli ultimi 30 giorni in relazione: allenamento, carico, corpo, cuore, movimento, recupero e obiettivi."),
        ("Mix della settimana", "Volume, costanza e quota di tempo per tipo di sessione — la settimana in un colpo d’occhio."),
        ("Confronto live", "Due sessioni sulla stessa mappa 3D: i pallini avanzano insieme con tempo, passo, FC e pendenza."),
        ("Volo Satellite 3D", "Rivedi il percorso in Satellite 3D con play e velocità: zone FC e metriche sync mentre voli sul tracciato."),
    ],
    "en": [
        ("Metrics & Spotlight", "One view of recovery, HRV, activity, VO₂ max and resting HR — filter by Sport, Body and Movement."),
        ("Analyze every workout", "Duration, distance, pace, HR, zones, calories, elevation and GPS map — everything to understand the session."),
        ("Compare performance", "Two workouts side by side: duration, distance, pace, HR, energy, elevation and load — see what changed."),
        ("Training load", "Duration, intensity, volume and load over time: a fuller read of how you train."),
        ("Smart analysis", "The last 30 days connected: training, load, body, heart, movement, recovery and goals."),
        ("Weekly mix", "Volume, consistency and time share by session type — your week at a glance."),
        ("Live compare", "Two sessions on the same 3D map: dots move together with time, pace, HR and grade."),
        ("3D Satellite flight", "Replay the route in Satellite 3D with play and speed: HR zones and metrics stay in sync as you fly."),
    ],
    "fr": [
        ("Métriques et Spotlight", "Une seule vue sur récupération, VFC, activité, VO₂ max et FC au repos — filtrable par Sport, Corps et Mouvement."),
        ("Analysez chaque séance", "Durée, distance, allure, FC, zones, kcal, dénivelé et carte GPS : tout pour comprendre la séance."),
        ("Comparez vos perfs", "Deux sorties côte à côte : durée, distance, allure, FC, énergie, dénivelé et charge — voyez ce qui a changé."),
        ("Charge d’entraînement", "Durée, intensité, volume et charge dans le temps : une lecture plus complète de votre entraînement."),
        ("Analyse intelligente", "Les 30 derniers jours reliés : entraînement, charge, corps, cœur, mouvement, récupération et objectifs."),
        ("Mix de la semaine", "Volume, constance et part du temps par type de séance — la semaine d’un coup d’œil."),
        ("Comparaison live", "Deux séances sur la même carte 3D : les pastilles avancent ensemble avec temps, allure, FC et pente."),
        ("Vol Satellite 3D", "Revivez le parcours en Satellite 3D avec lecture et vitesse : zones FC et métriques synchronisées pendant le vol."),
    ],
    "de": [
        ("Metriken & Spotlight", "Ein Blick auf Erholung, HRV, Aktivität, VO₂ max und Ruhepuls — filterbar nach Sport, Körper und Bewegung."),
        ("Jede Einheit analysieren", "Dauer, Distanz, Tempo, HF, Zonen, kcal, Höhenmeter und GPS-Karte — alles, um die Einheit zu verstehen."),
        ("Leistungen vergleichen", "Zwei Einheiten nebeneinander: Dauer, Distanz, Tempo, HF, Energie, Höhenmeter und Last — sieh, was sich geändert hat."),
        ("Trainingslast", "Dauer, Intensität, Volumen und Last über die Zeit: ein vollständigeres Bild deines Trainings."),
        ("Intelligente Analyse", "Die letzten 30 Tage verbunden: Training, Last, Körper, Herz, Bewegung, Erholung und Ziele."),
        ("Wochen-Mix", "Volumen, Beständigkeit und Zeitanteil nach Einheitstyp — die Woche auf einen Blick."),
        ("Live-Vergleich", "Zwei Einheiten auf derselben 3D-Karte: Punkte laufen gemeinsam mit Zeit, Tempo, HF und Steigung."),
        ("3D-Satellitenflug", "Route im Satelliten-3D mit Play und Tempo nochmals erleben: HF-Zonen und Kennzahlen synchron zum Flug."),
    ],
}

COPY = {
    "it": {
        "lang": "it",
        "title": "LifeNex Allenamento e Recupero — Energia, sonno e stress",
        "desc": "Scopri ogni giorno quanta energia hai, come hai dormito, il tuo stress e come si riprendono i muscoli. LifeNex legge i tuoi allenamenti da Apple Salute.",
        "nav_home": "Home",
        "nav_app": "App",
        "nav_privacy": "Privacy",
        "nav_terms": "Termini",
        "nav_contact": "Contatti",
        "eyebrow": "iOS · Apple Salute · HealthKit",
        "h1": "La tua energia e il tuo recupero.",
        "lead": "Ogni mattina scopri quanta energia hai, come hai dormito, il tuo stress e come si riprendono i muscoli. Corsa, palestra, bici, nuoto: LifeNex legge i tuoi allenamenti da Apple Salute. Il compagno ideale per Apple Watch.",
        "cta_store": "Scarica su App Store",
        "cta_see": "Esplora l’app",
        "video_id": "hcJJeJJv1AY",
        "food_h2": "Alimentazione e sport",
        "food_sub": "Fotografa il piatto: LifeNex stima calorie e macro e ti mostra il bilancio energetico con lo sport, su iPhone e Apple Watch.",
        "food_long": "tnbkiMsJA88",
        "food_long_title": "Contare le calorie con una foto del piatto | LifeNex",
        "v3d_h2": "Rivivi ogni percorso in 3D",
        "v3d_p": "Crea il video 3D della tua sessione e condividilo: il volo su tutto il percorso o i momenti salienti, con salite, discese e i punti più spettacolari.",
        "v3d_note": "Salvalo nelle Foto o condividilo con un tocco.",
        "video_h2": "Guarda LifeNex in azione",
        "video_sub": "Tutta l’app in tre minuti: su iPhone, Apple Watch Ultra e iPhone Duo.",
        "video_title": "LifeNex – Energia e recupero con Apple Watch",
        "what_h2": "Dal dato all’interpretazione",
        "what_sub": "Non è solo un diario degli allenamenti. È lo strumento per osservare nel tempo come cambiano prestazioni, corpo e indicatori principali.",
        "features": [
            ("Oggi, a colpo d’occhio", "Ogni mattina l’energia del momento, la previsione per stasera e cosa potresti fare oggi, con l’energia per ciascuno dei tuoi sport."),
            ("Analizza ogni allenamento", "Durata, distanza, passo, velocità, calorie, dislivello, frequenza cardiaca, zone di intensità e mappa GPS. E metti a confronto due sessioni sullo stesso percorso."),
            ("Stress, sonno e diario", "Il tuo stress durante la giornata, da battito e HRV; la notte appena passata con le sue fasi; un diario degli ultimi giorni che mette insieme sonno, stress e sport."),
            ("Una visione completa", "FC, FC a riposo, HRV, VO₂ max, pressione, ossigenazione, sonno, peso, BMI, massa grassa e magra, passi e attività — organizzati in un unico spazio."),
            ("Carico e corpo", "Monitora durata, intensità, volume e carico nel tempo. Segui peso, massa grassa e magra sullo storico."),
            ("Obiettivi e analisi intelligente", "Imposta obiettivi e segui i progressi. L’analisi mette in relazione gli ultimi 30 giorni di allenamento, carico, corpo, cuore, movimento e recupero."),
        ],
        "show_h2": "Tutto in un’unica app",
        "show_sub": "Oggi, Metriche, Sessioni, Carico, Obiettivi e Trend: un’esperienza pensata per passare dal dato alla sua interpretazione.",
        "band_h2": "Vedi i dati. Confrontali. Analizzali. Segui la tua evoluzione.",
        "band_p": "LifeNex riunisce ciò che Apple Salute raccoglie — e te lo fa leggere.",
        "band_cta": "Vai su App Store",
        "app_langs": "Disponibile in 10 lingue",
        "band_points": ["Gratis da scaricare", "Funziona con il dispositivo che preferisci", "I tuoi dati restano al sicuro in Salute"],
        "band_qr": "Inquadra con l’iPhone",
        "alt": [
            "Schermata Metriche LifeNex",
            "Schermata Sessioni",
            "Confronto tra due sessioni",
            "Schermata Carico",
            "Schermata Trend con AI",
            "Mix sessioni settimanale",
            "Confronto sessioni live",
            "Volo Satellite 3D",
        ],
    },
    "en": {
        "lang": "en",
        "title": "LifeNex: Training & Recovery — Energy, sleep and stress",
        "desc": "Every day, see how much energy you have, how you slept, your stress and how your muscles are recovering. LifeNex reads your workouts from Apple Health.",
        "nav_home": "Home",
        "nav_app": "App",
        "nav_privacy": "Privacy",
        "nav_terms": "Terms",
        "nav_contact": "Contact",
        "eyebrow": "iOS · Apple Health · HealthKit",
        "h1": "Your energy and your recovery.",
        "lead": "Every morning, see how much energy you have, how you slept, your stress and how your muscles are doing. Running, gym, cycling, swimming: LifeNex reads your workouts from Apple Health. The ideal companion for Apple Watch.",
        "cta_store": "Download on the App Store",
        "cta_see": "Explore the app",
        "video_id": "UGWl_lvVl6E",
        "food_h2": "Nutrition and sport",
        "food_sub": "Snap your plate: LifeNex estimates calories and macros and shows your energy balance with your sport, on iPhone and Apple Watch.",
        "food_short": "Z1fx5S1Qu-w",
        "food_short_title": "Count calories with a photo of your plate (Short)",
        "v3d_h2": "Relive every route in 3D",
        "v3d_p": "Create a 3D video of your session and share it: a flight over the whole route or the highlights, with climbs, descents and the most spectacular spots.",
        "v3d_note": "Save it to Photos or share it in one tap.",
        "video_h2": "See LifeNex in action",
        "video_sub": "The full app tour in three minutes: on iPhone, Apple Watch Ultra and iPhone Duo.",
        "video_title": "LifeNex – Energy and recovery with Apple Watch",
        "what_h2": "From data to insight",
        "what_sub": "Not just a workout diary. A tool to watch how your performance, body and key indicators change over time.",
        "features": [
            ("Today, at a glance", "Every morning your energy right now, tonight's forecast and what you could do today, with energy for each of your sports."),
            ("Analyze every workout", "Duration, distance, pace, speed, calories, elevation, heart rate, intensity zones and GPS map. And compare two sessions on the same route."),
            ("Stress, sleep and diary", "Your stress through the day, from heart rate and HRV; last night's sleep with its stages; a diary of the last days bringing sleep, stress and sports together."),
            ("A complete health view", "HR, resting HR, HRV, VO₂ max, blood pressure, oxygen, sleep, weight, BMI, fat and lean mass, steps and activity — organized in one place."),
            ("Load and body", "Track duration, intensity, volume and load over time. Follow weight, fat and lean mass on your history."),
            ("Goals and smart analysis", "Set goals and follow progress. Analysis connects the last 30 days of training, load, body, heart, movement and recovery."),
        ],
        "show_h2": "Everything in one app",
        "show_sub": "Today, Metrics, Sessions, Load, Goals and Trends — designed to move from the number to what it means.",
        "band_h2": "See the data. Compare it. Analyze it. Follow your evolution.",
        "band_p": "LifeNex brings together what Apple Health collects — and helps you read it.",
        "band_cta": "Go to the App Store",
        "app_langs": "Available in 10 languages",
        "band_points": ["Free to download", "Works with the device you prefer", "Your data stays safe in Apple Health"],
        "band_qr": "Scan with your iPhone",
        "alt": [
            "LifeNex Metrics screen",
            "Sessions screen",
            "Compare two sessions",
            "Training load screen",
            "Trend screen with AI",
            "Weekly session mix",
            "Live session compare",
            "3D Satellite flight",
        ],
    },
    "fr": {
        "lang": "fr",
        "title": "LifeNex : Entraînement & Récup — Énergie, sommeil et stress",
        "desc": "Chaque jour, votre énergie, votre sommeil, votre stress et l’état de vos muscles. LifeNex lit vos entraînements depuis Santé.",
        "nav_home": "Accueil",
        "nav_app": "App",
        "nav_privacy": "Confidentialité",
        "nav_terms": "Conditions",
        "nav_contact": "Contact",
        "eyebrow": "iOS · Apple Santé · HealthKit",
        "h1": "Votre énergie et votre récupération.",
        "lead": "Chaque matin, découvrez votre énergie du moment, votre nuit, votre stress et l’état de vos muscles. Course, muscu, vélo, natation : LifeNex lit vos entraînements depuis Santé. Le compagnon idéal de l’Apple Watch.",
        "cta_store": "Télécharger sur l’App Store",
        "cta_see": "Explorer l’app",
        "video_id": "eXtY8h0h61E",
        "v3d_h2": "Revivez chaque parcours en 3D",
        "v3d_p": "Créez la vidéo 3D de votre séance et partagez-la : le survol de tout le parcours ou les moments forts, avec montées, descentes et points les plus spectaculaires.",
        "v3d_note": "Enregistrez-la dans Photos ou partagez-la d’un geste.",
        "video_h2": "Découvrez LifeNex en action",
        "video_sub": "Toute l’app en trois minutes : sur iPhone, Apple Watch Ultra et iPhone Duo.",
        "video_title": "LifeNex – Énergie et récupération avec l’Apple Watch",
        "what_h2": "De la donnée à l’interprétation",
        "what_sub": "Pas seulement un journal d’entraînement. Un outil pour observer comment évoluent vos performances, votre corps et vos indicateurs clés.",
        "features": [
            ("Aujourd’hui, en un coup d’œil", "Chaque matin votre énergie du moment, la prévision pour ce soir et ce que vous pourriez faire, avec l’énergie pour chacun de vos sports."),
            ("Analysez chaque séance", "Durée, distance, allure, vitesse, calories, dénivelé, fréquence cardiaque, zones d’intensité et carte GPS. Et comparez deux séances sur le même parcours."),
            ("Stress, sommeil et journal", "Votre stress au fil de la journée, d’après le pouls et la VFC ; la nuit passée avec ses phases ; un journal des derniers jours qui réunit sommeil, stress et sports."),
            ("Une vision santé complète", "FC, FC au repos, VFC, VO₂ max, tension, oxygénation, sommeil, poids, IMC, masse grasse et maigre, pas et activité — organisés au même endroit."),
            ("Charge et corps", "Suivez durée, intensité, volume et charge dans le temps. Contrôlez poids, masse grasse et maigre sur l’historique."),
            ("Objectifs et analyse intelligente", "Fixez vos objectifs et suivez les progrès. L’analyse relie les 30 derniers jours d’entraînement, charge, corps, cœur, mouvement et récupération."),
        ],
        "show_h2": "Tout dans une seule app",
        "show_sub": "Aujourd’hui, Métriques, Séances, Charge, Objectifs et Tendances : une expérience conçue pour passer de la donnée à son sens.",
        "band_h2": "Voyez les données. Comparez-les. Analysez-les. Suivez votre évolution.",
        "band_p": "LifeNex rassemble ce qu’Apple Santé collecte — et vous aide à le lire.",
        "band_cta": "Aller sur l’App Store",
        "app_langs": "Disponible en 10 langues",
        "band_points": ["Téléchargement gratuit", "Fonctionne avec l’appareil de votre choix", "Vos données restent en sécurité dans Santé"],
        "band_qr": "Scannez avec votre iPhone",
        "alt": [
            "Écran Métriques LifeNex",
            "Écran Séances",
            "Comparer deux séances",
            "Écran Charge",
            "Écran Tendances avec IA",
            "Mix des séances de la semaine",
            "Comparaison séances live",
            "Vol Satellite 3D",
        ],
    },
    "de": {
        "lang": "de",
        "title": "LifeNex: Training & Erholung — Energie, Schlaf und Stress",
        "desc": "Jeden Tag deine Energie, dein Schlaf, dein Stress und der Zustand deiner Muskeln. LifeNex liest deine Trainings aus Apple Health.",
        "nav_home": "Home",
        "nav_app": "App",
        "nav_privacy": "Datenschutz",
        "nav_terms": "Nutzung",
        "nav_contact": "Kontakt",
        "eyebrow": "iOS · Apple Gesundheit · HealthKit",
        "h1": "Deine Energie und deine Erholung.",
        "lead": "Jeden Morgen siehst du deine Energie, wie du geschlafen hast, deinen Stress und den Zustand deiner Muskeln. Laufen, Fitnessstudio, Radfahren, Schwimmen: LifeNex liest deine Trainings aus Health. Der ideale Begleiter für die Apple Watch.",
        "cta_store": "Im App Store laden",
        "cta_see": "App entdecken",
        "video_id": "BMpx37XDeQU",
        "food_h2": "Ernährung und Sport",
        "food_sub": "Fotografiere deinen Teller: LifeNex schätzt Kalorien und Makros und zeigt dir deine Energiebilanz mit deinem Sport, auf iPhone und Apple Watch.",
        "food_short": "FW5NX6U_exA",
        "food_short_title": "Kalorien zählen mit einem Foto vom Teller (Short)",
        "v3d_h2": "Erlebe jede Route in 3D",
        "v3d_p": "Erstelle ein 3D-Video deiner Einheit und teile es: der Flug über die ganze Route oder die Highlights, mit Anstiegen, Abfahrten und den spektakulärsten Stellen.",
        "v3d_note": "Speichere es in Fotos oder teile es mit einem Tippen.",
        "video_h2": "LifeNex in Aktion",
        "video_sub": "Die ganze App in drei Minuten: auf iPhone, Apple Watch Ultra und iPhone Duo.",
        "video_title": "LifeNex – Energie und Erholung mit der Apple Watch",
        "what_h2": "Vom Wert zur Einsicht",
        "what_sub": "Nicht nur ein Trainingstagebuch. Ein Werkzeug, um zu sehen, wie sich Leistung, Körper und zentrale Indikatoren verändern.",
        "features": [
            ("Heute auf einen Blick", "Jeden Morgen deine Energie im Moment, die Prognose für heute Abend und was du heute tun könntest, mit Energie für jede deiner Sportarten."),
            ("Jede Einheit analysieren", "Dauer, Distanz, Tempo, Geschwindigkeit, Kalorien, Höhenmeter, Herzfrequenz, Intensitätszonen und GPS-Karte. Und vergleiche zwei Einheiten auf derselben Strecke."),
            ("Stress, Schlaf und Tagebuch", "Dein Stress im Lauf des Tages, aus Puls und HRV; die letzte Nacht mit ihren Phasen; ein Tagebuch der letzten Tage, das Schlaf, Stress und Sport zusammenbringt."),
            ("Ein vollständiger Gesundheitsblick", "HF, Ruhepuls, HRV, VO₂ max, Blutdruck, Sauerstoff, Schlaf, Gewicht, BMI, Fett- und Magermasse, Schritte und Aktivität — an einem Ort."),
            ("Last und Körper", "Verfolge Dauer, Intensität, Volumen und Last über die Zeit. Behalte Gewicht, Fett- und Magermasse im Blick."),
            ("Ziele und intelligente Analyse", "Setze Ziele und folge dem Fortschritt. Die Analyse verbindet die letzten 30 Tage aus Training, Last, Körper, Herz, Bewegung und Erholung."),
        ],
        "show_h2": "Alles in einer App",
        "show_sub": "Heute, Metriken, Einheiten, Last, Ziele und Trends — gemacht, um vom Wert zur Bedeutung zu kommen.",
        "band_h2": "Sieh die Daten. Vergleiche sie. Analysiere sie. Folge deiner Entwicklung.",
        "band_p": "LifeNex bündelt, was Apple Gesundheit sammelt — und hilft dir, es zu lesen.",
        "band_cta": "Zum App Store",
        "app_langs": "In 10 Sprachen verfügbar",
        "band_points": ["Kostenlos laden", "Funktioniert mit dem Gerät deiner Wahl", "Deine Daten bleiben sicher in Apple Health"],
        "band_qr": "Mit dem iPhone scannen",
        "alt": [
            "LifeNex-Metriken",
            "Einheiten-Übersicht",
            "Zwei Einheiten vergleichen",
            "Trainingslast",
            "Trend mit KI",
            "Wochen-Mix der Einheiten",
            "Live-Einheitenvergleich",
            "3D-Satellitenflug",
        ],
    },
    "es": {
        "lang": "es",
        "title": "LifeNex Entreno y Recuperación — Energía, sueño y estrés",
        "desc": "Cada día, cuánta energía tienes, cómo dormiste, tu estrés y cómo se recuperan tus músculos. LifeNex lee tus entrenamientos de Apple Salud.",
        "nav_home": "Inicio",
        "nav_app": "App",
        "nav_privacy": "Privacidad",
        "nav_terms": "Términos",
        "nav_contact": "Contacto",
        "eyebrow": "iOS · Apple Salud · HealthKit",
        "h1": "Tu energía y tu recuperación.",
        "lead": "Cada mañana descubre cuánta energía tienes, cómo dormiste, tu estrés y cómo se recuperan tus músculos. Correr, gimnasio, bici, natación: LifeNex lee tus entrenamientos de Apple Salud. El compañero ideal para Apple Watch.",
        "cta_store": "Descargar en el App Store",
        "cta_see": "Explora la app",
        "video_id": "UGWl_lvVl6E",
        "v3d_h2": "Revive cada ruta en 3D",
        "v3d_p": "Crea el vídeo 3D de tu sesión y compártelo: el vuelo por toda la ruta o los mejores momentos, con subidas, bajadas y los puntos más espectaculares.",
        "v3d_note": "Guárdalo en Fotos o compártelo con un toque.",
        "video_h2": "Mira LifeNex en acción",
        "video_sub": "Toda la app en tres minutos, en inglés: en iPhone, Apple Watch Ultra y iPhone Duo.",
        "video_title": "LifeNex – Energy and recovery with Apple Watch",
        "what_h2": "Del dato a su significado",
        "what_sub": "No es solo un diario de entrenamientos. Es la herramienta para ver cómo cambian con el tiempo tu rendimiento, tu cuerpo y tus indicadores principales.",
        "features": [
            ("Hoy, de un vistazo", "Cada mañana tu energía del momento, la previsión para esta noche y lo que podrías hacer hoy, con la energía para cada uno de tus deportes."),
            ("Analiza cada entrenamiento", "Duración, distancia, ritmo, velocidad, calorías, desnivel, frecuencia cardiaca, zonas de intensidad y mapa GPS. Y compara dos sesiones en la misma ruta."),
            ("Estrés, sueño y diario", "Tu estrés a lo largo del día, a partir del pulso y la VFC; la noche anterior con sus fases; un diario de los últimos días que reúne sueño, estrés y deporte."),
            ("Una visión completa", "FC, FC en reposo, VFC, VO₂ máx., presión arterial, oxígeno, sueño, peso, IMC, masa grasa y magra, pasos y actividad, en un solo lugar."),
            ("Carga y cuerpo", "Sigue duración, intensidad, volumen y carga en el tiempo. Controla peso, masa grasa y magra en tu historial."),
            ("Objetivos y análisis inteligente", "Fija objetivos y sigue tu progreso. El análisis relaciona los últimos 30 días de entrenamiento, carga, cuerpo, corazón, movimiento y recuperación."),
        ],
        "show_h2": "Todo en una sola app",
        "show_sub": "Hoy, Métricas, Sesiones, Carga, Objetivos y Tendencias: pensada para pasar del dato a lo que significa.",
        "band_h2": "Mira los datos. Compáralos. Analízalos. Sigue tu evolución.",
        "band_p": "LifeNex reúne lo que recoge Apple Salud y te ayuda a leerlo.",
        "band_cta": "Ir al App Store",
        "app_langs": "Disponible en 10 idiomas",
        "band_points": ["Descarga gratuita", "Funciona con el dispositivo que prefieras", "Tus datos siguen seguros en Salud"],
        "band_qr": "Escanea con tu iPhone",
        "alt": [
            "Pantalla Métricas de LifeNex",
            "Pantalla Sesiones",
            "Comparar dos sesiones",
            "Pantalla Carga",
            "Pantalla Tendencias con IA",
            "Mezcla semanal de sesiones",
            "Comparación de sesiones en directo",
            "Vuelo Satélite 3D",
        ],
    },
}

# Immagini App Store 1.2.8 (pubblicazione/Marketing/build_v3.py, galleria blu del 19 dic 2026; l'Energia sempre per prima).
STORE_SHOTS = {
    "it": [
        ('Quanta energia hai oggi', 'Per ogni sport, dal tuo Apple Watch.'),
        ('Quali muscoli sono pronti', 'Il recupero di ogni muscolo, dopo ogni allenamento.'),
        ('Il tuo bilancio energetico', 'Fotografa il pasto: assunte e bruciate, ogni giorno.'),
        ('Stress e sonno dal tuo Apple Watch', 'Ogni mattina vedi come hai dormito e come stai.'),
        ('Rivivi ogni percorso in 3D', 'Il tuo allenamento sul paesaggio vero, anche in video. Con Plus.'),
        ('Sfida il te stesso di ieri', 'Due sessioni sullo stesso percorso, fianco a fianco.'),
        ('Allenati con equilibrio', 'Il carico di ogni settimana, confrontato con il tuo ritmo.'),
        ('Tutta la tua salute, in un posto', "Cuore, VO₂ max, sonno, peso e altro, con l'andamento nel tempo."),
        ('I tuoi trend, in parole semplici', "Con l'analisi AI di Plus e Max, anche gli ultimi 30 giorni spiegati."),
        ('I tuoi dati restano tuoi', 'LifeNex legge Salute direttamente sul tuo iPhone.'),
    ],
    "en": [
        ('How much energy you have today', 'For every sport, from your Apple Watch.'),
        ('Which muscles are ready', 'Recovery for every muscle, after every workout.'),
        ('Your energy balance', 'Snap your meal: calories eaten and burned, every day.'),
        ('Stress and sleep from your Apple Watch', 'Every morning, see how you slept and how you feel.'),
        ('Relive every route in 3D', 'Your workout on the real landscape, also as a video. With Plus.'),
        ('Race your past self', 'Two sessions on the same route, side by side.'),
        ('Train in balance', 'Your load every week, compared with your usual rhythm.'),
        ('All your health, in one place', 'Heart, VO₂ max, sleep, weight and more, with trends over time.'),
        ('Your trends, in plain words', 'With Plus and Max AI analysis, your last 30 days explained too.'),
        ('Your data stays yours', 'LifeNex reads Health right on your iPhone.'),
    ],
    "fr": [
        ('Votre énergie du jour', 'Pour chaque sport, depuis votre Apple Watch.'),
        ('Quels muscles sont prêts', 'La récupération de chaque muscle, après chaque entraînement.'),
        ('Votre bilan énergétique', 'Photographiez votre repas : calories consommées et brûlées, chaque jour.'),
        ('Stress et sommeil depuis votre Apple Watch', 'Chaque matin, voyez votre sommeil et comment vous allez.'),
        ('Revivez chaque parcours en 3D', 'Votre entraînement sur le vrai paysage, aussi en vidéo. Avec Plus.'),
        ('Défiez la personne que vous étiez hier', 'Deux séances sur le même parcours, côte à côte.'),
        ('Entraînez-vous avec équilibre', 'La charge de chaque semaine, comparée à votre rythme habituel.'),
        ('Toute votre santé, au même endroit', 'Cœur, VO₂ max, sommeil, poids et plus, avec leur évolution dans le temps.'),
        ('Vos tendances, en mots simples', "Avec l'analyse IA de Plus et Max, vos 30 derniers jours expliqués."),
        ('Vos données restent à vous', 'LifeNex lit Santé directement sur votre iPhone.'),
    ],
    "de": [
        ('Wie viel Energie du heute hast', 'Für jeden Sport, von deiner Apple Watch.'),
        ('Welche Muskeln bereit sind', 'Die Erholung jedes Muskels, nach jedem Training.'),
        ('Deine Energiebilanz', 'Fotografiere dein Essen: aufgenommene und verbrannte Kalorien, jeden Tag.'),
        ('Stress und Schlaf von deiner Apple Watch', 'Jeden Morgen siehst du, wie du geschlafen hast und wie es dir geht.'),
        ('Erlebe jede Strecke in 3D', 'Dein Training in der echten Landschaft, auch als Video. Mit Plus.'),
        ('Fordere dein gestriges Ich heraus', 'Zwei Einheiten auf derselben Strecke, Seite an Seite.'),
        ('Trainiere im Gleichgewicht', 'Deine Belastung jeder Woche, verglichen mit deinem Rhythmus.'),
        ('Deine ganze Gesundheit an einem Ort', 'Herz, VO₂max, Schlaf, Gewicht und mehr, mit dem Verlauf über die Zeit.'),
        ('Deine Trends, in einfachen Worten', 'Mit der KI-Analyse von Plus und Max auch die letzten 30 Tage erklärt.'),
        ('Deine Daten bleiben deine', 'LifeNex liest Health direkt auf deinem iPhone.'),
    ],
    "es": [
        ('Cuánta energía tienes hoy', 'Para cada deporte, desde tu Apple Watch.'),
        ('Qué músculos están listos', 'La recuperación de cada músculo, después de cada entrenamiento.'),
        ('Tu balance energético', 'Fotografía tu comida: calorías ingeridas y quemadas, cada día.'),
        ('Estrés y sueño desde tu Apple Watch', 'Cada mañana ves cómo dormiste y cómo estás.'),
        ('Revive cada ruta en 3D', 'Tu entrenamiento sobre el paisaje real, también en vídeo. Con Plus.'),
        ('Supera a tu yo de ayer', 'Dos sesiones en la misma ruta, una al lado de la otra.'),
        ('Entrena con equilibrio', 'La carga de cada semana, comparada con tu ritmo habitual.'),
        ('Toda tu salud, en un solo lugar', 'Corazón, VO₂ máx., sueño, peso y más, con su evolución en el tiempo.'),
        ('Tus tendencias, en palabras sencillas', 'Con el análisis IA de Plus y Max, también tus últimos 30 días explicados.'),
        ('Tus datos son tuyos', 'LifeNex lee Salud directamente en tu iPhone.'),
    ],
}


HOME_PATH = {"it": ".", "en": "en", "fr": "fr", "de": "de", "es": "es"}
PREFIX = {"it": "", "en": "../", "fr": "../", "de": "../", "es": "../"}
SHOT_PREFIX = {"it": "it", "en": "en", "fr": "fr", "de": "de", "es": "es"}
APP_LANGUAGES = "Italiano · English · Français · Deutsch · Español · Português · Nederlands · 日本語 · 한국어 · 繁體中文"

ASSET = {"it": "assets/", "en": "../assets/", "fr": "../assets/", "de": "../assets/", "es": "../assets/"}
CSS = {"it": "styles.css", "en": "../styles.css", "fr": "../styles.css", "de": "../styles.css", "es": "../styles.css"}
HOME_HREF = {"it": "./", "en": "./", "fr": "./", "de": "./", "es": "./"}
PRIVACY_HREF = {"it": "privacy/", "en": "privacy/", "fr": "privacy/", "de": "privacy/", "es": "privacy/"}
ROOT_HOME = {"it": "./", "en": "../", "fr": "../", "de": "../", "es": "../"}


def lang_switch(active: str, base: str) -> str:
    # base is path prefix to site root from current page ("" or "../")
    it_href = f"{base}" if base else "./"
    if it_href == "":
        it_href = "./"
    links = [
        ("it", it_href if base == "" else f"{base}", "IT"),
        ("en", f"{base}en/", "EN"),
        ("fr", f"{base}fr/", "FR"),
        ("de", f"{base}de/", "DE"),
        ("es", f"{base}es/", "ES"),
    ]
    # From non-IT home, IT should be ../
    if base == "../":
        links[0] = ("it", "../", "IT")
    parts = []
    for code, href, label in links:
        cls = ' class="active"' if code == active else ""
        parts.append(f'<a href="{href}"{cls}>{label}</a>')
    return '<div class="lang-switch" aria-label="Language">' + "".join(parts) + "</div>"


SITE_URL = "https://lifenex.it"
LANGS = ("it", "en", "fr", "de", "es")
PAGE_SUFFIX = {"home": "", "privacy": "privacy/", "terms": "terms/"}


APP_STORE_ID = "6804388724"
APP_STORE_URL = "https://apps.apple.com/app/id6804388724"
# Pagina prodotto «Alimentazione» in App Store: il link resta lo stesso quando Apple approva una versione nuova.
FOOD_STORE_URL = APP_STORE_URL + "?ppid=02189a7f-ba31-4227-adde-7d5b476926b1"
OG_LOCALE = {"it": "it_IT", "en": "en_US", "fr": "fr_FR", "de": "de_DE", "es": "es_ES"}


def page_url(lang: str, page: str) -> str:
    """URL assoluto di una pagina, es. https://lifenex.it/en/privacy/."""
    return SITE_URL + "/" + ("" if lang == "it" else f"{lang}/") + PAGE_SUFFIX[page]


def seo_home_head(lang: str, c: dict) -> str:
    """Anteprime di condivisione, banner App Store di Safari e dati strutturati dell'app."""
    import json
    url = page_url(lang, "home")
    image = f"{SITE_URL}/assets/og/lifenex-{lang}.jpg?v=2"
    data = {
        "@context": "https://schema.org",
        "@type": "MobileApplication",
        "name": "LifeNex",
        "url": url,
        "description": c["desc"],
        "inLanguage": lang,
        "operatingSystem": "iOS",
        "applicationCategory": "HealthApplication",
        "image": image,
        "installUrl": APP_STORE_URL,
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
        "author": {"@type": "Person", "name": "Stefano Toncelli"},
    }
    alternates = "\n".join(
        f'  <meta property="og:locale:alternate" content="{OG_LOCALE[code]}">' for code in LANGS if code != lang
    )
    return f"""  <meta name="apple-itunes-app" content="app-id={APP_STORE_ID}">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="LifeNex">
  <meta property="og:url" content="{url}">
  <meta property="og:title" content="{c['title']}">
  <meta property="og:description" content="{c['desc']}">
  <meta property="og:image" content="{image}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:locale" content="{OG_LOCALE[lang]}">
{alternates}
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{c['title']}">
  <meta name="twitter:description" content="{c['desc']}">
  <meta name="twitter:image" content="{image}">
  <script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>"""


def lang_head(lang: str, page: str) -> str:
    """hreflang links + automatic language detection.

    Only the Italian pages (site root) redirect: a visitor whose browser is
    in English, French or German is sent to that version; any other browser
    language gets English. A choice made with the IT/EN/FR/DE/ES switch is
    remembered and wins over the browser language. The /en/, /fr/, /de/ and /es/
    pages never redirect, so links to them always open as shared.
    """
    suffix = PAGE_SUFFIX[page]
    links = []
    for code in LANGS:
        path = "/" + ("" if code == "it" else f"{code}/") + suffix
        links.append(f'  <link rel="alternate" hreflang="{code}" href="{SITE_URL}{path}">')
    links.append(f'  <link rel="alternate" hreflang="x-default" href="{SITE_URL}/{suffix}">')
    links.insert(0, f'  <link rel="canonical" href="{page_url(lang, page)}">')
    up = "" if page == "home" else "../"
    targets = ",".join(f'{code}:"{up}{code}/{suffix}"' for code in LANGS if code != "it")
    script = (
        "  <script>\n"
        "  (function () {\n"
        '    var K = "lifenex-lang", L = [' + ", ".join(f'"{code}"' for code in LANGS) + '];\n'
        '    document.addEventListener("click", function (e) {\n'
        '      var a = e.target.closest && e.target.closest(".lang-switch a");\n'
        "      if (a) { try { localStorage.setItem(K, a.textContent.trim().toLowerCase()); } catch (x) {} }\n"
        "    });\n"
        + ("    return;\n" if lang != "it" else
           f"    var T = {{{targets}}};\n"
           "    if (/bot|crawl|spider|slurp|lighthouse/i.test(navigator.userAgent)) return;\n"
           "    var p = null;\n"
           "    try { p = localStorage.getItem(K); } catch (x) {}\n"
           "    if (L.indexOf(p) < 0) {\n"
           '      p = "en";\n'
           '      var ls = navigator.languages && navigator.languages.length ? navigator.languages : [navigator.language || ""];\n'
           "      for (var i = 0; i < ls.length; i++) {\n"
           '        var c = String(ls[i] || "").slice(0, 2).toLowerCase();\n'
           "        if (L.indexOf(c) >= 0) { p = c; break; }\n"
           "      }\n"
           "    }\n"
           "    if (T[p]) location.replace(T[p] + location.search + location.hash);\n")
        + "  })();\n"
        "  </script>"
    )
    return "\n".join(links) + "\n" + script


def shots_html(lang: str) -> str:
    a = ASSET[lang]
    prefix = SHOT_PREFIX[lang]
    blocks = []
    for i, (title, body) in enumerate(STORE_SHOTS[lang], start=1):
        src = f"{a}store/{prefix}-{i}.jpg?v=5"
        blocks.append(
            f"""        <figure class="shot">
          <a class="shot-frame" href="{src}"><img src="{src}" alt="{title}" loading="lazy"></a>
          <figcaption><strong>{title}</strong><span>{body}</span></figcaption>
        </figure>"""
        )
    return "\n".join(blocks)



def features_html(lang: str) -> str:
    blocks = []
    for title, body in COPY[lang]["features"]:
        blocks.append(
            f"""        <article class="card">
          <h3>{title}</h3>
          <p>{body}</p>
        </article>"""
        )
    return "\n".join(blocks)


def food_video_html(c: dict, lang: str) -> str:
    """Sezione «Alimentazione e sport» (22 dic 2026): in italiano il video lungo, largo come quello del giro;
    in inglese e tedesco lo Short verticale. Senza video nella lingua, niente sezione."""
    vid = c.get("food_long") or c.get("food_short")
    if not vid:
        return ""
    title = c["food_long_title"] if c.get("food_long") else c["food_short_title"]
    frame = "video-frame" if c.get("food_long") else "video-frame video-short"
    wrap_open, wrap_close = ("", "") if c.get("food_long") else ('      <div class="food-videos only-short">\n', '      </div>\n')
    return f"""
  <section class="section video-section" id="alimentazione">
    <div class="section-inner">
      <h2>{c['food_h2']}</h2>
      <p class="sub">{c['food_sub']}</p>
{wrap_open}      <div class="{frame}">
        <iframe src="https://www.youtube-nocookie.com/embed/{vid}?rel=0" title="{title}" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
      </div>
{wrap_close}      <p class="{'food-store' if c.get('food_long') else 'food-store centered'}">
        <a class="store-badge" href="{FOOD_STORE_URL}" rel="noopener noreferrer">
          <img src="{ASSET[lang]}badges/app-store-{lang}.svg?v=2" alt="{c['cta_store']}" height="48" width="144">
        </a>
      </p>
    </div>
  </section>
"""


def home_html(lang: str) -> str:
    c = COPY[lang]
    base = PREFIX[lang] if lang != "it" else ""
    if lang == "it":
        base_for_lang = "./"
        # for IT root, links to en/ fr/ de/ are relative without ../
        switch = lang_switch("it", "")
    else:
        switch = lang_switch(lang, "../")
    a = ASSET[lang]
    lightbox_js = "lightbox.js" if lang == "it" else "../lightbox.js"
    close_label = {"it": "Chiudi", "en": "Close", "fr": "Fermer", "de": "Schließen", "es": "Cerrar"}[lang]
    return f"""<!DOCTYPE html>
<html lang="{c['lang']}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{c['desc']}">
  <title>{c['title']}</title>
  <link rel="icon" href="{a}app-icon.png" type="image/png">
  <link rel="apple-touch-icon" href="{a}apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;600;700&family=Syne:wght@600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{CSS[lang]}?v=34">
{seo_home_head(lang, c)}
{lang_head(lang, "home")}
</head>
<body>
  <header class="site-header">
    <div class="header-inner">
      <a class="brand" href="{HOME_HREF[lang]}">
        <img src="{a}app-icon.png" alt="" width="36" height="36">
        LifeNex
      </a>
      <div class="header-right">
        <nav class="nav-links" aria-label="Main">
          <a href="{HOME_HREF[lang]}">{c['nav_home']}</a>
          <a href="#app">{c['nav_app']}</a>
          <a href="{PRIVACY_HREF[lang]}">{c['nav_privacy']}</a>
          <a href="terms/">{c['nav_terms']}</a>
          <a href="mailto:support@lifenex.it">{c['nav_contact']}</a>
        </nav>
        {switch}
      </div>
    </div>
  </header>

  <section class="hero">
    <div class="hero-inner">
      <div class="hero-copy">
        <p class="eyebrow">{c['eyebrow']}</p>
        <p class="brand-hero">LifeNex</p>
        <h1>{c['h1']}</h1>
        <p class="lead">{c['lead']}</p>
        <div class="cta-row">
          <a class="store-badge" href="https://apps.apple.com/it/app/lifenex-salute-e-fitness/id6804388724" rel="noopener noreferrer">
            <img src="{a}badges/app-store-{lang}.svg?v=2" alt="{c['cta_store']}" height="40" width="120">
          </a>
          <a class="btn btn-ghost" href="#app">{c['cta_see']}</a>
        </div>
        <p class="app-langs"><strong>{c['app_langs']}</strong> <span lang="mul">{APP_LANGUAGES}</span></p>
      </div>
      <div class="hero-phones" aria-hidden="true">
        <div class="phone phone-left"><img src="{a}screenshots/{SHOT_PREFIX[lang]}-movimento.png?v=2" alt=""></div>
        <div class="phone phone-main"><img src="{a}screenshots/{SHOT_PREFIX[lang]}-oggi.png?v=3" alt=""></div>
        <div class="phone phone-right"><img src="{a}screenshots/{SHOT_PREFIX[lang]}-muscoli.png?v=1" alt=""></div>
      </div>
    </div>
  </section>

  <section class="section video-section" id="video">
    <div class="section-inner">
      <h2>{c['video_h2']}</h2>
      <p class="sub">{c['video_sub']}</p>
      <div class="video-frame">
        <iframe src="https://www.youtube-nocookie.com/embed/{c['video_id']}?rel=0" title="{c['video_title']}" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
      </div>
    </div>
  </section>
{food_video_html(c, lang)}
  <section class="section">
    <div class="section-inner">
      <h2>{c['what_h2']}</h2>
      <p class="sub">{c['what_sub']}</p>
      <div class="grid-features">
{features_html(lang)}
      </div>
    </div>
  </section>

  <section class="section showcase" id="app">
    <div class="section-inner">
      <h2>{c['show_h2']}</h2>
      <p class="sub">{c['show_sub']}</p>
      <div class="shot-grid">
{shots_html(lang)}
      </div>
    </div>
  </section>

  <div class="cta-band">
    <div class="cta-band-copy">
      <h2>{c['band_h2']}</h2>
      <p>{c['band_p']}</p>
      <ul class="cta-band-points">
        {"".join(f"<li>{point}</li>" for point in c['band_points'])}
      </ul>
      <div class="cta-band-get">
        <a class="store-badge" href="https://apps.apple.com/it/app/lifenex-salute-e-fitness/id6804388724" rel="noopener noreferrer">
          <img src="{a}badges/app-store-{lang}.svg?v=2" alt="{c['band_cta']}" height="56" width="168">
        </a>
        <figure class="cta-band-qr">
          <img src="{a}app-store-qr.svg" alt="" width="92" height="92">
          <figcaption>{c['band_qr']}</figcaption>
        </figure>
      </div>
    </div>
    <figure class="cta-band-video">
      <video src="{a}video/highlights-{SHOT_PREFIX[lang]}.mp4" poster="{a}video/highlights-{SHOT_PREFIX[lang]}.jpg" autoplay muted loop playsinline preload="metadata" aria-label="{c['v3d_h2']}"></video>
      <figcaption>{c['v3d_h2']}</figcaption>
    </figure>
  </div>

  <footer class="site-footer">
    <div class="footer-inner">
      <span>© 2026 LifeNex</span>
      <span>
        <a href="{PRIVACY_HREF[lang]}">{c['nav_privacy']}</a> ·
        <a href="terms/">{c['nav_terms']}</a> ·
        <a href="mailto:support@lifenex.it">support@lifenex.it</a>
      </span>
    </div>
  </footer>

  <div id="lightbox" class="lightbox" style="display:none" aria-hidden="true" role="dialog" aria-modal="true" aria-label="Screenshot">
    <div class="lightbox-dialog">
      <button type="button" class="lightbox-close" aria-label="{close_label}">&times;</button>
      <img class="lightbox-img" alt="">
    </div>
  </div>
  <script src="{lightbox_js}?v=2" defer></script>
</body>
</html>
"""


PRIVACY = {
    "it": {
        "title": "Privacy — LifeNex",
        "h1": "Informativa sulla privacy",
        "meta": 'Titolare: Stefano Toncelli · Contatto: <a href="mailto:support@lifenex.it">support@lifenex.it</a><br>Ultimo aggiornamento: 25 dicembre 2026',
        "nav": "Privacy",
        "contact": "Contatti",
        "back": "Torna alla home",
        "body": """
    <p>LifeNex è un’app iOS che ti aiuta a osservare l’evoluzione dei dati già presenti in Apple Salute e a restare motivato verso i tuoi obiettivi. Non è un dispositivo medico, non diagnostica e non prescrive intensità o terapie.</p>
    <h2>Dati che l’app legge</h2>
    <p>Con il tuo consenso, LifeNex <strong>legge</strong> da Salute (HealthKit), in sola lettura:</p>
    <ul>
      <li>attività (passi, energie, minuti esercizio, distanza)</li>
      <li>sessioni (allenamenti, percorso GPS se presente, sforzo, frequenza cardiaca di sessione)</li>
      <li>cardio (FC, FC a riposo, HRV, VO₂ max)</li>
      <li>corpo (peso, altezza, BMI, massa grassa e magra)</li>
      <li>sonno e, se presenti in Salute, vitali come pressione, saturazione e temperatura del polso durante il sonno</li>
      <li>dinamiche di corsa e cammino, se le scrive il tuo dispositivo</li>
    </ul>
    <p>LifeNex <strong>non scrive</strong> e <strong>non modifica</strong> i dati in Salute.</p>
    <h2>Dove vengono trattati</h2>
    <p>I dati di Salute restano <strong>sul tuo iPhone</strong> (archivio locale). Non c’è un account LifeNex obbligatorio.</p>
    <p><strong>Analisi intelligente con AI (opzionale):</strong> solo se attivi il consenso «Lettura intelligente» in Preferenze e chiedi tu una lettura (Genera / Aggiorna), LifeNex invia <strong>riassunti numerici già calcolati in app</strong> (medie, conteggi, confronti, tipi di allenamento), se registri i pasti i loro <strong>totali stimati</strong> (calorie, proteine, carboidrati e grassi dei giorni registrati per intero e dei pasti nelle ore prima della sessione analizzata) e, se li hai indicati, lo stato dei tuoi muscoli sulla mappa (fatica, indolenzimento, infortunio) per preparare il testo. Non partono tracciati GPS, foto (nemmeno quelle dei piatti), nomi dei piatti né la cronologia grezza di Salute. Puoi revocare il consenso in qualsiasi momento.</p>
    <p>Questi riassunti sono trattati da:</p>
    <ul>
      <li><strong>il nostro server</strong> (regione Unione Europea), che inoltra la richiesta e conta le analisi usate: non conserva i riassunti né i testi generati;</li>
      <li><strong>un fornitore esterno di intelligenza artificiale</strong>, che genera il testo per nostro conto. Riceve solo il testo dei riassunti, senza identificativi dell’abbonamento o del dispositivo. Non usa questi dati per addestrare i propri modelli e può conservarli per un periodo limitato (fino a 30 giorni) solo per prevenire abusi. Opera come responsabile del trattamento. I dati possono essere trattati fuori dallo Spazio Economico Europeo, anche negli Stati Uniti, sulla base di clausole contrattuali standard o di una decisione di adeguatezza.</li>
    </ul>
    <p>Le letture generate restano salvate sul tuo iPhone e, se iCloud è attivo, nel tuo iCloud privato (vedi sotto).</p>
    <p><strong>Alimentazione (stima dei pasti):</strong> quando chiedi la stima di un pasto, LifeNex invia solo quello che scegli tu in quel momento: la <strong>foto del piatto</strong>, la <strong>foto dell’etichetta</strong> oppure la <strong>descrizione</strong> che scrivi, insieme al tipo di pasto. La richiesta passa dal nostro server (regione Unione Europea), che conta le stime usate e non ne conserva il contenuto, e arriva a un <strong>fornitore esterno di intelligenza artificiale</strong> che, per nostro conto, riconosce gli alimenti e stima quantità e valori nutrizionali, alle stesse condizioni descritte sopra (niente addestramento, conservazione limitata solo per prevenire abusi, possibile trattamento fuori dallo Spazio Economico Europeo con le stesse garanzie). Le stime sono indicative e non sostituiscono il parere di un medico o di un nutrizionista. Puoi anche registrare i pasti a mano, senza inviare nulla.</p>
    <p><strong>Codice a barre:</strong> l’app cerca il prodotto in un <strong>database pubblico di alimenti</strong>, inviando solo il numero del codice.</p>
    <p>I pasti che registri, con le loro foto, restano sul tuo iPhone e, se iCloud è attivo, nel tuo iCloud privato. Alle letture con l’AI arrivano solo i totali descritti sopra, e solo quando le chiedi tu.</p>
    <p><strong>Chat (opzionale, dai 18 anni):</strong> se apri la chat e dai il tuo consenso esplicito, a ogni domanda LifeNex invia il testo della domanda, le ultime domande e risposte della stessa chat (fino a 6) e solo i dati che servono a rispondere, letti sul tuo iPhone: per esempio sonno, battito, HRV, allenamenti con il nome del luogo (mai le coordinate GPS), pasti registrati con i loro valori, peso, obiettivi e previsioni del meteo. Insieme partono la lingua dell’app, la data di oggi e, se è indicato in Salute, il sesso, per rispondere al maschile o al femminile. La richiesta passa dal nostro server (regione Unione Europea), che non conserva né la conversazione né i dati, e arriva al <strong>fornitore esterno di intelligenza artificiale</strong>, alle stesse condizioni descritte sopra (niente addestramento, conservazione fino a 30 giorni solo per prevenire abusi, possibile trattamento fuori dallo Spazio Economico Europeo con le stesse garanzie). Le chat restano salvate solo sul dispositivo su cui le scrivi. Se usi «Segnala» su una risposta, riceviamo solo quella domanda e quella risposta e le cancelliamo dopo 6 mesi. Puoi ritirare il consenso quando vuoi dalle impostazioni della chat.</p>
    <p><strong>Meteo (opzionale):</strong> solo se accendi la card Meteo in Oggi e consenti la posizione, l’app usa la tua <strong>posizione</strong>, solo mentre la usi, per mostrarti il nome del posto in cui sei, e ne invia ad Apple (servizio Apple Meteo, WeatherKit) una versione arrotondata a circa 1 km per avere il meteo della zona. Non la salviamo sul nostro server e non la colleghiamo a te; sul telefono resta solo l’ultimo meteo scaricato. Puoi spegnere la card o revocare la posizione in Impostazioni → Privacy → Localizzazione.</p>
    <p><strong>Mappe e rilievo:</strong> per mostrare i percorsi l’app scarica le immagini della mappa da Apple Mappe e, nelle viste 3D, le quote del terreno della zona da un servizio pubblico di dati sul terreno. Queste richieste indicano solo l’area di mappa da scaricare (riquadri di alcuni chilometri), non il tracciato GPS, i tempi o altri dati di Salute, e non sono collegate a te; come per qualsiasi sito web, il fornitore vede l’indirizzo IP della connessione. Le quote scaricate restano in cache sul tuo iPhone.</p>
    <p><strong>iCloud (sincronizzazione tra i tuoi dispositivi):</strong> se iCloud è attivo, le letture AI salvate, i pasti che registri con i preferiti e i tuoi alimenti, i tuoi obiettivi, i valori che indichi sulla mappa dei muscoli (fatica, indolenzimento, infortunio) e alcune preferenze (zone cardiache, disposizione della dashboard, lingua, consenso alla lettura intelligente) vengono copiati nel <strong>tuo iCloud privato</strong>, così li ritrovi su iPhone e iPad con lo stesso Apple ID. Sono conservati da Apple nel tuo account: noi non possiamo leggerli. I dati di Salute non passano da qui: li sincronizza Apple Salute.</p>
    <h2>Cosa non facciamo</h2>
    <ul><li>non vendiamo i tuoi dati</li><li>non usiamo i dati Salute per pubblicità o tracking tra app</li><li>non condividiamo dati sanitari con terze parti a scopo commerciale</li></ul>
    <h2>Conservazione e cancellazione</h2>
    <p>I dati restano sul dispositivo finché l’app è installata. Per cancellarli: elimina LifeNex e, in Impostazioni → Salute → Accesso app e dati, revoca l’accesso. La copia in iCloud si elimina da Impostazioni → [il tuo nome] → iCloud → Gestisci spazio → LifeNex.</p>
    <p>Sul nostro server non ci sono <strong>dati di salute</strong>, a parte il numero totale di allenamenti importati da Salute, se da Salute arrivano misure (solo sì o no) e da quanti giorni hai dati e allenamenti in Salute (solo il numero di giorni), senza valori. Restano solo:</p>
    <ul>
      <li>i contatori delle analisi AI, legati all’abbonamento Apple;</li>
      <li>i contatori dell’alimentazione (quante stime hai usato nel mese o nel ciclo dell’abbonamento, mai foto, testi o valori dei pasti), legati all’abbonamento Apple oppure a un codice anonimo ricavato dal tuo account iCloud, da cui non si risale all’account (senza iCloud, al dispositivo), insieme all’identificativo casuale del dispositivo che le ha chieste;</li>
      <li>per la chat, un conto legato al codice anonimo del tuo account Apple: quante domande gratuite hai usato, il credito comprato e quanto ne resta, e per ogni domanda solo i token usati e il costo, mai il testo della domanda o della risposta; per i pacchetti comprati, l’identificativo della transazione Apple, il prodotto, il prezzo e il paese dello store;</li>
      <li>un identificativo casuale del dispositivo, il suo token per le notifiche e un’impronta non reversibile del codice che Apple assegna al download;</li>
      <li>dati tecnici del dispositivo: modello, versione di iOS e dell’app, paese dello store, se è abbinato un Apple Watch e i modelli degli orologi che registrano il battito in Salute (solo marca e modello, mai le misure);</li>
      <li>date di apertura, quando e quante volte usi pagine, funzioni e grafici, anche per tipo di sport, mai i valori, e quali messaggi dell’app hai visto;</li>
      <li>se rispondi a un questionario nell’app, le risposte che scegli e il testo che scrivi (fino a 300 caratteri). Ti chiediamo di non scriverci dati personali o di salute.</li>
    </ul>
    <p>Servono per l’assistenza e le statistiche d’uso, compreso sapere se l’app è ancora installata. Non contengono nome, email o Apple ID, non vengono condivisi con terzi né usati per il tracciamento. Li cancelliamo automaticamente dopo 24 mesi senza utilizzo. Per farli cancellare prima scrivi al contatto qui sotto.</p>
    <h2>Basi legali</h2>
    <ul>
      <li><strong>Funzioni e abbonamento:</strong> il contratto con te.</li>
      <li><strong>Assistenza e statistiche d’uso:</strong> il nostro legittimo interesse a far funzionare e migliorare l’app; puoi opporti.</li>
      <li><strong>Analisi intelligente con AI:</strong> il tuo consenso esplicito, anche per i dati sulla salute, che puoi revocare in Preferenze.</li>
      <li><strong>Stima dei pasti:</strong> il tuo consenso esplicito, che dai la prima volta che chiedi una stima e poi ogni volta che invii una foto o una descrizione.</li>
          <li><strong>Chat:</strong> il tuo consenso esplicito, anche per i dati sulla salute, che dai prima di usarla e puoi ritirare dalle impostazioni della chat. Per il pacchetto di domande: il contratto con te.</li>
    </ul>

    <h2>I tuoi diritti</h2>
    <p>Puoi chiedere l’accesso ai tuoi dati, la rettifica, la cancellazione, la limitazione e la portabilità, opporti al trattamento e revocare il consenso, scrivendo a <a href="mailto:support@lifenex.it">support@lifenex.it</a>. Puoi anche fare reclamo al Garante per la protezione dei dati personali o all’autorità del tuo paese.</p>

    <h2>Permessi</h2>
    <p>Puoi rifiutare o revocare i permessi Salute in qualsiasi momento. Senza permessi l’app funziona in modo limitato. La posizione si chiede solo per la card Meteo: senza, la card non compare. La fotocamera si chiede solo quando fotografi un pasto, un’etichetta o un codice a barre: senza, puoi scegliere una foto dalla libreria o scrivere il pasto.</p>
    <h2>Minori</h2>
    <p>LifeNex non è destinata a bambini. Non raccogliamo consapevolmente dati di minori. La chat è riservata a chi ha almeno 18 anni.</p>
    <h2>Abbonamenti</h2>
    <p>Gli abbonamenti Plus e Max sono gestiti da Apple tramite l’App Store. LifeNex legge lo stato dell’abbonamento per sbloccare funzioni e quote di analisi intelligente e invia al nostro server la prova d’acquisto firmata da Apple (identificativo della transazione, prodotto, date) per verificare l’abbonamento e contare le analisi. LifeNex non riceve né conserva dati di pagamento.</p>
    <p>Il <strong>pacchetto di domande della chat</strong> è un acquisto singolo, senza rinnovo, gestito da Apple. Per aggiungere il credito l’app invia al nostro server la prova d’acquisto firmata da Apple (identificativo della transazione, prodotto, prezzo e paese dello store); se Apple rimborsa l’acquisto, il credito del pacchetto viene tolto.</p>
    <h2>Modifiche</h2>
    <p>Se cambierà il modo in cui trattiamo i dati, aggiorneremo questa pagina <strong>prima</strong> che la modifica arrivi nell’app.</p>
    <p>Per domande: <a href="mailto:support@lifenex.it">support@lifenex.it</a></p>
""",
    },
    "en": {
        "title": "Privacy — LifeNex",
        "h1": "Privacy policy",
        "meta": 'Controller: Stefano Toncelli · Contact: <a href="mailto:support@lifenex.it">support@lifenex.it</a><br>Last updated: 25 December 2026',
        "nav": "Privacy",
        "contact": "Contact",
        "back": "Back to home",
        "body": """
    <p>LifeNex is an iOS app that helps you observe how the data already in Apple Health evolves and stay motivated toward goals you choose. It is not a medical device, does not diagnose, and does not prescribe intensity or therapy.</p>
    <h2>Data the app reads</h2>
    <p>With your consent, LifeNex <strong>reads</strong> from Health (HealthKit), read-only:</p>
    <ul>
      <li>activity (steps, energy, exercise minutes, distance)</li>
      <li>workouts (sessions, GPS route if present, effort, session heart rate)</li>
      <li>cardio (HR, resting HR, HRV, VO₂ max)</li>
      <li>body (weight, height, BMI, body fat and lean mass)</li>
      <li>sleep and, if present in Health, vitals such as blood pressure, oxygen saturation and sleeping wrist temperature</li>
      <li>running and walking dynamics, if written by your device</li>
    </ul>
    <p>LifeNex does <strong>not write</strong> or <strong>modify</strong> Health data.</p>
    <h2>Where data is processed</h2>
    <p>Health data stays <strong>on your iPhone</strong> (local storage). There is no mandatory LifeNex account.</p>
    <p><strong>Optional AI analysis:</strong> only if you turn on the «Smart reading» consent in Settings and request a reading yourself (Generate / Update), LifeNex sends <strong>numeric summaries already computed in the app</strong> (averages, counts, comparisons, workout types), if you log meals their <strong>estimated totals</strong> (calories, protein, carbohydrates and fat of fully logged days and of the meals in the hours before the session being analysed) and, if you reported them, the state of your muscles on the map (fatigue, soreness, injury) to prepare the text. GPS tracks, photos (meal photos included), dish names and raw Health history are never sent. You can withdraw consent at any time.</p>
    <p>These summaries are processed by:</p>
    <ul>
      <li><strong>our server</strong> (European Union region), which forwards the request and counts the analyses used: it does not keep the summaries or the generated texts;</li>
      <li><strong>an external artificial intelligence provider</strong>, which generates the text on our behalf. It receives only the summary text, without subscription or device identifiers. It does not use this data to train its models and may keep it for a limited time (up to 30 days) only to prevent abuse. It acts as a data processor. Data may be processed outside the European Economic Area, including in the United States, on the basis of standard contractual clauses or an adequacy decision.</li>
    </ul>
    <p>Generated readings stay saved on your iPhone and, if iCloud is on, in your private iCloud (see below).</p>
    <p><strong>Nutrition (meal estimates):</strong> when you ask for a meal estimate, LifeNex sends only what you choose at that moment: the <strong>photo of your plate</strong>, the <strong>photo of the label</strong> or the <strong>description</strong> you write, together with the meal type. The request goes through our server (European Union region), which counts the estimates used and does not keep their content, to an <strong>external artificial intelligence provider</strong> that, on our behalf, recognises the foods and estimates quantities and nutritional values, under the same conditions described above (no training, limited retention only to prevent abuse, possible processing outside the European Economic Area with the same safeguards). Estimates are indicative and do not replace the advice of a doctor or a nutritionist. You can also log meals by hand, without sending anything.</p>
    <p><strong>Barcode:</strong> the app looks up the product in a <strong>public food database</strong>, sending only the barcode number.</p>
    <p>The meals you log, with their photos, stay on your iPhone and, if iCloud is on, in your private iCloud. AI readings receive only the totals described above, and only when you ask for them.</p>
    <p><strong>Chat (optional, 18+):</strong> if you open the chat and give your explicit consent, with each question LifeNex sends the text of the question, the latest questions and answers of the same chat (up to 6) and only the data needed to answer, read on your iPhone: for example sleep, heart rate, HRV, workouts with the place name (never GPS coordinates), logged meals with their values, weight, goals and the weather forecast. The app language, today’s date and, if set in Health, your sex (to address you correctly) are sent too. The request goes through our server (European Union region), which keeps neither the conversation nor the data, and reaches the <strong>external artificial intelligence provider</strong> under the same conditions described above (no training, retention up to 30 days only to prevent abuse, possible processing outside the European Economic Area with the same safeguards). Chats are saved only on the device where you write them. If you use “Report” on an answer, we receive only that question and that answer and delete them after 6 months. You can withdraw consent at any time from the chat settings.</p>
    <p><strong>Weather (optional):</strong> only if you turn on the Weather card in Today and allow location, the app uses your <strong>location</strong>, only while you use it, to show the name of the place you’re in, and sends Apple (Apple Weather service, WeatherKit) a version rounded to about 1 km to get the weather for your area. We do not store it on our server or link it to you; the phone keeps only the last weather downloaded. You can turn the card off or revoke location in Settings → Privacy → Location Services.</p>
    <p><strong>Maps and terrain:</strong> to show your routes the app downloads map imagery from Apple Maps and, in 3D views, terrain elevation for the area from a public terrain data service. These requests only specify the map area to download (tiles a few kilometres wide), not your GPS track, times or any other Health data, and they are not linked to you; as with any website, the provider sees the IP address of the connection. Downloaded elevation data stays cached on your iPhone.</p>
    <p><strong>iCloud (sync across your devices):</strong> if iCloud is on, saved AI readings, the meals you log with your favourites and your foods, your goals, the values you report on the muscle map (fatigue, soreness, injury) and some preferences (heart rate zones, dashboard layout, language, smart reading consent) are copied to <strong>your private iCloud</strong>, so you find them on iPhone and iPad with the same Apple ID. They are stored by Apple in your account: we cannot read them. Health data does not go through here: Apple Health syncs it.</p>
    <h2>What we do not do</h2>
    <ul><li>we do not sell your data</li><li>we do not use Health data for advertising or cross-app tracking</li><li>we do not share health data with third parties for commercial purposes</li></ul>
    <h2>Retention and deletion</h2>
    <p>Data stays on the device while the app is installed. To delete it, remove LifeNex and revoke access in Settings → Health → Data Access &amp; Devices. The iCloud copy can be deleted in Settings → [your name] → iCloud → Manage Account Storage → LifeNex.</p>
    <p>Our server holds no <strong>health data</strong>, apart from the total number of workouts imported from Health, whether any measurements arrive from Health (yes or no only) and for how many days you have had data and workouts in Health (the number of days only), with no values. It keeps only:</p>
    <ul>
      <li>AI analysis counters, linked to the Apple subscription;</li>
      <li>nutrition counters (how many estimates you used this month or subscription cycle, never photos, texts or meal values), linked to the Apple subscription or to an anonymous code derived from your iCloud account, which cannot be traced back to the account (without iCloud, to the device), together with the random identifier of the device that requested them;</li>
      <li>for the chat, an account linked to the anonymous code of your Apple account: how many free questions you have used, the credit bought and how much is left, and for each question only the tokens used and the cost, never the text of the question or the answer; for packs you buy, the Apple transaction identifier, product, price and store country;</li>
      <li>a random device identifier, its notification token and an irreversible fingerprint of the code Apple assigns to the download;</li>
      <li>technical device data: model, iOS and app version, store country, whether an Apple Watch is paired and the models of the watches that record heart rate in Health (make and model only, never the readings);</li>
      <li>opening dates, when and how many times you use pages, features and charts, also by type of sport, never the values, and which app messages you saw;</li>
      <li>if you answer a questionnaire in the app, the answers you pick and the text you write (up to 300 characters). Please don’t include personal or health details.</li>
    </ul>
    <p>They are used for support and usage statistics, including knowing whether the app is still installed. They contain no name, email or Apple ID, and are not shared with third parties or used for tracking. We delete them automatically after 24 months without use. To have them deleted sooner, write to the contact below.</p>
    <h2>Legal bases</h2>
    <ul>
      <li><strong>Features and subscription:</strong> our contract with you.</li>
      <li><strong>Support and usage statistics:</strong> our legitimate interest in running and improving the app; you can object.</li>
      <li><strong>Smart analysis with AI:</strong> your explicit consent, including for health-related data, which you can withdraw in Settings.</li>
      <li><strong>Meal estimates:</strong> your explicit consent, given the first time you ask for an estimate and then each time you send a photo or a description.</li>
          <li><strong>Chat:</strong> your explicit consent, including for health data, given before using it and revocable from the chat settings. For the question pack: the contract with you.</li>
    </ul>

    <h2>Your rights</h2>
    <p>You can request access to your data, rectification, erasure, restriction and portability, object to processing and withdraw consent, by writing to <a href="mailto:support@lifenex.it">support@lifenex.it</a>. You can also lodge a complaint with the Italian Data Protection Authority (Garante) or the authority in your country.</p>

    <h2>Permissions</h2>
    <p>You can refuse or revoke Health permissions at any time. Without permissions the app works in a limited way. Location is requested only for the Weather card: without it, the card is not shown. The camera is requested only when you photograph a meal, a label or a barcode: without it, you can pick a photo from your library or type the meal.</p>
    <h2>Children</h2>
    <p>LifeNex is not intended for children. We do not knowingly collect data from minors. The chat is only for people aged 18 or over.</p>
    <h2>Subscriptions</h2>
    <p>Plus and Max subscriptions are managed by Apple through the App Store. LifeNex reads the subscription status to unlock features and smart analysis quotas, and sends our server the purchase proof signed by Apple (transaction identifier, product, dates) to verify the subscription and count analyses. LifeNex does not receive or store payment data.</p>
    <p>The <strong>chat question pack</strong> is a one-time purchase, with no renewal, managed by Apple. To add the credit, the app sends our server the proof of purchase signed by Apple (transaction identifier, product, price and store country); if Apple refunds the purchase, the pack’s credit is removed.</p>
    <h2>Changes</h2>
    <p>If the way we process data changes, we will update this page <strong>before</strong> the change reaches the app.</p>
    <p>Questions: <a href="mailto:support@lifenex.it">support@lifenex.it</a></p>
""",
    },
    "fr": {
        "title": "Confidentialité — LifeNex",
        "h1": "Politique de confidentialité",
        "meta": 'Responsable : Stefano Toncelli · Contact : <a href="mailto:support@lifenex.it">support@lifenex.it</a><br>Dernière mise à jour : 25 décembre 2026',
        "nav": "Confidentialité",
        "contact": "Contact",
        "back": "Retour à l’accueil",
        "body": """
    <p>LifeNex est une app iOS qui vous aide à observer l’évolution des données déjà présentes dans Apple Santé et à rester motivé vers vos objectifs. Ce n’est pas un dispositif médical, elle ne diagnostique pas et ne prescrit ni intensité ni thérapie.</p>
    <h2>Données lues par l’app</h2>
    <p>Avec votre consentement, LifeNex <strong>lit</strong> dans Santé (HealthKit), en lecture seule :</p>
    <ul>
      <li>activité (pas, énergie, minutes d’exercice, distance)</li>
      <li>séances (entraînements, parcours GPS si présent, effort, FC de séance)</li>
      <li>cardio (FC, FC au repos, VFC, VO₂ max)</li>
      <li>corps (poids, taille, IMC, masse grasse et maigre)</li>
      <li>sommeil et, si présents, des signes vitaux comme tension, saturation et température du poignet pendant le sommeil</li>
      <li>dynamiques de course et de marche, si votre appareil les écrit</li>
    </ul>
    <p>LifeNex <strong>n’écrit</strong> ni <strong>ne modifie</strong> les données Santé.</p>
    <h2>Où les données sont traitées</h2>
    <p>Les données Santé restent <strong>sur votre iPhone</strong> (stockage local). Aucun compte LifeNex n’est obligatoire.</p>
    <p><strong>Analyse par IA (facultative) :</strong> uniquement si vous activez le consentement « Lecture intelligente » dans Préférences et demandez vous-même une lecture (Générer / Mettre à jour), LifeNex envoie des <strong>résumés chiffrés déjà calculés dans l’app</strong> (moyennes, comptages, comparaisons, types de séances), si vous enregistrez vos repas leurs <strong>totaux estimés</strong> (calories, protéines, glucides et lipides des jours enregistrés en entier et des repas des heures précédant la séance analysée) et, si vous les avez indiqués, l’état de vos muscles sur la carte (fatigue, courbatures, blessure) pour préparer le texte. Aucun tracé GPS, aucune photo (pas même celles des plats), aucun nom de plat ni l’historique brut de Santé ne sont envoyés. Vous pouvez retirer votre consentement à tout moment.</p>
    <p>Ces résumés sont traités par :</p>
    <ul>
      <li><strong>notre serveur</strong> (région Union européenne), qui transmet la demande et compte les analyses utilisées : il ne conserve ni les résumés ni les textes générés ;</li>
      <li><strong>un fournisseur externe d’intelligence artificielle</strong>, qui génère le texte pour notre compte. Il reçoit uniquement le texte des résumés, sans identifiant d’abonnement ni d’appareil. Il n’utilise pas ces données pour entraîner ses modèles et peut les conserver pendant une durée limitée (jusqu’à 30 jours) uniquement pour prévenir les abus. Il agit en tant que sous-traitant. Les données peuvent être traitées en dehors de l’Espace économique européen, y compris aux États-Unis, sur la base de clauses contractuelles types ou d’une décision d’adéquation.</li>
    </ul>
    <p>Les lectures générées restent enregistrées sur votre iPhone et, si iCloud est activé, dans votre iCloud privé (voir ci-dessous).</p>
    <p><strong>Alimentation (estimation des repas) :</strong> quand vous demandez l’estimation d’un repas, LifeNex envoie uniquement ce que vous choisissez à ce moment-là : la <strong>photo de l’assiette</strong>, la <strong>photo de l’étiquette</strong> ou la <strong>description</strong> que vous écrivez, avec le type de repas. La demande passe par notre serveur (région Union européenne), qui compte les estimations utilisées sans en conserver le contenu, et arrive à un <strong>fournisseur externe d’intelligence artificielle</strong> qui, pour notre compte, reconnaît les aliments et estime les quantités et les valeurs nutritionnelles, aux mêmes conditions que ci-dessus (pas d’entraînement, conservation limitée uniquement pour prévenir les abus, traitement possible en dehors de l’Espace économique européen avec les mêmes garanties). Les estimations sont indicatives et ne remplacent pas l’avis d’un médecin ou d’un nutritionniste. Vous pouvez aussi saisir vos repas à la main, sans rien envoyer.</p>
    <p><strong>Code-barres :</strong> l’app recherche le produit dans une <strong>base de données publique d’aliments</strong>, en envoyant uniquement le numéro du code.</p>
    <p>Les repas que vous enregistrez, avec leurs photos, restent sur votre iPhone et, si iCloud est activé, dans votre iCloud privé. Les lectures par IA ne reçoivent que les totaux décrits plus haut, et seulement quand vous les demandez.</p>
    <p><strong>Chat (facultatif, dès 18 ans) :</strong> si vous ouvrez le chat et donnez votre consentement explicite, à chaque question LifeNex envoie le texte de la question, les dernières questions et réponses du même chat (jusqu’à 6) et uniquement les données nécessaires pour répondre, lues sur votre iPhone : par exemple sommeil, fréquence cardiaque, VFC, entraînements avec le nom du lieu (jamais les coordonnées GPS), repas enregistrés avec leurs valeurs, poids, objectifs et prévisions météo. La langue de l’app, la date du jour et, s’il est indiqué dans Santé, votre sexe (pour s’adresser à vous correctement) sont aussi envoyés. La demande passe par notre serveur (région Union européenne), qui ne conserve ni la conversation ni les données, et parvient au <strong>fournisseur externe d’intelligence artificielle</strong>, aux mêmes conditions que ci-dessus (pas d’entraînement, conservation jusqu’à 30 jours uniquement pour prévenir les abus, traitement possible hors de l’Espace économique européen avec les mêmes garanties). Les chats restent enregistrés uniquement sur l’appareil où vous les écrivez. Si vous utilisez « Signaler » sur une réponse, nous recevons uniquement cette question et cette réponse et les supprimons après 6 mois. Vous pouvez retirer votre consentement à tout moment dans les réglages du chat.</p>
    <p><strong>Météo (facultatif) :</strong> uniquement si vous activez la carte Météo dans Aujourd’hui et autorisez la localisation, l’app utilise votre <strong>position</strong>, seulement pendant l’utilisation, pour afficher le nom du lieu où vous êtes, et envoie à Apple (service Météo d’Apple, WeatherKit) une version arrondie à environ 1 km pour obtenir la météo de votre zone. Nous ne la conservons pas sur notre serveur et ne la relions pas à vous ; le téléphone garde seulement la dernière météo téléchargée. Vous pouvez désactiver la carte ou retirer la localisation dans Réglages → Confidentialité → Service de localisation.</p>
    <p><strong>Cartes et relief :</strong> pour afficher vos parcours, l’app télécharge les images de carte depuis Plans d’Apple et, dans les vues 3D, l’altitude du terrain de la zone depuis un service public de données de terrain. Ces requêtes indiquent uniquement la zone de carte à télécharger (des tuiles de quelques kilomètres), pas votre tracé GPS, vos horaires ni d’autres données Santé, et ne sont pas liées à vous ; comme pour tout site web, le fournisseur voit l’adresse IP de la connexion. Les altitudes téléchargées restent en cache sur votre iPhone.</p>
    <p><strong>iCloud (synchronisation entre vos appareils) :</strong> si iCloud est activé, les lectures IA enregistrées, les repas que vous enregistrez avec vos favoris et vos aliments, vos objectifs, les valeurs indiquées sur la carte des muscles (fatigue, courbatures, blessure) et certaines préférences (zones cardiaques, disposition du tableau de bord, langue, consentement à la lecture intelligente) sont copiés dans <strong>votre iCloud privé</strong>, pour les retrouver sur iPhone et iPad avec le même identifiant Apple. Ils sont conservés par Apple dans votre compte : nous ne pouvons pas les lire. Les données Santé ne passent pas par ici : Apple Santé les synchronise.</p>
    <h2>Ce que nous ne faisons pas</h2>
    <ul><li>nous ne vendons pas vos données</li><li>nous n’utilisons pas les données Santé pour la publicité ou le suivi entre apps</li><li>nous ne partageons pas de données de santé avec des tiers à des fins commerciales</li></ul>
    <h2>Conservation et suppression</h2>
    <p>Les données restent sur l’appareil tant que l’app est installée. Pour les supprimer, supprimez LifeNex et révoquez l’accès dans Réglages → Santé → Accès aux données et appareils. La copie iCloud se supprime dans Réglages → [votre nom] → iCloud → Gérer le stockage du compte → LifeNex.</p>
    <p>Notre serveur ne contient aucune <strong>donnée de santé</strong>, à part le nombre total d’entraînements importés depuis Santé, le fait que des mesures arrivent de Santé (oui ou non seulement) et depuis combien de jours tu as des données et des séances dans Santé (le nombre de jours seulement), sans valeurs. Il conserve uniquement :</p>
    <ul>
      <li>les compteurs d’analyses IA, liés à l’abonnement Apple ;</li>
      <li>les compteurs de l’alimentation (combien d’estimations vous avez utilisées dans le mois ou le cycle d’abonnement, jamais de photos, de textes ni de valeurs des repas), liés à l’abonnement Apple ou à un code anonyme dérivé de votre compte iCloud, qui ne permet pas de remonter au compte (sans iCloud, à l’appareil), avec l’identifiant aléatoire de l’appareil qui les a demandées ;</li>
      <li>pour le chat, un compte lié au code anonyme de votre compte Apple : combien de questions gratuites vous avez utilisées, le crédit acheté et ce qu’il en reste, et pour chaque question uniquement les jetons utilisés et le coût, jamais le texte de la question ou de la réponse ; pour les packs achetés, l’identifiant de transaction Apple, le produit, le prix et le pays du store ;</li>
      <li>un identifiant aléatoire de l’appareil, son jeton de notifications et une empreinte irréversible du code qu’Apple attribue au téléchargement ;</li>
      <li>des données techniques de l’appareil : modèle, version d’iOS et de l’app, pays de l’App Store, présence d’une Apple Watch jumelée et modèles des montres qui enregistrent la fréquence cardiaque dans Santé (marque et modèle uniquement, jamais les mesures) ;</li>
      <li>les dates d’ouverture, quand et combien de fois vous utilisez les pages, fonctions et graphiques, y compris par type de sport, jamais les valeurs, et les messages de l’app que vous avez vus ;</li>
      <li>si vous répondez à un questionnaire dans l’app, les réponses choisies et le texte écrit (300 caractères au plus). Merci de ne pas y mettre de données personnelles ou de santé.</li>
    </ul>
    <p>Elles servent à l’assistance et aux statistiques d’utilisation, y compris pour savoir si l’app est toujours installée. Elles ne contiennent ni nom, ni e-mail, ni identifiant Apple, et ne sont ni partagées avec des tiers ni utilisées pour le suivi. Nous les supprimons automatiquement après 24 mois sans utilisation. Pour les faire supprimer plus tôt, écrivez au contact ci-dessous.</p>
    <h2>Bases légales</h2>
    <ul>
      <li><strong>Fonctions et abonnement :</strong> le contrat avec vous.</li>
      <li><strong>Assistance et statistiques d’utilisation :</strong> notre intérêt légitime à faire fonctionner et améliorer l’app ; vous pouvez vous y opposer.</li>
      <li><strong>Analyse intelligente avec IA :</strong> votre consentement explicite, y compris pour les données de santé, que vous pouvez retirer dans les Préférences.</li>
      <li><strong>Estimation des repas :</strong> votre consentement explicite, donné la première fois que vous demandez une estimation, puis à chaque envoi d’une photo ou d’une description.</li>
          <li><strong>Chat :</strong> votre consentement explicite, y compris pour les données de santé, donné avant de l’utiliser et révocable dans les réglages du chat. Pour le pack de questions : le contrat avec vous.</li>
    </ul>

    <h2>Vos droits</h2>
    <p>Vous pouvez demander l’accès à vos données, leur rectification, leur effacement, leur limitation et leur portabilité, vous opposer au traitement et retirer votre consentement, en écrivant à <a href="mailto:support@lifenex.it">support@lifenex.it</a>. Vous pouvez aussi introduire une réclamation auprès de l’autorité italienne de protection des données (Garante) ou de celle de votre pays.</p>

    <h2>Autorisations</h2>
    <p>Vous pouvez refuser ou révoquer les autorisations Santé à tout moment. Sans autorisations, l’app fonctionne de façon limitée. La localisation n’est demandée que pour la carte Météo : sans elle, la carte ne s’affiche pas. L’appareil photo n’est demandé que lorsque vous photographiez un repas, une étiquette ou un code-barres : sans lui, vous pouvez choisir une photo dans votre bibliothèque ou écrire le repas.</p>
    <h2>Mineurs</h2>
    <p>LifeNex n’est pas destinée aux enfants. Nous ne collectons pas sciemment de données de mineurs. Le chat est réservé aux personnes de 18 ans ou plus.</p>
    <h2>Abonnements</h2>
    <p>Les abonnements Plus et Max sont gérés par Apple via l’App Store. LifeNex lit l’état de l’abonnement pour débloquer des fonctions et des quotas d’analyse intelligente, et envoie à notre serveur la preuve d’achat signée par Apple (identifiant de transaction, produit, dates) pour vérifier l’abonnement et compter les analyses. LifeNex ne reçoit ni ne conserve de données de paiement.</p>
    <p>Le <strong>pack de questions du chat</strong> est un achat unique, sans renouvellement, géré par Apple. Pour ajouter le crédit, l’app envoie à notre serveur la preuve d’achat signée par Apple (identifiant de transaction, produit, prix et pays du store) ; si Apple rembourse l’achat, le crédit du pack est retiré.</p>
    <h2>Modifications</h2>
    <p>Si notre façon de traiter les données change, nous mettrons cette page à jour <strong>avant</strong> que la modification arrive dans l’app.</p>
    <p>Questions : <a href="mailto:support@lifenex.it">support@lifenex.it</a></p>
""",
    },
    "de": {
        "title": "Datenschutz — LifeNex",
        "h1": "Datenschutzerklärung",
        "meta": 'Verantwortlich: Stefano Toncelli · Kontakt: <a href="mailto:support@lifenex.it">support@lifenex.it</a><br>Stand: 25. Dezember 2026',
        "nav": "Datenschutz",
        "contact": "Kontakt",
        "back": "Zur Startseite",
        "body": """
    <p>LifeNex ist eine iOS-App, die dir hilft, die Entwicklung der Daten in Apple Gesundheit zu beobachten und motiviert bei Zielen zu bleiben, die du selbst wählst. Kein Medizinprodukt, keine Diagnose, keine Vorgabe von Intensität oder Therapie.</p>
    <h2>Daten, die die App liest</h2>
    <p>Mit deiner Einwilligung <strong>liest</strong> LifeNex aus Gesundheit (HealthKit), nur lesend:</p>
    <ul>
      <li>Aktivität (Schritte, Energie, Trainingsminuten, Distanz)</li>
      <li>Einheiten (Workouts, GPS-Route falls vorhanden, Aufwand, Einheiten-Herzfrequenz)</li>
      <li>Cardio (HF, Ruhepuls, HRV, VO₂ max)</li>
      <li>Körper (Gewicht, Größe, BMI, Fett- und Magermasse)</li>
      <li>Schlaf und, falls vorhanden, Werte wie Blutdruck, Sättigung und Handgelenkstemperatur im Schlaf</li>
      <li>Lauf- und Geh-Dynamik, falls dein Gerät sie schreibt</li>
    </ul>
    <p>LifeNex <strong>schreibt</strong> und <strong>ändert</strong> keine Gesundheitsdaten.</p>
    <h2>Wo Daten verarbeitet werden</h2>
    <p>Health-Daten bleiben <strong>auf deinem iPhone</strong> (lokaler Speicher). Ein LifeNex-Konto ist nicht nötig.</p>
    <p><strong>KI-Analyse (optional):</strong> nur wenn du in den Einstellungen die Einwilligung «Intelligente Lesung» aktivierst und selbst eine Auswertung anforderst (Erstellen / Aktualisieren), sendet LifeNex <strong>bereits in der App berechnete Zahlenzusammenfassungen</strong> (Mittelwerte, Zählungen, Vergleiche, Trainingsarten), wenn du Mahlzeiten einträgst deren <strong>geschätzte Summen</strong> (Kalorien, Eiweiß, Kohlenhydrate und Fett der vollständig eingetragenen Tage und der Mahlzeiten in den Stunden vor der analysierten Einheit) und, falls du ihn angegeben hast, den Zustand deiner Muskeln auf der Karte (Ermüdung, Muskelkater, Verletzung), um den Text zu erstellen. GPS-Routen, Fotos (auch keine Fotos von Gerichten), Namen von Gerichten und der Health-Rohverlauf werden nie gesendet. Du kannst die Einwilligung jederzeit widerrufen.</p>
    <p>Diese Zusammenfassungen werden verarbeitet von:</p>
    <ul>
      <li><strong>unserem Server</strong> (Region Europäische Union), der die Anfrage weiterleitet und die genutzten Analysen zählt: Er speichert weder die Zusammenfassungen noch die erzeugten Texte;</li>
      <li><strong>einem externen Anbieter künstlicher Intelligenz</strong>, der den Text in unserem Auftrag erzeugt. Er erhält nur den Text der Zusammenfassungen, ohne Abo- oder Gerätekennungen. Er nutzt diese Daten nicht zum Training seiner Modelle und kann sie für begrenzte Zeit (bis zu 30 Tage) ausschließlich zur Missbrauchsverhinderung aufbewahren. Er handelt als Auftragsverarbeiter. Die Daten können außerhalb des Europäischen Wirtschaftsraums verarbeitet werden, auch in den USA, auf Grundlage von Standardvertragsklauseln oder eines Angemessenheitsbeschlusses.</li>
    </ul>
    <p>Erzeugte Auswertungen bleiben auf deinem iPhone gespeichert und, wenn iCloud aktiv ist, in deiner privaten iCloud (siehe unten).</p>
    <p><strong>Ernährung (Schätzung von Mahlzeiten):</strong> Wenn du eine Mahlzeit schätzen lässt, sendet LifeNex nur das, was du in diesem Moment auswählst: das <strong>Foto deines Tellers</strong>, das <strong>Foto des Etiketts</strong> oder die <strong>Beschreibung</strong>, die du schreibst, zusammen mit der Art der Mahlzeit. Die Anfrage läuft über unseren Server (Region Europäische Union), der die genutzten Schätzungen zählt und ihren Inhalt nicht speichert, zu einem <strong>externen Anbieter künstlicher Intelligenz</strong>, der in unserem Auftrag die Lebensmittel erkennt und Mengen und Nährwerte schätzt, zu denselben Bedingungen wie oben (kein Training, begrenzte Aufbewahrung nur zur Missbrauchsverhinderung, mögliche Verarbeitung außerhalb des Europäischen Wirtschaftsraums mit denselben Garantien). Die Schätzungen sind Richtwerte und ersetzen nicht den Rat einer Ärztin, eines Arztes oder einer Ernährungsfachkraft. Du kannst Mahlzeiten auch von Hand eintragen, ohne etwas zu senden.</p>
    <p><strong>Barcode:</strong> Die App sucht das Produkt in einer <strong>öffentlichen Lebensmitteldatenbank</strong> und sendet dabei nur die Nummer des Codes.</p>
    <p>Die Mahlzeiten, die du einträgst, bleiben mit ihren Fotos auf deinem iPhone und, wenn iCloud aktiv ist, in deiner privaten iCloud. KI-Lesungen erhalten nur die oben beschriebenen Summen, und nur wenn du sie anforderst.</p>
    <p><strong>Chat (optional, ab 18):</strong> Wenn du den Chat öffnest und ausdrücklich zustimmst, sendet LifeNex bei jeder Frage den Text der Frage, die letzten Fragen und Antworten desselben Chats (bis zu 6) und nur die Daten, die für die Antwort nötig sind, gelesen auf deinem iPhone: zum Beispiel Schlaf, Herzfrequenz, HRV, Trainings mit dem Ortsnamen (nie GPS-Koordinaten), erfasste Mahlzeiten mit ihren Werten, Gewicht, Ziele und die Wettervorhersage. Außerdem werden die App-Sprache, das heutige Datum und, falls in Health angegeben, dein Geschlecht (für die richtige Anrede) gesendet. Die Anfrage läuft über unseren Server (Region Europäische Union), der weder das Gespräch noch die Daten speichert, und erreicht den <strong>externen Anbieter künstlicher Intelligenz</strong> zu denselben Bedingungen wie oben (kein Training, Speicherung bis zu 30 Tage nur zur Missbrauchsverhinderung, mögliche Verarbeitung außerhalb des Europäischen Wirtschaftsraums mit denselben Garantien). Chats bleiben nur auf dem Gerät gespeichert, auf dem du sie schreibst. Wenn du bei einer Antwort „Melden“ verwendest, erhalten wir nur diese Frage und diese Antwort und löschen sie nach 6 Monaten. Du kannst die Zustimmung jederzeit in den Chat-Einstellungen widerrufen.</p>
    <p><strong>Wetter (optional):</strong> Nur wenn du die Wetter-Karte in Heute einschaltest und den Standort erlaubst, verwendet die App deinen <strong>Standort</strong>, nur während der Nutzung, um den Namen deines Ortes anzuzeigen, und sendet Apple (Apple Wetter, WeatherKit) eine auf etwa 1 km gerundete Version, um das Wetter deiner Umgebung zu erhalten. Wir speichern ihn nicht auf unserem Server und verknüpfen ihn nicht mit dir; auf dem Telefon bleibt nur das zuletzt geladene Wetter. Du kannst die Karte ausschalten oder den Standort unter Einstellungen → Datenschutz → Ortungsdienste widerrufen.</p>
    <p><strong>Karten und Gelände:</strong> Um deine Routen anzuzeigen, lädt die App Kartenbilder von Apple Karten und in den 3D-Ansichten Geländehöhen der Umgebung von einem öffentlichen Dienst für Geländedaten. Diese Anfragen enthalten nur den zu ladenden Kartenbereich (Kacheln von einigen Kilometern), nicht deine GPS-Route, Zeiten oder andere Health-Daten, und sind nicht mit dir verknüpft; wie bei jeder Website sieht der Anbieter die IP-Adresse der Verbindung. Die geladenen Höhendaten bleiben im Cache auf deinem iPhone.</p>
    <p><strong>iCloud (Synchronisierung zwischen deinen Geräten):</strong> Wenn iCloud aktiv ist, werden gespeicherte KI-Auswertungen, die Mahlzeiten, die du einträgst, mit deinen Favoriten und deinen Lebensmitteln, deine Ziele, die auf der Muskelkarte angegebenen Werte (Ermüdung, Muskelkater, Verletzung) und einige Einstellungen (Herzfrequenzzonen, Dashboard-Anordnung, Sprache, Einwilligung zur intelligenten Lesung) in <strong>deine private iCloud</strong> kopiert, damit du sie auf iPhone und iPad mit derselben Apple-ID wiederfindest. Apple speichert sie in deinem Konto: Wir können sie nicht lesen. Health-Daten laufen nicht darüber: Die synchronisiert Apple Health.</p>
    <h2>Was wir nicht tun</h2>
    <ul><li>wir verkaufen deine Daten nicht</li><li>wir nutzen Health-Daten nicht für Werbung oder App-übergreifendes Tracking</li><li>wir geben Gesundheitsdaten nicht zu kommerziellen Zwecken an Dritte weiter</li></ul>
    <h2>Speicherung und Löschung</h2>
    <p>Die Daten bleiben auf dem Gerät, solange die App installiert ist. Zum Löschen entferne LifeNex und widerrufe den Zugriff unter Einstellungen → Health → Datenzugriff &amp; Geräte. Die iCloud-Kopie löschst du unter Einstellungen → [dein Name] → iCloud → Accountspeicher verwalten → LifeNex.</p>
    <p>Auf unserem Server liegen keine <strong>Gesundheitsdaten</strong>, abgesehen von der Gesamtzahl der aus Health importierten Trainings, davon, ob Messwerte aus Health ankommen (nur ja oder nein), und seit wie vielen Tagen du Daten und Trainings in Health hast (nur die Anzahl der Tage), ohne Werte. Gespeichert werden nur:</p>
    <ul>
      <li>die Zähler der KI-Analysen, verknüpft mit dem Apple-Abo;</li>
      <li>die Zähler der Ernährung (wie viele Schätzungen du im Monat oder im Abozeitraum genutzt hast, nie Fotos, Texte oder Werte der Mahlzeiten), verknüpft mit dem Apple-Abo oder mit einem anonymen Code, der aus deinem iCloud-Account abgeleitet wird und keinen Rückschluss auf den Account erlaubt (ohne iCloud mit dem Gerät), zusammen mit der zufälligen Kennung des Geräts, das sie angefragt hat;</li>
      <li>für den Chat ein Konto, verknüpft mit dem anonymen Code deines Apple-Accounts: wie viele kostenlose Fragen du genutzt hast, das gekaufte Guthaben und was davon übrig ist, und für jede Frage nur die verwendeten Tokens und die Kosten, nie der Text der Frage oder der Antwort; für gekaufte Pakete die Apple-Transaktionskennung, das Produkt, der Preis und das Store-Land;</li>
      <li>eine zufällige Gerätekennung, sein Token für Mitteilungen und ein nicht umkehrbarer Fingerabdruck des Codes, den Apple dem Download zuweist;</li>
      <li>technische Gerätedaten: Modell, iOS- und App-Version, App-Store-Land, ob eine Apple Watch gekoppelt ist, und die Modelle der Uhren, die die Herzfrequenz in Health aufzeichnen (nur Marke und Modell, nie die Messwerte);</li>
      <li>Öffnungsdaten, wann und wie oft du Seiten, Funktionen und Diagramme nutzt, auch nach Sportart, nie die Werte, und welche App-Mitteilungen du gesehen hast;</li>
      <li>wenn du in der App einen Fragebogen beantwortest, die gewählten Antworten und den Text, den du schreibst (bis zu 300 Zeichen). Bitte keine persönlichen oder Gesundheitsdaten.</li>
    </ul>
    <p>Sie dienen dem Support und der Nutzungsstatistik, auch um zu wissen, ob die App noch installiert ist. Sie enthalten keinen Namen, keine E-Mail und keine Apple-ID und werden weder an Dritte weitergegeben noch zum Tracking verwendet. Wir löschen sie automatisch nach 24 Monaten ohne Nutzung. Um sie früher löschen zu lassen, schreibe an den Kontakt unten.</p>
    <h2>Rechtsgrundlagen</h2>
    <ul>
      <li><strong>Funktionen und Abo:</strong> der Vertrag mit dir.</li>
      <li><strong>Support und Nutzungsstatistik:</strong> unser berechtigtes Interesse, die App zu betreiben und zu verbessern; du kannst widersprechen.</li>
      <li><strong>Intelligente Analyse mit KI:</strong> deine ausdrückliche Einwilligung, auch für Gesundheitsdaten, die du in den Einstellungen widerrufen kannst.</li>
      <li><strong>Schätzung von Mahlzeiten:</strong> deine ausdrückliche Einwilligung, die du beim ersten Mal gibst, wenn du eine Schätzung anforderst, und danach jedes Mal, wenn du ein Foto oder eine Beschreibung sendest.</li>
          <li><strong>Chat:</strong> deine ausdrückliche Einwilligung, auch für Gesundheitsdaten, die du vor der Nutzung gibst und in den Chat-Einstellungen widerrufen kannst. Für das Fragenpaket: der Vertrag mit dir.</li>
    </ul>

    <h2>Deine Rechte</h2>
    <p>Du kannst Auskunft über deine Daten, Berichtigung, Löschung, Einschränkung und Übertragbarkeit verlangen, der Verarbeitung widersprechen und deine Einwilligung widerrufen, indem du an <a href="mailto:support@lifenex.it">support@lifenex.it</a> schreibst. Du kannst dich auch bei der italienischen Datenschutzbehörde (Garante) oder der Behörde deines Landes beschweren.</p>

    <h2>Berechtigungen</h2>
    <p>Du kannst Health-Berechtigungen jederzeit verweigern oder widerrufen. Ohne Berechtigungen funktioniert die App nur eingeschränkt. Der Standort wird nur für die Wetter-Karte abgefragt: Ohne ihn erscheint die Karte nicht. Die Kamera wird nur abgefragt, wenn du eine Mahlzeit, ein Etikett oder einen Barcode fotografierst: Ohne sie kannst du ein Foto aus deiner Mediathek wählen oder die Mahlzeit eintippen.</p>
    <h2>Kinder</h2>
    <p>LifeNex ist nicht für Kinder bestimmt. Wir erheben nicht wissentlich Daten von Minderjährigen. Der Chat ist nur für Personen ab 18 Jahren.</p>
    <h2>Abonnements</h2>
    <p>Die Abos Plus und Max werden von Apple über den App Store verwaltet. LifeNex liest den Abo-Status, um Funktionen und Kontingente für die intelligente Auswertung freizuschalten, und sendet unserem Server den von Apple signierten Kaufnachweis (Transaktionskennung, Produkt, Daten), um das Abo zu prüfen und Analysen zu zählen. LifeNex erhält und speichert keine Zahlungsdaten.</p>
    <p>Das <strong>Fragenpaket des Chats</strong> ist ein einmaliger Kauf ohne Verlängerung, verwaltet von Apple. Um das Guthaben hinzuzufügen, sendet die App unserem Server den von Apple signierten Kaufnachweis (Transaktionskennung, Produkt, Preis und Store-Land); erstattet Apple den Kauf, wird das Guthaben des Pakets entfernt.</p>
    <h2>Änderungen</h2>
    <p>Wenn sich die Art der Datenverarbeitung ändert, aktualisieren wir diese Seite, <strong>bevor</strong> die Änderung in die App kommt.</p>
    <p>Fragen: <a href="mailto:support@lifenex.it">support@lifenex.it</a></p>
""",
    },
    "es": {
        "title": "Privacidad — LifeNex",
        "h1": "Política de privacidad",
        "meta": 'Responsable: Stefano Toncelli · Contacto: <a href="mailto:support@lifenex.it">support@lifenex.it</a><br>Última actualización: 25 de diciembre de 2026',
        "nav": "Privacidad",
        "contact": "Contacto",
        "back": "Volver al inicio",
        "body": """
    <p>LifeNex es una app para iOS que te ayuda a ver cómo evolucionan los datos que ya están en Apple Salud y a mantener la motivación hacia los objetivos que tú eliges. No es un dispositivo médico, no diagnostica y no prescribe intensidades ni terapias.</p>
    <h2>Datos que lee la app</h2>
    <p>Con tu consentimiento, LifeNex <strong>lee</strong> de Salud (HealthKit), solo en lectura:</p>
    <ul>
      <li>actividad (pasos, energía, minutos de ejercicio, distancia)</li>
      <li>entrenamientos (sesiones, ruta GPS si existe, esfuerzo, frecuencia cardiaca de la sesión)</li>
      <li>cardio (FC, FC en reposo, VFC, VO₂ máx.)</li>
      <li>cuerpo (peso, altura, IMC, masa grasa y magra)</li>
      <li>sueño y, si están en Salud, constantes como presión arterial, saturación de oxígeno y temperatura de la muñeca durante el sueño</li>
      <li>dinámicas de carrera y marcha, si las escribe tu dispositivo</li>
    </ul>
    <p>LifeNex <strong>no escribe</strong> ni <strong>modifica</strong> los datos de Salud.</p>
    <h2>Dónde se tratan los datos</h2>
    <p>Los datos de Salud se quedan <strong>en tu iPhone</strong> (almacenamiento local). No hace falta una cuenta de LifeNex.</p>
    <p><strong>Análisis con IA (opcional):</strong> solo si activas el consentimiento «Lectura inteligente» en Preferencias y pides tú una lectura (Generar / Actualizar), LifeNex envía <strong>resúmenes numéricos ya calculados en la app</strong> (medias, recuentos, comparaciones, tipos de entrenamiento), si registras comidas sus <strong>totales estimados</strong> (calorías, proteínas, carbohidratos y grasas de los días registrados por completo y de las comidas de las horas previas a la sesión analizada) y, si lo has indicado, el estado de tus músculos en el mapa (fatiga, agujetas, lesión) para preparar el texto. Nunca se envían rutas GPS, fotos (tampoco las de los platos), nombres de platos ni el historial en bruto de Salud. Puedes retirar el consentimiento en cualquier momento.</p>
    <p>Estos resúmenes los tratan:</p>
    <ul>
      <li><strong>nuestro servidor</strong> (región de la Unión Europea), que reenvía la petición y cuenta los análisis usados: no guarda los resúmenes ni los textos generados;</li>
      <li><strong>un proveedor externo de inteligencia artificial</strong>, que genera el texto por cuenta nuestra. Recibe solo el texto de los resúmenes, sin identificadores de la suscripción ni del dispositivo. No usa estos datos para entrenar sus modelos y puede conservarlos durante un tiempo limitado (hasta 30 días) solo para prevenir abusos. Actúa como encargado del tratamiento. Los datos pueden tratarse fuera del Espacio Económico Europeo, también en Estados Unidos, sobre la base de cláusulas contractuales tipo o de una decisión de adecuación.</li>
    </ul>
    <p>Las lecturas generadas se quedan guardadas en tu iPhone y, si iCloud está activado, en tu iCloud privado (ver más abajo).</p>
    <p><strong>Alimentación (estimación de comidas):</strong> cuando pides la estimación de una comida, LifeNex envía solo lo que eliges en ese momento: la <strong>foto del plato</strong>, la <strong>foto de la etiqueta</strong> o la <strong>descripción</strong> que escribes, junto con el tipo de comida. La petición pasa por nuestro servidor (región de la Unión Europea), que cuenta las estimaciones usadas y no guarda su contenido, y llega a un <strong>proveedor externo de inteligencia artificial</strong> que, por cuenta nuestra, reconoce los alimentos y estima cantidades y valores nutricionales, en las mismas condiciones descritas arriba (sin entrenamiento, conservación limitada solo para prevenir abusos, posible tratamiento fuera del Espacio Económico Europeo con las mismas garantías). Las estimaciones son orientativas y no sustituyen el consejo de un médico o de un nutricionista. También puedes registrar las comidas a mano, sin enviar nada.</p>
    <p><strong>Código de barras:</strong> la app busca el producto en una <strong>base de datos pública de alimentos</strong>, enviando solo el número del código.</p>
    <p>Las comidas que registras, con sus fotos, se quedan en tu iPhone y, si iCloud está activado, en tu iCloud privado. Las lecturas con IA solo reciben los totales descritos arriba, y solo cuando las pides.</p>
    <p><strong>Chat (opcional, desde los 18 años):</strong> si abres el chat y das tu consentimiento explícito, con cada pregunta LifeNex envía el texto de la pregunta, las últimas preguntas y respuestas del mismo chat (hasta 6) y solo los datos necesarios para responder, leídos en tu iPhone: por ejemplo sueño, frecuencia cardiaca, VFC, entrenamientos con el nombre del lugar (nunca las coordenadas GPS), comidas registradas con sus valores, peso, objetivos y el pronóstico del tiempo. También se envían el idioma de la app, la fecha de hoy y, si está indicado en Salud, tu sexo (para dirigirse a ti correctamente). La solicitud pasa por nuestro servidor (región Unión Europea), que no guarda ni la conversación ni los datos, y llega al <strong>proveedor externo de inteligencia artificial</strong>, en las mismas condiciones descritas arriba (sin entrenamiento, conservación de hasta 30 días solo para prevenir abusos, posible tratamiento fuera del Espacio Económico Europeo con las mismas garantías). Los chats quedan guardados solo en el dispositivo donde los escribes. Si usas «Reportar» en una respuesta, recibimos solo esa pregunta y esa respuesta y las borramos a los 6 meses. Puedes retirar el consentimiento cuando quieras desde los ajustes del chat.</p>
    <p><strong>Tiempo (opcional):</strong> solo si activas la tarjeta Tiempo en Hoy y permites la ubicación, la app usa tu <strong>ubicación</strong>, solo mientras la usas, para mostrarte el nombre del lugar donde estás, y envía a Apple (servicio Tiempo de Apple, WeatherKit) una versión redondeada a 1 km aproximadamente para obtener el tiempo de tu zona. No la guardamos en nuestro servidor ni la vinculamos contigo; en el teléfono queda solo el último tiempo descargado. Puedes desactivar la tarjeta o retirar la ubicación en Ajustes → Privacidad → Localización.</p>
    <p><strong>Mapas y relieve:</strong> para mostrar tus rutas, la app descarga las imágenes del mapa de Apple Mapas y, en las vistas 3D, la altitud del terreno de la zona de un servicio público de datos del terreno. Estas peticiones indican solo la zona del mapa que se descarga (cuadros de unos kilómetros), no tu ruta GPS, tus horarios ni otros datos de Salud, y no están vinculadas contigo; como en cualquier web, el proveedor ve la dirección IP de la conexión. Las altitudes descargadas quedan en caché en tu iPhone.</p>
    <p><strong>iCloud (sincronización entre tus dispositivos):</strong> si iCloud está activado, las lecturas de IA guardadas, las comidas que registras con tus favoritos y tus alimentos, tus objetivos, los valores que indicas en el mapa de los músculos (fatiga, agujetas, lesión) y algunas preferencias (zonas de frecuencia cardiaca, disposición del panel, idioma, consentimiento a la lectura inteligente) se copian en <strong>tu iCloud privado</strong>, para que los encuentres en iPhone y iPad con el mismo Apple ID. Apple los guarda en tu cuenta: nosotros no podemos leerlos. Los datos de Salud no pasan por aquí: los sincroniza Apple Salud.</p>
    <h2>Lo que no hacemos</h2>
    <ul><li>no vendemos tus datos</li><li>no usamos los datos de Salud para publicidad ni para seguimiento entre apps</li><li>no compartimos datos de salud con terceros con fines comerciales</li></ul>
    <h2>Conservación y eliminación</h2>
    <p>Los datos se quedan en el dispositivo mientras la app esté instalada. Para borrarlos, elimina LifeNex y retira el acceso en Ajustes → Salud → Acceso a datos y dispositivos. La copia de iCloud se borra en Ajustes → [tu nombre] → iCloud → Gestionar almacenamiento → LifeNex.</p>
    <p>En nuestro servidor no hay <strong>datos de salud</strong>, salvo el número total de entrenamientos importados de Salud, si llegan mediciones de Salud (solo sí o no) y desde cuántos días tienes datos y entrenamientos en Salud (solo el número de días), sin valores. Solo se guardan:</p>
    <ul>
      <li>los contadores de análisis de IA, vinculados a la suscripción de Apple;</li>
      <li>los contadores de la alimentación (cuántas estimaciones has usado en el mes o en el ciclo de la suscripción, nunca fotos, textos ni valores de las comidas), vinculados a la suscripción de Apple o a un código anónimo derivado de tu cuenta de iCloud, que no permite llegar a la cuenta (sin iCloud, al dispositivo), junto con el identificador aleatorio del dispositivo que las ha pedido;</li>
      <li>para el chat, una cuenta vinculada al código anónimo de tu cuenta de Apple: cuántas preguntas gratuitas has usado, el crédito comprado y cuánto queda, y por cada pregunta solo los tokens usados y el coste, nunca el texto de la pregunta o de la respuesta; para los paquetes comprados, el identificador de la transacción de Apple, el producto, el precio y el país de la tienda;</li>
      <li>un identificador aleatorio del dispositivo, su token de notificaciones y una huella no reversible del código que Apple asigna a la descarga;</li>
      <li>datos técnicos del dispositivo: modelo, versión de iOS y de la app, país de la tienda, si hay un Apple Watch enlazado y los modelos de los relojes que registran la frecuencia cardíaca en Salud (solo marca y modelo, nunca las mediciones);</li>
      <li>fechas de apertura, cuándo y cuántas veces usas páginas, funciones y gráficos, también por tipo de deporte, nunca los valores, y qué mensajes de la app has visto;</li>
      <li>si respondes a un cuestionario en la app, las respuestas que eliges y el texto que escribes (hasta 300 caracteres). Te pedimos que no incluyas datos personales ni de salud.</li>
    </ul>
    <p>Sirven para la asistencia y las estadísticas de uso, también para saber si la app sigue instalada. No contienen nombre, email ni Apple ID, y no se comparten con terceros ni se usan para seguimiento. Los borramos automáticamente tras 24 meses sin uso. Para que los borremos antes, escribe al contacto de abajo.</p>
    <h2>Bases legales</h2>
    <ul>
      <li><strong>Funciones y suscripción:</strong> el contrato contigo.</li>
      <li><strong>Asistencia y estadísticas de uso:</strong> nuestro interés legítimo en hacer funcionar y mejorar la app; puedes oponerte.</li>
      <li><strong>Análisis inteligente con IA:</strong> tu consentimiento explícito, también para los datos de salud, que puedes retirar en Preferencias.</li>
      <li><strong>Estimación de comidas:</strong> tu consentimiento explícito, que das la primera vez que pides una estimación y luego cada vez que envías una foto o una descripción.</li>
          <li><strong>Chat:</strong> tu consentimiento explícito, también para los datos de salud, que das antes de usarlo y puedes retirar desde los ajustes del chat. Para el paquete de preguntas: el contrato contigo.</li>
    </ul>

    <h2>Tus derechos</h2>
    <p>Puedes pedir el acceso a tus datos, su rectificación, supresión, limitación y portabilidad, oponerte al tratamiento y retirar el consentimiento escribiendo a <a href="mailto:support@lifenex.it">support@lifenex.it</a>. También puedes presentar una reclamación ante la autoridad italiana de protección de datos (Garante) o ante la de tu país, como la Agencia Española de Protección de Datos.</p>

    <h2>Permisos</h2>
    <p>Puedes rechazar o retirar los permisos de Salud en cualquier momento. Sin permisos, la app funciona de forma limitada. La ubicación se pide solo para la tarjeta Tiempo: sin ella, la tarjeta no aparece. La cámara se pide solo cuando fotografías una comida, una etiqueta o un código de barras: sin ella, puedes elegir una foto de tu fototeca o escribir la comida.</p>
    <h2>Menores</h2>
    <p>LifeNex no está pensada para niños. No recogemos a sabiendas datos de menores. El chat es solo para personas de 18 años o más.</p>
    <h2>Suscripciones</h2>
    <p>Las suscripciones Plus y Max las gestiona Apple a través del App Store. LifeNex lee el estado de la suscripción para desbloquear funciones y cuotas de análisis inteligente, y envía a nuestro servidor la prueba de compra firmada por Apple (identificador de la transacción, producto, fechas) para verificar la suscripción y contar los análisis. LifeNex no recibe ni guarda datos de pago.</p>
    <p>El <strong>paquete de preguntas del chat</strong> es una compra única, sin renovación, gestionada por Apple. Para añadir el crédito, la app envía a nuestro servidor la prueba de compra firmada por Apple (identificador de la transacción, producto, precio y país de la tienda); si Apple reembolsa la compra, se retira el crédito del paquete.</p>
    <h2>Cambios</h2>
    <p>Si cambia la forma en que tratamos los datos, actualizaremos esta página <strong>antes</strong> de que el cambio llegue a la app.</p>
    <p>Preguntas: <a href="mailto:support@lifenex.it">support@lifenex.it</a></p>
""",
    },
}


def privacy_html(lang: str) -> str:
    p = PRIVACY[lang]
    a = ASSET[lang] if lang == "it" else ("../" + ASSET[lang].lstrip("../") if False else ASSET[lang])
    # From privacy/ subfolder, assets are one level deeper for non-root... 
    # IT privacy is at privacy/ → ../assets/
    # EN privacy at en/privacy/ → ../../assets/
    if lang == "it":
        asset = "../assets/"
        css = "../styles.css"
        home = "../"
        switch = lang_switch("it", "../")
        # Fix IT lang switch from privacy: IT home is ../, EN is ../en/
        switch = '''<div class="lang-switch" aria-label="Language">
          <a href="./" class="active">IT</a>
          <a href="../en/privacy/">EN</a>
          <a href="../fr/privacy/">FR</a>
          <a href="../de/privacy/">DE</a>
          <a href="../es/privacy/">ES</a>
        </div>'''
    else:
        asset = "../../assets/"
        css = "../../styles.css"
        home = "../"
        switch = f'''<div class="lang-switch" aria-label="Language">
          <a href="../../privacy/">IT</a>
          <a href="../../en/privacy/"{' class="active"' if lang=='en' else ''}>EN</a>
          <a href="../../fr/privacy/"{' class="active"' if lang=='fr' else ''}>FR</a>
          <a href="../../de/privacy/"{' class="active"' if lang=='de' else ''}>DE</a>
          <a href="../../es/privacy/"{' class="active"' if lang=='es' else ''}>ES</a>
        </div>'''
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{p['title']}</title>
  <link rel="icon" href="{asset}app-icon.png" type="image/png">
  <link rel="apple-touch-icon" href="{asset}apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;600;700&family=Syne:wght@600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{css}">
{lang_head(lang, "privacy")}
</head>
<body class="page-shell">
  <header class="site-header">
    <div class="header-inner">
      <a class="brand" href="{home}">
        <img src="{asset}app-icon.png" alt="" width="36" height="36">
        LifeNex
      </a>
      <div class="header-right">
        <nav class="nav-links" aria-label="Main">
          <a href="{home}">{COPY[lang]['nav_home']}</a>
          <a class="active" href="./">{p['nav']}</a>
          <a href="../terms/">{COPY[lang]['nav_terms']}</a>
          <a href="mailto:support@lifenex.it">{p['contact']}</a>
        </nav>
        {switch}
      </div>
    </div>
  </header>
  <article class="legal-page">
    <h1>{p['h1']}</h1>
    <p class="legal-meta">{p['meta']}</p>
    {p['body']}
  </article>
  <footer class="site-footer">
    <div class="footer-inner">
      <span>© 2026 LifeNex</span>
      <a href="{home}">{p['back']}</a>
    </div>
  </footer>
</body>
</html>
"""


TERMS = {
    "it": {
        "title": "Termini di utilizzo — LifeNex",
        "h1": "Termini di utilizzo",
        "meta": 'Titolare: Stefano Toncelli · Contatto: <a href="mailto:support@lifenex.it">support@lifenex.it</a><br>Ultimo aggiornamento: 26 dicembre 2026',
        "body": """
    <p>Usando LifeNex accetti questi termini. Se non sei d’accordo, non usare l’app.</p>

    <h2>Cos’è LifeNex</h2>
    <p>LifeNex è un’app iOS di benessere e fitness che <strong>osserva</strong> i dati già presenti in Apple Salute e può <strong>motivarti</strong> rispetto a obiettivi che scegli tu. <strong>Non è un dispositivo medico</strong>: non diagnostica, non cura, non prescrive terapie, farmaci, intensità di allenamento o piani clinici.</p>

    <h2>Licenza d’uso</h2>
    <p>Ti concediamo una licenza personale, non esclusiva e non trasferibile per usare LifeNex sul tuo dispositivo Apple. Non puoi copiare, modificare, distribuire o fare reverse engineering dell’app oltre quanto consentito dalla legge.</p>

    <h2>Apple Salute (HealthKit)</h2>
    <p>L’app legge i dati di Salute solo con il tuo consenso. I dati restano sul dispositivo, salvo le funzioni opzionali che richiedono un’ulteriore autorizzazione (vedi <a href="../privacy/">Informativa privacy</a>).</p>

    <h2>Analisi intelligente (opzionale)</h2>
    <p>Se attivi il consenso in Preferenze e chiedi una lettura, LifeNex può inviare riassunti numerici già calcolati in app e lo stato dei muscoli che hai indicato a un gateway per produrre un testo. Il servizio ha un tetto di letture per periodo di abbonamento. Non sostituisce un parere professionale.</p>

    <h2>Abbonamenti Plus e Max</h2>
    <ul>
      <li>Acquisti e rinnovi sono gestiti da Apple tramite l’App Store.</li>
      <li>Prezzi e prove gratuite, se presenti, sono quelli mostrati in App Store al momento dell’acquisto.</li>
      <li>Puoi gestire o disdire l’abbonamento in Impostazioni iPhone → Apple ID → Abbonamenti.</li>
      <li>I rimborsi seguono le regole Apple.</li>
      <li>Plus e Max (mensile o annuale) sbloccano funzioni e quote di analisi intelligente come descritto in app.</li>
    </ul>
    <p>Per gli abbonamenti auto-rinnovabili vale anche il <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/" rel="noopener noreferrer">Contratto di licenza standard per applicazioni (EULA) di Apple</a>, oltre a questi termini.</p>

    <h2>Chat (opzionale, dai 18 anni)</h2>
    <ul>
      <li>La chat è riservata a chi ha almeno 18 anni e funziona solo dopo il tuo consenso all’invio dei dati che servono a rispondere (vedi <a href="../privacy/">Informativa privacy</a>).</li>
      <li>Risponde un’intelligenza artificiale: può sbagliare, anche quando sembra sicura. Le risposte aiutano a leggere i tuoi dati e non sono una diagnosi né un parere medico. Non iniziare, cambiare o sospendere cure, farmaci, diete o allenamenti solo per quello che leggi.</li>
      <li>Ogni account Apple ha alcune domande gratuite, una volta sola. Poi puoi comprare un pacchetto di domande dall’App Store: è un acquisto singolo, senza rinnovo, al prezzo mostrato al momento dell’acquisto.</li>
      <li>Il credito del pacchetto cala del costo vero di ogni risposta: il numero di domande indicato è una stima e dipende da quanto sono complesse. Il credito non scade, è legato al tuo account Apple e non è convertibile in denaro.</li>
      <li>I rimborsi seguono le regole Apple; se Apple rimborsa un pacchetto, il suo credito viene tolto.</li>
    </ul>

    <h2>Fonti dei valori nutrizionali della chat</h2>
    <p>Quando la chat parla di quanto contiene un alimento in generale usa valori medi presi da: tabelle di composizione degli alimenti del <strong>CREA</strong>, Centro di ricerca Alimenti e Nutrizione (<a href="https://www.alimentinutrizione.it" rel="noopener noreferrer">alimentinutrizione.it</a>); <strong>banca dati svizzera dei valori nutritivi</strong>, versione 7.1, Ufficio federale della sicurezza alimentare e di veterinaria (<a href="https://naehrwertdaten.ch" rel="noopener noreferrer">naehrwertdaten.ch</a>); <strong>USDA FoodData Central</strong>, SR Legacy (<a href="https://fdc.nal.usda.gov" rel="noopener noreferrer">fdc.nal.usda.gov</a>). Se un alimento non c’è, la chat dà una stima. Questi enti non hanno partecipato all’app e non la approvano.</p>

    <h2>Responsabilità</h2>
    <p>Non è obbligatorio un account LifeNex. Sei responsabile dell’uso dell’app e delle decisioni che prendi. LifeNex non è responsabile di danni derivanti da un uso non conforme o da dati Salute incompleti o errati.</p>

    <h2>Limitazione di garanzia</h2>
    <p>L’app è fornita «così com’è», nei limiti consentiti dalla legge. Non garantiamo assenza di interruzioni o errori, né risultati di fitness o salute.</p>

    <h2>Modifiche</h2>
    <p>Possiamo aggiornare questi termini. La data in alto indica l’ultima revisione.</p>

    <p>Domande: <a href="mailto:support@lifenex.it">support@lifenex.it</a> · <a href="../privacy/">Privacy</a></p>
""",
    },
    "en": {
        "title": "Terms of use — LifeNex",
        "h1": "Terms of use",
        "meta": 'Controller: Stefano Toncelli · Contact: <a href="mailto:support@lifenex.it">support@lifenex.it</a><br>Last updated: 26 December 2026',
        "body": """
    <p>By using LifeNex you agree to these terms. If you do not agree, do not use the app.</p>

    <h2>What LifeNex is</h2>
    <p>LifeNex is an iOS wellness and fitness app that <strong>observes</strong> data already in Apple Health and can <strong>motivate</strong> you toward goals you choose. <strong>It is not a medical device</strong>: it does not diagnose, treat, or prescribe therapy, medication, training intensity, or clinical plans.</p>

    <h2>License</h2>
    <p>We grant you a personal, non-exclusive, non-transferable license to use LifeNex on your Apple device. You may not copy, modify, distribute, or reverse-engineer the app beyond what applicable law allows.</p>

    <h2>Apple Health (HealthKit)</h2>
    <p>The app reads Health data only with your consent. Data stays on device except for optional features that need further explicit permission (see the <a href="../privacy/">Privacy policy</a>).</p>

    <h2>Optional smart analysis</h2>
    <p>If you enable consent in Settings and request a reading, LifeNex may send numeric summaries already computed in the app and the muscle status you reported to a gateway to produce text. Usage is capped per subscription period. It does not replace professional advice.</p>

    <h2>Plus and Max subscriptions</h2>
    <ul>
      <li>Purchases and renewals are handled by Apple via the App Store.</li>
      <li>Prices and free trials, if any, are those shown in the App Store at purchase time.</li>
      <li>Manage or cancel in iPhone Settings → Apple ID → Subscriptions.</li>
      <li>Refunds follow Apple’s rules.</li>
      <li>Plus and Max (monthly or yearly) unlock features and AI reading quotas as described in the app.</li>
    </ul>
    <p>Auto-renewable subscriptions are also subject to Apple’s <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/" rel="noopener noreferrer">Standard Licensed Application End User License Agreement (EULA)</a>, in addition to these terms.</p>

    <h2>Chat (optional, 18+)</h2>
    <ul>
      <li>The chat is only for people aged 18 or over and works only after you consent to sending the data needed to answer (see the <a href="../privacy/">Privacy policy</a>).</li>
      <li>Answers come from an artificial intelligence: it can be wrong, even when it sounds sure. Answers help you read your data and are not a diagnosis or medical advice. Do not start, change or stop treatments, medicines, diets or training only because of what you read.</li>
      <li>Each Apple account gets a few free questions, once. After that you can buy a question pack from the App Store: a one-time purchase, with no renewal, at the price shown when you buy.</li>
      <li>The pack’s credit goes down by the real cost of each answer: the number of questions shown is an estimate and depends on how complex they are. The credit does not expire, is linked to your Apple account and cannot be exchanged for money.</li>
      <li>Refunds follow Apple’s rules; if Apple refunds a pack, its credit is removed.</li>
    </ul>

    <h2>Sources of the chat’s nutritional values</h2>
    <p>When the chat talks about what a food generally contains, it uses average values taken from: the food composition tables of <strong>CREA</strong>, the Italian Research Centre for Food and Nutrition (<a href="https://www.alimentinutrizione.it" rel="noopener noreferrer">alimentinutrizione.it</a>); the <strong>Swiss Food Composition Database</strong>, version 7.1, Federal Food Safety and Veterinary Office (<a href="https://naehrwertdaten.ch" rel="noopener noreferrer">naehrwertdaten.ch</a>); <strong>USDA FoodData Central</strong>, SR Legacy (<a href="https://fdc.nal.usda.gov" rel="noopener noreferrer">fdc.nal.usda.gov</a>). If a food is not listed, the chat gives an estimate. These bodies did not take part in the app and do not endorse it.</p>

    <h2>Responsibility</h2>
    <p>No LifeNex account is required. You are responsible for how you use the app and the decisions you make. LifeNex is not liable for damages from non-compliant use or incomplete or inaccurate Health data.</p>

    <h2>Disclaimer</h2>
    <p>The app is provided “as is,” to the extent permitted by law. We do not warrant uninterrupted or error-free operation, or any fitness or health outcomes.</p>

    <h2>Changes</h2>
    <p>We may update these terms. The date above shows the latest revision.</p>

    <p>Questions: <a href="mailto:support@lifenex.it">support@lifenex.it</a> · <a href="../privacy/">Privacy</a></p>
""",
    },
    "fr": {
        "title": "Conditions d’utilisation — LifeNex",
        "h1": "Conditions d’utilisation",
        "meta": 'Responsable : Stefano Toncelli · Contact : <a href="mailto:support@lifenex.it">support@lifenex.it</a><br>Dernière mise à jour : 26 décembre 2026',
        "body": """
    <p>En utilisant LifeNex, vous acceptez ces conditions. Sinon, n’utilisez pas l’app.</p>

    <h2>Qu’est-ce que LifeNex</h2>
    <p>LifeNex est une app iOS de bien-être et de fitness qui <strong>observe</strong> les données déjà présentes dans Apple Santé et peut vous <strong>motiver</strong> vers des objectifs que vous choisissez. <strong>Ce n’est pas un dispositif médical</strong> : elle ne diagnostique pas, ne soigne pas et ne prescrit ni thérapies, ni médicaments, ni intensité d’entraînement.</p>

    <h2>Licence</h2>
    <p>Nous vous accordons une licence personnelle, non exclusive et non transférable pour utiliser LifeNex sur votre appareil Apple.</p>

    <h2>Apple Santé (HealthKit)</h2>
    <p>L’app lit les données Santé uniquement avec votre consentement. Les données restent sur l’appareil, sauf fonctions optionnelles avec autorisation supplémentaire (voir la <a href="../privacy/">politique de confidentialité</a>).</p>

    <h2>Analyse intelligente (optionnelle)</h2>
    <p>Si vous activez le consentement et demandez une lecture, LifeNex peut envoyer des résumés numériques déjà calculés dans l’app et l’état des muscles que vous avez indiqué à une passerelle pour produire un texte. Le service a un plafond par période d’abonnement. Cela ne remplace pas un avis professionnel.</p>

    <h2>Abonnements Plus et Max</h2>
    <ul>
      <li>Achats et renouvellements gérés par Apple via l’App Store.</li>
      <li>Prix et essais affichés dans l’App Store au moment de l’achat.</li>
      <li>Gestion / résiliation : Réglages iPhone → Apple ID → Abonnements.</li>
      <li>Remboursements selon les règles Apple.</li>
    </ul>
    <p>Les abonnements à renouvellement automatique sont aussi soumis à l’<a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/" rel="noopener noreferrer">EULA standard Apple</a>.</p>

    <h2>Chat (facultatif, dès 18 ans)</h2>
    <ul>
      <li>Le chat est réservé aux personnes de 18 ans ou plus et ne fonctionne qu’après votre consentement à l’envoi des données nécessaires pour répondre (voir la <a href="../privacy/">politique de confidentialité</a>).</li>
      <li>Les réponses viennent d’une intelligence artificielle : elle peut se tromper, même quand elle semble sûre. Elles aident à lire vos données et ne sont ni un diagnostic ni un avis médical. Ne commencez, ne modifiez ni n’arrêtez des soins, médicaments, régimes ou entraînements uniquement sur la base de ce que vous lisez.</li>
      <li>Chaque compte Apple dispose de quelques questions gratuites, une seule fois. Ensuite, vous pouvez acheter un pack de questions sur l’App Store : un achat unique, sans renouvellement, au prix affiché au moment de l’achat.</li>
      <li>Le crédit du pack baisse du coût réel de chaque réponse : le nombre de questions indiqué est une estimation et dépend de leur complexité. Le crédit n’expire pas, est lié à votre compte Apple et n’est pas convertible en argent.</li>
      <li>Les remboursements suivent les règles d’Apple ; si Apple rembourse un pack, son crédit est retiré.</li>
    </ul>

    <h2>Sources des valeurs nutritionnelles du chat</h2>
    <p>Quand le chat indique ce que contient un aliment en général, il utilise des valeurs moyennes issues : des tables de composition des aliments du <strong>CREA</strong>, centre de recherche italien Alimentation et Nutrition (<a href="https://www.alimentinutrizione.it" rel="noopener noreferrer">alimentinutrizione.it</a>) ; de la <strong>Base de données suisse des valeurs nutritives</strong>, version 7.1, Office fédéral de la sécurité alimentaire et des affaires vétérinaires (<a href="https://naehrwertdaten.ch" rel="noopener noreferrer">naehrwertdaten.ch</a>) ; de l’<strong>USDA FoodData Central</strong>, SR Legacy (<a href="https://fdc.nal.usda.gov" rel="noopener noreferrer">fdc.nal.usda.gov</a>). Si un aliment n’y figure pas, le chat donne une estimation. Ces organismes n’ont pas participé à l’app et ne la cautionnent pas.</p>

    <h2>Responsabilité</h2>
    <p>Aucun compte LifeNex n’est obligatoire. Vous êtes responsable de l’usage de l’app et de vos décisions.</p>

    <h2>Modifications</h2>
    <p>Nous pouvons mettre à jour ces conditions. La date ci-dessus indique la dernière révision.</p>

    <p>Questions : <a href="mailto:support@lifenex.it">support@lifenex.it</a> · <a href="../privacy/">Confidentialité</a></p>
""",
    },
    "de": {
        "title": "Nutzungsbedingungen — LifeNex",
        "h1": "Nutzungsbedingungen",
        "meta": 'Verantwortlich: Stefano Toncelli · Kontakt: <a href="mailto:support@lifenex.it">support@lifenex.it</a><br>Stand: 26. Dezember 2026',
        "body": """
    <p>Mit der Nutzung von LifeNex akzeptierst du diese Bedingungen. Wenn nicht, verwende die App nicht.</p>

    <h2>Was LifeNex ist</h2>
    <p>LifeNex ist eine iOS-App für Wellness und Fitness, die Daten in Apple Gesundheit <strong>beobachtet</strong> und dich zu selbst gewählten Zielen <strong>motivieren</strong> kann. <strong>Kein Medizinprodukt</strong>: keine Diagnose, Therapie, Medikamente oder Vorgaben zur Trainingsintensität.</p>

    <h2>Lizenz</h2>
    <p>Du erhältst eine persönliche, nicht ausschließliche, nicht übertragbare Lizenz zur Nutzung auf deinem Apple-Gerät.</p>

    <h2>Apple Gesundheit (HealthKit)</h2>
    <p>Die App liest Gesundheitsdaten nur mit deiner Zustimmung. Daten bleiben auf dem Gerät, außer optionale Funktionen mit zusätzlicher Erlaubnis (siehe <a href="../privacy/">Datenschutzerklärung</a>).</p>

    <h2>Optionale intelligente Analyse</h2>
    <p>Mit Zustimmung in den Einstellungen und auf Anfrage kann LifeNex bereits berechnete Zahlenzusammenfassungen und den von dir angegebenen Muskelzustand an ein Gateway senden. Es gibt ein Kontingent pro Abo-Zeitraum. Kein Ersatz für fachlichen Rat.</p>

    <h2>Abos Plus und Max</h2>
    <ul>
      <li>Käufe und Verlängerungen über den App Store von Apple.</li>
      <li>Preise und Testphasen wie im App Store zum Kaufzeitpunkt angezeigt.</li>
      <li>Verwalten/kündigen: iPhone-Einstellungen → Apple-ID → Abonnements.</li>
      <li>Erstattungen nach Apple-Regeln.</li>
    </ul>
    <p>Für Auto-Renew-Abos gilt zusätzlich Apples <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/" rel="noopener noreferrer">Standard-EULA</a>.</p>

    <h2>Chat (optional, ab 18)</h2>
    <ul>
      <li>Der Chat ist nur für Personen ab 18 Jahren und funktioniert erst, nachdem du dem Senden der für die Antwort nötigen Daten zugestimmt hast (siehe <a href="../privacy/">Datenschutzerklärung</a>).</li>
      <li>Es antwortet eine künstliche Intelligenz: Sie kann sich irren, auch wenn sie sicher klingt. Die Antworten helfen, deine Daten zu lesen, und sind keine Diagnose und kein ärztlicher Rat. Beginne, ändere oder beende Behandlungen, Medikamente, Diäten oder Trainings nicht nur wegen dem, was du liest.</li>
      <li>Jeder Apple-Account erhält einmalig einige kostenlose Fragen. Danach kannst du im App Store ein Fragenpaket kaufen: ein einmaliger Kauf ohne Verlängerung, zum beim Kauf angezeigten Preis.</li>
      <li>Das Guthaben des Pakets sinkt um die echten Kosten jeder Antwort: Die angezeigte Zahl der Fragen ist eine Schätzung und hängt davon ab, wie komplex sie sind. Das Guthaben verfällt nicht, ist mit deinem Apple-Account verknüpft und nicht in Geld umtauschbar.</li>
      <li>Erstattungen folgen den Regeln von Apple; erstattet Apple ein Paket, wird sein Guthaben entfernt.</li>
    </ul>

    <h2>Quellen der Nährwerte im Chat</h2>
    <p>Wenn der Chat angibt, was ein Lebensmittel allgemein enthält, verwendet er Durchschnittswerte aus: den Nährwerttabellen des <strong>CREA</strong>, des italienischen Forschungszentrums für Lebensmittel und Ernährung (<a href="https://www.alimentinutrizione.it" rel="noopener noreferrer">alimentinutrizione.it</a>); der <strong>Schweizer Nährwertdatenbank</strong>, Version 7.1, Bundesamt für Lebensmittelsicherheit und Veterinärwesen (<a href="https://naehrwertdaten.ch" rel="noopener noreferrer">naehrwertdaten.ch</a>); <strong>USDA FoodData Central</strong>, SR Legacy (<a href="https://fdc.nal.usda.gov" rel="noopener noreferrer">fdc.nal.usda.gov</a>). Fehlt ein Lebensmittel, gibt der Chat eine Schätzung an. Diese Stellen waren nicht an der App beteiligt und empfehlen sie nicht.</p>

    <h2>Verantwortung</h2>
    <p>Kein LifeNex-Konto erforderlich. Du bist für die Nutzung der App und deine Entscheidungen verantwortlich.</p>

    <h2>Änderungen</h2>
    <p>Wir können diese Bedingungen aktualisieren. Das Datum oben zeigt die letzte Fassung.</p>

    <p>Fragen: <a href="mailto:support@lifenex.it">support@lifenex.it</a> · <a href="../privacy/">Datenschutz</a></p>
""",
    },
    "es": {
        "title": "Términos de uso — LifeNex",
        "h1": "Términos de uso",
        "meta": 'Responsable: Stefano Toncelli · Contacto: <a href="mailto:support@lifenex.it">support@lifenex.it</a><br>Última actualización: 26 de diciembre de 2026',
        "body": """
    <p>Al usar LifeNex aceptas estos términos. Si no estás de acuerdo, no uses la app.</p>

    <h2>Qué es LifeNex</h2>
    <p>LifeNex es una app para iOS de bienestar y fitness que <strong>observa</strong> los datos que ya están en Apple Salud y puede <strong>motivarte</strong> hacia los objetivos que tú eliges. <strong>No es un dispositivo médico</strong>: no diagnostica, no cura y no prescribe terapias, medicamentos, intensidades de entrenamiento ni planes clínicos.</p>

    <h2>Licencia de uso</h2>
    <p>Te concedemos una licencia personal, no exclusiva e intransferible para usar LifeNex en tu dispositivo Apple. No puedes copiar, modificar, distribuir ni aplicar ingeniería inversa a la app más allá de lo que permita la ley.</p>

    <h2>Apple Salud (HealthKit)</h2>
    <p>La app lee los datos de Salud solo con tu consentimiento. Los datos se quedan en el dispositivo, salvo las funciones opcionales que necesitan una autorización adicional (ver la <a href="../privacy/">Política de privacidad</a>).</p>

    <h2>Análisis inteligente (opcional)</h2>
    <p>Si activas el consentimiento en Preferencias y pides una lectura, LifeNex puede enviar resúmenes numéricos ya calculados en la app y el estado de los músculos que has indicado a una pasarela para producir un texto. El servicio tiene un límite de lecturas por periodo de suscripción. No sustituye la opinión de un profesional.</p>

    <h2>Suscripciones Plus y Max</h2>
    <ul>
      <li>Las compras y renovaciones las gestiona Apple a través del App Store.</li>
      <li>Los precios y las pruebas gratuitas, si las hay, son los que muestra el App Store en el momento de la compra.</li>
      <li>Puedes gestionar o cancelar la suscripción en Ajustes del iPhone → Apple ID → Suscripciones.</li>
      <li>Los reembolsos siguen las reglas de Apple.</li>
      <li>Plus y Max (mensual o anual) desbloquean funciones y cuotas de análisis inteligente como se describe en la app.</li>
    </ul>
    <p>A las suscripciones de renovación automática se aplica también el <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/" rel="noopener noreferrer">Contrato de licencia de usuario final estándar (EULA) de Apple</a>, además de estos términos.</p>

    <h2>Chat (opcional, desde los 18 años)</h2>
    <ul>
      <li>El chat es solo para personas de 18 años o más y funciona solo después de tu consentimiento al envío de los datos necesarios para responder (ver la <a href="../privacy/">política de privacidad</a>).</li>
      <li>Responde una inteligencia artificial: puede equivocarse, incluso cuando parece segura. Las respuestas ayudan a leer tus datos y no son un diagnóstico ni un consejo médico. No empieces, cambies ni suspendas tratamientos, medicamentos, dietas o entrenamientos solo por lo que leas.</li>
      <li>Cada cuenta de Apple tiene algunas preguntas gratuitas, una sola vez. Después puedes comprar un paquete de preguntas en la App Store: una compra única, sin renovación, al precio mostrado en el momento de la compra.</li>
      <li>El crédito del paquete baja según el coste real de cada respuesta: el número de preguntas indicado es una estimación y depende de lo complejas que sean. El crédito no caduca, está vinculado a tu cuenta de Apple y no se puede cambiar por dinero.</li>
      <li>Los reembolsos siguen las reglas de Apple; si Apple reembolsa un paquete, se retira su crédito.</li>
    </ul>

    <h2>Fuentes de los valores nutricionales del chat</h2>
    <p>Cuando el chat habla de lo que contiene un alimento en general, usa valores medios tomados de: las tablas de composición de alimentos del <strong>CREA</strong>, centro italiano de investigación en Alimentación y Nutrición (<a href="https://www.alimentinutrizione.it" rel="noopener noreferrer">alimentinutrizione.it</a>); la <strong>base de datos suiza de valores nutritivos</strong>, versión 7.1, Oficina Federal de Seguridad Alimentaria y Veterinaria (<a href="https://naehrwertdaten.ch" rel="noopener noreferrer">naehrwertdaten.ch</a>); <strong>USDA FoodData Central</strong>, SR Legacy (<a href="https://fdc.nal.usda.gov" rel="noopener noreferrer">fdc.nal.usda.gov</a>). Si un alimento no está, el chat da una estimación. Estos organismos no han participado en la app ni la avalan.</p>

    <h2>Responsabilidad</h2>
    <p>No hace falta una cuenta de LifeNex. Eres responsable del uso de la app y de las decisiones que tomes. LifeNex no se hace responsable de daños derivados de un uso no conforme o de datos de Salud incompletos o erróneos.</p>

    <h2>Limitación de garantía</h2>
    <p>La app se ofrece «tal cual», en la medida en que lo permita la ley. No garantizamos que funcione sin interrupciones ni errores, ni resultados de fitness o de salud.</p>

    <h2>Cambios</h2>
    <p>Podemos actualizar estos términos. La fecha de arriba indica la última revisión.</p>

    <p>Preguntas: <a href="mailto:support@lifenex.it">support@lifenex.it</a> · <a href="../privacy/">Privacidad</a></p>
""",
    },
}


def terms_html(lang: str) -> str:
    t = TERMS[lang]
    p = PRIVACY[lang]
    codes = LANGS
    if lang == "it":
        asset = "../assets/"
        css = "../styles.css"
        hrefs = {code: "./" if code == "it" else f"../{code}/terms/" for code in codes}
    else:
        asset = "../../assets/"
        css = "../../styles.css"
        hrefs = {code: "./" if code == lang else ("../../terms/" if code == "it" else f"../../{code}/terms/") for code in codes}
    active = ' class="active"'
    links = "\n".join(
        f'          <a href="{hrefs[code]}"{active if code == lang else ""}>{code.upper()}</a>'
        for code in codes
    )
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{t['title']}</title>
  <link rel="icon" href="{asset}app-icon.png" type="image/png">
  <link rel="apple-touch-icon" href="{asset}apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;600;700&family=Syne:wght@600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{css}">
{lang_head(lang, "terms")}
</head>
<body class="page-shell">
  <header class="site-header">
    <div class="header-inner">
      <a class="brand" href="../">
        <img src="{asset}app-icon.png" alt="" width="36" height="36">
        LifeNex
      </a>
      <div class="header-right">
        <nav class="nav-links" aria-label="Main">
          <a href="../">{COPY[lang]['nav_home']}</a>
          <a href="../privacy/">{p['nav']}</a>
          <a class="active" href="./">{COPY[lang]['nav_terms']}</a>
          <a href="mailto:support@lifenex.it">{p['contact']}</a>
        </nav>
        <div class="lang-switch" aria-label="Language">
{links}
        </div>
      </div>
    </div>
  </header>
  <article class="legal-page">
    <h1>{t['h1']}</h1>
    <p class="legal-meta">{t['meta']}</p>
{t['body']}  </article>
  <footer class="site-footer">
    <div class="footer-inner">
      <span>© 2026 LifeNex</span>
      <a href="../">{p['back']}</a>
    </div>
  </footer>
</body>
</html>
"""


def main():
    for lang in LANGS:
        if lang == "it":
            path = ROOT / "index.html"
        else:
            path = ROOT / lang / "index.html"
            path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(home_html(lang))
        print("wrote", path)

        if lang == "it":
            ppath = ROOT / "privacy" / "index.html"
        else:
            ppath = ROOT / lang / "privacy" / "index.html"
            ppath.parent.mkdir(parents=True, exist_ok=True)
        ppath.write_text(privacy_html(lang))
        print("wrote", ppath)

        tpath = (ROOT if lang == "it" else ROOT / lang) / "terms" / "index.html"
        tpath.parent.mkdir(parents=True, exist_ok=True)
        tpath.write_text(terms_html(lang))
        print("wrote", tpath)



def write_seo_files():
    """sitemap.xml con le alternative di lingua, robots.txt e llms.txt."""
    import datetime
    today = datetime.date.today().isoformat()
    entries = []
    for page in ("home", "privacy", "terms"):
        for lang in LANGS:
            alts = "".join(
                f'\n    <xhtml:link rel="alternate" hreflang="{code}" href="{page_url(code, page)}"/>' for code in LANGS
            )
            priority = "1.0" if page == "home" else "0.3"
            entries.append(
                f"  <url>\n    <loc>{page_url(lang, page)}</loc>\n    <lastmod>{today}</lastmod>\n"
                f"    <priority>{priority}</priority>{alts}\n  </url>"
            )
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + "\n".join(entries) + "\n</urlset>\n"
    )
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")
    (ROOT / "llms.txt").write_text(f"""# LifeNex

> LifeNex is an iOS app for health and fitness. Record your workouts with the device you prefer (best with Apple Watch): everything flows into Apple Health, and LifeNex turns it into goals, session comparisons and AI analysis of your progress. Available in Italian, English, French, German, Spanish, Portuguese, Dutch, Japanese, Korean and Traditional Chinese.

- App Store: {APP_STORE_URL}
- Price: free to download; Plus and Max subscriptions unlock 3D maps and videos, goals and AI analysis.
- Platform: iPhone and iPad (iOS), works with Apple Watch and any device or app that writes to Apple Health.
- Privacy: LifeNex reads Health data read-only; data stays on the user's iPhone. AI analysis is optional and, with consent, sends only numeric summaries and the muscle status the user reported.
- Developer: Stefano Toncelli (Italy). Support: support@lifenex.it

## Main features

- Workout analysis: duration, distance, pace, heart rate, zones, elevation and GPS map for every session.
- Compare two sessions on the same route, side by side on a 3D map.
- Relive any route in Satellite 3D and create a shareable 3D video (route flight or highlights).
- Training load over time compared with your usual rhythm; recovery, HRV (including Recovery HRV on Apple Watch Series 12 and Ultra 4), resting heart rate, VO2 max, sleep, weight and body composition.
- Stress through the day (from heart rate and HRV), last night's sleep with its stages, and a diary of the last days bringing sleep, stress and sports together.
- Goals and AI analysis of the last 30 days, written in plain words, with suggestions (not medical advice).

## Pages

- [Home (Italian)]({page_url("it", "home")})
- [Home (English)]({page_url("en", "home")})
- [Accueil (français)]({page_url("fr", "home")})
- [Startseite (Deutsch)]({page_url("de", "home")})
- [Inicio (español)]({page_url("es", "home")})
- [Privacy policy]({page_url("en", "privacy")})
- [Terms of use]({page_url("en", "terms")})
""")
    print("wrote sitemap.xml, robots.txt, llms.txt")


if __name__ == "__main__":
    main()
    write_seo_files()
