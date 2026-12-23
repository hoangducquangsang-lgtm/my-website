# -*- coding: utf-8 -*-
"""Short answers (answer boxes) and page-specific FAQs for product and Dog/Cat Toys pages. Added 2026-09-26."""

PRODUCT_ANSWERS = {
 "coconut-fiber-dog-ball": ("<strong>Short answer:</strong> a coconut fiber dog ball is a ball of coir — the coarse fibre from the coconut husk — "
   "wound tight for supervised fetch and carry play. VietPaw’s catalogue references three sizes: S 4–6 cm, M 6–8 cm and L 8–10 cm in "
   "diameter, confirmed by sample. Selected standard lines start from 50 pcs; printed tags or boxes with the print quantity confirmed in the quote. It is a play "
   "ball, not a chew — strong chewers belong on the Gorilla coffee wood line."),
 "coconut-fiber-cat-ball": ("<strong>Short answer:</strong> a coconut fiber cat ball is a small, light ball of wound coir for batting and "
   "chasing. It is specified for cats — diameter, finished weight and any attachment set by an approved sample — rather than scaled down "
   "from a dog ball. Selected standard lines start from 50 pcs; 3 samples are free and you cover the courier."),
 "hemp-fiber-ball": ("<strong>Short answer:</strong> a hemp fiber ball is hemp rope knotted into a round ball for supervised carry and "
   "fetch play. The catalogue references three sizes: S 4–5 cm, M 6–7 cm and L 8–9 cm in diameter. A ball without a handle and a "
   "ball-with-rope are different products; selected standard hemp products start from 50 pcs."),
 "hemp-rope-dog-toy": ("<strong>Short answer:</strong> a hemp rope dog toy is knotted hemp cord — a tug, a loop, or a ball with a rope "
   "handle — made for owner-led tug play, not unsupervised chewing. It is specified by finished length, rope diameter and knot layout, "
   "and quoted per design with a separate packaging minimum."),
 "loofah-cat-toy": ("<strong>Short answer:</strong> a loofah cat toy is dried loofah-gourd fibre cut into a light shape — fish, mouse, "
   "bone, duck, rabbit or bear — for batting, carrying and biting. Each shape has its own dimensions; catnip, eyes, tails or wands are "
   "separate components stated per SKU. Minimums are quoted per shape; printed packaging quantities are confirmed in the quote."),
}

PRODUCT_FAQS = {
 "coconut-fiber-dog-ball": [("How do I keep reorders identical?","Fix the diameter, finished weight and winding on an approved sample, and require approval for any change of core or binding material."),("What packaging works for coir balls?","A branded hang tag, a label or a small paper box. Print quantities are confirmed in the quote."),
                            ("What sizes do coconut fiber dog balls come in?","The catalogue references S 4–6 cm, M 6–8 cm and L 8–10 cm in diameter. Confirm the diameter and finished weight on your sample."),
                            ("Can I sell a coconut fiber ball for strong chewers?","No. It is made for supervised fetch and carry. For strong chewers, choose the thick-cut Gorilla coffee wood chew.")],
 "coconut-fiber-cat-ball": [("Can I add a bell or tail?","Yes, as a separate component. State the material and fixing method, and include a pull check in the inspection plan."),("Can I sell cat balls as a set?","Yes. Quote the number of balls per set and the carton count together, with your tag or box."),
                            ("How is a cat ball different from a dog ball?","It is lighter and smaller, specified for batting and chasing. Keep the cat range separate from dog-ball sizes and instructions.")],
 "hemp-fiber-ball": [("Can I add a rope handle?","Yes, but a ball with a rope is a separate product with its own sample, knots and price."),("Can hemp balls be laser engraved?","No. Engraving suits wood. Use a branded tag, label or box for hemp."),
                            ("What sizes do hemp rope balls come in?","The catalogue references S 4–5 cm, M 6–7 cm and L 8–9 cm in diameter; tolerances are confirmed on the sample.")],
 "hemp-rope-dog-toy": [("Can I advertise a tensile rating?","Not without a test on your exact design. Agree a pull check for the knots and joins instead."),
                            ("Can I sell hemp rope toys for power chewers?","Only for supervised, owner-led tug. Left alone, a strong chewer can shred rope and swallow strands."),
                       ("How do I specify a rope toy?","By finished length, rope diameter, number and position of knots, and handle opening — not by photo alone.")],
 "loofah-cat-toy": [("Can I order a custom shape?","Yes, as an OEM/ODM project with its own sample and component list."),("Can I mix shapes in one trial order?","Ask for it in the brief. Minimums are quoted per shape, and mixed-shape feasibility is confirmed in the quote."),
                            ("Which loofah shapes are available?","Fish, mouse, bone, duck, rabbit and bear shapes, each with its own dimensions. Request a dimensioned sample of every shape you plan to sell."),
                    ("Do loofah toys contain catnip?","Only when the quoted SKU says so. Catnip is optional, with the amount and source confirmed per product.")],
}

