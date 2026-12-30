"""All site content lives here. Edit this file, then run:  python3 _source/build.py

Every fact comes from the CV (25 December 2026) or, for the paper summaries,
from the published abstracts. HTML is allowed inside strings.
"""

UPDATED = "2026-12-30"
SITE = "https://viznuv.github.io"
NAME = "Vishnu Prasad V"
EMAIL = "vishnu.prasad@spjimr.org"

# Paste full profile URLs between the quotes. Blank ones are left off the site.
# These matter: they let search engines and AI assistants tie the profiles together.
PROFILES = {
    "Google Scholar": "",
    "ORCID": "",
    "LinkedIn": "",
    "SPJIMR profile": "",
    "GitHub": "https://github.com/viznuv",
}

# Codes from Google Search Console and Bing Webmaster Tools (the content="..." part).
GOOGLE_VERIFICATION = ""
BING_VERIFICATION = ""

# Set to False to take the titles of papers under review off the whole site
# (useful while a double-anonymous review is running).
SHOW_UNDER_REVIEW = True

ME = "Vishnu Prasad, V."

# --------------------------------------------------------------- publications
# authors: APA style strings; full: names used in structured data
PAPERS = [
    dict(
        slug="influencer-disclosure-signal-interference", programme="algorithms",
        authors=[ME, "Murthy, M. D. P.", "Jain, R.", "Sreejesh, S."], year="in press", y=2026,
        title="Beyond transparency: How persona consistency and dyadic fit moderate disclosure effects in influencer marketing through signal interference",
        short="Beyond transparency: disclosure in influencer marketing",
        journal="European Journal of Marketing", detail="Accepted for publication.", rating="ABDC A*",
        line="When an influencer says a post is paid for, the effect depends on what else the audience is reading from the persona and the pairing.",
        question="Regulators and platforms ask influencers to declare paid partnerships. The label is meant to inform, but audiences do not read it in isolation. They read it next to everything else they know about the influencer and the brand. This paper asks when those other signals support a disclosure and when they get in its way.",
        approach="The paper treats a sponsored post as a bundle of signals. It examines two conditions under which a disclosure can work differently: how consistent the influencer’s persona is, and how well the influencer and the brand fit each other. Signal interference is the mechanism that links them.",
        findings=None,
        matters="Disclosure rules tend to assume that a label works the same way for everyone who uses it. If its effect depends on persona and fit, brands need to think about the partnership before they think about the wording, and regulators have reason to look beyond whether a label is present.",
        keywords=["influencer marketing", "sponsorship disclosure", "signalling theory", "persona consistency", "influencer–brand fit", "advertising transparency"],
    ),
    dict(
        slug="nft-signal-coherence-liquidity", programme="virtual",
        authors=[ME, "Murthy, M. D. P.", "Jain, R."], year="2026", y=2026,
        title="Beyond hype: The role of signal coherence in liquidity and market-making for NFTs",
        short="Beyond hype: signal coherence in NFT markets",
        journal="Journal of Strategic Marketing", pages=("1", "20"), detail="Advance online publication.",
        doi="10.1080/0965254X.2026.2695266", rating="ABDC A",
        line="Collections trade when their signals agree with each other. The weakest signal, not the average, decides whether a buyer steps in.",
        question="Expensive NFT collections often struggle to attract trades, while modest but internally consistent ones do well. Classical signalling theory has trouble explaining this, because a stronger signal should always help.",
        approach="The paper recasts market-making as a coordination problem and introduces the Brand × Topology × Dispersion (BTD) framework. The framework is tested in a 2 × 2 × 2 experiment with 336 participants and in a six-month panel of Ethereum data, analysed with fractional logit and Cox hazard models.",
        findings=["The weakest of the three signals, rather than their average, dominates the decision to trade.",
                  "Conflicting signals reduce engagement by more than consistent signals raise it.",
                  "Signals complement one another in thin markets and substitute for one another in mature ones.",
                  "The field data show the same patterns as the experiment."],
        matters="For anyone launching a digital asset, the practical advice is to repair the weakest signal before adding to the strongest. A famous brand does not make up for an incoherent collection.",
        keywords=["non-fungible tokens", "market-making", "liquidity", "signalling theory", "Brand × Topology × Dispersion framework", "Ethereum", "blockchain"],
    ),
    dict(
        slug="metaverse-service-competence-warmth", programme="virtual",
        authors=["Murthy, M. D. P.", ME, "Sreejesh, S."], year="2026", y=2026,
        title="Exploring the new frontiers of immersive service experiences: Role of competence and warmth in the metaverse environment",
        short="Competence and warmth in metaverse services",
        journal="Journal of Consumer Behaviour", volume="25", issue="5", pages=("2354", "2373"),
        doi="10.1002/cb.70170", rating="ABDC A",
        line="Technology makes a virtual service look competent. Relationships make it feel warm. Both encourage users to engage and to recommend.",
        question="People judge other people on two dimensions, competence and warmth. This paper asks whether users judge an immersive service environment the same way, and what leads them to see it as capable or as caring.",
        approach="The work draws on the Stereotype Content Model. Qualitative interviews first identified what users associate with competence and with warmth in metaverse services. The resulting relationships were then tested.",
        findings=["Technological factors such as reliability, responsiveness and security mainly drive perceived competence.",
                  "Relational factors such as emotional experience, sociability and self-expression mainly drive perceived warmth.",
                  "Both perceptions support engagement and advocacy.",
                  "Innovativeness did not significantly predict competence. Users may already expect a baseline of innovation from these platforms."],
        matters="Novelty alone does not persuade users that a virtual service is good at its job. Service designers are better served by getting reliability and security right, then investing in the social side of the experience.",
        keywords=["metaverse", "immersive services", "Stereotype Content Model", "competence", "warmth", "customer engagement", "word of mouth"],
    ),
    dict(
        slug="recommerce-norms-emotions-motives", programme="ethics",
        authors=[ME, "Murthy, M. D. P.", "Sreejesh, S."], year="2026", y=2026,
        title="Embracing the pre-loved: How norms, emotions, and motives shape sustainable recommerce behavior",
        short="Embracing the pre-loved: why people buy second-hand",
        journal="Journal of Consumer Behaviour", volume="25", issue="4", pages=("2221", "2240"),
        doi="10.1002/cb.70166", rating="ABDC A",
        line="Personal norms lead people to buy pre-owned goods, with pride and guilt carrying the effect. Perceived social sanctions weaken it.",
        question="Buying pre-owned goods keeps products out of landfill, yet stigma still holds many consumers back. This paper asks what leads people to choose recommerce, and how platforms can encourage the choice.",
        approach="The paper combines the Norm Activation Model with anticipated self-conscious emotions. It reports experiments together with two field studies, one covering 1.43 million marketplace listings and the other 1,050 public posts.",
        findings=["The sequence from awareness to responsibility to personal norms reliably predicts intention to buy pre-owned.",
                  "Anticipated pride and guilt follow from personal norms and strengthen intention.",
                  "Perceived social sanctions weaken this pathway, which marks an important limit on norm-based appeals."],
        matters="Resale platforms can reduce stigma with messages that let buyers feel proud of helping others, backed by visible quality assurance and community endorsement.",
        keywords=["recommerce", "second-hand consumption", "sustainable consumption", "Norm Activation Model", "anticipated pride", "anticipated guilt", "circular economy"],
    ),
    dict(
        slug="voluntary-simplicity-tourism-wellbeing", programme="ethics",
        authors=["Murthy, M. D. P.", ME, "Sreejesh, S."], year="2025", y=2025,
        title="Exploring the path to tourist well-being: Analysis of voluntary simplicity tourism engagement",
        short="Voluntary simplicity tourism and well-being",
        journal="International Journal of Tourism Research", volume="27", issue="5", artno="e70113",
        doi="10.1002/jtr.70113", rating="ABDC A",
        line="Travellers who care about nature build an identity around travelling simply, and that identity raises their well-being. Pride persuades them better than guilt.",
        question="Some travellers deliberately choose simpler, less resource-heavy trips. This paper asks what draws them to voluntary simplicity tourism and whether it leaves them better off.",
        approach="The study applies the Values–Identity–Personal Norms perspective. It uses structural equation modelling on survey data from mindful travellers, and it also compares the message appeals used to promote this kind of travel.",
        findings=["Biospheric values strongly shape self-identity, which in turn raises well-being.",
                  "Non-monetary well-being appeals increase intentions among travellers with low goal orientation and high biospheric values.",
                  "Appeals based on pride work better than appeals based on guilt."],
        matters="Tourism boards and policymakers promoting low-impact travel can speak to identity and well-being. Asking people to feel bad about travelling is the weaker strategy.",
        keywords=["voluntary simplicity", "sustainable tourism", "tourist well-being", "biospheric values", "self-identity", "message appeals"],
    ),
    dict(
        slug="what-decides-nft-purchase", programme="virtual",
        authors=[ME, "Murthy, M. D. P.", "Joseph, J.", "Adhikari, A."], year="2024", y=2024,
        title="What decides my purchase of non-fungible tokens?",
        short="What decides my purchase of NFTs?",
        journal="Journal of Consumer Behaviour", volume="23", issue="2", pages=("586", "607"),
        doi="10.1002/cb.2221", rating="ABDC A",
        line="Exclusivity makes buyers willing to pay more for an NFT. The promise that it will gain value makes more of them want to buy.",
        question="An NFT is an unfamiliar product sold in an unfamiliar market. This paper asks what motivates consumers to buy one, what holds them back, and what part trust plays.",
        approach="The study extends the valence framework, which weighs benefits against risks, with three sources of trust: trust in the marketplace, the marketplace’s reputation, and perceived regulatory support. It also compares three benefit appeals.",
        findings=["Appeals to exclusivity led to higher willingness to pay.",
                  "Appeals to value appreciation produced the highest purchase intention of the three appeals tested."],
        matters="The right message depends on the goal. Sellers seeking a higher price and sellers seeking more buyers should not run the same campaign. By including perceived regulatory support, the study also treats regulation as part of what a buyer weighs, not only as a constraint on the seller.",
        keywords=["non-fungible tokens", "purchase intention", "willingness to pay", "valence framework", "marketplace trust", "perceived regulatory support"],
    ),
]

