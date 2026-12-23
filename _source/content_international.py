# -*- coding: utf-8 -*-
"""Localised coffee wood landing pages (Owner instruction 2026-12-23: add German, French,
Spanish and Japanese). One buyer-facing page per language at /de/, /fr/, /es/ and /ja/.

Every figure is taken from the English source of truth (content_helpers / coffeewoodchew.com):
MOQ, samples, lead times, Incoterms, payment, QC, documents, SGS scope and carton counts.
Correspondence stays in English and each page says so. Do not add claims here that the
English site does not make (no caffeine-free, splinter-free or dental claims)."""
from html import escape
from common import page, write_page, EMAIL, PHONE, PHONE_TEL, WHATSAPP_BTN, WHATSAPP_URL
from content_helpers import spec_table, section, p, ul, table

IMG = "/assets/img/"
SIZES = ("XS", "S", "M", "L", "XL", "XXL")
LENGTH = ("10\u201311 cm", "13\u201314 cm", "17\u201318 cm", "18\u201319 cm", "20\u201321 cm", "22\u201323 cm")
WEIGHT = ("23\u201330 g", "35\u201345 g", "90\u2013110 g", "120\u2013180 g", "230\u2013400 g", "325\u2013600 g")
DOG = (None, "3\u20135 kg", "5\u20138 kg", "8\u201312 kg", "12\u201320 kg", None)
CARTON_BULK = (None, "512", "224", "126", "85", None)
CARTON = (None, None, "120", "100", "50", None)

L = {}