CATEGORY_ANSWERS = {
 "/dog-toys/chew-toys/": ("<strong>Short answer:</strong> VietPaw’s natural dog chews are non-edible coffee wood chews in two lines: the standard "
   "CC01 stick in six sizes (XS–XXL, 23–600 g) for moderate chewers, and the thick-cut Gorilla line (GRLS–GRLXL, 155 g to 1.1 kg) for strong "
   "chewers. Every batch is dried below 14% moisture; any cracked piece is rejected. From 50 pcs per product; plain goods are produced in 8–10 days for 50–200 pcs."),
 "/dog-toys/fetch-toys/": ("<strong>Short answer:</strong> natural fetch toys from VietPaw are coconut fiber balls (S 4–6, M 6–8, L 8–10 cm) and "
   "knotted hemp rope balls (S 4–5, M 6–7, L 8–9 cm), made for supervised fetch and carry. They are play balls, not chews. Selected "
   "standard lines start from 50 pcs; printed tags and boxes with the print quantity confirmed in the quote."),
 "/dog-toys/rope-toys/": ("<strong>Short answer:</strong> natural rope and tug toys from VietPaw are knotted hemp and coconut fiber ropes, loop "
   "tugs and ball-with-rope designs for owner-led tug play. Specify each design by finished length, rope diameter and knot layout; the "
   "join between rope and ball is its own inspection point. Minimums and packaging are quoted per design."),
 "/cat-toys/": ("<strong>Short answer:</strong> VietPaw’s natural cat toys are loofah shapes (fish, mouse, bone, duck, rabbit, bear) and small "
   "coconut fiber balls, made for batting, carrying and chasing. Each shape and ball is specified for cats by its own dimensions; catnip "
   "is optional per SKU. 3 samples are free and you cover the courier; printed packaging quantities are confirmed in the quote."),
}

CATEGORY_FAQS = {
 "/dog-toys/chew-toys/": [("Which chew should I stock for strong chewers?","The Gorilla line — thick-cut coffee wood chews from GRLS (155–230 g) to GRLXL (550–1,100 g)."),
                          ("Can I list coffee wood chews as edible?","No. They are chew toys for supervised use, not food."),
                          ("How many chew sizes should a first range have?","Two or three. Sizes can be mixed inside the 50 pcs minimum, so a small trial can cover them.")],
 "/dog-toys/fetch-toys/": [("Coconut fiber or hemp for a fetch ball?","Coir is coarse and springy; hemp rope is firmer and knotted. Both are supervised play balls — choose by texture and size."),
                           ("What should the specification say?","Diameter, finished weight, winding or knot layout, and any core or binding material. A size letter alone is not enough to reorder against."),
                           ("Can I sell balls as a mixed-size set?","Yes. Quote the size mix, the unit count per set and the carton count together, and label each size.")],
 "/dog-toys/rope-toys/": [("What use instruction does a rope toy need?","State owner-led tug under supervision. Left alone, a strong chewer can shred rope and swallow strands."),
                          ("Can I print a pull-strength figure?","Only with a test on the exact design. No tensile rating is published for these toys, so agree an attachment check instead."),
                          ("Can rope be combined with coffee wood?","Yes. Treat it as a multi-component product: approve the wood, the cord and the connection separately.")],
 "/cat-toys/": [("Which natural materials suit a cat range?","Loofah shapes and small coconut fiber balls — light enough to bat and carry."),
                ("Can I sell a small dog ball as a cat toy?","No. Specify the cat ball separately — diameter, weight and any attachment — and keep cat instructions on the pack."),
                ("Is catnip included in every loofah toy?","No. Each SKU states whether it is plain or contains catnip, with the amount and source confirmed.")],
}