BOOK = dict(
    slug="responsible-artificial-intelligence-book",
    authors=["Roy, S.", ME], year="forthcoming",
    title="Responsible Artificial Intelligence: Principles, Methods, and Governance for the Generative AI Era",
    publisher="CRC Press, Taylor & Francis", detail="Under contract. Manuscript submitted November 2026.",
)

# (title, co-authors, journal, status, rating)
REVISE = [
    ("The dark side of clarification: How organizational answers become misleading evidence in digital publics", "R. Jain and M. D. P. Murthy", "Journal of Management Studies", "Revise and resubmit", "FT50, ABDC A*"),
    ("Seamless when answerable: Designing delegated service experiences for AI agents that act on customers’ behalf", "M. D. P. Murthy", "Journal of Service Research", "Revise and resubmit", "ABDC A*"),
    ("From platform power to discursive drift: Techno-oligarchy, electoral polarisation, and elite agenda formation across election cycles", "S. Rajan and P. Sarma", "International Journal of Public Opinion Research", "Revise and resubmit, minor revision", "ABDC A"),
    ("When exposure is generated from expression: Reply-specific uptake in political conversations with AI", "S. Rajan and P. Sarma", "International Journal of Public Opinion Research", "Revise and resubmit", "ABDC A"),
]
REVIEW = [
    ("Rethinking computational advantage: Quantum resources and organizational decision frontiers", "D. Mahapatra, A. Modi and S. Roy", "Information Systems Research", "Under review", "FT50, ABDC A*"),
    ("Bounded agentic synthesis: Connecting meta-analysis and theoretical development with generative AI", "S. Roy and M. Swami", "Information Systems Research", "Under review, special issue on Generative AI and New Methods of Inquiry", "FT50, ABDC A*"),
    ("Who decides what AI can promise? Authority, responsibility, and access in Indian-language AI", "", "Journal of Strategic Information Systems", "Under review", "ABDC A*"),
    ("When AI reframes innovation: Frame fidelity and the loss of communicative control in new product launches", "M. D. P. Murthy", "Journal of Product Innovation Management", "Under review", "ABDC A*"),
    ("From possibility to promise: Customer authorization and joint orchestration in AI-enabled experience innovation", "M. D. P. Murthy", "Journal of Service Research", "Under review", "ABDC A*"),
    ("Do purchase bursts signal customer momentum? Selection, circularity, and value inference", "", "Decision Sciences", "Under review", "ABDC A*"),
]
PROGRESS = [
    ("Brand effects and transparency in influencer marketing", "J. Joseph"),
    ("Brand trust violation across brand activism scenarios", "J. Joseph"),
    ("Brand activism trust and its antecedents", "J. Joseph"),
    ("From peer-production to verification commons: How LLMs rewire social capital and governance in online knowledge networks", "R. Jain"),
]
CONFERENCES = [
    ("2026", "Opinion under AI’s spell: Unravelling the hidden dynamics of belief change in human–LLM interaction", "American Marketing Association (AMA) Winter Academic Conference"),
    ("2026", "The hidden rhythm of buying: Detecting, predicting, and valuing consumer hot streaks", "American Marketing Association (AMA) Winter Academic Conference"),
    ("2025", "Navigating new norms: The transformation of work cultures in tech companies, an institutional logics investigation", "India Conference on Information Systems (InCIS)"),
    ("2025", "Signal interference in influencer marketing: How authenticity and brand fit moderate disclosure effects on engagement", "Gesellschaft für Klassifikation (GfKl), AG Marketing Conference"),
    ("2025", "The hidden rhythm of buying: Why consumers shop in streaks", "Gesellschaft für Klassifikation (GfKl), AG Marketing Conference"),
    ("2025", "Standing for a cause, stumbling at the finish: Why activism trust gains vanish overnight", "Indian Marketing Research Conference (IMRC), IIM Ahmedabad"),
    ("2025", "Beyond the first green choice: How moral licensing shapes the long-term trajectory of sustainable consumption", "Indian Marketing Research Conference (IMRC), IIM Ahmedabad"),
    ("2025", "Brand representations in large language models: Developing benchmarks for generative engine optimization", "NASMEI Conference"),
    ("2025", "Can technology build trust? The role of digital transparency in overcoming greenwashing skepticism", "NASMEI Conference"),
    ("2023", "Exploring psychological factors in non-compliant account-sharing on streaming platforms", "European Marketing Academy (EMAC) Conference"),
    ("2023", "Embracing the beauty of simplicity: Understanding psychological factors in voluntary simplicity tourism", "Australian &amp; New Zealand Marketing Academy (ANZMAC) Conference"),
    ("2022", "What decides my purchase of NFTs?", "16th NASMEI Conference, Chennai"),
]
WORKSHOPS = [
    "<i>Information Systems Journal</i> paper development workshop, InCIS",
    "<i>Journal of Management Studies</i> paper development workshop, JMS Conference, University of Cambridge",
    "<i>Journal of Strategic Information Systems</i> paper development workshop, InCIS",
    "Invited paper, <i>International Journal of Public Opinion Research</i>, following proposal submission",
]