L["de"] = dict(
 title="Kaffeeholz-Kauartikel f\u00fcr Hunde \u2013 Gro\u00dfhandel & Private Label | VietPaw",
 description="Kaffeeholz-Kaustangen aus Vietnam f\u00fcr Marken, Gro\u00dfh\u00e4ndler und Importeure: sechs Gr\u00f6\u00dfen, ab 50 St\u00fcck pro Produkt, 3 kostenlose Muster, Feuchte unter 14 %.",
 eyebrow="VietPaw \u00b7 Naturkauartikel aus Vietnam",
 h1="Kaffeeholz-Kauartikel f\u00fcr Hunde aus Vietnam \u2013 Gro\u00dfhandel & Private Label ab 50 St\u00fcck",
 lede="VietPaw ist die B2B-Marke von WINVN INT CO., LTD mit zwei Werken in Dak Lak und Gia Lai. Dort werden Kaustangen aus Kaffeeholz sowie Spielzeug aus Kokosfaser, Hanf und Luffa hergestellt und verpackt; der Versand erfolgt ab unserem Exportlager in Ho-Chi-Minh-Stadt \u2013 f\u00fcr Marken, Gro\u00dfh\u00e4ndler und Einzelh\u00e4ndler.",
 cta="Kostenlose Muster anfordern",
 proof=("SGS-gepr\u00fcft: Schwermetalle, ASTM F963 \u00a74.3.5", "Export in \u00fcber 40 L\u00e4nder",
        "Feuchte unter 14 % beim Verpacken", "3 kostenlose Muster, Versand zahlt der K\u00e4ufer"),
 supply_t="Was wir liefern",
 supply="Gro\u00dfhandel ab Lager mit freigegebener Standardspezifikation, Private Label mit Ihrer Gravur, Ihren Etiketten oder Ihrer bedruckten Verpackung, oder OEM/ODM f\u00fcr eine neue Konstruktion nach Ihrer Vorgabe. Standardprodukte gibt es ab 50 St\u00fcck pro Produkt; Gr\u00f6\u00dfen lassen sich innerhalb dieser 50 St\u00fcck mischen, und ein Produkt mit eigenem Label hat dasselbe Minimum.",
 sizes_t="Gr\u00f6\u00dfen und Kartonmengen",
 headers=("Gr\u00f6\u00dfe", "L\u00e4nge", "Gewicht", "Richtwert Hundegewicht", "St\u00fcck pro Karton, lose (Bulk)", "St\u00fcck pro Karton, Einzelverpackung"),
 upto="Bis 3 kg", over="20 kg und mehr", onreq="Auf Anfrage",
 caption="Referenzwerte. Kaffeeholz ist ein Naturmaterial; das Gewicht schwankt innerhalb jeder Gr\u00f6\u00dfe. Das Hundegewicht ist ein Ausgangspunkt f\u00fcr die Gr\u00f6\u00dfenwahl, keine tier\u00e4rztliche Beurteilung. Masterkarton 51 \u00d7 31 \u00d7 39 cm.",
 terms_t="Bestellbedingungen", terms_h=("Punkt", "Bedingung"),
 terms=(("Mindestmenge", "Ab 50 St\u00fcck pro Produkt, Gr\u00f6\u00dfen mischbar."),
        ("Muster", "3 kostenlose Muster pro Kunde; der K\u00e4ufer tr\u00e4gt die Kurierkosten. Standardmuster werden innerhalb eines Arbeitstages nach Best\u00e4tigung versendet."),
        ("Produktionszeit", "Neutrale Ware: 8\u201310 Tage f\u00fcr 50\u2013200 St\u00fcck, 10\u201315 Tage f\u00fcr 200\u20131.000 St\u00fcck, 25\u201327 Tage f\u00fcr 1.000\u20135.000 St\u00fcck, 30\u201345 Tage f\u00fcr einen 20-Fu\u00df-Container. Seefracht ab Cat Lai: etwa 28\u201345 Tage bis in die EU oder die USA."),
        ("Incoterms", "EXW, FCA, FOB, CIF, DAP und DDP, jeweils mit benanntem Ort."),
        ("Zahlung", "30 % Anzahlung bei Lagerware, 50 % bei eigenem Label oder bedruckter Verpackung; Restbetrag gegen Versanddokumente.")),
 qc_t="Qualit\u00e4tskontrolle",
 qc=("Feuchte unter 14 % vor dem Verpacken, pro Charge gemessen; danach vakuumverpackt mit Trockenmittelbeutel.",
     "\u00b13 mm L\u00e4ngentoleranz bei der Stangenlinie.",
     "Jedes St\u00fcck mit Riss wird bei der Sortierung aussortiert.",
     "F\u00fcnf Kontrollpunkte zwischen Rohstamm und versiegeltem Karton."),
 docs_t="Dokumente und Pr\u00fcfbericht",
 docs="Handelsrechnung, Packliste und Konnossement oder Luftfrachtbrief; Ursprungszeugnis in der passenden Form, zum Beispiel EUR.1 f\u00fcr die EU (EVFTA), Form VJ f\u00fcr Japan oder Form B; Pflanzengesundheits- und Begasungszeugnis je Sendung. HS-Code 4421.99 \u2013 bitte von Ihrem Zollagenten best\u00e4tigen lassen.",
 sgs="Kaffeeholz-Kaustangen wurden im September 2026 von SGS Vietnam gepr\u00fcft: acht l\u00f6sliche Schwermetalle nach ASTM F963-23, Abschnitt 4.3.5, Muster Gr\u00f6\u00dfe L, alle nicht nachweisbar, Ergebnis PASS. Der Bericht gilt f\u00fcr das eingereichte Muster.",
 sgs_link="Vollst\u00e4ndigen Bericht ansehen (Englisch)",
 safety="Nur f\u00fcr beaufsichtigtes Kauen, kein Futter. W\u00e4hlen Sie eine Gr\u00f6\u00dfe, die nicht ganz verschluckt werden kann.",
 contact_t="Kontakt",
 contact="Ihre Ansprechpartnerin ist Sarah, die Exportanfragen direkt bearbeitet. Wir antworten in der Regel innerhalb eines Arbeitstages (vietnamesische Zeit, UTC+7). Die Korrespondenz f\u00fchren wir auf Englisch.",
 form_note="Das Anfrageformular ist auf Englisch; nur die E-Mail-Adresse ist Pflicht.",
 more="Vollst\u00e4ndige Spezifikation auf Englisch: <a href=\"/products/coffee-wood-dog-chew/\">Kaffeeholz-Kaustangen</a>, <a href=\"/factory/\">Werke</a>, <a href=\"/certifications/\">Pr\u00fcfungen und Dokumente</a>.",
 bar="Bereit, Muster f\u00fcr Ihr Sortiment zu pr\u00fcfen?", bar_cta="Muster anfordern",
)

