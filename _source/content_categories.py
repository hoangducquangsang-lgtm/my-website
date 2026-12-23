# -*- coding: utf-8 -*-
from content_helpers import (publish, section, p, ul, cards, table, terms, trust_links, SAFETY, SAFETY_DOG_CHEW,
                             answer, fit, steps, spec_table, figure, media)
from content_products import product_cards

CATEGORIES = [
("/dog-toys/","Wholesale Natural Dog Toys from Vietnam","Dog Toys","golden-retriever-gnawing-coffee-wood.jpg",
 "Build a wholesale dog-toy assortment around coffee wood, coconut fiber and hemp. Compare play types, sample-approved sizes and private-label packaging with a Vietnam manufacturer.",
 ["coffee-wood-dog-chew","coconut-fiber-dog-ball","hemp-rope-dog-toy"],
 [("Chew toys","Wood stick specifications and responsible chew-range planning.","/dog-toys/chew-toys/"),
 ("Rope & tug toys","Define length, knots and attachment checks.","/dog-toys/rope-toys/"),
 ("Fetch & balls","Compare diameter, construction and pack format.","/dog-toys/fetch-toys/")],
 [("Coffee wood","Hard chew format","Size, surface, cracks and a conservative use label"),
 ("Coconut fiber","Supervised fetch and carry","Diameter, winding, loose fiber and internal components"),
 ("Hemp fiber","Supervised interactive play","Knot security, fraying and any rope connections")],
 "Start with a narrow assortment that has a clear role at shelf: a wood chew, a fetch ball and an interactive rope. For each, specify the intended dog size and play context. Add more designs after sample evaluation and actual sell-through data."),
("/dog-toys/chew-toys/","Natural Dog Chews Wholesale","Dog Toys","vietpaw-coffee-wood-sizes.png",
 "Source non-edible natural dog chew toys led by coffee wood sticks. Compare reference sizes, review use limitations and approve the product specification before placing a wholesale order.",
 ["coffee-wood-dog-chew","gorilla-coffee-wood-dog-chew"],[],
 [("Standard stick","Single wood component","Confirm size and composition"),
 ("Wood with rope","Multi-component toy","Confirm both materials and connection security"),
 ("Private-label pack","Brand-specific presentation","Size guide, warnings and pack protection")],
 "This category covers chew toys, not edible treats. Harder does not automatically mean safer or better for strong chewers. Select a range only after reviewing sample construction and clear supervised-use instructions. Coffee wood collection information supports supplier selection; the product page carries the detailed size table."),
("/dog-toys/rope-toys/","Rope & Tug Dog Toys Wholesale","Dog Toys","hemp-rope-loop-ball-toy.jpg",
 "Discuss natural-fiber rope, knotted and ball-with-rope designs for supervised tug play. Specify fiber identity, rope geometry and packaging for wholesale or private-label orders.",
 ["hemp-rope-dog-toy","hemp-fiber-ball"],[],
 [("Knotted rope","Length, diameter, knots","Inspect knot security and fraying"),
 ("Ball with rope","Ball and handle geometry","Assess the connection as a separate part"),
 ("Wood with rope","Wood and rope specification","Agree component and attachment checks")],
 "Hemp, cotton and coconut fiber are different materials; confirm the exact fiber or blend in the selected design. A catalogue photo is not proof of reinforcement or measured pull strength. Define any test method and acceptance criteria before using a strength claim on packaging."),
("/dog-toys/fetch-toys/","Natural Fetch & Ball Dog Toys Wholesale","Dog Toys","coconut-fiber-ball-sizes-with-rope-toy.jpg",
 "Compare coconut-fiber and hemp balls for a supervised fetch-and-carry assortment. Approve diameter, weight, surface and packing before committing to volume.",
 ["coconut-fiber-dog-ball","hemp-fiber-ball"],[],
 [("Coir ball","Texture and winding","Confirm diameter and any core"),
 ("Hemp ball","Wound-fiber construction","Confirm the three catalogue size references"),
 ("Multi-pack","Assortment and carton","Check every component and sold-as-set label")],
 "A natural-fiber ball is not a rubber ball with a different appearance. Do not assume bounce, flotation, weather resistance or a fixed lifespan. The ball must be too large to swallow whole, and the chosen sample should be assessed for the intended style of supervised play."),
("/cat-toys/","Wholesale Natural Cat Toys","Cat Toys","cat-hugging-loofah-toy.jpg",
 "Build a cat-toy range from coconut-fiber balls and loofah shapes. Compare construction, shape-specific dimensions and private-label packaging for international retail.",
 ["coconut-fiber-cat-ball","loofah-cat-toy"],
 [],
 [("Coconut-fiber balls","Batting and chasing","Check size and loose fiber"),
 ("Loofah shapes","Lightweight play","Check stitching and detachable parts"),
 ("Optional catnip","Development request","Confirm inclusion, source and labeling")],
 "A cat assortment needs its own specifications rather than scaled-down dog-toy descriptions. Ask for each shape's measurements and every internal or attached component. Plan pack information around supervised play, inspection and replacement, without promising dental or therapeutic benefits."),
]


