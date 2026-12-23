# -*- coding: utf-8 -*-
from common import page, write_page, breadcrumb_html, BRAND, BRAND_INTRO, BRAND_ENTITY_STATEMENT, CONTRACT_NOTICE, PHONE, PHONE_TEL, EMAIL, ADDRESS, social_html
from content_helpers import answer, fit, steps, spec_table, figure, media  # noqa: F401
IMG = "/assets/img/"
from content_helpers import publish, hero, section, p, ul, table, cards, terms, trust_links, gallery, full_terms, SAMPLES, SAMPLE_DISPATCH, LEAD, PRIVATE_LABEL, EXPORT_DOCS, RANGE_SCOPE, SOURCE_OEM, FTC, CPSC, ECHA
from content_materials import MATERIALS
from forms import quote_form, catalogue_form

def build(root):
    publish(root,"/capabilities/","OEM, ODM & Private-Label Capabilities | VietPaw",
        "Compare VietPaw wholesale, OEM/ODM and private-label pet toy services. Choose the right route for standard products, custom development and branded packaging.",
        "OEM, ODM & Private-Label Pet Toy Manufacturing in Vietnam",
        "Choose an existing design, build to your specification or develop a new construction. We separate the product brief, sample approval and packaging decisions so your quote is clear.",
        [section("Choose the right manufacturing service",cards([
            ("OEM / ODM manufacturing","Specification-led production, prototype review and new construction development.","/services/oem-odm-pet-toy-manufacturing/"),
            ("Private-label pet toys","Existing designs with your label, wood engraving or branded packaging.","/services/private-label-pet-toys/"),
            ("Wholesale pet products","Standard products, multi-SKU orders and repeat-purchase planning.","/services/wholesale-pet-products/")])+
            table(["Route","What changes","What to approve"],[
                ("Wholesale","Quantity and packing on existing references","SKU list, sample and order terms"),
                ("Private label","Brand presentation","Product sample, artwork and packaging"),
                ("OEM / ODM","Product specification or construction","Brief, prototype, materials and inspection criteria")])),
         section("What can be customized",ul([
            "Logo engraving on suitable wood surfaces, with position and legibility agreed on the sample.",
            "Product tags, size labels, paper/kraft boxes and pack artwork.",
            "Wood-and-rope combinations, rope geometry and loofah shapes, subject to feasibility.",
            "Product photography or video support by agreement; scope and cost depend on the project."])+
            p(f'We run these services at our two factories — see our <a href="{SOURCE_OEM}">manufacturing and order information</a>. Specific charges, minimums and deliverables are confirmed in your quotation.'),True),
         section("Before approving a sample",ul([
            "Agree materials, dimensions, tolerances and intended pet/use.",
            "List every component, including thread, cores, adhesive and packaging film.",
            "Confirm artwork, barcode file, warnings and market-specific testing needs.",
            "Record approval and the circumstances that require a new sample."],True)+trust_links()),
         section("Capability, photographed",
            p("Our coffee wood, coconut fiber, hemp and loofah toys are made at our two factories in Dak Lak and Gia Lai; goods are shipped from our warehouse in Ho Chi Minh City. The photographs below are from our own lines and warehouse.")+
            gallery([
              ("grading-chews-at-the-packing-bench.jpg","Grading before packing."),
              ("laser-engraving-a-coffee-wood-chew.jpg","Logo engraving on the chew itself."),
              ("packing-vacuum-packs-into-export-carton.jpg","Packing to the approved carton plan."),
              ("warehouse-stock-of-packed-cartons.jpg","Standard sizes held in stock."),
              ("inspector-checking-cartons-with-a-checklist.jpg","Checks against the packing list."),
              ("forklift-loading-a-container-for-export.jpg","Container loading at our warehouse."),
            ])),
         section("Order planning",terms(),True)],
        active="Manufacturing",image="/assets/img/process-laser-engraving.jpg",
        faqs=[("Is every customization included in the standard price?", "No. Engraving, printing, box production, new tooling, tests and media work must be itemized where applicable."),
              ("Does a small product MOQ also apply to printed boxes?", "No. Selected standard products and suitable coffee wood engraving start at 50 pcs. "+PRIVATE_LABEL)])
    publish(root,"/materials/","Pet Toy Materials: Coffee Wood, Coir, Hemp & Loofah | VietPaw",
        "Compare coffee wood, coconut fiber, hemp and loofah for wholesale pet toys. Review product formats, component declarations and sourcing questions.",
        "Four Natural Materials for Your Pet Toy Range",
        "Start with the material and intended play type, then verify the complete construction. A natural ingredient is the beginning of a sourcing decision, not a finished-product certification.",
        [section("Which material for which toy",
            answer("<strong>Short answer:</strong> choose coffee wood for hard, long chewing (the thick-cut Gorilla line for strong chewers), "
                   "coconut fiber for fetch-and-carry balls, hemp for rope and tug toys, and loofah for light cat play. All four are made at "
                   "VietPaw’s two factories in Vietnam, from 50 pcs per product on selected standard products.")
            +spec_table(["Material","Typical products","Best for","Main check at sample approval"],[
                ("Coffee wood","CC01 chew sticks XS–XXL; Gorilla GRLS–GRLXL","Dogs that chew","Dimensions, finish, cracks, moisture below 14%"),
                ("Coconut fiber","Dog balls S/M/L, cat balls, coir rope toys","Fetch, carry, cat batting","Diameter, weight, winding, any core"),
                ("Hemp fiber","Rope balls S/M/L, ball-with-rope and loop toys","Owner-led tug and carry","Fibre declaration, knots, joins"),
                ("Loofah","Cut shapes: fish, mouse, bone, duck, rabbit","Light cat play","Shape, thickness, attachments, filling"),
            ])),
         section("Explore the material collections",cards([
            ("Coffee Wood","Mature coffee-tree timber for shaped chew sticks.","/collections/coffee-wood/","/assets/img/coffee-wood-chew-grain-detail.jpg"),
            ("Coconut Fiber","Coconut-husk fiber for textured balls and coir formats.","/collections/coconut-fiber/","/assets/img/coconut-fiber-ball-top-view.jpg"),
            ("Hemp Fiber","Plant fiber used in wound balls and rope constructions.","/collections/hemp-fiber/","/assets/img/hemp-rope-balls-three-sizes.jpg"),
            ("Loofah","Dried gourd fiber cut and shaped for lightweight toys.","/collections/loofah/","/assets/img/vietpaw-loofah-growing.png")],4)+p(RANGE_SCOPE)),
         section("Read the full bill of materials",p("Request the primary material, core, binding thread, adhesive, filling, decoration and any surface treatment for the selected product. A wood stick with a rope is not the same construction as a plain stick, and a loofah shape with filling is not the same as a plain cut piece.")+
            p("The retail pack needs its own material list. Paper boxes can include coatings or windows; vacuum bags are not automatically plastic-free.")+
            p('<a href="/sustainability/">Read the material-claim approach</a> and <a href="/certifications/">testing/document scope</a>.'),True),
         section("From material to commercial brief",p("Choose the product, target pet, use, dimensions and first-order quantity. Then decide whether to use a standard wholesale design, add private-label packaging, or develop a new construction.")+
            p('<a href="/capabilities/">Compare manufacturing options</a> or <a href="/services/wholesale-pet-products/">plan a mixed-material wholesale order</a>.'))],
        active="Materials",
        faqs=[("Which material should I choose for a dog chew range?","Coffee wood. For strong chewers, choose the thick-cut Gorilla line rather than a larger standard stick."),
              ("Which materials should I choose for a cat range?","Loofah shapes and small coconut fiber balls, specified for cats rather than scaled down from dog toys."),
              ("Can I order several materials in one shipment?","Yes. Each product has its own minimum, with sizes mixed inside it, and samples can cover several materials."),
              ("Are these materials biodegradable?","They are plant materials, but a biodegradable claim must cover the finished toy and pack with evidence. VietPaw does not publish such a claim.")])
    publish(root,"/certifications/","Pet Toy Testing & Export Documentation | VietPaw",
        "Understand product testing, inspection and shipment documents for VietPaw pet toys. Confirm report scope and destination requirements before ordering.",
        "Pet Toy Testing, Quality Records & Export Documents",
        "A test report, a lot inspection and a shipment certificate answer different questions. Agree the evidence your buyer, importer and destination require before production.",
        [section("Three different types of evidence",table(["Evidence","What it addresses","What it does not establish"],[
            ("Product/material test report","Named samples, methods, tested substances or physical properties","Blanket certification of every product and future batch"),
            ("QC / inspection record","Checks against an agreed specification for a sample or lot","Automatic legal approval in every country"),
            ("Export / shipment document","Origin, movement or treatment of specified goods","A universal pet-safety or sustainability certification")])),
         section("Confirm documents for your shipment",p(CONTRACT_NOTICE)+p(EXPORT_DOCS)+table(["Document","How to scope it"],[
            ("Commercial invoice and packing list","Confirm product description, quantities, packages and contracting parties."),
            ("Certificate of Origin (CO)","Confirm the applicable form, issuing details and origin/destination requirements."),
            ("Fumigation Certificate","Confirm treatment applicability, covered goods, certificate details and destination requirements."),
            ("Phytosanitary Certificate","Confirm plant-material requirements for the selected product and destination."),
            ("Bill of Lading (B/L)","For sea shipments, check shipper, consignee, ports and cargo details against the invoice and packing list. Agree the transport document for other modes."),
            ("Batch moisture reading — on request","For coffee wood, request the batch-linked reading showing below 14% before packing. This is a QC record, not a customs certificate."),
            ("Preferential origin evidence, including EUR.1 where applicable","Have the importer or broker verify origin rules and tariff eligibility; preference is not automatic."),
            ("Inspection report","Agree who inspects, which lot, when, and against what criteria."),
            ("Other material or forestry records","Request where relevant to the selected product and applicable requirements.")])+
            p("A standard paperwork bundle cannot guarantee customs clearance. Use the destination, product construction and shipment details to agree the required list with your broker.")+
            p('Request documents for your specific order and confirm the issuing party, dates, product scope and shipment details before relying on them.'),True),
         section("Product testing is scoped, not implied",
            p("Third-party testing can be discussed against the requirements applicable to your target market, retailer, product construction and buyer specification. Confirm the laboratory, sample identification, test method, report date, result and limits of the assessment.")+
            p(f'<a href="{CPSC}">CPSC toy-safety guidance</a> addresses children’s toys; do not assume every pet toy needs a children’s-product certificate. <a href="{ECHA}">REACH restrictions</a> can apply to substances in articles; natural materials do not automatically establish compliance.')+
            p("One SGS report is published below. Beyond its stated scope, this website does not present a current, SKU-specific SGS, Intertek, CPSIA or REACH certificate as already verified: ask us to confirm what evidence exists for your SKU and what needs to be arranged.")),
         section("A third-party test report you can check",
            p("Coffee wood chews were tested by SGS Vietnam in September 2026. The report is published in full so you can read the scope rather than take a logo on trust.")+
            spec_table(["Field","As stated in the report"],[
              ("Report","SGS Vietnam, No. VNHL2609024326HG, dated 18 September 2026"),
              ("Laboratory","SGS Vietnam Ltd, ISO/IEC 17025 accredited (VILAS 237)"),
              ("Sample tested","Coffee wooden pet toy, size L, 19\u201320 cm \u00d7 3.5\u20134.5 cm, 120\u2013140 g, finished product, produced 15 July 2026"),
              ("Method","ASTM F963-23 Clause 4.3.5 \u2014 soluble heavy elements in substrate materials, ICP-OES"),
              ("Elements covered","Lead, antimony, arsenic, barium, cadmium, chromium, mercury, selenium"),
              ("Result","All eight recorded as ND (not detected); conclusion PASS"),
              ("Scope limit","The report covers the submitted sample, not every size, material or future batch"),
            ], caption="Reproduced from the report. SGS results refer to the submitted sample only \u2014 this is a test report, not a certification of the range.")+
            gallery([
              ("docs/sgs-test-report-astm-f963-cover.jpg","Report cover: sample, dates, method and conclusion."),
              ("docs/sgs-test-report-heavy-elements-results.jpg","Results page: eight soluble heavy elements, all not detected."),
            ],2)+
            p('<a href="/assets/downloads/sgs-test-report-vnhl2609024326hg.pdf">Download the full SGS report (PDF, 3 pages)</a>. '
              "ASTM F963 is the US toy-safety standard; clause 4.3.5 is the heavy-elements requirement. It does not by itself establish compliance with every destination\u2019s rules for pet products \u2014 confirm what your market and retailer require."),True),
         section("Shipment documents from an actual export",
            p("Two specimens from a coffee wood shipment to Germany. Consignee details, certificate numbers, quantities and dates are blacked out \u2014 those belong to the buyer \u2014 and the documents are shown so you can see the forms we actually issue, not as evidence about your own order.")+
            gallery([
              ("docs/phytosanitary-certificate-coffee-wood-toys.jpg","Phytosanitary certificate: Coffea spp., coffee wooden pet toys, origin Vietnam, issued in Ho Chi Minh City."),
              ("docs/eur1-movement-certificate-coffee-wood-toys.jpg","EUR.1 movement certificate under the EU\u2013Viet Nam agreement, HS 4421.99, origin Vietnam."),
            ],2)+
            p("EUR.1 supports a preferential duty claim in the EU; it does not make preference automatic \u2014 your importer or broker still verifies the origin rule and the tariff line. Equivalent forms are issued for other markets: Form VJ for Japan, Form B elsewhere.")+
            p("The documents for your own shipment are issued in your names and numbers. Ask for a redacted specimen set with your quotation.")),
         section("The company behind the documents",
            spec_table(["Field","Detail"],[
              ("Exporter of record","WINVN INT CO., LTD — VietPaw is its B2B brand"),
              ("Factories","Two, operated by WINVN INT CO., LTD, in Dak Lak and Gia Lai"),
              ("Business registration number","0316014351"),
              ("Registered","12 November 2019, Ho Chi Minh City, Vietnam"),
              ("Registered office and export warehouse",ADDRESS),
              ("Port of loading","Cat Lai, Ho Chi Minh City"),
            ], caption="The registration number is public: check it on Vietnam\u2019s national business registration portal before you order \u2014 from us or from anyone else.")+
            p(CONTRACT_NOTICE),True),
         section("What the shipment evidence looks like",
            p("Documents are prepared with the goods, not after them. These are our own photographs of the carton, inspection and sealing steps the documents describe.")+
            gallery([
              ("palletised-export-cartons-with-size-labels.jpg","Carton marks matching the packing list."),
              ("measuring-a-carton-stack-during-inspection.jpg","Carton data verified before booking."),
              ("pre-shipment-inspection-at-the-container-door.jpg","Pre-shipment inspection at the container."),
              ("checking-the-carton-wall-inside-a-container.jpg","Load checked before the doors close."),
              ("applying-the-container-seal-before-departure.jpg","Seal number recorded on the documents."),
              ("sealed-container-leaving-the-warehouse.jpg","Container leaving for Cat Lai port."),
            ]),True),
         section("What to request before signing the order",ul([
            "Current company details matching the contracting party and payment beneficiary.",
            "The precise SKU/material list covered by each report, including attachments and treatments.",
            "Report number, date and issuing organization, plus permission to verify the report.",
            "A shipment-linked document checklist, with responsibility for obtaining each item.",
            "Written claim-handling, inspection and acceptance terms rather than an assumed blanket replacement promise."])+trust_links(),True)],
        active="Manufacturing",image=IMG+"container-seal-applied.jpg",
        faqs=[("Does every order automatically include every certificate?", "No. Document applicability, availability, cost and timing are confirmed for the shipment."),
              ("Can I arrange an independent pre-shipment inspection?", "Yes. It is carried out at our Ho Chi Minh City export warehouse before the container is sealed. Agree the inspector, scope and date with us before dispatch."),
              ("Are historical sample documents proof for my order?", "No. Verify the entity, product scope, dates and shipment linkage; examples and templates are not current certificates.")])
    publish(root,"/sustainability/","Natural Materials & Responsible Product Claims | VietPaw",
        "Review VietPaw material sourcing and packaging options without blanket green claims. Separate reuse, plant origin and disposal evidence for each product.",
        "Natural Materials, Specific Claims, Clear Evidence",
        "We focus on coffee wood, coconut fiber, hemp and loofah. Responsible sourcing copy should explain what the selected product contains and what evidence supports each claim.",
        [section("Different materials, different sourcing stories",table(["Material","Supported starting description","Evidence to request"],[
            ("Coffee wood","Timber from mature coffee trees described in the product information","Sourcing location, material identity and removal/reuse history"),
            ("Coconut fiber","Fiber from coconut husks","Source and processing information for the selected supply"),
            ("Hemp fiber","Plant-derived fiber used in rope/ball designs","Fiber identity, blends and source"),
            ("Loofah","Dried gourd-fiber material","Cultivation/source, preparation and complete toy construction")])+
            p("Hemp and loofah are not automatically by-products or waste streams. We do not apply an upcycled claim to the entire range or publish carbon savings without a defined assessment.")),
         section("Product and packaging must be checked separately",
            p("Review every component: wood or fiber, internal core, thread, glue, filling, paint, ink, coating, tag and wrapping. Packaging can be discussed in bulk, individual or paper/kraft formats. Vacuum film, laminated paper and coated boxes should not be described as plastic-free without confirmation.")+
            p("Charcoal and silica gel are different desiccants; replacing the contents of a sachet does not establish that its outer packet or the shipment is plastic-free. Agree moisture protection on performance and the actual packaging specification."),True),
         section("Biodegradability requires conditions and scope",
            p("VietPaw does not publish biodegradability claims without appropriate evidence for the finished product and its disposal conditions.")+
            p(f'Material origin does not by itself substantiate a whole-product disposal claim. Define the component, disposal environment, time period and test evidence before using biodegradability or compostability language. See the <a href="{FTC}">FTC environmental-claims guidance</a>.')+
            p("We hold no product-wide compostability certificate and publish no fixed decomposition time. Do not instruct customers to bury toys or dispose of them in a compost stream unless the exact construction and local acceptance support that instruction.")),
         section("Where the coffee wood actually comes from",
            p("The stems are taken out during a grower\u2019s normal replanting cycle in Dak Lak and Gia Lai and previously went to firewood or were burned off in the field. These are our own photographs of that collection.")+
            gallery([
              ("collecting-coffee-stems-at-the-plantation.jpg","Stems cut during replanting."),
              ("worker-loading-coffee-stems-onto-trailer.jpg","Loaded at the plantation edge."),
              ("coffee-wood-stacked-for-air-seasoning.jpg","Air seasoning before machining."),
            ]),True),
         section("What buyers can build into a sourcing brief",ul([
            "A complete bill of materials for the product and the pack.",
            "Clear requirements for thread, cores, adhesives, dyes, coatings and plastic components.",
            "Specific origin/reuse statements, avoiding unverified waste-diversion or carbon numbers.",
            "A test or evidence plan for the environmental claim you intend to print.",
            "Written approval of artwork and disposal language before production."])+
            p("Community-impact claims, beneficiary numbers, recycled percentages and comparative environmental advantages need their own records. They are not inferred from the location of a workshop.")+
            p('<a href="/solutions/eco-pet-shops/">Plan an eco-retail assortment</a> or <a href="/services/private-label-pet-toys/">review private-label packaging</a>.'),True)],
        active="Company",image="/assets/img/process-coffeewood-styled.jpg")
    publish(root,"/how-to-order/","How to Order Pet Toys: Samples, MOQ & Lead Time | VietPaw",
        "Plan your VietPaw sample and wholesale order: product brief, MOQ, artwork approval, production, inspection and destination-specific shipping.",
        "From Product Brief to Sample-Approved Order",
        "Make the first order manageable by agreeing the product, pack and responsibilities before paying for production.",
        [section("The ordering sequence",ul([
            "<strong>Send the brief.</strong> Product references, sizes, quantities per SKU, destination, channel and branding requirements.",
            "<strong>Review an itemized quote.</strong> Include product, packaging, development/testing, sample and freight items where applicable.",
            "<strong>Approve the physical sample and artwork.</strong> Record dimensions, materials, tolerances, label content and any changes.",
            "<strong>Confirm the order.</strong> Agree payment, lead time, Incoterm with named place, document scope and inspection terms.",
            "<strong>Produce and inspect.</strong> Use the approved reference and agreed checkpoints; resolve deviations before dispatch.",
            "<strong>Ship and receive.</strong> Review the packing list and shipment documents, then follow the agreed receiving and claim process."],True)),
         section("MOQ, samples and production timing",'<div id="order-terms">'+full_terms()+"</div>"+p("Sample preparation, custom prototyping, artwork revisions, outside testing and transport are separate stages. The production estimate starts only after the required approvals and commercial conditions are met."),True),
         section("Shipping and payment are order-specific",
            p(CONTRACT_NOTICE)+p("Ask for transport mode, named origin/destination, packed dimensions and weight before comparing shipping quotes. Air, courier and sea services are not interchangeable; there is no single worldwide freight timeline.")+
            p("We quote six Incoterms: EXW, FCA, FOB, CIF, DAP and DDP. The named place or port and the Incoterms version must be stated in the quotation. Destination duties, taxes, clearance and local delivery should be itemized rather than assumed to be included.")+
            p("Payment schedule, inspection acceptance and handling of defective goods belong in the written order agreement. This page does not set an automatic credit, refund or replacement entitlement.")),
         section("What happens to your order in our warehouse",
            p("Stock sizes are picked, checked and loaded in Ho Chi Minh City; made-to-order sizes come down from the factories first.")+
            gallery([
              ("warehouse-stock-of-packed-cartons.jpg","Stock picked from the warehouse."),
              ("checking-packs-inside-an-export-carton.jpg","Cartons opened and checked."),
              ("stretch-wrapped-pallet-of-export-cartons.jpg","Pallets wrapped for your shipment."),
              ("loading-cartons-into-the-container.jpg","Loading on your booked date."),
              ("applying-the-container-seal-before-departure.jpg","Seal applied and reported to you."),
              ("sealed-container-leaving-the-warehouse.jpg","Departure for Cat Lai port."),
            ])),
         section("For reorders",p("Keep the approved sample/version, product codes, artwork, carton configuration and inspection criteria together. Confirm material or packaging changes before repeat production. Share a rolling forecast with required delivery dates rather than relying on an annual capacity headline.")+
            p('<a href="/solutions/wholesalers/">Distributor reorder planning</a> · <a href="/solutions/retail-chains/">Retail-chain supply preparation</a>'),True)],
        active="Company",image=IMG+"inspection-documents-at-pallets.jpg")
    # The wholesale catalogue route was retired on 2026-10-29. .htaccess 301s it to the
    # RFQ page, so nothing here publishes it and nothing links to it.
    build_rfq(root)
    contact_sections=[
      section("How to reach VietPaw",
        answer("Email <a href=\"mailto:"+EMAIL+"\">"+EMAIL+"</a> or message +84 906 111 016 on WhatsApp. "
               "Your contact is Sarah, who handles export enquiries directly \u2014 you are not writing to a shared "
               "inbox. Enquiries are normally answered within one business day, Vietnam time (UTC+7).")
        + '<div class="grid grid-2"><div>'
        + spec_table(["Channel","Detail","Best for"],[
            ('Email','<a href="mailto:'+EMAIL+'">'+EMAIL+'</a>','Specifications, artwork, quotations and anything you want in writing'),
            ('WhatsApp','<a href="https://wa.me/'+PHONE_TEL[1:]+'">+84 906 111 016</a>','Quick questions, sample follow-ups and production updates'),
            ('Phone','<a href="tel:'+PHONE_TEL+'">'+PHONE+'</a>','Scheduled calls \u2014 Vietnam is UTC+7, so morning in Europe is late afternoon here'),
            ('Structured enquiry','<a href="/request-a-quote/">Request a quote or sample</a>','A first enquiry, if you would rather answer prompts than write an email'),
            ('Office',ADDRESS,'Registered office and export warehouse'),
          ], caption="Vietnam runs UTC+7. A message sent at the end of a European working day is usually answered the following Vietnamese morning.")
        + '</div><div class="contact-social">'+social_html("Follow VietPaw","h3")
        + p('<span class="small">Product photos, factory footage and new formats go out on these channels first.</span>')
        + '</div></div>'),

      section("What to put in a first enquiry",
        p("The difference between a same-day quotation and a week of back-and-forth is usually four lines of "
          "information. You do not need a finished technical brief \u2014 just enough for us to price the right thing.")
        + spec_table(["Tell us","Why it changes the answer"],[
            ("The product and size","A size M coffee wood stick and a size XL are different prices, different carton counts and sometimes different lead times"),
            ("Quantity per SKU","This decides which lead-time band applies"),
            ("Destination country","It sets the certificate list, the transit time and whether phytosanitary and fumigation documents need booking"),
            ("Branding, if any","Engraving and printed packaging have separate minimums and separate approval paths"),
            ("Timing","Production time is not an arrival date; if you have a shelf date, say so early"),
          ], caption="Optional but useful: your sales channel, any testing your buyer requires, and whether you have a competitor product you want matched or beaten.")
        + p('<span class="small">Please do not send payment-card details or confidential designs in a first '
            'message. If you need a confidentiality agreement in place first, ask and we will arrange it.</span>'), True),

      section("What happens after you write",
        steps([
          ("We reply with questions or a quotation",
           "If the brief is complete we quote; if not, we come back with the two or three things still missing.",
           "A quotation you can compare against another supplier\u2019s, normally within one business day."),
          ("You approve a sample",
           "Three free samples with courier at your cost; standard samples dispatch within one working day once the selection and courier are confirmed.",
           "A physical reference you have measured and retained."),
          ("We confirm terms and documents",
           "Incoterm with named place, carton data, payment terms and the certificate list for your customs entry.",
           "A booking with its paperwork attached rather than chased afterwards."),
        ])
        + p('For production locations and inspection arrangements, see <a href="/factory/">factory and '
            'production</a>. Pre-shipment inspection can be arranged at our Ho Chi Minh City warehouse, and dated '
            'photos or a production video of your production line are available on request.')
        + p(CONTRACT_NOTICE)),
    ]
    publish(root,"/contact/","Contact VietPaw | Samples, Quotes & Wholesale Enquiries",
        "Email sarah@vietpaw.com or message us on WhatsApp for natural pet toy samples, wholesale quotations, "
        "private label and OEM/ODM from Vietnam. Replies normally within one business day.",
        "Contact VietPaw",
        "Email, WhatsApp or a structured enquiry \u2014 and the four lines of information that turn a first message "
        "into a same-day quotation.",
        contact_sections, active="Company", image="/assets/img/coffee-wood-chew-size-row.jpg",
        faqs=[
          ("How quickly will I get a reply?",
           "Normally within one business day. Vietnam is UTC+7, so a message sent at the end of a European working day is "
           "usually answered the following Vietnamese morning. If something is urgent, WhatsApp reaches us faster than email."),
          ("Who will I be dealing with?",
           "Sarah, who handles export enquiries directly. You are not writing into a shared inbox and you will not be passed "
           "between account handlers between the enquiry and the shipment."),
          ("Can I get samples before committing to an order?",
           "Yes \u2014 three free samples, with courier at your cost. Standard samples dispatch within one working day once the "
           "selection and courier arrangements are confirmed. Custom prototypes are quoted separately on timing."),
          ("Do you work with small buyers and new brands?",
           "Yes. Selected standard SKUs start at 50 pcs, and laser engraving also starts at 50 pcs, so a small branded trial "
           "is possible before committing to a printed-packaging run."),
          ("How can I check production before I pay the balance?",
           "Ask for dated photos of your line, a production video and the batch moisture record filed against your lot. "
           "Pre-shipment inspection at our Ho Chi Minh City warehouse can be arranged before the container is sealed, and we "
           "would encourage it for a first container."),
          ("What languages do you work in?",
           "English and Vietnamese. Coffee wood overviews are also available in <a href=\"/de/\">German</a>, <a href=\"/fr/\">French</a>, <a href=\"/es/\">Spanish</a> and <a href=\"/ja/\">Japanese</a>; correspondence is in English."),
        ])