L["fr"] = dict(
 title="B\u00e2tonnets \u00e0 m\u00e2cher en bois de caf\u00e9ier \u2013 Gros & marque priv\u00e9e | VietPaw",
 description="B\u00e2tonnets \u00e0 m\u00e2cher en bois de caf\u00e9ier fabriqu\u00e9s au Vietnam pour marques, grossistes et importateurs : six tailles, d\u00e8s 50 pi\u00e8ces par produit, 3 \u00e9chantillons gratuits.",
 eyebrow="VietPaw \u00b7 Articles \u00e0 m\u00e2cher naturels du Vietnam",
 h1="B\u00e2tonnets \u00e0 m\u00e2cher en bois de caf\u00e9ier pour chiens, fabriqu\u00e9s au Vietnam \u2013 gros et marque priv\u00e9e d\u00e8s 50 pi\u00e8ces",
 lede="VietPaw est la marque B2B de WINVN INT CO., LTD, qui exploite deux usines \u00e0 Dak Lak et Gia Lai. Les b\u00e2tonnets en bois de caf\u00e9ier et les jouets en fibre de coco, chanvre et luffa y sont fabriqu\u00e9s et emball\u00e9s, puis exp\u00e9di\u00e9s depuis notre entrep\u00f4t d\u2019export d\u2019H\u00f4 Chi Minh-Ville aux marques, grossistes et d\u00e9taillants.",
 cta="Demander des \u00e9chantillons gratuits",
 proof=("Test\u00e9 par SGS : m\u00e9taux lourds, ASTM F963 \u00a74.3.5", "Export\u00e9 dans plus de 40 pays",
        "Humidit\u00e9 inf\u00e9rieure \u00e0 14 % \u00e0 l\u2019emballage", "3 \u00e9chantillons gratuits, transport \u00e0 votre charge"),
 supply_t="Ce que nous fournissons",
 supply="Vente en gros sur stock selon une sp\u00e9cification standard valid\u00e9e, marque priv\u00e9e avec votre gravure, vos \u00e9tiquettes ou votre emballage imprim\u00e9, ou OEM/ODM pour une nouvelle construction selon votre cahier des charges. Les produits standard sont disponibles d\u00e8s 50 pi\u00e8ces par produit ; les tailles peuvent \u00eatre panach\u00e9es dans ces 50 pi\u00e8ces, et un produit sous votre marque a le m\u00eame minimum.",
 sizes_t="Tailles et quantit\u00e9s par carton",
 headers=("Taille", "Longueur", "Poids", "Poids du chien (rep\u00e8re)", "Pi\u00e8ces par carton, en vrac", "Pi\u00e8ces par carton, emballage individuel"),
 upto="Jusqu\u2019\u00e0 3 kg", over="20 kg et plus", onreq="Sur demande",
 caption="Valeurs de r\u00e9f\u00e9rence. Le bois de caf\u00e9ier est un mat\u00e9riau naturel ; le poids varie dans chaque taille. Le poids du chien sert de point de d\u00e9part pour choisir la taille, ce n\u2019est pas un avis v\u00e9t\u00e9rinaire. Carton ma\u00eetre 51 \u00d7 31 \u00d7 39 cm.",
 terms_t="Conditions de commande", terms_h=("Point", "Condition"),
 terms=(("Quantit\u00e9 minimale", "D\u00e8s 50 pi\u00e8ces par produit, tailles panachables."),
        ("\u00c9chantillons", "3 \u00e9chantillons gratuits par client ; l\u2019acheteur prend en charge le coursier. Les \u00e9chantillons standard partent sous un jour ouvr\u00e9 apr\u00e8s confirmation."),
        ("D\u00e9lai de production", "Produits neutres : 8\u201310 jours pour 50\u2013200 pi\u00e8ces, 10\u201315 jours pour 200\u20131 000 pi\u00e8ces, 25\u201327 jours pour 1 000\u20135 000 pi\u00e8ces, 30\u201345 jours pour un conteneur 20 pieds. Transit maritime depuis Cat Lai : environ 28\u201345 jours vers l\u2019UE ou les \u00c9tats-Unis."),
        ("Incoterms", "EXW, FCA, FOB, CIF, DAP et DDP, toujours avec le lieu convenu."),
        ("Paiement", "Acompte de 30 % sur une commande en stock, 50 % avec votre marque ou un emballage imprim\u00e9 ; solde contre documents d\u2019exp\u00e9dition.")),
 qc_t="Contr\u00f4le qualit\u00e9",
 qc=("Humidit\u00e9 inf\u00e9rieure \u00e0 14 % avant emballage, mesur\u00e9e par lot ; puis mise sous vide avec un sachet d\u00e9shydratant.",
     "Tol\u00e9rance de longueur de \u00b13 mm sur la gamme de b\u00e2tonnets.",
     "Toute pi\u00e8ce fissur\u00e9e est \u00e9cart\u00e9e au tri.",
     "Cinq points de contr\u00f4le entre la tige brute et le carton scell\u00e9."),
 docs_t="Documents et rapport d\u2019essai",
 docs="Facture commerciale, liste de colisage et connaissement ou LTA ; certificat d\u2019origine adapt\u00e9 \u00e0 la destination, par exemple EUR.1 pour l\u2019UE (accord UE\u2013Vietnam), formulaire VJ pour le Japon ou formulaire B ; certificats phytosanitaire et de fumigation par exp\u00e9dition. Code SH 4421.99, \u00e0 confirmer par votre commissionnaire en douane.",
 sgs="Les b\u00e2tonnets en bois de caf\u00e9ier ont \u00e9t\u00e9 test\u00e9s par SGS Vietnam en septembre 2026 : huit m\u00e9taux lourds solubles selon ASTM F963-23, article 4.3.5, \u00e9chantillon taille L, tous non d\u00e9tect\u00e9s, conclusion PASS. Le rapport couvre l\u2019\u00e9chantillon soumis.",
 sgs_link="Voir le rapport complet (en anglais)",
 safety="Pour une mastication sous surveillance uniquement, ce n\u2019est pas un aliment. Choisissez une taille qui ne peut pas \u00eatre aval\u00e9e enti\u00e8re.",
 contact_t="Contact",
 contact="Votre interlocutrice est Sarah, qui traite directement les demandes export. Nous r\u00e9pondons g\u00e9n\u00e9ralement sous un jour ouvr\u00e9 (heure du Vietnam, UTC+7). Nos \u00e9changes se font en anglais.",
 form_note="Le formulaire de demande est en anglais ; seul l\u2019e-mail est obligatoire.",
 more="Sp\u00e9cification compl\u00e8te en anglais : <a href=\"/products/coffee-wood-dog-chew/\">b\u00e2tonnets en bois de caf\u00e9ier</a>, <a href=\"/factory/\">usines</a>, <a href=\"/certifications/\">essais et documents</a>.",
 bar="Pr\u00eat \u00e0 tester des \u00e9chantillons pour votre gamme ?", bar_cta="Demander des \u00e9chantillons",
)