# --------------------------------------------------------------------- awards
AWARDS = [
    ("2026", "Raisina Young Fellow", "Observer Research Foundation and Stiftung Mercator",
     "Selected by the Asian Forum on Global Governance, a programme for emerging leaders in policy, geopolitics and global governance."),
    ("2025", "Franco Nicosia Best Paper Award", "Association for Consumer Research (ACR)",
     "For “Align or Alienate? The Impact of Ideological Confidence and Message Certainty in Responses to Brand Activism”."),
    ("2025", "Bala &amp; Vasantha Balachandran Faculty Research Grant", "NASMEI",
     "For “Brand Representations in Large Language Models: Developing Benchmarks for Generative Engine Optimization”."),
    ("2025", "Sheth Foundation Marketing Research Grant", "Academy of Indian Marketing and Academy of International Business (AIM–AIB)",
     "For “Agentic AI in inclusive consumer purchase decisions”, under the special theme Marketing in the Age of AI and Sustainability."),
]

# ------------------------------------------------------------------ programmes
PROGRAMMES = [
    dict(id="virtual", title="Consumer psychology in virtual environments",
         home="Why people buy, share and overspend in places that barely existed ten years ago: NFT markets, streaming platforms, the metaverse and social commerce.",
         intro="Digital markets keep producing goods and settings that consumers have no habits for. This programme asks which psychological mechanisms take over when that happens, and in particular what fear of missing out, scarcity and social influence do to a decision.",
         strands=[
            ("NFT purchase and trading", "Two papers follow the market from the buyer’s motives to the liquidity of whole collections. The first separates what draws consumers in, what holds them back and what makes them trust a marketplace. The second shows that a collection’s weakest signal decides whether it trades."),
            ("Services in the metaverse", "Users judge immersive services on competence and warmth, much as they judge people. This work shows which design choices feed each judgement and how both lead to engagement and word of mouth."),
            ("Streaming and account sharing", "Surveys combined with behavioural traces, used to study platform cues, password sharing and the tactics that keep viewers engaged."),
            ("Overconsumption in social commerce", "A multi-method study of the psychological routes into overconsumption and of the self-regulation that interrupts them."),
         ]),
    dict(id="algorithms", title="Algorithmic marketing and human–AI interaction",
         home="How algorithms shape consumers and are shaped by them, from recommendation engines to language models that describe brands and AI agents that buy on our behalf.",
         intro="An algorithm used to sit between a company and its customer. It now talks to the customer, describes the brand and is beginning to make the purchase. This programme studies what that does to choice, to persuasion and to belief.",
         strands=[
            ("Brands inside large language models", "When a buyer asks an AI assistant for advice, the model’s picture of a brand may matter as much as the brand’s own advertising. With support from a NASMEI faculty research grant, this project develops benchmarks for how language models represent brands, a basis for what is now called generative engine optimization."),
            ("AI agents that act for customers", "Work on delegated service and customer authorization, together with a project on agentic AI in inclusive purchase decisions that is supported by a Sheth Foundation grant. The central concern is who remains answerable when software acts for someone."),
            ("Opinion change in conversation with AI", "Longer dialogues with a language model narrow the vocabulary people use, yet widen the distance between their beliefs on contentious topics. This work was presented at the 2026 AMA Winter Academic Conference."),
            ("Influencer marketing and disclosure", "A sponsorship label is one signal among several. The paper accepted at the <i>European Journal of Marketing</i> examines how persona consistency and influencer–brand fit change its effect."),
            ("Recommendation and personalization", "Comparisons of personalized, collaborative-filter and generic recommendation engines using multilevel mixed-effects models and causal estimators, alongside work on fine-tuning language models to shopper intent."),
         ]),
    dict(id="ethics", title="Brand ethics and societal engagement",
         home="What consumers expect from brands that take a stand, what happens when those brands stumble, and what moves people towards more sustainable choices.",
         intro="Consumers hold brands to moral standards, and brands increasingly invite them to. This programme looks at when that relationship builds trust, when it breaks, and what gets people to act on the values they say they hold.",
         strands=[
            ("Brand activism and trust", "A framework of balance between brand, cause and consumer. Congruence and believable messages strengthen trust, while misalignment triggers reactance. A paper from this work received the Franco Nicosia Best Paper Award from the Association for Consumer Research in 2025."),
            ("Expectation violation and recovery", "Laboratory, field and event studies of how the timing, valence and attribution of a misstep unravel the trust that activism had built."),
            ("Sustainable consumption", "Studies of second-hand buying and of voluntary simplicity in travel. In both, pride and personal identity do much of the work."),
            ("Cause-related marketing", "A multi-method study of perceived values, emotions and product type in charity-linked products."),
         ]),
]

