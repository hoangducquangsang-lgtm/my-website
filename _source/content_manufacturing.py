# -*- coding: utf-8 -*-
"""Distinct commercial intents: manufacturer, service routes, factory and QC."""
from content_helpers import finishing_videos, publish, section, p, ul, table, spec_table, steps, cards, terms, trust_links, gallery, INCOTERMS, PAYMENT, CARTON_NOTE, MOULD_COMMITMENT, SOURCE_OEM, LEAD, PRIVATE_LABEL, SAMPLES, SAMPLE_DISPATCH, QC_PROTOCOL, MOISTURE, RANGE_SCOPE
from content_products import product_cards
from common import SITES

def build(root):
    publish(root,"/pet-toys-manufacturer-vietnam/","Pet Toy Manufacturer Vietnam | OEM & Private Label | VietPaw",
        "Source natural pet toys through VietPaw. Review Vietnam production, OEM/ODM, quality control, samples and order-specific manufacturing information.",
        "Natural Pet Toy Manufacturer in Vietnam for B2B Brands",
        "Source coffee wood, coconut fiber, hemp and loofah pet toys through VietPaw with product specifications, production checks and order-specific documentation.",
        [section("A Vietnam manufacturing brief, not just a product list",
            p("Our coffee wood, coconut fiber, hemp and loofah toys are made at our two factories in Dak Lak and Gia Lai. The factories are operated by WINVN INT CO., LTD, the company behind the VietPaw brand. Goods are packed at the factory; our Ho Chi Minh City address is the office and export warehouse.")+
            p("For your order, confirm the actual production location, the approved product specification and the company named in the contract. A manufacturer description should lead to verifiable project details, not replace them.")),
         section("Natural materials we manufacture",cards([
            ("Coffee wood dog chews","Standard sticks and specification-led wood/rope combinations.","/collections/coffee-wood/"),
            ("Coconut fiber pet toys","Cat and dog ball constructions and other coir formats.","/collections/coconut-fiber/"),
            ("Hemp pet toys","Standalone balls, rope forms and mixed-material designs.","/collections/hemp-fiber/"),
            ("Loofah pet toys","Lightweight shapes with design-specific dimensions.","/collections/loofah/")],4),True),
         section("OEM, ODM and private-label manufacturing",p("A brand using an existing design needs artwork and pack approval. A buyer changing the construction needs a documented brief, prototype and feasibility review. Both need a final specification against which production can be checked.")+
            cards([("OEM / ODM","Develop to an agreed specification.","/services/oem-odm-pet-toy-manufacturing/"),
                   ("Private label","Brand an approved standard design.","/services/private-label-pet-toys/"),
                   ("Wholesale","Plan a standard or mixed-material order.","/services/wholesale-pet-products/")])),
         section("Factory and quality checks before purchase",ul([
            "Identify the current site making the chosen product, with an address and project contact.",
            "Request a dated video of the line and agree a pre-shipment inspection if you need one.",
            "Agree a physical reference sample, measurable dimensions and acceptable natural variation.",
            "Confirm the QC record, shipment-document list and responsibility for any outside testing."])+trust_links(),True),
         section("What the work looks like",
            p("Our coffee wood, coconut fiber, hemp and loofah toys are made at our two factories in Dak Lak and Gia Lai; goods are shipped from our warehouse in Ho Chi Minh City. These are our own photos of that run.")+
            gallery([
              ("coffee-stems-on-trailer-central-highlands.jpg","Stems collected in the Central Highlands."),
              ("coffee-wood-chews-on-drying-racks.jpg","Shaped chews on the drying racks."),
              ("moisture-meter-reading-on-coffee-wood-chew.jpg","Batch moisture read before packing."),
              ("staff-packing-chews-into-export-carton.jpg","Packing into export cartons."),
              ("ho-chi-minh-city-warehouse-aisle.jpg","Stock in the Ho Chi Minh City warehouse."),
              ("sealed-container-leaving-the-warehouse.jpg","Sealed container on its way to Cat Lai port."),
            ]),True),
         section("From sample to repeatable supply",p(LEAD)+p("Ask for a production slot based on SKU mix and packaging, not annual capacity alone. Freight time, testing, artwork changes and importer clearance are separate. A small initial run can help you evaluate receiving quality and sell-through before increasing volume.")+
            p('<a href="/how-to-order/">Review the order sequence</a> and <a href="/request-a-quote/">send a manufacturing enquiry</a>.'))],
        active="Manufacturing",image="/assets/img/process-raw-sticks.jpg",
        faqs=[("Do you serve international brands and importers?", "The offer is designed for wholesale buyers, pet brands, retailers and marketplace sellers. Quote the destination and product requirements for your order."),
              ("Where can I verify our factory?", "Use our factory page as an overview, then request site details, a dated video of the line and a pre-shipment inspection arrangement."),
              ("What is the starting MOQ?", "Selected standard products start from 50 pcs per product. Custom constructions, dimensions and packaging minimums are confirmed separately.")])
    publish(root,"/services/oem-odm-pet-toy-manufacturing/","OEM & ODM Pet Toy Manufacturing in Vietnam | VietPaw",
        "Develop custom natural pet toys with VietPaw: specification review, prototypes, material selection, packaging and production approval in Vietnam.",
        "OEM & ODM Pet Toy Manufacturing",
        "Turn a drawing or product idea into an agreed manufacturing specification. Start with intended use, materials and dimensions, then work through prototype and production approval.",
        [section("OEM or ODM: define the scope first",table(["Route","Who brings the design","What you approve"],[
            ("OEM","You supply a design, drawing, reference or a defined change","Feasibility, tolerances and conformance to your brief"),
            ("ODM","Developed or adapted with our production team","Concept, prototype, ownership terms and the final specification")])+
            p('Suppliers use these terms differently, so write down the scope, deliverables and approvals. If an existing design already fits and only the branding changes, that is <a href="/services/private-label-pet-toys/">private label</a>, a shorter route.')),
         section("What can be developed, by material",table(["Material","What can change","What to confirm on the prototype"],[
            ('<a href="/collections/coffee-wood/">Coffee wood</a>',"Stick dimensions, surface finish, engraving and wood/rope assemblies","Length (±3 mm on the stick line), grading of the natural diameter, cracks, edge finish and attachment security"),
            ('<a href="/collections/coconut-fiber/">Coconut fiber</a>',"Ball dimensions, winding and other coir constructions","Winding, diameter, loose fiber, core and binding components"),
            ('<a href="/collections/hemp-fiber/">Hemp</a>',"Rope geometry, knots, balls and connection details","Knots, strand shedding, dimensions and pull points"),
            ('<a href="/collections/loofah/">Loofah</a>',"Silhouette, dimensions, stitching and optional fillings","Dryness, seams, attachments, filling and shape consistency")])+
            p("Our coffee wood, coconut fiber, hemp and loofah toys are made at our two factories in Dak Lak and Gia Lai. Your quotation names the site for your order. Material, construction, tooling, test and print requirements are quoted for the specific project."),True),
         section("The development sequence, gate by gate",steps([
            ("Brief review","Send the target pet, play context, destination, intended claims and indicative volume.","A shared description of what is being developed."),
            ("Feasibility","We review material availability, workable dimensions, manufacturing method and cost drivers.","A decision on what can be made, and what must change."),
            ("Prototype","Review form, finish, attachments and the complete component list. Prototype cost and timing are quoted separately.","A physical sample with your written comments."),
            ("Design approval","Freeze the drawings, reference sample, artwork and inspection criteria.","One specification both sides inspect against."),
            ("Production release","Confirm commercial terms, timing, quality records and how later changes are approved.","A scheduled order; changes go back through approval.")])),
         section("What moves the cost and the schedule",table(["Factor","Why it matters","Settle it at"],[
            ("New construction or tooling","Adds development work before any bulk production","Feasibility"),
            ("Materials and excluded components","Changes sourcing, assembly and the claims you can make","Brief review"),
            ("Prototype revisions","Each round adds sampling and courier time","Prototype"),
            ("Testing your market or retailer requires","Laboratory work is arranged and quoted separately","Brief review"),
            ("Packaging and artwork","Printed packaging has its own print quantity","Design approval"),
            ("Quantity per SKU and reorder forecast","Separates development economics from reorder economics","Quotation")])+
            p('The 50-piece starting MOQ applies to selected standard products and own-label runs; it is not a universal custom-development minimum. A custom project is scheduled after prototype approval, and sea transit is additional.'),True),
         section("Where development work happens",
            gallery([
              ("grading-chews-at-the-packing-bench.jpg","Sample grading at the bench."),
              ("laser-engraving-a-coffee-wood-chew.jpg","Engraving trials on the actual material."),
              ("moisture-meter-reading-on-coffee-wood-chew.jpg","Moisture is part of the specification."),
              ("cut-coffee-wood-billets.jpg","Billets the construction is cut from."),
            ])),
         section("What to include in your OEM or ODM request",table(["Input","Why it matters"],[
            ("Drawing / reference and dimensions","Makes the design and tolerance discussion concrete"),
            ("Target pet, use and market","Informs construction, instructions and the test brief"),
            ("Materials and excluded components","Prevents unexpected blends, cores or finishes"),
            ("Quantity per SKU and forecast","Separates development economics from reorder economics"),
            ("Packaging and barcode files","Defines printing, assembly and carton requirements"),
            ("Ownership / confidentiality expectations","Allows terms to be agreed before sharing sensitive design files")])+
            p("Design exclusivity, intellectual-property ownership and confidentiality are negotiated terms, not automatic benefits. If you need a confidentiality agreement before sending design files, ask and we will arrange it.")+
            p('Planning the commercial side: <a href="/guides/pet-toy-moq-fob-pricing-lead-times/">MOQ, pricing and lead times</a> · <a href="/how-to-order/">samples and payment</a> · <a href="/certifications/">testing and export documents</a>.')+
            p('<a class="btn btn-primary" href="/request-a-quote/">Send your development brief</a>'),True)],
        active="Manufacturing",image="/assets/img/process-laser-engraving.jpg",
        faqs=[("Who owns a design developed for my brand?", "Agree it in writing before development starts. Ownership, usage rights, territory and any exclusivity are negotiated terms and are not created automatically by placing an order."),
              ("Can you copy a competitor's design?", "Provide a design you are entitled to use and describe your functional needs. Ownership and permission must be resolved before development."),
              ("Can a new design be finished in seven days?", "Do not assume so. Standard sampling and custom prototyping are different stages; timing depends on complexity, revisions and testing."),
              ("Do I need a prototype for a repeat order?", "Use a version-controlled approved sample. Re-sampling may be needed when materials, construction or packaging change.")])
    publish(root,"/services/private-label-pet-toys/","Private Label Pet Toys | Natural Materials | VietPaw",
        "Private-label pet toys from the same 50 pcs minimum, with custom hang tags and printed boxes quoted on their print quantity. Coffee wood laser engraving is available separately from 50 pcs.",
        "Private-Label Pet Toys for Your Brand",
        "Put your identity on an existing natural-material design, with an own-label product carrying the same 50 pcs minimum. Agree the product sample, labels, artwork and packaging before production.",
        [section("Choose the product, then the branding that suits it",table(["Starting product","Branding that suits it","Check on the sample"],[
            ('<a href="/products/coffee-wood-dog-chew/">Coffee wood dog chew</a>',"Laser engraving on the wood, hang tag, label or printed box","Logo legibility across natural grain and on narrow sizes"),
            ('<a href="/products/coconut-fiber-dog-ball/">Coconut fiber dog ball</a>',"Hang tag, label or printed packaging","Tag attachment and loose fiber around it"),
            ('<a href="/products/hemp-fiber-ball/">Hemp ball</a>',"Hang tag, label or printed packaging","Tag attachment, size identification and strand shedding"),
            ('<a href="/products/loofah-cat-toy/">Loofah cat toy</a>',"Hang tag, label or printed packaging","Shape protection inside the pack")])+
            p('Private label keeps the existing construction and changes the presentation. A changed shape or assembly moves the brief into <a href="/services/oem-odm-pet-toy-manufacturing/">OEM or ODM development</a>.')),
         section("Branding options and starting quantities",table(["Option","Starting quantity","What to approve"],[
            ("Laser engraving on coffee wood","50 pcs, charged separately","Logo size, placement, contrast and effect on the surface"),
            ("Custom hang tag or label","Print quantity quoted","Attachment, legibility, material and product identification"),
            ("Custom printed box — ivory board or unbleached kraft, no plastic window or laminate","Print quantity quoted","Dieline, print, fit and pack dimensions"),
            ("Individual or bulk wrapping","Quoted with the order","Bag specification, packing count and any required warning language")])+
            p("An own-label product starts at the same 50 pcs as a plain one. The packaging print quantity can be a separate figure, so ask who keeps any unused tags or boxes."),True),
         section("What to send for artwork and packaging",ul([
            "Brand name, logo file, approved colors and contact information for the relevant market.",
            "Product name, complete material description, size and intended use.",
            "Supervision and replacement instructions appropriate to the product.",
            "Barcode artwork from the buyer and clear unit, set and carton identification.",
            "Any environmental or performance claim, with its evidence and scope."])+
            p("A natural-material toy in a plastic film is not a plastic-free pack. Confirm coatings, inks, glue and wrapping before approving final sustainability language.")),
         section("From logo file to approved pack",steps([
            ("Approve the unbranded product","Choose the product and size, and request samples.","A reference for material, size and finish."),
            ("Send files and the pack brief","Logo, label text, barcode, warnings and pack contents.","A quote that separates product, engraving, printing and artwork support."),
            ("Check the print proof","Review wording, barcode, dimensions and placement.","A locked artwork version."),
            ("Approve a branded sample","Check the engraving or print on the real material and inside the pack.","The physical reference for production and reorders."),
            ("Release production","Pay the 50% deposit that applies to an order with your own label or printed box; the balance is due against shipping documents.","A production date confirmed for your order."),
            ("Reorder against the same reference","Quote the approved artwork version and component list; approve any change first.","Repeat orders that match.")]),True),
         section("Minimums, samples and timing",table(["Item","Private-label planning figure"],[
            ("Minimum","50 pcs per product"),
            ("Samples","3 free standard samples; you cover the courier"),
            ("Production time","Confirmed per order with your label, box or engraving"),
            ("Sea transit","28–45 days port to port to the EU or the US, after production")])+
            p('Selling through a particular channel? See <a href="/solutions/amazon-sellers/">Amazon preparation</a>, <a href="/solutions/eco-pet-shops/">eco-retail packaging</a> or <a href="/solutions/startup-brands/">startup launch planning</a>.')),
         section("Branding and packing, photographed",
            gallery([
              ("laser-engraving-a-coffee-wood-chew.jpg","Laser engraving on a coffee wood chew."),
              ("bagging-coffee-wood-chews-for-export.jpg","Bagging ahead of your own pack."),
              ("vacuum-packs-layered-in-export-carton.jpg","Packs layered into the export carton."),
            ])+trust_links(),True)],
        active="Manufacturing",image="/assets/img/process-laser-engraving.jpg",
        faqs=[("Can I use my own logo?", "Yes. Engraving is for suitable wood surfaces; fiber toys usually use tags, labels or branded packaging."),
              ("Is private label the same as exclusivity?", "No. Brand presentation does not automatically make an existing product design exclusive. Discuss any exclusivity separately."),
              ("Can I start with a single SKU?", "Yes. An own-label product carries the same 50 pcs minimum; confirm the print quantity for your chosen SKU and artwork. Standard products or engraving alone may start at 50 pcs.")])
    publish(root,"/services/wholesale-pet-products/","Wholesale Natural Pet Products Supplier | VietPaw",
        "Plan wholesale natural pet toy orders across coffee wood, coir, hemp and loofah. Confirm quantities per SKU, mixed cartons, pricing and reorder specifications.",
        "Wholesale Natural Pet Products for Focused Ranges",
        "Build an assortment across four core natural materials. We focus on pet toys and non-edible chew formats, with order terms confirmed per SKU and pack.",
        [section("Choose a range with a clear role for each item",cards([
            ("Dog toys","Chews, balls and interactive rope designs.","/dog-toys/"),
            ("Cat toys","Cat-specific balls and loofah play shapes.","/cat-toys/"),
            ("Material collections","Compare the four natural-material routes.","/materials/")])+
            p("Use one or two sample-approved products to establish the range, then add complementary designs where your retail data or distributor demand supports them. A broad catalogue is not a requirement to buy every format.")+p(RANGE_SCOPE)),
         section("Wholesale order sizes and production time",spec_table(["Order size","Production time, plain goods","Typical use"],[
            ("From 50 pcs per product","8–10 days for 50–200 pcs","Trying a line; sizes can be mixed inside the 50"),
            ("Trial Box, 100 pcs (coffee wood)","8–10 days","Comparing sizes before a wider order"),
            ("Starting Box, 500 pcs (coffee wood)","10–15 days","A first stocking order for a shop group or marketplace"),
            ("200–1,000 pcs","10–15 days","Regular replenishment"),
            ("1,000–5,000 pcs","25–27 days","Distributor or seasonal programme"),
            ("Full 20 ft container","30–45 days","Container supply; the count depends on the pack configuration")],
            caption="Stock sizes are picked from our Ho Chi Minh City warehouse. Production times exclude sampling and transit; orders with your own branding are confirmed per order."),True),
         section("Carton data for freight planning",table(["Coffee wood reference","Pack","Pieces per master carton"],[
            ("CC01M / CC01L / CC01XL","Bulk packing, loose sticks","224 / 126 / 85"),
            ("S3CC01S","Size S, pack of 3","300"),
            ("CC01M","Size M, retail single pack","120"),
            ("CC01L","Size L, retail single pack","100"),
            ("CC01XL","Size XL, retail single pack","50")])+
            p(CARTON_NOTE+' Other packs and mixed orders are calculated before the proforma; see the <a href="/products/coffee-wood-dog-chew/">full packing table</a>. Pallet and container counts are confirmed for your packed order.')),
         section("A comparable wholesale quote",table(["Quote line","Confirm before purchase"],[
            ("Product and size","Reference SKU, dimensions, materials and tolerance"),
            ("Quantity","Minimum per product, size mix and any packaging print quantity"),
            ("Unit and packaging cost","What is included in each stated price"),
            ("Carton configuration","Units per pack and carton, carton size and gross weight"),
            ("Commercial basis","Currency, validity, payment and named-place Incoterm"),
            ("Additional services","Testing, inspection, artwork or other quoted costs"),
            ("Delivery plan","Production slot, transport mode and destination responsibilities")]),True),
         section("Incoterms, payment and shipping",table(["Term","Wholesale planning information"],[
            ("Incoterms",INCOTERMS),
            ("Payment",PAYMENT),
            ("Sea transit","28–45 days port to port from Cat Lai to the EU or the US; inland delivery and clearance are additional"),
            ("Samples","3 free samples; you cover the courier, which may be credited against a first qualifying order"),
            ("Export documents",'Agreed per shipment and destination — see <a href="/certifications/">testing and export documents</a>')])),
         section("Mixed SKUs and volume planning",p("A mixed order combines approved line items. Confirm the minimum for each product, whether separate sizes or designs can share cartons and how retail units are identified. For a combo box, check that every item and the outer pack are specified.")+
            p("Volume pricing depends on product mix and packaging efficiency. Ask for relevant quantity breaks rather than assuming the same discount tiers for wood sticks, hand-shaped loofah and printed boxes.")+
            p('<a href="/solutions/wholesalers/">Distributor supply planning</a> and <a href="/solutions/retail-chains/">retail-chain preparation</a> address recurring orders and rollout needs.'),True),
         section("Stock, picking and dispatch",
            p("Standard sizes that are already packed are picked from stock; anything else follows the production times above.")+
            gallery([
              ("warehouse-stock-of-packed-cartons.jpg","Packed cartons held as stock."),
              ("forklift-moving-an-export-pallet.jpg","Picking a pallet for dispatch."),
              ("labelled-export-cartons-on-a-pallet.jpg","Cartons labelled by size and quantity."),
              ("stretch-wrapped-pallet-of-export-cartons.jpg","Wrapped and staged for collection."),
              ("forklift-loading-a-pallet-into-the-container.jpg","Loading into the container."),
              ("container-loaded-with-export-cartons.jpg","A loaded container before the doors close."),
            ])+
            p("Keep an approved sample, artwork version and carton configuration for reorders, and review any production change before it becomes a receiving problem.")+trust_links())],
        active="Manufacturing",image="/assets/img/pallet-stack-inspection.jpg",
        faqs=[("Is there a universal wholesale price list?", "Request current pricing for the actual product, quantities and pack. Catalogue examples are not binding quotations."),
              ("Can sizes be mixed within the minimum?", "Yes. Sizes can be mixed inside the 50 pcs minimum for a product. Confirm the size split and carton plan in the quotation."),
              ("Do you sell every type of pet product?", "This website focuses on coffee wood, coconut fiber, hemp and loofah pet toys, rather than an all-category pet-supply offer."),
              ("Can I order without my own branding?", "Discuss a standard wholesale configuration. Custom packaging and development are separate options.")])
    publish(root,"/factory/","Pet Toy Factory Vietnam | Process & Verification | VietPaw",
        "Two factories in Dak Lak and Gia Lai, Vietnam, make VietPaw’s natural pet toys: 100,000 pieces a month, five QC checkpoints and production videos on request.",
        "Our Two Factories in Vietnam",
        "Our coffee wood, coconut fiber, hemp and loofah toys are made at our two factories in Dak Lak and Gia Lai; goods are shipped from our warehouse in Ho Chi Minh City.",
        [section("Two factories, one specification",
            p("Our coffee wood, coconut fiber, hemp and loofah toys are made at our two factories in Vietnam — one in Dak Lak and one in Gia Lai, both in the Central Highlands, close to where the coffee wood is collected. Both are operated by WINVN INT CO., LTD, build to one specification and release against the same quality checks. Goods are packed at the factory, then held and shipped from our export warehouse in Ho Chi Minh City.")+
            table(["Site","Location"],SITES)+
            p("Monthly capacity is 100,000 pieces across the product lines. A monthly figure says little about a short run of several sizes with different labels, so the volume and dates for your order are planned against the actual SKU mix and confirmed in your quotation.")+
            p("Pre-shipment inspection can be arranged at our Ho Chi Minh City warehouse, and dated photos or a production video of your production line are available on request.")),
         section("Coffee wood drying and quality protocol",
            p("Coffee wood follows a "+QC_PROTOCOL+". The five checkpoints are inspection controls within that process.")+
            p(MOISTURE)+
            p('Drying temperatures, drying times and the order of the drying stages are proprietary and are not published. What we do publish is the result: finished-batch moisture below 14%. Ask for the moisture record linked to your order.'),True),
         section("Surface finishing, filmed on our line",
            p("Every chew is sanded by hand after cutting. These three clips are filmed in our workshop; tap a video to play it.")+
            finishing_videos()),
         section("From plantation to billet: raw material intake",
            p("Coffee wood reaches our factories as stems taken out during a grower\u2019s normal replanting cycle in Dak Lak and Gia Lai. "
              "They are cut to billets in the field, delivered to the intake yard and air-seasoned for about a year before machining.")+
            gallery([
              ("coffee-stems-on-trailer-central-highlands.jpg","Collection at the plantation edge in the Central Highlands."),
              ("worker-loading-coffee-stems-onto-trailer.jpg","Stems are loaded by hand onto the trailer."),
              ("collecting-coffee-stems-at-the-plantation.jpg","Cut stems gathered where the replanting happens."),
              ("coffee-stem-intake-yard.jpg","Intake yard at the factory."),
              ("coffee-wood-stacked-for-air-seasoning.jpg","Air-seasoning stacks, roughly a year before machining."),
              ("cut-coffee-wood-billets.jpg","Billets cut and sorted ready for the line."),
            ])),
         section("Drying, grading and the moisture record",
            p("After shaping, chews are dried and graded before they are packed. Batch moisture is measured below 14% and the reading is filed against your lot.")+
            gallery([
              ("coffee-wood-chews-on-drying-racks.jpg","Shaped chews on the drying racks."),
              ("coffee-wood-chews-inside-drying-chamber.jpg","Chews held under cover in the drying area."),
              ("graded-coffee-wood-chews-on-rack-rows.jpg","Graded by size before packing."),
              ("moisture-meter-reading-on-coffee-wood-chew.jpg","Moisture meter reading on a finished chew."),
              ("moisture-meter-probes-in-chew-stick.jpg","Every batch is read below 14% before it is packed."),
              ("grading-chews-at-the-packing-bench.jpg","Grading at the packing bench; cracked pieces are rejected."),
            ]),True),
         section("Packing: vacuum pack, desiccant, export carton",
            p("Packing is done at the factory. Standard coffee wood is vacuum packed with a desiccant sachet inside, layered into the export master carton and labelled by size and quantity.")+
            gallery([
              ("staff-packing-chews-into-export-carton.jpg","Packing chews into the export carton."),
              ("bagging-coffee-wood-chews-for-export.jpg","Bagging before cartoning."),
              ("silica-gel-sachet-inside-vacuum-pack.jpg","Desiccant sachet sealed inside the pack."),
              ("vacuum-packs-layered-in-export-carton.jpg","Vacuum packs layered into the carton."),
              ("packing-vacuum-packs-into-export-carton.jpg","Carton built up pack by pack."),
              ("palletised-export-cartons-with-size-labels.jpg","Cartons marked with size and quantity."),
            ])),
         section("Ho Chi Minh City: office and export warehouse",
            p("Goods are shipped from our warehouse in Ho Chi Minh City. Stock sizes are held there, pre-shipment inspection can be arranged before the container is sealed, and the container leaves for Cat Lai port.")+
            gallery([
              ("ho-chi-minh-city-warehouse-aisle.jpg","Stock held in our Ho Chi Minh City warehouse."),
              ("stretch-wrapped-pallet-of-export-cartons.jpg","Pallets wrapped and staged for dispatch."),
              ("inspector-checking-cartons-with-a-checklist.jpg","Carton check against the packing list."),
              ("measuring-a-carton-stack-during-inspection.jpg","Carton dimensions verified during inspection."),
              ("loading-cartons-into-the-container.jpg","Loading at the warehouse bay."),
              ("stacking-cartons-inside-the-container.jpg","Cartons stacked by hand inside the container."),
              ("team-stacking-cartons-in-the-container.jpg","The loading team builds the stack row by row."),
              ("checking-the-carton-wall-inside-a-container.jpg","The finished carton wall is checked before the doors close."),
              ("applying-the-container-seal-before-departure.jpg","Numbered seal applied before departure."),
              ("sealed-container-leaving-the-warehouse.jpg","Sealed and on its way to Cat Lai port."),
              ("warehouse-container-loading-bay.jpg","The loading bay at the warehouse."),
            ]),True),
         section("What to request in a factory verification pack",ul([
            "Current company registration and site details matching the proposed contract.",
            "A dated video identifying the product line and stages handled there.",
            "Production slot and capacity calculation for the actual SKU mix and pack.",
            "Quality checkpoints, measuring equipment and sample/lot identification.",
            "Arrangements for independent pre-shipment inspection at the export warehouse.",
            "Authorized, appropriately redacted shipment examples where relevant."])+
            p('<a href="/quality-control/">Review the quality-control workflow</a> and <a href="/certifications/">document scope</a> before agreeing the inspection brief.'),True)],
        active="Manufacturing",image="/assets/img/process-raw-sticks.jpg",
        faqs=[("How is production capacity confirmed?", "Monthly capacity is 100,000 pieces across the product lines. That figure is a ceiling, not a promise for your order: capacity is planned against your actual product mix and packaging, and the lead time and production slot are confirmed in your quotation."),
              ("Where is production carried out?", "Our coffee wood, coconut fiber, hemp and loofah toys are made at our two factories, in Dak Lak and Gia Lai. The specification, the production plan, the QC checkpoints and the quality release are ours, and so are the export documents. Goods are shipped from our Ho Chi Minh City warehouse, and we will name the site that makes your order."),
              ("How can I verify production without travelling?", "Ask for dated photos of your line, a production video and the batch moisture record filed against your lot. Pre-shipment inspection can be arranged at our Ho Chi Minh City warehouse before the container is sealed.")])
    publish(root,"/quality-control/","Pet Toy Quality Control | VietPaw",
        "Coffee wood follows our drying and quality protocol with five QC checkpoints. Review batch moisture below 14% before packing and inspection records.",
        "Quality Control for Natural Pet Toy Orders",
        "Coffee wood follows a "+QC_PROTOCOL+". Use an approved sample, agreed acceptance criteria and batch-linked records to review your order.",
        [section("Six process stages and five QC checkpoints",
            p("The drying and quality protocol has six stages; the five QC checkpoints are controls inside those stages. Drying temperatures, drying times and the order of the drying stages are proprietary and are not published.")+
            p('See our <a href="/collections/coffee-wood/">coffee wood material page</a> for the current process summary. For other materials, agree the checks appropriate to the construction rather than applying a wood-drying protocol to every toy.')),
         section("Inspection records to agree for your order",table(["Review area","What to agree for your product","Record to request"],[
            ("Raw material","Material identity, cleanliness, visible defects and declared treatment","Intake record linked to material/lot"),
            ("In-process","Preparation, drying, cutting, winding or shaping against the process specification","Process check and deviation notes"),
            ("Semi-finished","Dimensions, assembly and consistency before final work","Intermediate measurements and correction record"),
            ("Final product","Finish, attachment security, sample match and packaging","Finished-product inspection results"),
            ("Pre-shipment","Order count, labels, cartons and shipment-document match","Release check and agreed shipment inspection")])+
            p("These are buyer review areas, not a disclosure of the drying sequence or the exact placement of the five checkpoints. Adapt the checklist to wood, coir, hemp or loofah and confirm the inspection plan for the chosen product.")),
         section("Material-specific checks",table(["Product","Priority checks"],[
            ("Coffee wood sticks","Dimension bands, visible cracks, edge finish and agreed moisture measurement"),
            ("Coir balls","Winding, diameter, loose fiber, core and binding components"),
            ("Hemp ropes/balls","Knots, strand shedding, dimensions and attachment/pull checks"),
            ("Loofah shapes","Dryness, seams, attachments, filling and shape consistency"),
            ("All retail packs","Artwork version, product identity, warnings, count and carton data")]),True),
         section("Coffee wood moisture: below 14% before packing",
            p(MOISTURE)+p("This is a production control, not a universal pet-safety standard or a promise that mold and cracking cannot occur. Dry storage and suitable moisture-protective packing still matter.")+
            p("Ask which meter/method is used, where readings are taken, how many units are checked, when measurements happen and how deviations are handled. Calibration status and a lot-linked record should be part of the discussion if moisture is a contractual acceptance criterion.")),
         section("What the checkpoints look like",
            p("Five QC checkpoints sit inside the process: at intake, after seasoning, after shaping, at grading and at the packing bench. Pre-shipment checks are made at our Ho Chi Minh City warehouse before the container is sealed.")+
            gallery([
              ("coffee-stem-intake-yard.jpg","Intake: material arriving at the yard."),
              ("graded-coffee-wood-chews-on-rack-rows.jpg","After seasoning: graded by size."),
              ("grading-chew-sticks-by-hand.jpg","At grading: cracked pieces are taken out."),
              ("moisture-meter-probes-in-chew-stick.jpg","At the bench: batch moisture below 14%."),
              ("moisture-check-before-packing.jpg","A second reading at the packing table."),
              ("checking-packs-inside-an-export-carton.jpg","Packs checked inside the carton."),
              ("vacuum-pack-with-desiccant-sachet-in-carton.jpg","Desiccant sachet in every vacuum pack."),
              ("inspector-checking-cartons-with-a-checklist.jpg","Carton check against the packing list."),
              ("measuring-a-carton-stack-during-inspection.jpg","Dimensions verified during inspection."),
              ("pre-shipment-inspection-at-the-container-door.jpg","Pre-shipment inspection at the container door."),
            ]),True),
         section("What we commit to, and how a claim is assessed",p(MOULD_COMMITMENT)),
         section("Agree quality before the purchase order",ul([
            "Approved physical sample and current specification version.",
            "Measurable dimensions, material composition and acceptable natural variation.",
            "Defect definitions and the sampling and acceptance plan (for example an AQL level) agreed for your order.",
            "Any required independent lab test or third-party inspection, scoped separately.",
            "Hold/rework/rejection process and written receiving/claim terms."])+
            p("Do not use the phrase SGS-certified as a substitute for a report with a named product, method, date and scope. Inspection, laboratory testing and shipment documentation serve different purposes.")+
            p('<a href="/certifications/">Understand testing and export documents</a> or <a href="/services/oem-odm-pet-toy-manufacturing/">include QC in an OEM brief</a>.'),True)],
        active="Manufacturing",image="/assets/img/vietpaw-moisture-check.jpg")