IMG = "/assets/img/"

DOG_TOYS_LEDE = ("Coffee wood chews, coconut fiber balls and hemp rope toys, made in Vietnam. Compare the "
                 "materials by chewing style, size the range to the dogs your customers own, and take the "
                 "specification rather than the photograph.")

def dog_toys_sections():
    return [
    section("What VietPaw makes for dogs",
      answer("Three materials cover the dog range: coffee wood for hard chewing, coconut fiber for fetch and "
             "carry, and hemp or cotton rope for tug and interactive play. Wood and rope are also combined into "
             "multi-component toys. Everything is supervised-play product \u2014 none of it is edible, and none of it "
             "is sold with a dental or digestibility claim.")
      + p("The useful question for a buyer is not which material is best, but which chewing style each one "
          "actually serves. A range that puts a hard wood chew in front of a power chewer and a fraying rope in "
          "front of a strand-swallower will generate returns whatever the material story says.")
      + spec_table(["Material", "Chewing style it suits", "How lifespan behaves", "Main thing to check"], [
          ("Coffee wood", "Persistent gnawing and shredding", "Longest of the range; the dog sets it, so no figure is published", "Size against the dog; strong chewers go to the thicker Gorilla line"),
          ("Coconut fiber (coir)", "Fetch, carry and light mouthing", "Moderate; set by winding density more than diameter", "Shedding fiber, and what sits under the winding \u2014 core, thread, adhesive"),
          ("Hemp / cotton rope", "Tug and interactive play with a person", "Short to moderate; frays by design", "The join, not the cord \u2014 rope toys fail where components meet"),
          ("Wood and rope combined", "Mixed chew and tug", "Set by whichever component goes first", "Three approvals: the wood, the cord and the connection"),
        ], caption="Lifespan is genuinely dog-dependent and no supplier in this category publishes a figure. "
                   "These are relative descriptions for planning an assortment, not a durability claim.")),

    section("Browse by play type", cards([
        ("Chew toys", "Coffee wood stick specifications and honest chew-range planning.", "/dog-toys/chew-toys/", IMG+"vietpaw-coffee-wood-sizes.png"),
        ("Rope & tug toys", "Cord geometry, knot construction and attachment checks.", "/dog-toys/rope-toys/", IMG+"hemp-rope-loop-ball-toy.jpg"),
        ("Fetch & balls", "Diameter, winding density, pack format.", "/dog-toys/fetch-toys/", IMG+"coconut-fiber-ball-with-rope-toy.jpg")], 3), True),

    section("Sizing the range to real dogs",
      media(p("Most first orders in this category buy too many sizes. Six coffee wood sizes look thorough on a "
              "spreadsheet, but two of them usually carry the sell-through while the rest tie up stock. Start "
              "with the dogs your customers actually own \u2014 for most European and North American pet retail that "
              "is the 5\u201320 kg band, which is sizes M, L and XL \u2014 then add the extremes once you have sell-through "
              "data rather than before.")
            + p("The reference dog weights below are a starting point for picking a size, not a veterinary "
                "suitability assessment. A 25 kg dog that chews gently and a 25 kg dog that cracks things need "
                "different products, and no weight chart captures that.")
            + p('Full lengths, diameters, weights and carton counts are on the '
                '<a href="/products/coffee-wood-dog-chew/">coffee wood product page</a>; sizing by behaviour is '
                'covered in the <a href="/guides/coffee-wood-chew-size-guide/">chew size guide</a>.'),
            IMG+"coffee-wood-chew-size-row.jpg",
            "Hand holding four coffee wood chew sticks of increasing size for scale comparison",
            "Four sizes in one hand. Scale is easier to judge on a sample than on a size chart.")),

    section("Where each material stops being the right answer",
      fit(["A range that needs a long-lasting hard chew and can carry a supervision instruction \u2014 coffee wood.",
           "Fetch and carry play where texture matters more than bounce \u2014 coconut fiber.",
           "Interactive tug that a person takes part in \u2014 hemp or cotton rope.",
           "A natural-material story you can substantiate: coffee stem and coconut husk are by-products of existing agriculture."],
          ["The dog is a determined power chewer \u2014 choose the thicker Gorilla line rather than a standard stick.",
           "The dog swallows strands \u2014 rope is the wrong category for that animal, whatever the fiber.",
           "The customer wants an edible or digestible chew \u2014 none of this is food.",
           "The listing needs certified biodegradability, dental benefit or \u201csplinter-free\u201d \u2014 none of those can be supported here."])
      + p(SAFETY_DOG_CHEW), True),

    section("Product references for your brief", product_cards(["coffee-wood-dog-chew","coconut-fiber-dog-ball","hemp-rope-dog-toy"])),

    section("Enrichment and young-dog ranges",
      p("<strong>Enrichment.</strong> Coir balls, hemp knots and wood-and-rope combinations give a dog something to carry, nose and work at. "
        "They are texture-led toys, not tested food puzzles. A treat-dispensing mechanism is an OEM/ODM project with its own prototype and approval.")
      + p("<strong>Puppies.</strong> We do not offer a puppy-specific SKU. A small size does not make a hard chew puppy-safe, so do not list "
          "coffee wood XS or S as a teething product. A dedicated puppy design can be developed with its own age range and suitability review.")),

    section("Building the first order",
      steps([
        ("Pick three products, not thirty",
         "One hard chew, one fetch item, one interactive rope, each in the one or two sizes that match your customer base.",
         "An assortment with a clear role per SKU at shelf, and a manageable first order.",
         "Breadth is easy to add after sell-through data. It is expensive to add before."),
        ("Approve a sample of each and keep one",
         "Measure it, check the components a photo does not show, and retain a piece as your reference.",
         "A physical standard to check the next delivery against."),
        ("Write the warnings to match the construction",
         "Name the actual failure modes: hard-chew tooth risk for wood, loose fiber for coir, long strands and loops for rope.",
         "Pack copy that holds up, instead of generic boilerplate."),
        ("Settle pack format before artwork",
         "Bulk, single bag, vacuum pack or retail box \u2014 and singles or sets.",
         "A carton count and pack weight you can use for freight and listings.",
         "Pack format changes pieces per carton, so artwork sized before this usually has to be redone."),
      ])),

    section("Wholesale terms: MOQ, samples and lead time", terms() + trust_links(), True),

    section("Private label and development",
      p("Laser engraving on suitable coffee wood surfaces starts at 50 pcs and is separate from the print quantity for "
        "SKU minimum for printed tags, labels and boxes. That gap is useful: it lets you run a small engraved "
        "trial before committing to printed packaging.")
      + p('Explore <a href="/services/private-label-pet-toys/">private-label options</a> for branding an approved '
          'design, or <a href="/services/oem-odm-pet-toy-manufacturing/">OEM/ODM development</a> when the '
          'construction itself changes. For recurring assortments, see '
          '<a href="/services/wholesale-pet-products/">wholesale ordering</a>.')
      + p('Review <a href="/guides/pet-toy-safety-testing-requirements/">how to scope product testing</a> and '
          '<a href="/sustainability/">how material claims are qualified</a> before printing anything.')),
    ]