PILOTS = [
    ("Thumbnail optimization", "Computer-vision saliency detection with mixed-effects models, used to predict which thumbnails are clicked. The pilot improved click-through prediction accuracy by 23 per cent. Manuscript in preparation."),
    ("Dynamic budget allocation", "Contextual bandits with Thompson sampling and regret minimization. The algorithm has been validated and a field deployment is planned."),
    ("Influencer marketing-mix modelling", "Hierarchical Bayesian models for attribution across platforms."),
    ("Dynamic pricing", "Q-learning with ε-greedy exploration. A retail pilot is in progress."),
    ("NFT brand signalling", "Graph neural networks combined with sentiment mining of social media. The architecture is under development."),
]

APPROACH = [
    ("Theory first, then computation", "Computational methods are most useful when a behavioural theory says what to look for. My papers begin with a psychological mechanism and use data at scale to test how far it holds."),
    ("Several disciplines", "The questions sit between marketing, information systems and computer science, so the methods do too."),
    ("More than one kind of evidence", "Where possible, an experiment is paired with field or observational data, so that a finding does not rest on the weaknesses of a single method."),
    ("Ethics as part of the design", "Studies of algorithms should ask who bears the consequences. I treat ethics and impact assessment as part of the research question."),
]
METHODS = [
    ("Experimental", "Laboratory experiments, field experiments, A/B testing"),
    ("Statistical", "Quasi-experimental methods, structural equation modelling, multilevel mixed-effects models, hierarchical Bayesian models"),
    ("Machine learning", "Neural networks, transformer-based models, reinforcement learning"),
    ("Language and AI", "Natural language processing, fine-tuning of large language models, attention analysis, interpretability"),
    ("Software", "Python, PyMC, SPSS"),
]

