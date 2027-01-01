"""All site content lives here. Edit this file, then run:  python3 _source/build.py

Every fact comes from the CV (25 December 2026) or, for the paper summaries,
from the published abstracts. HTML is allowed inside strings.
"""

UPDATED = "2026-12-30"
GUIDES_PUBLISHED = "2026-12-30"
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
GOOGLE_VERIFICATION = "jTX-aVZ5fXi24m_-Ex4NtowYBpQBnmUJ5TQyZQIBEjE"
BING_VERIFICATION = ""

# IndexNow key: lets the deployment tell Bing and others about new pages.
INDEXNOW_KEY = "68a6ba49d5c222833a8b44127fcd47f2"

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
        early="An earlier version was presented at the AG Marketing meeting in November 2025. It compared disclosed and undisclosed posts within 51,270 influencer–brand pairs. Low-salience labels had neutral to positive effects on engagement, while high-salience labels carried a penalty. The penalty was largest when authenticity and brand fit were both low, and about half as large when the signals agreed. The figures in the published article may differ. The abstract appears in the <a href=\"https://publikationen.bibliothek.kit.edu/1000193606\">meeting report</a>.",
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
            ("Opinion change in conversation with AI", "Longer dialogues with a language model narrow the vocabulary in use, yet widen belief distance on contentious topics. This work was presented at the 2026 AMA Winter Academic Conference."),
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
    ("Does a disclosure label protect consumers?", "Advertising rules rely on influencers declaring paid partnerships. My work with colleagues shows why the label should not be judged alone. Its effect is tied to the influencer’s persona and to the fit with the brand.", "influencer-disclosure"),
    ("Who answers for what an AI system promises?", "I study authority, responsibility and access in Indian-language AI, and what customers need to authorize before an AI agent acts for them. Both questions bear on how accountability is assigned as AI services reach people in more languages and take on more tasks.", "ai-agents-acting-for-customers"),
    ("What do conversations with AI do to political opinion?", "With S. Rajan and P. Sarma, I look at political conversations with AI and at how platform power relates to elite agendas and polarisation across election cycles. Related work finds that extended dialogue with a language model widens belief distance on contentious topics.", "ai-conversations-and-political-opinion"),
    ("What moves people towards sustainable choices?", "Across two studies, pride emerges as an effective lever. In sustainable tourism it outperforms guilt. In second-hand markets it strengthens the intention that personal norms create, while perceived social sanctions weaken it.", "pride-guilt-sustainable-consumption"),
    ("What makes a digital asset market trustworthy?", "The NFT studies examine how buyers weigh marketplace reputation and perceived regulatory support, and why incoherent signals leave a market illiquid.", "what-decides-nft-purchase"),
]
INDUSTRY = [
    ("How your brand appears in AI answers", "Customers now ask language models which product to choose. I develop benchmarks for how these models represent brands, so that a firm can measure its position before trying to change it.", "generative-engine-optimization"),
    ("Designing services for AI agents", "When software shops or complains on a customer’s behalf, firms must decide what it may do and who is responsible. My research on delegated service speaks directly to that design problem.", "ai-agents-acting-for-customers"),
    ("Influencer partnerships and disclosure", "Choosing partners whose persona and fit support a disclosure, and measuring what those partnerships contribute across platforms.", "influencer-disclosure"),
    ("Taking a public position", "When brand activism earns trust, when it provokes a reaction, and why gains can disappear after a misstep.", "brand-activism-and-trust"),
    ("Building AI capability in teams", "Executive programmes on AI, language-model applications and agentic AI for managers who need to make decisions about these tools and not only hear about them.", None),
]