def build_rfq(root):
    bc,bs=breadcrumb_html([("Home","/"),("Request a Quote",None)])
    content=bc+hero("Request a Quote or Product Sample",
        "Tell us the product and destination first. Add what you know about quantities, branding and launch timing; you do not need a finished technical brief.",eyebrow="VietPaw B2B enquiries",ctas=False)
    proof=figure(IMG+"container-loading-forklift.jpg",
        "Cartons being loaded into an export container by forklift",
        "Order loading at our Ho Chi Minh City warehouse. Pre-shipment inspection can be arranged before the container is sealed.")
    stats=('<div class="stats">'
        '<div><strong>40+</strong><span>Export markets</span></div>'
        '<div><strong>5</strong><span>Coffee wood QC checkpoints</span></div>'
        '<div><strong>50</strong><span>Pieces per product, starting MOQ on selected products</span></div></div>')
    steps_next=ul([
        "<strong>Within one business day.</strong> We confirm product availability, MOQ, sample terms and an indicative timeline.",
        "<strong>Sample selection.</strong> "+SAMPLES+" "+SAMPLE_DISPATCH,
        "<strong>Written quotation.</strong> Pricing against your Incoterm and named place, with carton data and the document list for your shipment.",
        "<strong>Production.</strong> The production start date is confirmed in writing after sample, artwork and order approval.",
        ],True)
    content+=f"""
<section class="section"><div class="wrap grid grid-2">
{quote_form()}
<div><h2>Why buyers start here</h2>
<div class="rfq-proof">{proof}
{stats}</div>
<h3>Specifications before purchase</h3><p>Sizes, weights, moisture bands and carton data are published on the product and guide pages before you ask, so you can check them against your own brief first.</p>
<h3>Five quality checkpoints</h3><p>Moisture, length tolerance, crack rejection, surface finish and packing are each checked and recorded against your lot.</p>
<h3>Export documents agreed per shipment</h3><p>The document list, including any certificate of origin, phytosanitary or fumigation certificate your destination needs, is confirmed in your quotation. The scope is set out below.</p>
<h3>Samples</h3><p>{SAMPLES} {SAMPLE_DISPATCH}</p>
<h3>Contact sales directly</h3><p><a href="mailto:{EMAIL}">{EMAIL}</a><br><a href="tel:{PHONE_TEL}">{PHONE}</a><br><a href="https://wa.me/{PHONE_TEL[1:]}">WhatsApp</a></p>
<p class="small">Do not include payment-card information or confidential designs in this first enquiry. Request an agreed confidentiality process if needed.</p></div></div></section>
<section class="section section-alt"><div class="wrap"><h2>What happens next</h2><p>We review your brief and confirm product availability, MOQ, sample terms and an indicative timeline. New development or testing may need a separate feasibility discussion.</p>
{steps_next}
<h3>Order planning</h3>
{ul(["Starting MOQ from 50 pcs on selected standard products; confirm each line.",PRIVATE_LABEL,LEAD,EXPORT_DOCS])}
<h3>Company details for your order</h3>{p(CONTRACT_NOTICE)}
{trust_links()}</div></section>
"""
    write_page(root,"/request-a-quote/",page("Request Pet Toy Samples & Wholesale Quote | VietPaw",
        "Request a quote or product sample from VietPaw. Share your products of interest for pricing, lead time and sample availability — usually within one business day.",
        "/request-a-quote/",content,schemas=[bs]))
    bc,bs=breadcrumb_html([("Home","/"),("Request a Quote","/request-a-quote/"),("Thank You",None)])
    thanks=bc+hero("Thank you — we've got your enquiry",
        "Our team will get back to you, usually within one business day, with indicative pricing, MOQ and lead time. If your request is urgent, reach us directly on WhatsApp or by phone.",
        eyebrow="Enquiry received",ctas=False)
    thanks+=section("Stay in touch",p(f'<a class="btn btn-primary" href="https://wa.me/{PHONE_TEL[1:]}">Contact us on WhatsApp</a>')+
        p(f'<a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="tel:{PHONE_TEL}">{PHONE}</a>')+
        p('<a href="/guides/">Read the buyer guides</a> or <a href="/">return to the homepage</a>.'))
    write_page(root,"/request-a-quote/thank-you/",page("Thank You for Your Enquiry | VietPaw",
        "Thank you for contacting VietPaw. Our team will review your pet toy enquiry and reply with pricing, sample availability and lead time.",
        "/request-a-quote/thank-you/",thanks,schemas=[bs],noindex=True))