L["es"] = dict(
 title="Mordedores de madera de caf\u00e9 \u2013 Mayorista y marca blanca | VietPaw",
 description="Mordedores de madera de caf\u00e9 fabricados en Vietnam para marcas, mayoristas e importadores: seis tallas, desde 50 piezas por producto, 3 muestras gratis, humedad < 14 %.",
 eyebrow="VietPaw \u00b7 Mordedores naturales de Vietnam",
 h1="Mordedores de madera de caf\u00e9 para perros, fabricados en Vietnam \u2013 mayorista y marca blanca desde 50 piezas",
 lede="VietPaw es la marca B2B de WINVN INT CO., LTD, que opera dos f\u00e1bricas en Dak Lak y Gia Lai. All\u00ed se fabrican y embalan los mordedores de madera de caf\u00e9 y los juguetes de fibra de coco, c\u00e1\u00f1amo y lufa, que se env\u00edan desde nuestro almac\u00e9n de exportaci\u00f3n en Ciudad Ho Chi Minh a marcas, mayoristas y minoristas.",
 cta="Solicitar muestras gratis",
 proof=("Analizado por SGS: metales pesados, ASTM F963 \u00a74.3.5", "Exportado a m\u00e1s de 40 pa\u00edses",
        "Humedad inferior al 14 % al embalar", "3 muestras gratis, el env\u00edo lo paga usted"),
 supply_t="Qu\u00e9 suministramos",
 supply="Venta al por mayor desde stock con una especificaci\u00f3n est\u00e1ndar aprobada, marca blanca con su grabado, etiquetas o embalaje impreso, u OEM/ODM para una construcci\u00f3n nueva seg\u00fan su dise\u00f1o. Los productos est\u00e1ndar se venden desde 50 piezas por producto; las tallas pueden combinarse dentro de esas 50 piezas y un producto con su marca tiene el mismo m\u00ednimo.",
 sizes_t="Tallas y unidades por caja",
 headers=("Talla", "Longitud", "Peso", "Peso orientativo del perro", "Piezas por caja, a granel", "Piezas por caja, envase individual"),
 upto="Hasta 3 kg", over="20 kg o m\u00e1s", onreq="Bajo pedido",
 caption="Valores de referencia. La madera de caf\u00e9 es un material natural; el peso var\u00eda dentro de cada talla. El peso del perro es un punto de partida para elegir la talla, no una evaluaci\u00f3n veterinaria. Caja m\u00e1ster de 51 \u00d7 31 \u00d7 39 cm.",
 terms_t="Condiciones de pedido", terms_h=("Punto", "Condici\u00f3n"),
 terms=(("Pedido m\u00ednimo", "Desde 50 piezas por producto, tallas combinables."),
        ("Muestras", "3 muestras gratis por cliente; el comprador paga el mensajero. Las muestras est\u00e1ndar se env\u00edan en 1 d\u00eda laborable tras la confirmaci\u00f3n."),
        ("Plazo de producci\u00f3n", "Producto sin marca: 8\u201310 d\u00edas para 50\u2013200 piezas, 10\u201315 d\u00edas para 200\u20131.000, 25\u201327 d\u00edas para 1.000\u20135.000 y 30\u201345 d\u00edas para un contenedor de 20 pies. Tr\u00e1nsito mar\u00edtimo desde Cat Lai: unos 28\u201345 d\u00edas a la UE o EE. UU."),
        ("Incoterms", "EXW, FCA, FOB, CIF, DAP y DDP, siempre con el lugar convenido."),
        ("Pago", "Anticipo del 30 % en pedidos de stock y del 50 % con su marca o embalaje impreso; resto contra documentos de embarque.")),
 qc_t="Control de calidad",
 qc=("Humedad inferior al 14 % antes de embalar, medida por lote; despu\u00e9s se envasa al vac\u00edo con un sobre desecante.",
     "Tolerancia de longitud de \u00b13 mm en la l\u00ednea de palitos.",
     "Toda pieza agrietada se retira en la clasificaci\u00f3n.",
     "Cinco puntos de control entre el tallo en bruto y la caja sellada."),
 docs_t="Documentos e informe de ensayo",
 docs="Factura comercial, lista de empaque y conocimiento de embarque o gu\u00eda a\u00e9rea; certificado de origen seg\u00fan el destino, por ejemplo EUR.1 para la UE (EVFTA), formulario VJ para Jap\u00f3n o formulario B; certificados fitosanitario y de fumigaci\u00f3n por env\u00edo. C\u00f3digo SA 4421.99, a confirmar con su agente de aduanas.",
 sgs="SGS Vietnam analiz\u00f3 los mordedores de madera de caf\u00e9 en septiembre de 2026: ocho metales pesados solubles seg\u00fan ASTM F963-23, apartado 4.3.5, muestra talla L, todos no detectados, conclusi\u00f3n PASS. El informe cubre la muestra enviada.",
 sgs_link="Ver el informe completo (en ingl\u00e9s)",
 safety="Solo para masticar bajo supervisi\u00f3n; no es un alimento. Elija una talla que no pueda tragarse entera.",
 contact_t="Contacto",
 contact="Su contacto es Sarah, que atiende directamente las consultas de exportaci\u00f3n. Normalmente respondemos en un d\u00eda laborable (hora de Vietnam, UTC+7). La correspondencia es en ingl\u00e9s.",
 form_note="El formulario de solicitud est\u00e1 en ingl\u00e9s; solo el correo electr\u00f3nico es obligatorio.",
 more="Especificaci\u00f3n completa en ingl\u00e9s: <a href=\"/products/coffee-wood-dog-chew/\">mordedores de madera de caf\u00e9</a>, <a href=\"/factory/\">f\u00e1bricas</a>, <a href=\"/certifications/\">ensayos y documentos</a>.",
 bar="\u00bfListo para probar muestras para su gama?", bar_cta="Solicitar muestras",
)