# ---------------------------------------------------------------------- index
# term: list of (label, target). Targets: "slug" of a paper, or "page.html#id".
R, P, T, O, C = "research-programme.html", "publications.html", "teaching-service.html", "policy-industry.html", "cv.html"
INDEX = {
    "Account sharing, streaming platforms": [("research", R + "#virtual"), ("conference paper, 2023", P + "#conferences")],
    "Agentic AI": [("guide", "ai-agents-acting-for-customers"), ("research on AI agents", R + "#algorithms"), ("Sheth Foundation grant", R + "#funding"), ("executive course", T + "#courses"), ("for organisations", O + "#industry")],
    "AI Classroom": [("public education", T + "#executive")],
    "AI governance and accountability": [("policy questions", O + "#policy"), ("Responsible AI book", "book")],
    "Awards and grants": [("research funding and awards", R + "#funding"), ("full list", C + "#honours")],
    "Bayesian models": [("methods", R + "#methods"), ("marketing-mix pilot", R + "#pilots")],
    "Blockchain": [("signal coherence", "nft-signal-coherence-liquidity"), ("NFT purchase", "what-decides-nft-purchase")],
    "Brand activism": [("guide", "brand-activism-and-trust"), ("research", R + "#ethics"), ("Franco Nicosia award", R + "#funding"), ("for organisations", O + "#industry")],
    "Brand representations in large language models": [("guide", "generative-engine-optimization"), ("research", R + "#algorithms"), ("NASMEI grant", R + "#funding"), ("conference paper, 2025", P + "#conferences")],
    "Brand trust": [("activism and recovery", R + "#ethics"), ("work in progress", P + "#progress")],
    "Cause-related marketing": [("research", R + "#ethics")],
    "Competence and warmth": [("metaverse services", "metaverse-service-competence-warmth")],
    "Contextual bandits": [("budget allocation pilot", R + "#pilots")],
    "Curriculum vitae": [("full CV", C)],
    "Doctoral training, IIM Kozhikode": [("education", C + "#education")],
    "Delegation to AI": [("guide", "ai-agents-acting-for-customers")],
    "Disclosure of sponsorship": [("guide", "influencer-disclosure"), ("article", "influencer-disclosure-signal-interference")],
    "Dynamic pricing": [("Q-learning pilot", R + "#pilots")],
    "Executive education": [("programmes", T + "#executive"), ("for organisations", O + "#industry")],
    "Experiments": [("methods", R + "#methods"), ("2 × 2 × 2 design, NFT markets", "nft-signal-coherence-liquidity"), ("recommerce", "recommerce-norms-emotions-motives")],
    "Generative engine optimization (GEO)": [("guide", "generative-engine-optimization"), ("research", R + "#algorithms"), ("for organisations", O + "#industry"), ("conference paper, 2025", P + "#conferences")],
    "Greenwashing": [("conference paper, 2025", P + "#conferences")],
    "Guilt and pride": [("guide", "pride-guilt-sustainable-consumption"), ("recommerce", "recommerce-norms-emotions-motives"), ("sustainable tourism", "voluntary-simplicity-tourism-wellbeing"), ("policy questions", O + "#policy")],
    "Human–AI interaction": [("research", R + "#algorithms"), ("policy questions", O + "#policy")],
    "Indian-language AI": [("policy questions", O + "#policy")],
    "Influencer marketing": [("guide to disclosure", "influencer-disclosure"), ("disclosure and signal interference", "influencer-disclosure-signal-interference"), ("research", R + "#algorithms"), ("marketing-mix pilot", R + "#pilots")],
    "Jio Institute": [("appointment", C + "#appointments"), ("service", T + "#university")],
    "Large language models": [("research", R + "#algorithms"), ("methods", R + "#methods"), ("courses", T + "#courses")],
    "Liquidity and market-making": [("NFT markets", "nft-signal-coherence-liquidity")],
    "Marketing analytics": [("teaching", T + "#courses")],
    "Metaverse": [("competence and warmth", "metaverse-service-competence-warmth"), ("research", R + "#virtual")],
    "Moral licensing": [("conference paper, 2025", P + "#conferences")],
    "Non-fungible tokens (NFTs)": [("purchase decisions", "what-decides-nft-purchase"), ("liquidity", "nft-signal-coherence-liquidity"), ("brand signalling pilot", R + "#pilots")],
    "Norm Activation Model": [("recommerce", "recommerce-norms-emotions-motives")],
    "Overconsumption": [("social commerce", R + "#virtual")],
    "Persuasion by AI": [("guide", "ai-conversations-and-political-opinion")],
    "Policy": [("questions for policy", O + "#policy"), ("Raisina Young Fellowship", O + "#raisina")],
    "Political communication": [("guide", "ai-conversations-and-political-opinion"), ("papers under revision", P + "#revise"), ("policy questions", O + "#policy")],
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
    "Sustainable consumption": [("guide", "pride-guilt-sustainable-consumption"), ("research", R + "#ethics"), ("recommerce", "recommerce-norms-emotions-motives"), ("tourism", "voluntary-simplicity-tourism-wellbeing")],
    "Tourism": [("voluntary simplicity", "voluntary-simplicity-tourism-wellbeing")],
    "Valence framework": [("NFT purchase", "what-decides-nft-purchase")],
    "Vodafone India": [("professional experience", C + "#experience"), ("industry background", O + "#background")],
    "Voluntary simplicity": [("tourist well-being", "voluntary-simplicity-tourism-wellbeing")],
    "Well-being": [("tourism", "voluntary-simplicity-tourism-wellbeing")],
}

