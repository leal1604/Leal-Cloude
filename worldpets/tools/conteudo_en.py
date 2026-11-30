"""English content for World Pets: guides and information pages.

Each guide follows the same order as GUIAS in conteudo_pt.py, so the language
switch links a guide to its translation.
"""
from comum import amazon

METHOD_RESEARCH = "Research and comparison of features. We have not tested these products at home."

GUIDES = [
    {
        "slug": "scratching-post-small-flat",
        "titulo": "How to choose a scratching post for a small flat",
        "descricao": "Sisal posts, cardboard scratchers, wall-mounted panels or compact cat trees: what to compare for a cat in a small flat in Portugal.",
        "lead": "Height, stability and material matter more than the size of the cat tree.",
        "para": "Cats",
        "tipo": "Buying guide",
        "metodo": METHOD_RESEARCH,
        "intro": """          <p>Scratching is a need, not a bad habit. Cats scratch to keep their claws in shape, to stretch and to leave their scent. Without a proper place for it, the sofa or the door frame becomes that place. In a small flat the question is which scratcher your cat will actually use, and which one fits your home.</p>""",
        "seccoes": [
            ("types", "Four types for small homes", """          <ul>
            <li><strong>Vertical sisal post:</strong> takes up little floor space and lets the cat stretch upright.</li>
            <li><strong>Cardboard scratcher:</strong> sits on the floor, costs little, and many cats like scratching horizontally.</li>
            <li><strong>Wall or corner scratcher:</strong> fixes to the wall or guards the corner of the sofa, using no floor space.</li>
            <li><strong>Compact cat tree:</strong> combines a post, a platform and a hideout on a small base, for cats that like to climb.</li>
          </ul>
          <div class="table-wrap">
            <table class="compare">
              <caption>Scratcher types compared</caption>
              <thead><tr><th scope="col">Type</th><th scope="col">Floor space</th><th scope="col">Scratching</th><th scope="col">Good for</th></tr></thead>
              <tbody>
                <tr><th scope="row">Sisal post</th><td>Little</td><td>Vertical</td><td>Cats that scratch the sofa standing up</td></tr>
                <tr><th scope="row">Cardboard</th><td>Little</td><td>Horizontal</td><td>Cats that scratch rugs; replace often</td></tr>
                <tr><th scope="row">Wall or corner</th><td>None</td><td>Vertical</td><td>Protecting one specific corner</td></tr>
                <tr><th scope="row">Compact cat tree</th><td>Medium</td><td>Vertical</td><td>Young, active cats that like height</td></tr>
              </tbody>
            </table>
          </div>"""),
            ("sizes", "The measurements that matter", """          <p><strong>Height:</strong> your cat should be able to stretch fully without reaching the top of the post. A stretched-out adult cat often measures 70 to 90 cm; measure yours and pick a post at least that tall.</p>
          <p><strong>Stability:</strong> a post that wobbles when the cat pulls on it stops being used. Look for a wide, heavy base, or a model you can fix to the wall. In buyer reviews, look for mentions of it being sturdy or tipping over.</p>
          <p><strong>Material:</strong> sisal rope lasts the longest. Sisal fabric is softer and some cats prefer it. Cardboard wears out quickly, but refills are cheap.</p>"""),
            ("where", "Where to put it", """          <p>Placement matters as much as the model. Cats tend to scratch when they wake up and near the places they pass through, so these spots work well:</p>
          <ul>
            <li>next to where your cat sleeps;</li>
            <li>beside the piece of furniture it already scratches;</li>
            <li>near the living room door, where it passes often.</li>
          </ul>
          <p>To get your cat used to it, reward it when it uses the scratcher and rub some catnip on it. Avoid holding its paws and forcing the movement.</p>"""),
            ("buying", "Before you buy on Amazon.es", """          <ul>
            <li>Check the usable height of the post, not the total height including the base.</li>
            <li>Look at the diameter and the weight of the base.</li>
            <li>Make sure the seller ships to Portugal and check the delivery cost.</li>
            <li>Read the returns policy, in case your cat ignores it.</li>
          </ul>
          <div class="shop">
            <h3>See options on Amazon.es</h3>
            <ul>
              <li>""" + amazon("poste arranhador gato sisal alto", "Sisal scratching posts") + """</li>
              <li>""" + amazon("rascador carton gato", "Cardboard scratchers") + """</li>
              <li>""" + amazon("rascador pared gato", "Wall-mounted scratchers") + """</li>
              <li>""" + amazon("arbol rascador gato pequeño", "Compact cat trees") + """</li>
            </ul>
            <small>Amazon.es search links. We may earn a commission.</small>
          </div>"""),
        ],
    },
    {
        "slug": "cat-carriers",
        "titulo": "Cat carriers: size, opening and cleaning",
        "descricao": "Hard, soft or backpack: how to choose the right carrier to take your cat to the vet or travelling, in Portugal.",
        "lead": "A good carrier makes the trip to the vet easier for both of you.",
        "para": "Cats",
        "tipo": "Comparison",
        "metodo": METHOD_RESEARCH,
        "intro": """          <p>For many cats, the carrier only comes out on vet day, so they get nervous the moment they see it. Choosing a model that is easy to open and to clean, and leaving it out at home, helps a lot.</p>""",
        "seccoes": [
            ("size", "The right size", """          <p>Your cat should be able to stand up, turn around and lie down inside. Measure it from nose to the base of the tail and from the floor to the top of its head, and compare with the carrier's inside measurements, not the outside ones.</p>
          <p>Bigger is not always better: in a carrier that is too large, the cat slides around when you carry it. If your cat is still growing, choose for its adult size.</p>"""),
            ("types", "Hard, soft or backpack", """          <div class="table-wrap">
            <table class="compare">
              <caption>Carrier types compared</caption>
              <thead><tr><th scope="col">Type</th><th scope="col">Strengths</th><th scope="col">Weaknesses</th><th scope="col">Good for</th></tr></thead>
              <tbody>
                <tr><th scope="row">Hard plastic</th><td>Protects well, easy to wash</td><td>Takes up space when stored</td><td>The vet and car journeys</td></tr>
                <tr><th scope="row">Soft fabric</th><td>Light, folds flat for storage</td><td>Harder to clean thoroughly</td><td>Homes with little storage, public transport</td></tr>
                <tr><th scope="row">Backpack</th><td>Hands free</td><td>Not every cat accepts it, gets warm</td><td>Calm cats and short walks</td></tr>
              </tbody>
            </table>
          </div>"""),
            ("opening", "Opening: the detail that helps most", """          <p>A carrier with a <strong>top opening</strong> as well as the front door lets you lower your cat in without pushing it. At the vet, a top that comes off completely lets the vet examine your cat without making it come out.</p>
          <p>Also check that the latches are firm and that the door cannot be pushed open from inside with a paw.</p>"""),
            ("cleaning", "Cleaning", """          <p>Accidents happen, especially with nervous cats. Go for a smooth plastic base and put a washable blanket or an absorbent pad on top. For fabric carriers, check whether the lining comes out and goes in the washing machine.</p>"""),
            ("travel", "Train, bus and plane", """          <p>The rules for travelling with pets change from one company to another, including the maximum carrier size and whether your pet needs a ticket. Always check the company's website before buying a carrier for a specific trip, especially by plane, where cabin size limits are tight.</p>
          <p class="note">Leave the carrier open at home for a few days, with a blanket and a toy inside. When vet day comes, your cat already knows it.</p>"""),
            ("buying", "Before you buy on Amazon.es", """          <div class="shop">
            <h3>See options on Amazon.es</h3>
            <ul>
              <li>""" + amazon("transportin gato rigido apertura superior", "Hard carriers with a top opening") + """</li>
              <li>""" + amazon("transportin gato plegable", "Foldable soft carriers") + """</li>
              <li>""" + amazon("mochila transporte gato", "Cat backpacks") + """</li>
            </ul>
            <small>Amazon.es search links. We may earn a commission.</small>
          </div>"""),
        ],
    },
    {
        "slug": "washable-dog-beds",
        "titulo": "Washable dog beds: what to compare before you buy",
        "descricao": "Size, shape, removable cover and machine washing: how to choose a washable bed for your dog.",
        "lead": "The right bed is one your dog uses and that fits in your washing machine.",
        "para": "Dogs",
        "tipo": "Buying guide",
        "metodo": METHOD_RESEARCH,
        "intro": """          <p>A dog bed gets dirty fast: hair, muddy paws and, with puppies or older dogs, the odd accident. So the first question is not the design, it is how you wash it.</p>""",
        "seccoes": [
            ("size", "Size", """          <p>Measure your dog lying in its usual sleeping position, from nose to tail, and add 15 to 20 cm. A dog that sleeps stretched out needs more length; one that curls up is fine in a smaller bed with raised sides.</p>"""),
            ("shape", "Shape, by the way your dog sleeps", """          <div class="table-wrap">
            <table class="compare">
              <caption>Bed shapes and the dogs they suit</caption>
              <thead><tr><th scope="col">Shape</th><th scope="col">What it is</th><th scope="col">Good for</th></tr></thead>
              <tbody>
                <tr><th scope="row">Nest or round</th><td>High sides all round</td><td>Dogs that curl up and like to rest their head</td></tr>
                <tr><th scope="row">Mattress</th><td>Flat, no sides</td><td>Dogs that sleep stretched out, and large dogs</td></tr>
                <tr><th scope="row">Orthopaedic</th><td>Thicker, firm foam</td><td>Older dogs or dogs with joint pain, on your vet's advice</td></tr>
                <tr><th scope="row">Raised</th><td>Fabric stretched over a frame</td><td>Balconies and hot days; air flows underneath</td></tr>
              </tbody>
            </table>
          </div>"""),
            ("washing", "Washing: four things to check", """          <ol>
            <li><strong>Zipped cover:</strong> the cover comes off and the filling stays out of the machine.</li>
            <li><strong>Temperature:</strong> check the listing and the label for the washing temperature.</li>
            <li><strong>Machine size:</strong> a large bed may not fit a 7 kg machine, common in Portuguese flats. Check the cover's measurements.</li>
            <li><strong>Drying:</strong> in Portugal a lot of laundry dries on the line; a thinner cover dries faster in winter.</li>
          </ol>
          <p>A waterproof inner cover protects the foam from accidents and is useful with puppies and older dogs.</p>"""),
            ("details", "Other details", """          <ul>
            <li>A non-slip base, for wooden or tiled floors.</li>
            <li>Tough fabric if your dog likes to dig or chew.</li>
            <li>A spare cover, so you are not left without a bed on washing day.</li>
          </ul>"""),
            ("buying", "Before you buy on Amazon.es", """          <div class="shop">
            <h3>See options on Amazon.es</h3>
            <ul>
              <li>""" + amazon("cama perro funda desenfundable lavable", "Beds with a removable cover") + """</li>
              <li>""" + amazon("cama ortopedica perro viscoelastica desenfundable", "Orthopaedic beds with a cover") + """</li>
              <li>""" + amazon("cama elevada perro", "Raised beds") + """</li>
            </ul>
            <small>Amazon.es search links. We may earn a commission.</small>
          </div>"""),
        ],
    },
    {
        "slug": "cat-litter-tracking",
        "titulo": "How to stop cat litter spreading around the house",
        "descricao": "Litter mats, top-entry boxes, litter types and box placement: fixes for the litter your cat tracks around the house.",
        "lead": "In most homes, a mat combined with a higher-sided box does the job.",
        "para": "Cats",
        "tipo": "Practical question",
        "metodo": METHOD_RESEARCH,
        "intro": """          <p>Litter leaves the box in two ways: stuck to paws and pads, or kicked out while your cat digs. Each has its own fix, and you often need both.</p>""",
        "seccoes": [
            ("mat", "A mat at the box exit", """          <p>It is the simplest change. <strong>Double-layer honeycomb</strong> mats let the litter fall inside and empty straight into the bin. Rubber or textured mats are easier to vacuum. The mat should be big enough for your cat to take two or three steps on it when leaving the box.</p>"""),
            ("box", "A box that holds the litter in", """          <div class="table-wrap">
            <table class="compare">
              <caption>Box types and what they change</caption>
              <thead><tr><th scope="col">Box</th><th scope="col">Helps with</th><th scope="col">Watch out</th></tr></thead>
              <tbody>
                <tr><th scope="row">High sides</th><td>Litter kicked out while digging</td><td>Older cats need a low entry</td></tr>
                <tr><th scope="row">Hooded</th><td>Kicked-out litter and smell in the living room</td><td>Some cats dislike enclosed spaces</td></tr>
                <tr><th scope="row">Top entry</th><td>Litter on paws: the cat steps out through the grated lid</td><td>Not for older, sore or very small cats</td></tr>
              </tbody>
            </table>
          </div>
          <p>A bigger box helps too: your cat digs less against the sides. The most quoted rule is one box per cat, plus one.</p>"""),
            ("litter", "The type of litter", """          <p>Very fine grains stick to paws more. Larger grains, such as wood pellets or some silica litters, tend to spread less, but every cat reacts differently.</p>
          <p class="note">Change litter gradually, mixing the new with the old over one to two weeks. A sudden switch can make your cat stop using the box.</p>"""),
            ("placement", "Where to put the box", """          <p>In a corner, with walls on two sides, kicked-out litter stays contained. In a flat, avoid putting it next to the washing machine: the noise can scare your cat. Leave room in front for the mat.</p>"""),
            ("buying", "Before you buy on Amazon.es", """          <div class="shop">
            <h3>See options on Amazon.es</h3>
            <ul>
              <li>""" + amazon("alfombrilla arena gato doble capa", "Double-layer litter mats") + """</li>
              <li>""" + amazon("arenero gato entrada superior", "Top-entry litter boxes") + """</li>
              <li>""" + amazon("arenero gato bordes altos", "High-sided litter boxes") + """</li>
            </ul>
            <small>Amazon.es search links. We may earn a commission.</small>
          </div>"""),
        ],
    },
]