DOG_TOYS_FAQ = [
  ("Which material should I stock as the long-lasting option?",
   "Coffee wood, with the thick-cut Gorilla line for strong chewers. We do not publish a lifespan figure in days or weeks, "
   "because the dog sets it rather than the material."),
  ("What should I stock for aggressive chewers?",
   "The Gorilla line \u2014 thick-cut coffee wood chews from GRLS (155\u2013230 g) to GRLXL (550\u20131,100 g). No chew is "
   "indestructible, so the pack should say to size it to the dog, supervise and replace it when it cracks or wears small."),
  ("What warnings should the pack carry?",
   "Supervised use, replace when damaged, and remove loose fiber or strands. Pieces can break off any chew, rope frays "
   "into strands, and none of these materials is digestible."),
  ("How many sizes should I stock?",
   "Two or three. Six coffee wood sizes look comprehensive and usually tie up stock \u2014 the 5\u201320 kg band, sizes M, "
   "L and XL, carries most of the sell-through in general pet retail. Add the extremes once your own data supports it."),
  ("Can I mix materials in one order?",
   "Yes, and it is a sensible way to build a first assortment. Each product has its own minimum and price. Sizes can be mixed inside a product minimum, but different products cannot share one."),
  ("Do these toys carry a safety certification?",
   "There is no universal pet-toy safety certification to carry. Test reports have a defined scope covering specific "
   "substances or methods for a specific product, so ask for the report that matches your SKU and your destination "
   "market rather than a general reassurance."),
  ("What is the difference between wholesale, private label and OEM?",
   "Wholesale is an approved standard specification shipped as-is. Private label is that same approved design with your "
   "engraving, tags or printed box. OEM/ODM is a new construction built from your drawing or brief, through feasibility "
   "and prototype. They have different minimums, lead times and approval paths."),
]