# --------------------------------------------------------------------- guides
# Plain-language pages on the questions people search for. Outside claims carry a
# reference that was checked in December 2026. Keep "own" to what is public.
GUIDES = [
    dict(
        slug="generative-engine-optimization", programme="algorithms", nav="How AI assistants describe brands",
        title="Generative engine optimization: how AI assistants describe brands",
        desc="What generative engine optimization (GEO) is, how it differs from SEO, what the evidence supports, and how firms can measure their brand in AI answers.",
        lede="Generative engine optimization, or GEO, means improving how a brand or a source appears in answers written by AI systems. Before a firm can improve its position, it has to be able to measure it.",
        sections=[
            ("How it differs from search", "<p>A search engine returns a list and leaves the reader to judge. An AI assistant writes the judgement itself. A brand can be recommended, mentioned in passing, described wrongly or left out, and the customer may never see the sources behind the answer. A rank position captures none of this.</p>"),
            ("What the evidence says", "<p>Aggarwal and colleagues (2024) introduced the term and tested it on a benchmark of queries. Adding citations, quotations from relevant sources and statistics raised a source’s visibility by up to 40 per cent, and the best method varied by subject. Most of that evidence comes from a simulated engine, so the size of the effect should not be assumed to carry over to every assistant.</p><p>Google’s own guidance is more conservative. It states that no special files or markup are needed to appear in its AI features, and that the usual foundations of search still apply.</p>"),
            ("What I am working on", "<p>With a Bala &amp; Vasantha Balachandran Faculty Research Grant from NASMEI, I am developing benchmarks for how large language models represent brands. The work was presented at the 2025 NASMEI Conference.</p>"),
            ("What a firm can do now", "<p>These are my suggestions, not results from the project.</p>" + "<ul><li>Ask the same questions of several models, more than once. Answers vary between models and between attempts.</li><li>Record two things separately: whether the brand is mentioned, and what is said about it.</li><li>Check the facts. An error about price, safety or availability matters more than a missing mention.</li><li>Keep basic information about the brand consistent, public and easy to crawl.</li></ul>"),
        ],
        refs=[
            ("Aggarwal, P., Murahari, V., Rajpurohit, T., Kalyan, A., Narasimhan, K., &amp; Deshpande, A. (2024). GEO: Generative engine optimization. <i>KDD ’24</i>.", "https://doi.org/10.48550/arXiv.2311.09735"),
            ("Google Search Central. AI features and your website.", "https://developers.google.com/search/docs/appearance/ai-features"),
        ], papers=[],
    ),
    dict(
        slug="ai-agents-acting-for-customers", programme="algorithms", nav="AI agents that act for customers",
        title="AI agents that act for customers: who is answerable?",
        desc="When AI agents shop and deal with companies for customers, who authorises them and who is responsible? What the evidence shows for service design and policy.",
        lede="An AI agent can now compare, choose and buy on a person’s behalf. Convenience is the easy part. The harder part is deciding what the agent may do and who answers when it gets something wrong.",
        sections=[
            ("Why delegation is different", "<p>Puntoni and colleagues (2021) describe four ways in which consumers experience AI: it captures their data, classifies them, acts for them and interacts with them socially. Acting for them is the third, delegation. A recommendation still leaves the choice with the customer. A delegated purchase does not, so consent has to be given before the event and not at the checkout.</p>"),
            ("What the evidence says", "<p>Agents do not shop as neutral experts. In randomized experiments in a mock marketplace, Allouah and colleagues (2025) found that where a product appears on the page has a large effect on whether an agent picks it. Listings tagged as sponsored were chosen less often, and an endorsement from the platform raised selection. The pattern differed from one model to another, so changing the model can change what gets bought.</p>"),
            ("What I am working on", "<p>I study delegated service and customer authorization, and I hold a Sheth Foundation Marketing Research Grant for work on agentic AI in inclusive consumer purchase decisions.</p>"),
            ("Questions to settle before launch", "<p>For a firm that offers an agent, or serves one, I would start here.</p><ul><li>What may the agent do without asking, and above what value or risk must it check?</li><li>Can the customer see what was done in their name, and why?</li><li>Can the decision be reversed, and by whom?</li><li>Does the service work for people who are less confident with digital tools or who use another language?</li></ul><p>Regulators face the same list from the other side, together with the question of who carries the loss when no one can say why the agent acted as it did.</p>"),
        ],
        refs=[
            ("Allouah, A., Besbes, O., Figueroa, J. D., Kanoria, Y., &amp; Kumar, A. (2025). What is your AI agent buying? <i>arXiv</i>.", "https://doi.org/10.48550/arXiv.2508.02630"),
            ("Puntoni, S., Reczek, R. W., Giesler, M., &amp; Botti, S. (2021). Consumers and artificial intelligence: An experiential perspective. <i>Journal of Marketing</i>, <i>85</i>(1), 131–151.", "https://doi.org/10.1177/0022242920953847"),
        ], papers=[],
    ),
    dict(
        slug="ai-conversations-and-political-opinion", programme="algorithms", nav="AI conversations and political opinion",
        title="What conversations with AI do to political opinion",
        desc="Can a chatbot change political views? Evidence from Nature, Science and ongoing research by Vishnu Prasad V on belief change in human–LLM conversation.",
        lede="Large experiments now show that a conversation with an AI system can move political attitudes. What such conversations do when no one has asked the system to persuade is less well understood.",
        sections=[
            ("What the evidence says", "<p>Lin and colleagues (2025) ran experiments around elections in the United States, Canada and Poland. Chatbots instructed to argue for a candidate shifted voters’ attitudes, and those arguing for candidates on the political right made more inaccurate claims in all three countries.</p><p>Hackenburg and colleagues (2025) asked what makes these systems persuasive. Post-training and prompting mattered more than personalization or the size of the model, and greater persuasiveness could come with lower factual accuracy.</p>"),
            ("What I am working on", "<p>My work in this area looks at the conversation itself. In research presented at the 2026 AMA Winter Academic Conference, longer dialogues with a language model reduced the variety of words used, yet widened belief distance on contentious topics. The language narrowed while the beliefs moved apart.</p><p>With S. Rajan and P. Sarma, I am also studying political conversations with AI, and platform power, elite agendas and polarisation across election cycles.</p>"),
            ("Why it matters for policy", "<p>Rules written for political advertising assume a message that is the same for everyone and can be archived. A conversation is neither. Each person receives a different one, shaped by what they said first. Oversight that looks only at published content will miss it, which is a reason to give independent researchers access to how these systems behave in long conversations.</p>"),
        ],
        refs=[
            ("Hackenburg, K., et al. (2025). The levers of political persuasion with conversational AI. <i>Science</i>.", "https://doi.org/10.1126/science.aea3884"),
            ("Lin, H., et al. (2025). Persuading voters using human–artificial intelligence dialogues. <i>Nature</i>, <i>648</i>, 394–401.", "https://doi.org/10.1038/s41586-025-09771-9"),
        ], papers=[],
    ),
    dict(
        slug="influencer-disclosure", programme="algorithms", nav="Does influencer disclosure work?",
        title="Does disclosing a paid partnership hurt an influencer’s post?",
        desc="What research shows about sponsorship disclosure in influencer marketing: when labels reduce engagement, when they do not, and what brands and regulators can do.",
        lede="Often, but not always, and the label is only part of the reason. The effect depends on how visible the disclosure is, how consistent the influencer’s persona is and how well the brand fits.",
        sections=[
            ("What the evidence says", "<p>Eisend and colleagues (2020) combined 61 papers on sponsored content. On average, disclosure lowered brand attitudes, credibility and evaluations of the source. It also did its job: people were more likely to recognise the content as advertising and to resist it.</p>"),
            ("What my work adds", "<p>An average hides the cases that matter to a brand. With M. D. P. Murthy, Rishika Jain and S. Sreejesh, I ask how a disclosure interacts with the other signals in a post. The article is in press at the <i>European Journal of Marketing</i>.</p><p>An earlier version, presented at the AG Marketing meeting in November 2025, used 51,270 influencer–brand pairs with both disclosed and undisclosed posts. Discreet labels had neutral to positive effects on engagement. Prominent labels carried a penalty, which was largest when authenticity and brand fit were both low and fell by about half when the signals agreed.</p>"),
            ("The rules in India", "<p>Guidelines from the Advertising Standards Council of India ask for an upfront label that is not buried in hashtags or a profile page. The Department of Consumer Affairs published its own guidance, <i>Endorsements Know-hows!</i>, in January 2023. Neither makes an exception for labels that cost engagement.</p>"),
            ("What follows", "<ul><li><b>For brands.</b> Choose the partner before worrying about the wording. Good fit and a consistent persona reduce the penalty that a clear label can carry, and hiding the label is not a legitimate option.</li><li><b>For influencers.</b> Keep sponsored posts in the same voice as everything else.</li><li><b>For regulators.</b> Creators have a commercial reason to make labels discreet. Clear standards on prominence protect those who comply.</li></ul>"),
        ],
        refs=[
            ("Advertising Standards Council of India. Social media disclosure guidelines.", "https://www.ascionline.in/social/guidelines/"),
            ("Eisend, M., van Reijmersdal, E. A., Boerman, S. C., &amp; Tarrahi, F. (2020). A meta-analysis of the effects of disclosing sponsored content. <i>Journal of Advertising</i>, <i>49</i>(3), 344–366.", "https://doi.org/10.1080/00913367.2020.1765909"),
            ("Paetz, F., &amp; Brüggemann, P. (2026). Report on the 7th working group meeting of AG Marketing. <i>Archives of Data Science, Series A</i>. Contains the abstract of the conference version.", "https://publikationen.bibliothek.kit.edu/1000193606"),
        ], papers=["influencer-disclosure-signal-interference"],
    ),
    dict(
        slug="brand-activism-and-trust", programme="ethics", nav="When brand activism builds trust",
        title="When does brand activism build trust, and when does it backfire?",
        desc="Research on brand activism and consumer trust: why fit and believable messages matter, how missteps undo gains, and what to ask before a brand takes a stand.",
        lede="Taking a stand can earn trust when the brand, the cause and the customer fit together and the message is believable. When they do not, people push back.",
        sections=[
            ("What the evidence says", "<p>Vredenburg and colleagues (2020) separate authentic activism from “woke washing”. A brand is authentic when its message matches its purpose, its values and what it does in practice. When the message is detached from practice, the activism is inauthentic. They also suggest that a moderate mismatch between brand and cause can work better than a perfect match.</p>"),
            ("What my work adds", "<p>My research treats activism as a balance between three parties: brand, cause and consumer. Congruence and believable messages strengthen trust. Misalignment triggers reactance, the urge to resist being told what to think. A related paper on ideological confidence and message certainty received the Franco Nicosia Best Paper Award from the Association for Consumer Research in 2025.</p><p>A second line of work follows what happens after a misstep. Laboratory, field and event studies examine how the timing, the direction and the perceived cause of a violation unravel trust that took much longer to build.</p>"),
            ("Before a brand speaks", "<p>Four questions I would ask of any proposed campaign.</p><ul><li>What has the company already done on this issue that a sceptic could verify?</li><li>Would customers expect this brand to have a view here?</li><li>Does the certainty of the message match the strength of the record behind it?</li><li>If something goes wrong next month, what will the company say and do?</li></ul>"),
        ],
        refs=[
            ("Vredenburg, J., Kapitan, S., Spry, A., &amp; Kemper, J. A. (2020). Brands taking a stand: Authentic brand activism or woke washing? <i>Journal of Public Policy &amp; Marketing</i>, <i>39</i>(4), 444–460.", "https://doi.org/10.1177/0743915620947359"),
        ], papers=[],
    ),
    dict(
        slug="pride-guilt-sustainable-consumption", programme="ethics", nav="Pride, guilt and sustainable choices",
        title="Pride or guilt: what moves people towards sustainable choices?",
        desc="Do pride or guilt appeals work better for sustainable behaviour? Evidence from research on second-hand shopping and simple travel, with advice for campaigns.",
        lede="Both emotions matter, but pride is usually the better starting point. In our research on travel it persuades better than guilt, and in second-hand markets both turn personal norms into intention.",
        sections=[
            ("What the evidence says", "<p>Many people hold a personal norm about the environment and do not act on it. Onwezen and colleagues (2013) showed that anticipated pride and guilt help to close that gap. The emotions people expect to feel carry part of the effect of personal norms on behaviour.</p>"),
            ("What my work adds", "<p><b>Second-hand buying.</b> In experiments and two field studies, including 1.43 million marketplace listings, awareness leads to a sense of responsibility, then to a personal norm, then to the intention to buy pre-owned. Anticipated pride and guilt strengthen the last step. Perceived social sanctions weaken the path.</p><p><b>Simple travel.</b> Among mindful travellers, caring about nature shapes identity, and identity raises well-being. Pride-based appeals outperformed guilt-based ones.</p>"),
            ("For campaigns", "<ul><li>Let people feel good about what they chose, and about whom it helps.</li><li>Remove the reasons for embarrassment. On resale platforms that means visible quality assurance and community endorsement.</li><li>Use guilt with care. It can support a norm that already exists, but it is the weaker appeal in our travel research.</li><li>Describe the benefit to well-being, not only the money saved.</li></ul>"),
        ],
        refs=[
            ("Onwezen, M. C., Antonides, G., &amp; Bartels, J. (2013). The Norm Activation Model: An exploration of the functions of anticipated pride and guilt in pro-environmental behaviour. <i>Journal of Economic Psychology</i>, <i>39</i>, 141–153.", "https://doi.org/10.1016/j.joep.2013.07.005"),
        ], papers=["recommerce-norms-emotions-motives", "voluntary-simplicity-tourism-wellbeing"],
    ),
]