CONTACT = '<span class="fill" data-fill="email">contact email to be added</span>'

PAGES = [
    ("affiliate-disclosure", "Affiliate links and disclosure",
     "How World Pets earns money from Amazon.es affiliate links, and what it means for you.",
     "How we make money, in plain words.",
     f"""          <h2 id="summary">In short</h2>
          <p>World Pets takes part in the Amazon.es Associates Programme. When you click one of our links to Amazon.es and buy something, Amazon may pay us a small commission. <strong>You pay the same price</strong>, with or without our link.</p>
          <p class="note">As an Amazon Associate, World Pets earns from qualifying purchases.<br>En calidad de Afiliado de Amazon, obtengo ingresos por las compras adscritas que cumplen los requisitos aplicables.</p>
          <h2 id="spotting">How to spot the links</h2>
          <ul>
            <li>Every guide with links to Amazon.es has a notice at the top.</li>
            <li>The blue “See options on Amazon.es” boxes always lead to Amazon.es.</li>
            <li>Affiliate links are marked as sponsored in the code (<code>rel="sponsored"</code>).</li>
          </ul>
          <h2 id="independence">What the commission does not change</h2>
          <ul>
            <li>We do not feature products we think are bad because they pay a commission.</li>
            <li>At the top of every guide we say whether we tested the product at home or whether the guide is research and a comparison of features.</li>
            <li>We do not make up reviews or tests we have not done.</li>
          </ul>
          <h2 id="prices">Prices and delivery in Portugal</h2>
          <p>We do not show prices in our guides because they change several times a day. The valid price is the one on Amazon.es when you buy. Delivery to Portugal depends on the product, the seller and your address: check it before you place the order. Amazon.es can be switched to English at the top of its pages.</p>
          <h2 id="contact">Questions</h2>
          <p>If you have any question about our links, write to {CONTACT}.</p>""", "transparencia"),
    ("about", "About World Pets",
     "World Pets helps people living in Portugal choose products for dogs and cats, with prices in euros and delivery in the country.",
     "Smart care and choices for dogs and cats in Portugal.",
     f"""          <h2 id="why">Why we exist</h2>
          <p>Choosing a scratching post, a bed or a carrier seems simple until there are ten similar options on screen. World Pets compares what matters, with people living in Portugal in mind, often in a flat with little space. The English edition is for the many English speakers who live here with their pets.</p>
          <h2 id="focus">Where we start</h2>
          <p>We start with accessories for dogs and cats living in flats:</p>
          <ul>
            <li>hygiene;</li>
            <li>rest;</li>
            <li>play;</li>
            <li>travel.</li>
          </ul>
          <h2 id="method">How we work</h2>
          <ul>
            <li>Each guide answers a practical question and compares features: sizes, materials, cleaning.</li>
            <li>We always say whether we tested the product or whether the guide is research.</li>
            <li>When we have our own photos and hands-on experience, we show them.</li>
            <li>We tell you what to check on Amazon.es before you buy: the price of the day and delivery to your address.</li>
          </ul>
          <h2 id="money">How we are funded</h2>
          <p>We are Amazon.es affiliates. If you buy through our links, we may earn a commission at no extra cost to you. <a class="link" href="affiliate-disclosure.html">Read our affiliate disclosure</a></p>
          <h2 id="contact">Contact</h2>
          <p>Guide suggestions and corrections are welcome: {CONTACT}.</p>""", "sobre"),
    ("privacy", "Privacy",
     "What data World Pets collects and how links to Amazon.es work.",
     "What we collect, and what happens when you click a link to Amazon.",
     f"""          <h2 id="data">Data we collect</h2>
          <p>World Pets does not ask for your name, email or payment, and has no user accounts. At the moment the site uses no cookies of its own and no analytics tools.</p>
          <p class="note">If we start measuring visits, this page will be updated first, naming the tool used and how to opt out.</p>
          <h2 id="fonts">Fonts</h2>
          <p>The site's fonts load from Google Fonts, which makes your browser contact Google's servers.</p>
          <h2 id="amazon">Links to Amazon.es</h2>
          <p>When you click a link to Amazon.es, you leave World Pets. Amazon may use cookies to record that your visit came from our site; that is how the commission is attributed. Amazon's privacy policy covers that data.</p>
          <h2 id="rights">Your rights</h2>
          <p>For any privacy question, write to {CONTACT}.</p>""", ""),
]