from content_answers import CATEGORY_ANSWERS, CATEGORY_FAQS

def build(root):
    for path,h1,active,img,lede,products,subcategories,comparison,notes in CATEGORIES:
        if path=="/dog-toys/":
            publish(root,path,"Wholesale Natural Dog Toys from Vietnam | Coffee Wood, Coir & Rope | VietPaw",
                "Coffee wood chews, coconut fiber balls and hemp rope dog toys from Vietnam. Compare materials by "
                "chewing style, see sizes and carton data, and order wholesale or private label from 50 pcs.",
                "Natural Dog Toys, Wholesale from Vietnam", DOG_TOYS_LEDE, dog_toys_sections(),
                active=active, image=IMG+"french-bulldog-chewing-coffee-wood.jpg", faqs=DOG_TOYS_FAQ)
            continue
        dog=path.startswith("/dog-toys/")
        wood=any("coffee-wood" in s for s in products)
        parts=[section("Plan the assortment",(answer(CATEGORY_ANSWERS[path]) if path in CATEGORY_ANSWERS else "")+p(notes)+(cards(subcategories,2) if subcategories else "")),
               section("Product references for your brief",product_cards(products),True),
               *(cat_toys_sections() if path=="/cat-toys/" else []),
               section("Materials, formats and buying checks",table(["Option","What to specify","What to check"],comparison)
                 +p(SAFETY_DOG_CHEW if dog and wood else SAFETY)),
               section("Wholesale terms: MOQ, samples and lead time",terms(wood=wood)+trust_links(),True)]
        publish(root,path,h1+" | VietPaw",lede,h1,lede,parts,active=active,image="/assets/img/"+img,
            faqs=CATEGORY_FAQS.get(path, []))


def cat_toys_sections():
    """Holds what the retired /cat-toys/balls/ and /cat-toys/catnip-toys/ pages covered."""
    return [
      section("Coconut fiber balls and chasers",
        p("Small, light coir balls for batting and chasing. Specify the diameter, finished weight and texture rather than selecting from S, M or L "
          "alone, and check the winding and any core or binding thread. A bell, tail or other attachment is a separate component to declare and inspect.")
        + p('See the <a href="/products/coconut-fiber-cat-ball/">coconut fiber cat ball specification</a>.')),
      section("Loofah shapes and catnip options",
        p("Fish, mouse, bone, duck, rabbit and bear shapes, each with its own dimensions. Catnip is never assumed: every quoted SKU states whether it "
          "is plain or filled, with the amount and source confirmed. A custom silhouette needs its own sample and component list.")
        + p('See the <a href="/products/loofah-cat-toy/">loofah cat toy specification</a>.'), True)]