L["ja"] = dict(
 title="コーヒーウッド犬用チュー 卸売・OEM（ベトナム製）| VietPaw",
 description="ベトナム製コーヒーウッドの犬用チュースティック。ブランド・卸売・輸入業者向け、6サイズ、1製品50個から、無料サンプル3点、梱包時含水率14%未満。",
 eyebrow="VietPaw \u00b7 ベトナム産の天然チュー",
 h1="ベトナム製コーヒーウッド犬用チュー：卸売・プライベートブランド、50個から",
 lede="VietPawは、ダクラク省とザライ省で2つの工場を運営するWINVN INT CO., LTDのB2Bブランドです。コーヒーウッドのチューと、ココナッツファイバー、ヘンプ、ヘチマ素材のおもちゃを両工場で製造・梱包し、ホーチミン市の輸出倉庫からブランド・卸売・小売の皆様へ出荷しています。",
 cta="無料サンプルを依頼する",
 proof=("SGS試験済み：重金属（ASTM F963 \u00a74.3.5）", "40か国以上へ輸出",
        "梱包時の含水率14%未満", "無料サンプル3点（送料はお客様負担）"),
 supply_t="供給内容",
 supply="承認済みの標準仕様による在庫からの卸売、刻印・ラベル・印刷パッケージによるプライベートブランド、またはご指定の設計による新規製品のOEM/ODMに対応します。標準品は1製品50個から。50個の中でサイズの組み合わせが可能で、プライベートブランド品も同じ最小数量です。",
 sizes_t="サイズとカートン入数",
 headers=("サイズ", "長さ", "重量", "犬の体重の目安", "カートン入数（バルク）", "カートン入数（個包装）"),
 upto="3 kgまで", over="20 kg以上", onreq="お問い合わせください",
 caption="参考値です。コーヒーウッドは天然素材のため、各サイズ内で重量にばらつきがあります。犬の体重はサイズ選びの目安であり、獣医学的な判断ではありません。マスターカートン 51 \u00d7 31 \u00d7 39 cm。",
 terms_t="取引条件", terms_h=("項目", "条件"),
 terms=(("最小発注数量", "1製品50個から。サイズの組み合わせ可。"),
        ("サンプル", "お客様1社につき無料サンプル3点。送料はお客様負担です。内容確定後、標準サンプルは1営業日以内に発送します。"),
        ("生産リードタイム", "無地品：50〜200個で8〜10日、200〜1,000個で10〜15日、1,000〜5,000個で25〜27日、20フィートコンテナ1本で30〜45日。カットライ港からEU・米国への海上輸送は約28〜45日です。"),
        ("インコタームズ", "EXW、FCA、FOB、CIF、DAP、DDP（いずれも指定地を明記）。"),
        ("支払条件", "在庫品は30%前払い、プライベートブランドまたは印刷パッケージの場合は50%前払い。残金は船積書類と引き換えです。")),
 qc_t="品質管理",
 qc=("梱包前の含水率14%未満をロットごとに測定し、乾燥剤入りで真空包装します。",
     "スティックの長さ公差は \u00b13 mm です。",
     "選別時にひび割れのある品はすべて除外します。",
     "原木から封緘カートンまで5か所で品質を確認します。"),
 docs_t="輸出書類と試験報告書",
 docs="商業送り状、梱包明細書、船荷証券または航空運送状。原産地証明書は仕向地に合わせて発行します（例：日本向けForm VJ、EU向けEUR.1、Form B）。植物検疫証明書と燻蒸証明書は出荷ごとに手配します。HSコード 4421.99（通関業者にご確認ください）。",
 sgs="コーヒーウッドのチュースティックは2026年9月にSGSベトナムで試験を受けました。ASTM F963-23 第4.3.5項に基づく可溶性重金属8元素、サンプルはLサイズで、すべて不検出、判定はPASSです。報告書は提出サンプルに対するものです。",
 sgs_link="報告書の全文を見る（英語）",
 safety="監督下でのみ使用してください。食品ではありません。丸飲みできない大きさのサイズを選んでください。",
 contact_t="お問い合わせ",
 contact="担当はSarahで、輸出のお問い合わせに直接対応します。通常1営業日以内（ベトナム時間 UTC+7）に返信します。やり取りは英語で行います。",
 form_note="お問い合わせフォームは英語です。必須項目はメールアドレスのみです。",
 more="英語の詳細仕様：<a href=\"/products/coffee-wood-dog-chew/\">コーヒーウッドチュー</a>、<a href=\"/factory/\">工場</a>、<a href=\"/certifications/\">試験・書類</a>。",
 bar="貴社の品揃えに合うサンプルをお試しください。", bar_cta="サンプルを依頼する",
)