# ------------------------------------------------------------- policy, industry
POLICY = [
    ("Does a disclosure label protect consumers?", "Advertising rules rely on influencers declaring paid partnerships. My work with colleagues shows why the label should not be judged alone. Its effect is tied to the influencer’s persona and to the fit with the brand.", "influencer-disclosure-signal-interference"),
    ("Who answers for what an AI system promises?", "I study authority, responsibility and access in Indian-language AI, and what customers need to authorize before an AI agent acts for them. Both questions bear on how accountability is assigned as AI services reach people in more languages and take on more tasks.", None),
    ("What do conversations with AI do to political opinion?", "With S. Rajan and P. Sarma, I look at political conversations with AI and at how platform power relates to elite agendas and polarisation across election cycles. Related work finds that extended dialogue with a language model widens belief distance on contentious topics.", None),
    ("What moves people towards sustainable choices?", "Across two studies, pride emerges as an effective lever. In sustainable tourism it outperforms guilt. In second-hand markets it strengthens the intention that personal norms create, while perceived social sanctions weaken it.", "recommerce-norms-emotions-motives"),
    ("What makes a digital asset market trustworthy?", "The NFT studies examine how buyers weigh marketplace reputation and perceived regulatory support, and why incoherent signals leave a market illiquid.", "what-decides-nft-purchase"),
]
INDUSTRY = [
    ("How your brand appears in AI answers", "Customers now ask language models which product to choose. I develop benchmarks for how these models represent brands, so that a firm can measure its position before trying to change it."),
    ("Designing services for AI agents", "When software shops or complains on a customer’s behalf, firms must decide what it may do and who is responsible. My research on delegated service speaks directly to that design problem."),
    ("Influencer partnerships and disclosure", "Choosing partners whose persona and fit support a disclosure, and measuring what those partnerships contribute across platforms."),
    ("Taking a public position", "When brand activism earns trust, when it provokes a reaction, and why gains can disappear after a misstep."),
    ("Building AI capability in teams", "Executive programmes on AI, language-model applications and agentic AI for managers who need to make decisions about these tools and not only hear about them."),
]