# Short answers injected after the hero by common.page() for pages built outside the product/category builders.
PAGE_ANSWERS = {
 "/collections/loofah/": "Loofah pet toys are made from the dried fibrous interior of a mature gourd — not a sea sponge — cut into light shapes for cat play: fish, mouse, bone, duck, rabbit and bear. Each shape is quoted with its own dimensions, and catnip, eyes, tails or wands are separate components stated per SKU. Print quantities for printed packaging are quoted separately.",
 "/pet-toys-manufacturer-vietnam/": "VietPaw is the B2B brand of WINVN INT CO., LTD, a natural pet toy manufacturer that operates two factories in Dak Lak and Gia Lai, Vietnam, and ships from its Ho Chi Minh City export warehouse. We make coffee wood chews (including the Gorilla line for strong chewers), coconut fiber, hemp and loofah toys for wholesale, private label and OEM/ODM, from 50 pcs per product on selected standard products.",
 "/capabilities/": "VietPaw offers three manufacturing routes: wholesale of standard products (from 50 pcs per product, 8–10 days for 50–200 pcs of plain goods), private label on existing designs (same 50 pcs minimum, confirmed per order with your label, box or engraving), and OEM/ODM development of new constructions (quoted per project after prototype approval).",
 "/factory/": "VietPaw is the B2B brand of WINVN INT CO., LTD, which operates two factories in Dak Lak and Gia Lai, in Vietnam’s Central Highlands. Coffee wood, coconut fiber, hemp and loofah toys are made and packed there, with a capacity of 100,000 pieces a month across all lines. Goods ship from the Ho Chi Minh City export warehouse, where pre-shipment inspection can be arranged. Dated photos and a video of your production line are available on request.",
 "/quality-control/": "VietPaw coffee wood follows a drying and quality protocol with five QC checkpoints — intake, after seasoning, after shaping, at grading and at the packing bench. Every batch is dried below 14% moisture, any cracked piece is rejected, and stick length is held to ±3 mm. Batch moisture readings are available on request for your order.",
 "/certifications/": "VietPaw agrees export documents for each shipment: Commercial Invoice, Packing List and Bill of Lading or Air Waybill, plus a Certificate of Origin and phytosanitary or fumigation certificates as your destination requires. Laboratory testing is arranged separately on request; we do not issue veterinary or FSC certificates.",
 "/services/oem-odm-pet-toy-manufacturing/": "OEM means VietPaw builds to your design or specification; ODM means we develop a new design with you. Both start with a brief and a prototype, move through specification sign-off, and are quoted per project. Agree design ownership and usage rights in writing before development starts.",
 "/services/private-label-pet-toys/": "Private label puts your brand on an existing VietPaw design. Laser engraving on coffee wood starts at 50 pcs; an own-label product carries the same 50 pcs minimum, with the print quantity for hang tags, labels and boxes quoted separately. Branded orders are scheduled per order — most of that window is artwork approval and printing — plus 28–45 days sea transit to the EU or the US.",
 "/services/wholesale-pet-products/": "VietPaw supplies natural pet toys wholesale across four materials — coffee wood, coconut fiber, hemp and loofah. Selected standard products start from 50 pcs per product, plain goods are produced in 8–10 days for 50–200 pcs, and the carton count for a 20 ft or 40 ft container is calculated for your pack configuration. Terms are confirmed per SKU and pack in your quotation.",
 "/how-to-order/": "Ordering from VietPaw takes six steps: send a brief, review an itemised quote, approve 3 free samples (you cover the courier) and any artwork, confirm the order with a 30% deposit (50% for branded orders), let us produce and inspect, then ship with the export documents agreed for your destination. Plain orders take 8–10 days for 50–200 pcs; own-label orders are confirmed per order.",
 "/solutions/amazon-sellers/": "For Amazon FBA sellers, VietPaw supplies natural pet toys with measured retail packs, your barcode artwork and carton data prepared for inbound rules. GRLS and GRLM Gorilla cartons stay within the 50 lb (22.7 kg) limit; GRLL needs a lower FBA carton count and GRLXL is built to a target weight. An own-label product carries the same 50 pcs minimum.",
 "/solutions/wholesalers/": "For wholesalers and distributors, VietPaw quotes the SKU mix you will actually reorder: from 50 pcs per product on selected standard products, 8–10 days for 50–200 pcs of plain goods, and export cartons of 51 × 31 × 39 cm, with the container count calculated for your pack configuration. The approved sample and pack configuration are kept for repeat orders.",
 "/solutions/startup-brands/": "Startup pet brands can begin with 3 free samples and a small stock-packed order from 50 pcs per product, then add branding: laser engraving from 50 pcs, or printed tags, labels and boxes quoted on their print quantity. Start with one clear product and two or three sizes, and expand once you have sales data.",
 "/solutions/pet-brands/": "For established pet brands, VietPaw develops natural-material lines under private label (same 50 pcs minimum) or OEM/ODM, with a locked specification, retained reference sample and version-controlled artwork, so every reorder matches the approved product.",
 "/solutions/eco-pet-shops/": "For eco pet shops, VietPaw offers plant-based toys in coffee wood, coconut fiber, hemp and loofah, with a full component list for each SKU. You can say what a product is made of; claims such as plastic-free or biodegradable need evidence for the finished toy and pack, and generic “eco-friendly” claims are restricted in the EU from 27 September 2026.",
 "/solutions/retail-chains/": "For retail chains, VietPaw prepares a vendor pack — company details, product specifications, unit dimensions, barcode artwork and master-carton marks — and plans a pilot-store run separately from roll-out volumes. Plain goods are produced in 8–10 days for 50–200 pcs; own-label packs are confirmed per order, plus 28–45 days sea transit.",
 "/sustainability/": "VietPaw works with four plant materials: coffee wood and coconut husk, which come from existing agriculture, and hemp and loofah, which are grown crops. We describe what each product contains and publish no biodegradable, compostable or carbon claim without evidence for the finished product and its disposal conditions.",
}

PAGE_FAQS = {
 "/how-to-order/": [("How long does an order take?","8–10 days to produce 50–200 pcs of plain goods, up to 30–45 days for a full 20 ft container, with own-label orders confirmed per order, plus 28–45 days sea transit to the EU or the US."),
                    ("What are the payment terms?","30% deposit on a stock order, 50% on a branded order, balance against shipping documents; air shipments are paid in full before handover.")],
 "/quality-control/": [("How is coffee wood moisture checked?","With a pin-type meter on every finished batch; chews are packed below 14% moisture, vacuum packed with a desiccant sachet, and the reading is available on request."),
                       ("How can I verify production without travelling?","Ask for dated photos of your line, a production video and the batch moisture record filed against your lot. Pre-shipment inspection can be arranged at our Ho Chi Minh City warehouse before the container is sealed.")],
 "/sustainability/": [("Can I sell VietPaw toys as biodegradable?","No. They are made from plant materials, but VietPaw publishes no biodegradable or compostable claim without evidence for the finished toy and its disposal conditions."),
                      ("Which materials are by-products?","Coffee stem wood and coconut husk come from existing agriculture; hemp and loofah are grown crops.")],
}