# No utm_* on internal links: they would overwrite the visitor's real traffic source in GA4.
RFQ = "/request-a-quote/?request=sample&product=Coffee+Wood+Dog+Chew"


def landing(code, d):
    rfq = RFQ
    hero = ('<section class="hero"><div class="wrap hero-inner"><div>'
            f'<p class="hero-eyebrow">{d["eyebrow"]}</p><h1>{d["h1"]}</h1><p class="hero-lede">{d["lede"]}</p>'
            f'<div class="hero-ctas"><a class="btn btn-primary" href="{escape(rfq, quote=True)}">{d["cta"]}</a>'
            f'{WHATSAPP_BTN}</div></div>'
            f'<img src="{IMG}vietpaw-coffee-wood-sizes.png" alt="Six coffee wood chew sticks laid out from XS to XXL" loading="eager">'
            '</div></section>')
    proof = ('<section class="proof-strip" aria-label="SGS"><div class="wrap"><ul>'
             f'<li><a href="/certifications/">{d["proof"][0]}</a></li>'
             + "".join(f"<li>{x}</li>" for x in d["proof"][1:]) + '</ul></div></section>')
    rows = []
    for i, size in enumerate(SIZES):
        dog = DOG[i] or (d["upto"] if i == 0 else d["over"])
        rows.append((size, LENGTH[i], WEIGHT[i], dog, CARTON_BULK[i] or d["onreq"], CARTON[i] or d["onreq"]))
    content = hero + proof
    content += section(d["supply_t"], p(d["supply"]))
    content += section(d["sizes_t"], spec_table(list(d["headers"]), rows, caption=d["caption"]) + p(d["safety"]), True)
    content += section(d["terms_t"], table(list(d["terms_h"]), list(d["terms"])))
    content += section(d["qc_t"], ul(list(d["qc"])), True)
    content += section(d["docs_t"], p(d["docs"]) + p(d["sgs"] + f' <a href="/certifications/">{d["sgs_link"]}</a>'))
    content += section(d["contact_t"],
        p(d["contact"])
        + ul([f'<a href="mailto:{EMAIL}">{EMAIL}</a>', f'<a href="{WHATSAPP_URL}">WhatsApp {PHONE}</a>'])
        + p(d["form_note"]) + p(d["more"]), True)
    content += (f'<section class="rfq-bar"><div class="wrap rfq-bar-inner"><p>{d["bar"]}</p>'
                f'<div class="cta-pair"><a class="btn btn-primary" href="{escape(rfq, quote=True)}">{d["bar_cta"]}</a>{WHATSAPP_BTN}</div></div></section>')
    return content


def build(root):
    for code, d in L.items():
        path = "/" + code + "/"
        write_page(root, path, page(d["title"], d["description"], path, landing(code, d),
                                    og_image=IMG + "vietpaw-coffee-wood-sizes.png", lang=code))