# ---------------------------------------------------------------------- index
# term: list of (label, target). Targets: "slug" of a paper, or "page.html#id".
R, P, T, O, C = "research-programme.html", "publications.html", "teaching-service.html", "policy-industry.html", "cv.html"
INDEX = {
    "Account sharing, streaming platforms": [("research", R + "#virtual"), ("conference paper, 2023", P + "#conferences")],
    "Agentic AI": [("research on AI agents", R + "#algorithms"), ("Sheth Foundation grant", R + "#funding"), ("executive course", T + "#courses"), ("for organisations", O + "#industry")],
    "AI Classroom": [("public education", T + "#executive")],
    "AI governance and accountability": [("policy questions", O + "#policy"), ("Responsible AI book", "book")],
    "Awards and grants": [("research funding and awards", R + "#funding"), ("full list", C + "#honours")],
    "Bayesian models": [("methods", R + "#methods"), ("marketing-mix pilot", R + "#pilots")],
    "Blockchain": [("signal coherence", "nft-signal-coherence-liquidity"), ("NFT purchase", "what-decides-nft-purchase")],
    "Brand activism": [("research", R + "#ethics"), ("Franco Nicosia award", R + "#funding"), ("for organisations", O + "#industry")],
    "Brand representations in large language models": [("research", R + "#algorithms"), ("NASMEI grant", R + "#funding"), ("conference paper, 2025", P + "#conferences")],
    "Brand trust": [("activism and recovery", R + "#ethics"), ("work in progress", P + "#progress")],
    "Cause-related marketing": [("research", R + "#ethics")],
    "Competence and warmth": [("metaverse services", "metaverse-service-competence-warmth")],
    "Contextual bandits": [("budget allocation pilot", R + "#pilots")],
    "Curriculum vitae": [("full CV", C)],
    "Doctoral training, IIM Kozhikode": [("education", C + "#education")],
    "Dynamic pricing": [("Q-learning pilot", R + "#pilots")],
    "Executive education": [("programmes", T + "#executive"), ("for organisations", O + "#industry")],
    "Experiments": [("methods", R + "#methods"), ("2 × 2 × 2 design, NFT markets", "nft-signal-coherence-liquidity"), ("recommerce", "recommerce-norms-emotions-motives")],
    "Generative engine optimization (GEO)": [("research", R + "#algorithms"), ("for organisations", O + "#industry"), ("conference paper, 2025", P + "#conferences")],
    "Greenwashing": [("conference paper, 2025", P + "#conferences")],
    "Guilt and pride": [("recommerce", "recommerce-norms-emotions-motives"), ("sustainable tourism", "voluntary-simplicity-tourism-wellbeing"), ("policy questions", O + "#policy")],
    "Human–AI interaction": [("research", R + "#algorithms"), ("policy questions", O + "#policy")],
    "Indian-language AI": [("policy questions", O + "#policy")],
    "Influencer marketing": [("disclosure and signal interference", "influencer-disclosure-signal-interference"), ("research", R + "#algorithms"), ("marketing-mix pilot", R + "#pilots")],
    "Jio Institute": [("appointment", C + "#appointments"), ("service", T + "#university")],
    "Large language models": [("research", R + "#algorithms"), ("methods", R + "#methods"), ("courses", T + "#courses")],
    "Liquidity and market-making": [("NFT markets", "nft-signal-coherence-liquidity")],
    "Marketing analytics": [("teaching", T + "#courses")],
    "Metaverse": [("competence and warmth", "metaverse-service-competence-warmth"), ("research", R + "#virtual")],
    "Moral licensing": [("conference paper, 2025", P + "#conferences")],
    "Non-fungible tokens (NFTs)": [("purchase decisions", "what-decides-nft-purchase"), ("liquidity", "nft-signal-coherence-liquidity"), ("brand signalling pilot", R + "#pilots")],
    "Norm Activation Model": [("recommerce", "recommerce-norms-emotions-motives")],
    "Overconsumption": [("social commerce", R + "#virtual")],
    "Policy": [("questions for policy", O + "#policy"), ("Raisina Young Fellowship", O + "#raisina")],
    "Political communication": [("papers under revision", P + "#revise"), ("policy questions", O + "#policy")],
    "Purchase bursts and hot streaks": [("conference papers", P + "#conferences")],
    "Raisina Young Fellowship": [("policy", O + "#raisina")],
    "Recommendation systems": [("research", R + "#algorithms")],
    "Recommerce": [("norms, emotions and motives", "recommerce-norms-emotions-motives")],
    "Reinforcement learning": [("methods", R + "#methods"), ("pilots", R + "#pilots")],
    "Responsible AI": [("book", "book"), ("elective", T + "#courses"), ("policy questions", O + "#policy")],
    "Reviewing": [("journals and conferences", T + "#academic")],
    "Signalling theory": [("influencer disclosure", "influencer-disclosure-signal-interference"), ("NFT markets", "nft-signal-coherence-liquidity")],
    "SPJIMR": [("appointment", C + "#appointments"), ("contact", "index.html#contact")],
    "Stereotype Content Model": [("metaverse services", "metaverse-service-competence-warmth")],
    "Sustainable consumption": [("research", R + "#ethics"), ("recommerce", "recommerce-norms-emotions-motives"), ("tourism", "voluntary-simplicity-tourism-wellbeing")],
    "Tourism": [("voluntary simplicity", "voluntary-simplicity-tourism-wellbeing")],
    "Valence framework": [("NFT purchase", "what-decides-nft-purchase")],
    "Vodafone India": [("professional experience", C + "#experience"), ("industry background", O + "#background")],
    "Voluntary simplicity": [("tourist well-being", "voluntary-simplicity-tourism-wellbeing")],
    "Well-being": [("tourism", "voluntary-simplicity-tourism-wellbeing")],
}