# Results drawn as a path. Each path is a list of steps; a step is (heading, detail).
FIGURES = {
    "recommerce-norms-emotions-motives": dict(
        caption="How awareness becomes an intention to buy pre-owned. Perceived social sanctions weaken the path.",
        paths=[[("Awareness", ""), ("Responsibility", ""), ("Personal norms", ""), ("Pride and guilt", "anticipated"), ("Intention", "to buy pre-owned")]]),
    "voluntary-simplicity-tourism-wellbeing": dict(
        caption="From caring about nature to feeling better for the trip.",
        paths=[[("Biospheric values", "caring about nature"), ("Self-identity", ""), ("Well-being", "")]]),
    "metaverse-service-competence-warmth": dict(
        caption="Two routes to engagement. Innovativeness did not significantly predict competence.",
        paths=[[("Technology", "reliability, responsiveness, security"), ("Competence", ""), ("Engagement", "and advocacy")],
               [("Relationship", "emotion, sociability, self-expression"), ("Warmth", ""), ("Engagement", "and advocacy")]]),
    "nft-signal-coherence-liquidity": dict(
        caption="The least clear of the three signals sets the outcome, not their average.",
        paths=[[("Three signals", "brand, topology, dispersion"), ("The weakest one", "sets the limit"), ("Trade", "or no trade")]]),
}

# Media coverage, interviews, op-eds, invited talks: (year, "text with <a> link").
# The section stays hidden until there is something to show.
MEDIA = []
