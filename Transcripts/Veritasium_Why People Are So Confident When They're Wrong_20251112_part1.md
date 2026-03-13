---
title: Veritasium_Why People Are So Confident When They're Wrong_20251112_part1
audio_file: Veritasium_Why People Are So Confident When They're Wrong_20251112_part1.mp3
note_id: 57910f10-88ff-4438-8b9b-ce70cec7573c
date_processed: '2026-01-06'
classification:
  primary_domain: Psychology
  sub_domains:
  - Cognitive Bias
  - Behavioral Economics
  - Finance
  - Decision Making
  difficulty_level: Intermediate
  content_type: Explainer
entities:
  people:
  - name: Nick Leeson
    role: Trader at Barings Bank
    contribution: Hidden a $40,000 loss, then made a series of overconfident trades
      that escalated into a multi‑million‑dollar collapse of Barings Bank
  works_cited: []
  concepts_mentioned:
  - Overconfidence
  - Calibration
  - Confidence bias
  - Risk taking
  - Financial collapse
  - Cognitive bias
  - Decision making
  laws_theories_cited: []
concepts:
- name: Overconfidence
  definition: A cognitive bias where individuals overestimate the accuracy of their
    knowledge, predictions, or abilities.
  parent_concepts:
  - Cognitive Bias
  related_concepts:
  - Confidence bias
  - Risk taking
  - Calibration
  abstraction_level: Fundamental
  confidence: 0.96
- name: Calibration
  definition: The degree to which a person's confidence judgments correspond to actual
    probabilities of being correct.
  parent_concepts:
  - Decision Making
  related_concepts:
  - Overconfidence
  - Confidence assessment
  abstraction_level: Theoretical
  confidence: 0.94
- name: Risk taking
  definition: Engaging in actions with uncertain outcomes that could lead to gains
    or losses, often amplified by overconfidence.
  parent_concepts:
  - Behavioral Economics
  related_concepts:
  - Overconfidence
  - Financial collapse
  abstraction_level: Applied
  confidence: 0.9
- name: Confidence bias
  definition: A systematic error where people assign higher confidence to their answers
    than is warranted by their actual performance.
  parent_concepts:
  - Cognitive Bias
  related_concepts:
  - Overconfidence
  - Calibration
  abstraction_level: Fundamental
  confidence: 0.92
- name: Financial collapse
  definition: A rapid and severe loss of value in financial institutions or markets,
    often triggered by poor risk management and decision errors.
  parent_concepts:
  - Finance
  related_concepts:
  - Overconfidence
  - Risk taking
  abstraction_level: Practical
  confidence: 0.93
relationships:
- source_concept: Overconfidence
  target_concept: Risk taking
  relationship_type: causes
  strength: 0.88
  evidence: The transcript describes Leeson making larger, riskier bets because he
    was convinced he could recover losses.
  reasoning: Overconfidence inflated his belief in success, prompting increasingly
    risky trades.
- source_concept: Overconfidence
  target_concept: Calibration
  relationship_type: contradicts
  strength: 0.85
  evidence: The speaker notes that people who are 91‑100% confident are only correct
    about 51% of the time, indicating poor calibration.
  reasoning: High confidence without corresponding accuracy shows mis‑calibration.
- source_concept: Poor calibration
  target_concept: Financial collapse
  relationship_type: contributes_to
  strength: 0.8
  evidence: Mis‑aligned confidence led Leeson to underestimate losses, eventually
    causing Barings Bank’s collapse.
  reasoning: When confidence does not match reality, decisions can amplify losses,
    leading to systemic failure.
- source_concept: Confidence bias
  target_concept: Overconfidence
  relationship_type: equivalent_to
  strength: 0.92
  evidence: The transcript uses the terms interchangeably when discussing the tendency
    to over‑estimate abilities.
  reasoning: Both refer to the same underlying cognitive distortion.
- source_concept: Calibration
  target_concept: Decision making
  relationship_type: applies_to
  strength: 0.9
  evidence: The speaker defines calibration as matching confidence with actual accuracy,
    a key component of sound decisions.
  reasoning: Accurate calibration improves the quality of decisions.
cross_domain_insights:
- connection_type: structural_analogy|principle_application
  source_domain: Psychology
  source_concept: Overconfidence bias
  target_domain: Engineering
  target_concept: Safety factor (margin of safety)
  insight: Overconfidence leads designers to set safety margins that are too thin,
    just as engineers use safety factors to compensate for uncertainty about loads
    and material properties.
  explanation: Both domains embed a systematic bias that underestimates true risk,
    prompting the need for an explicit buffer (confidence interval vs. safety factor).
    When the buffer is insufficient, catastrophic failure occurs.
  potential_applications:
  - Revising safety‑factor standards for autonomous vehicles
  - Integrating confidence‑bias diagnostics into aerospace certification processes
  confidence: 0.86
  historical_example: The 1986 Challenger disaster, where overconfidence in O‑ring
    performance reduced the safety margin and contributed to the failure.
- connection_type: principle_application|historical_precedent
  source_domain: Psychology
  source_concept: Calibration of confidence
  target_domain: Meteorology
  target_concept: Probability forecast verification (reliability diagrams)
  insight: 'Calibrated confidence in psychology mirrors calibrated probabilistic forecasts
    in weather: the stated confidence should match long‑run frequencies.'
  explanation: Both fields use a feedback loop where predictions are compared to outcomes
    to adjust future confidence levels, improving decision quality.
  potential_applications:
  - Designing AI models that self‑calibrate prediction probabilities
  - Enhancing risk communication in financial advisory services
  confidence: 0.92
  historical_example: NOAA’s 1990s overhaul of forecast verification that introduced
    Brier scores to align predicted rain probabilities with observed frequencies.
- connection_type: structural_analogy|metaphor
  source_domain: Psychology
  source_concept: Risk‑taking behavior
  target_domain: Evolutionary Biology
  target_concept: Bet‑hedging strategies (e.g., seed dormancy)
  insight: Human investors’ propensity to take high‑variance bets under uncertainty
    parallels organisms that diversify reproductive strategies to survive unpredictable
    environments.
  explanation: Both systems allocate limited resources across multiple probabilistic
    outcomes to maximize long‑term payoff, balancing variance against expected return.
  potential_applications:
  - Developing portfolio allocation algorithms that mimic biological bet‑hedging
  - Designing crop‑insurance products based on ecological diversification principles
  confidence: 0.79
  historical_example: The evolution of seed dormancy in desert plants as a response
    to erratic rainfall, studied since the 1970s.
- connection_type: structural_analogy|principle_application
  source_domain: Psychology
  source_concept: Confidence bias driving financial collapse
  target_domain: Power‑grid Engineering
  target_concept: Cascading failures due to underestimated component risk
  insight: Just as overconfident traders ignore systemic risk, grid operators who
    assume high reliability of individual lines can create conditions for a cascade
    when a single failure occurs.
  explanation: Both domains feature interdependent networks where local miscalibration
    amplifies into a system‑wide breakdown, highlighting the need for redundancy and
    real‑time risk monitoring.
  potential_applications:
  - Implementing confidence‑bias audits in financial risk models
  - Adding adaptive redundancy protocols to smart‑grid management
  confidence: 0.84
  historical_example: The 2003 North American blackout, where overconfidence in line
    capacities contributed to a massive cascade.
bridge_concepts:
- concept: Calibration
  appears_in_domains:
  - Psychology
  - Meteorology
  - Machine Learning
  - Medicine (dose‑response)
  role: Aligns subjective probability with empirical frequencies, enabling reliable
    prediction across fields.
  examples:
  - Confidence calibration in decision‑making experiments
  - Weather forecast reliability diagrams
  - Probability calibration of classification models (Platt scaling)
  - Dose‑response curves matching expected therapeutic effect
- concept: Feedback Loop
  appears_in_domains:
  - Psychology
  - Control Engineering
  - Ecology
  - Economics
  role: Provides a mechanism for self‑correction; mis‑calibrated feedback leads to
    drift or collapse.
  examples:
  - Post‑decision confidence updating
  - PID controllers adjusting system output
  - Predator‑prey population dynamics
  - Market price adjustments to supply‑demand imbalances
- concept: Threshold Effect
  appears_in_domains:
  - Psychology
  - Physics (phase transitions)
  - Finance (liquidity crunch)
  - Epidemiology (R0 crossing 1)
  role: Small changes near a critical point produce disproportionate outcomes.
  examples:
  - Confidence crossing a tipping point leading to reckless trading
  - Water freezing at 0°C
  - Asset price collapse when leverage exceeds a limit
  - Epidemic outbreak once reproduction number exceeds 1
mental_models:
- name: Probabilistic Thinking
  description: Evaluating outcomes in terms of likelihoods rather than certainties.
  applied_to:
  - Assessing confidence judgments of participants
  - Estimating risk of market moves
  transferable_to:
  - AI uncertainty quantification
  - Medical diagnosis decision support
  - Strategic planning in business
- name: Systems Thinking
  description: Viewing components as part of an interdependent whole, focusing on
    feedback and emergent behavior.
  applied_to:
  - Understanding how individual overconfidence aggregates into market‑wide bubbles
  transferable_to:
  - Ecological conservation
  - Supply‑chain resilience
  - Cybersecurity risk modeling
- name: First‑Principles Decomposition
  description: Breaking a problem down to its fundamental truths and rebuilding from
    the ground up.
  applied_to:
  - Identifying the root cognitive biases behind risky financial decisions
  transferable_to:
  - Product design innovation
  - Policy formulation for climate mitigation
  - Algorithmic optimization
analogies_used:
- source_domain: Aviation
  source_concept: Instrument landing system (ILS) providing calibrated guidance
  target_domain: Psychology
  target_concept: Calibration of confidence
  mapping:
    Instrument reading: Subjective confidence rating
    Runway alignment: Actual outcome frequency
    Pilot adjustment: Post‑decision confidence update
  pedagogical_value: Helps learners see confidence calibration as a navigational aid
    that must be continuously cross‑checked against reality.
- source_domain: Casino gambling
  source_concept: Betting odds versus house edge
  target_domain: Psychology
  target_concept: Overconfidence bias
  mapping:
    Perceived odds: Self‑assessed probability of success
    House edge: Actual statistical disadvantage
    Winning streak illusion: Illusory superiority
  pedagogical_value: Illustrates how overconfidence inflates perceived odds, leading
    to systematic losses—mirroring traders’ behavior in bull markets.
tags:
  hierarchical:
  - '#Psychology → #CognitiveBias → #Overconfidence'
  - '#Psychology → #DecisionMaking → #Calibration'
  - '#Finance → #FinancialCollapse → #BaringsBank'
  - '#BehavioralEconomics → #RiskTaking'
  topical:
  - '#Overconfidence'
  - '#Calibration'
  - '#RiskTaking'
  - '#FinancialCollapse'
  - '#ConfidenceBias'
  methodological:
  - '#ConfidenceAssessment'
  - '#EmpiricalSurvey'
  people:
  - '#NickLeeson'
  concepts:
  - '#Overconfidence'
  - '#Calibration'
  - '#RiskTaking'
  - '#ConfidenceBias'
  - '#FinancialCollapse'
  temporal:
  - '#1992'
  - '#1993'
summary: ''
key_ideas: []
---
## Key Concepts

**Overconfidence**  
A cognitive bias where individuals overestimate the accuracy of their knowledge, predictions, or abilities.

**Calibration**  
The degree to which a person's confidence judgments correspond to actual probabilities of being correct.

**Risk taking**  
Engaging in actions with uncertain outcomes that could lead to gains or losses, often amplified by overconfidence.

**Confidence bias**  
A systematic error where people assign higher confidence to their answers than is warranted by their actual performance.

**Financial collapse**  
A rapid and severe loss of value in financial institutions or markets, often triggered by poor risk management and decision errors.

## Cross-Domain Connections

**Psychology → Engineering**

*Overconfidence leads designers to set safety margins that are too thin, just as engineers use safety factors to compensate for uncertainty about loads and material properties.*

Both domains embed a systematic bias that underestimates true risk, prompting the need for an explicit buffer (confidence interval vs. safety factor). When the buffer is insufficient, catastrophic failure occurs.

**Psychology → Meteorology**

*Calibrated confidence in psychology mirrors calibrated probabilistic forecasts in weather: the stated confidence should match long‑run frequencies.*

Both fields use a feedback loop where predictions are compared to outcomes to adjust future confidence levels, improving decision quality.

**Psychology → Evolutionary Biology**

*Human investors’ propensity to take high‑variance bets under uncertainty parallels organisms that diversify reproductive strategies to survive unpredictable environments.*

Both systems allocate limited resources across multiple probabilistic outcomes to maximize long‑term payoff, balancing variance against expected return.

## Full Transcription



[ 0m0s777ms - 0m3s567ms ] [ Speaker 1 ] Friday, the 17th of July 1992.
[ 0m3s567ms - 0m6s917ms ] [ Speaker 1 ] Amidst the chaos of the trading floor at Singapore's International Stock Exchange,
[ 0m7s337ms - 0m10s497ms ] [ Speaker 1 ] one of the junior traders makes an expensive mistake.
[ 0m11s657ms - 0m14s367ms ] [ Speaker 1 ] Instead of buying 20 futures contracts for a client,
[ 0m14s367ms - 0m17s887ms ] [ Speaker 1 ] she sold them instead, costing Bering's bank nearly $40,000.
[ 0m18s737ms - 0m20s227ms ] [ Speaker 1 ] To save her job,
[ 0m20s227ms - 0m23s217ms ] [ Speaker 1 ] her boss Nick Leeson, a young trader keen to make his mark,
[ 0m23s217ms - 0m25s297ms ] [ Speaker 1 ] decides to hide the loss.
[ 0m25s857ms - 0m27s677ms ] [ Speaker 1 ] He puts it in an obscure error account.
[ 0m28s197ms - 0m30s307ms ] [ Speaker 1 ] That's account 88888.
[ 0m30s307ms - 0m34s127ms ] [ Speaker 1 ] It's used by banks to solve small discrepancies in trade.
[ 0m34s327ms - 0m38s847ms ] [ Speaker 1 ] It's a dangerous move, and it should have been picked out by the central office immediately,
[ 0m38s847ms - 0m43s467ms ] [ Speaker 1 ] but when nobody from Bering's notices, he gains confidence, convinced he can win back the loss
[ 0m43s467ms - 0m46s297ms ] [ Speaker 1 ] and get the team out of trouble.
[ 0m46s437ms - 0m48s77ms ] [ Speaker 2 ] I'm up right in the belief that I can get it back.
[ 0m49s387ms - 0m50s577ms ] [ Speaker 2 ] You know,
[ 0m50s577ms - 0m52s177ms ] [ Speaker 2 ] maybe it goes back to the confidence thing.
[ 0m52s797ms - 0m53s387ms ] [ Speaker 2 ] I don't know.
[ 0m53s537ms - 0m55s537ms ] [ Speaker 2 ] I mean, I'm confident I can get it back at that stage.
[ 0m55s797ms - 1m1s487ms ] [ Speaker 1 ] But Leeson's staggering overconfidence would create a debt of gargantuan proportions and lead to one of the biggest collapses in banking history.
[ 1m4s477ms - 1m7s87ms ] [ Speaker 3 ] It's easy for me to make the case that overconfidence is the most dangerous of the human biases.
[ 1m7s797ms - 1m9s337ms ] [ Speaker 3 ] Overconfidence
[ 1m10s47ms - 1m12s657ms ] [ Speaker 3 ] gets us into all sorts of trouble.
[ 1m13s507ms - 1m18s47ms ] [ Speaker 3 ] It leads us to take risks, make commitments, enter contests,
[ 1m18s447ms - 1m22s997ms ] [ Speaker 3 ] try things that will ultimately fail, sometimes in costly, embarrassing, and dangerous ways.
[ 1m23s557ms - 1m27s67ms ] [ Speaker 1 ] Overconfidence has been implicated in almost every big disaster,
[ 1m27s67ms - 1m32s307ms ] [ Speaker 1 ] from the sinking of the Titanic to the Chernobyl nuclear disaster, to the loss of the space shuttle Challenger.
[ 1m32s417ms - 1m35s347ms ] [ Speaker 1 ] But overconfidence isn't reserved for just a few reckless individuals.
[ 1m35s347ms - 1m37s87ms ] [ Speaker 1 ] We can all fall victim to it.
[ 1m37s297ms - 1m41s537ms ] [ Speaker 1 ] For example, 93% of us think we are better drivers than the median,
[ 1m41s537ms - 1m43s227ms ] [ Speaker 1 ] which is, of course, impossible.
[ 1m43s467ms - 1m46s7ms ] [ Speaker 1 ] The scale of the problem was identified in some now classic research
[ 1m46s7ms - 1m48s447ms ] [ Speaker 1 ] with a set of simple quiz questions.
[ 1m48s537ms - 1m51s537ms ] [ Speaker 4 ] True or false, Australia is wider than the moon?
[ 1m52s387ms - 1m53s837ms ] [ Speaker 5 ] Oh.
[ 1m54s597ms - 1m56s167ms ] [ Speaker 6 ] I bet they're about the same size.
[ 1m56s347ms - 1m58s307ms ] [ Speaker 7 ] It's just looks small on a map, but it's huge.
[ 1m58s507ms - 2m1s617ms ] [ Speaker 4 ] Are there more or less stars in the Milky Way than trees on Earth?
[ 2m1s677ms - 2m2s827ms ] [ Speaker 8 ] More stars. More stars.
[ 2m3s277ms - 2m7s57ms ] [ Speaker 4 ] One teaspoon of pure olive oil, around 4 and a half grams,
[ 2m7s57ms - 2m12s217ms ] [ Speaker 4 ] contains more chemical potential energy than an equivalent 4 and a half gram amount
[ 2m12s217ms - 2m14s37ms ] [ Speaker 4 ] of TNT.
[ 2m14s167ms - 2m15s277ms ] [ Speaker 9 ] I'm going to say true.
[ 2m15s667ms - 2m16s817ms ] [ Speaker 10 ] Oh, no.
[ 2m17s317ms - 2m18s647ms ] [ Speaker 11 ] This feels kind of like a trick question.
[ 2m19s147ms - 2m24s867ms ] [ Speaker 12 ] The energy density of butter is 10 times that of lithium batteries, right?
[ 2m25s397ms - 2m27s257ms ] [ Speaker 12 ] I mean, lithium batteries are rubbish.
[ 2m27s667ms - 2m28s377ms ] [ Speaker 13 ] Everyone's going on about
[ 2m28s377ms - 2m29s197ms ] [ Speaker 14 ] them.
[ 2m29s577ms - 2m30s337ms ] [ Speaker 12 ] Just run your car on butter,
[ 2m30s337ms - 2m31s387ms ] [ Speaker 12 ] I say.
[ 2m31s477ms - 2m35s367ms ] [ Speaker 4 ] True or false, plants are more efficient than the average solar panel at absorbing the sun's energy.
[ 2m35s627ms - 2m36s97ms ] [ Speaker 15 ] Yeah.
[ 2m36s617ms - 2m37s207ms ] [ Speaker 16 ] They must be.
[ 2m37s267ms - 2m40s587ms ] [ Speaker 1 ] Now, these aren't the exact questions from the original research, more on those later,
[ 2m40s587ms - 2m42s807ms ] [ Speaker 1 ] but the specifics don't really matter.
[ 2m42s807ms - 2m45s387ms ] [ Speaker 1 ] The interesting bit is what they asked next:
[ 2m45s387ms - 2m47s7ms ] [ Speaker 1 ] How confident are you that you were right?
[ 2m47s577ms - 2m48s957ms ] [ Speaker 17 ] 100% confident.
[ 2m48s957ms - 2m50s107ms ] [ Speaker 18 ] 100% confidence.
[ 2m50s107ms - 2m50s577ms ] [ Speaker 19 ] 100.
[ 2m50s577ms - 2m51s347ms ] [ Speaker 19 ] Yes.
[ 2m51s347ms - 2m52s207ms ] [ Speaker 20 ] I think it's true.
[ 2m52s897ms - 2m54s537ms ] [ Speaker 20 ] Um, so I'm also going to go 90%.
[ 2m54s817ms - 2m55s447ms ] [ Speaker 21 ] 100%.
[ 2m55s447ms - 2m55s837ms ] [ Speaker 22 ] 100%.
[ 2m55s907ms - 2m56s187ms ] [ Speaker 21 ] 100%.
[ 2m56s187ms - 2m56s537ms ] [ Speaker 21 ] Yeah.
[ 2m56s987ms - 3m0s517ms ] [ Speaker 23 ] I don't think we actually had any expectations.
[ 3m0s827ms - 3m6s577ms ] [ Speaker 23 ] This was very early on the in in the research on on confidence assessment.
[ 3m6s577ms - 3m8s987ms ] [ Speaker 23 ] We didn't really know what we what we would find.
[ 3m9s177ms - 3m13s217ms ] [ Speaker 1 ] The results revealed a surprising disparity between how accurate someone thinks they are
[ 3m13s217ms - 3m16s387ms ] [ Speaker 1 ] and how accurate they actually are.
[ 3m16s567ms - 3m19s537ms ] [ Speaker 1 ] When people are 90% certain, they are right
[ 3m19s537ms - 3m22s7ms ] [ Speaker 1 ] only 75% of the time.
[ 3m22s227ms - 3m25s397ms ] [ Speaker 1 ] In fact, we ran our own version of this online and found an even more extreme discrepancy.
[ 3m25s607ms - 3m30s307ms ] [ Speaker 1 ] We asked the Vertasium community a bunch of science questions and then asked how confident they were in their answer.
[ 3m30s387ms - 3m35s367ms ] [ Speaker 1 ] Our results showed that those who were the most confident, describing themselves as 91 to 100% sure,
[ 3m35s367ms - 3m38s827ms ] [ Speaker 1 ] were only correct 51% of the time.
[ 3m39s17ms - 3m43s727ms ] [ Speaker 1 ] Since the original research, these results have been replicated again and again in all areas from general knowledge to motor skills.
[ 3m43s867ms - 3m45s897ms ] [ Speaker 1 ] And it affects everyone, even experts.
[ 3m46s177ms - 3m51s987ms ] [ Speaker 3 ] I have a paper where we analyze a survey of professional forecasters, these are chief economists at various corporations
[ 3m52s227ms - 3m55s297ms ] [ Speaker 3 ] and banks, who are invited to forecast
[ 3m55s537ms - 3m57s707ms ] [ Speaker 3 ] the state of the economy on a quarterly basis.
[ 3m58s147ms - 4m2s417ms ] [ Speaker 3 ] We find that they are on average too sure that they know what's going to happen.
[ 4m2s637ms - 4m10s227ms ] [ Speaker 3 ] So they on average say there's something like 53% sure they have correctly predicted what's going to happen to inflation, for instance, and they are right like 23% of the time.
[ 4m10s387ms - 4m13s437ms ] [ Speaker 1 ] How well what you think you know matches with what you actually know
[ 4m13s437ms - 4m14s637ms ] [ Speaker 1 ] is called your calibration.
[ 4m14s867ms - 4m18s657ms ] [ Speaker 1 ] So, if you're perfectly calibrated and say 80% confident, you should be right 80% of the time.
[ 4m18s737ms - 4m20s777ms ] [ Speaker 1 ] But most of us are not well calibrated.
[ 4m21s77ms - 4m21s727ms ] [ Speaker 21 ] 100%.
[ 4m21s727ms - 4m22s77ms ] [ Speaker 22 ] 100%.
[ 4m22s347ms - 4m26s687ms ] [ Speaker 1 ] There are 200 billion stars in the Milky Way, but there are three trillion trees on Earth.
[ 4m26s687ms - 4m28s197ms ] [ Speaker 19 ] Oh,
[ 4m28s197ms - 4m28s887ms ] [ Speaker 24 ] yeah.
[ 4m28s997ms - 4m30s147ms ] [ Speaker 17 ] 100% confident.
[ 4m30s147ms - 4m30s537ms ] [ Speaker 19 ] 100.
[ 4m30s537ms - 4m30s827ms ] [ Speaker 19 ] Yes.
[ 4m30s937ms - 4m31s437ms ] [ Speaker 25 ] False.
[ 4m32s867ms - 4m34s777ms ] [ Speaker 1 ] Most of the time, being overconfident isn't a huge issue.
[ 4m36s207ms - 4m38s77ms ] [ Speaker 1 ] But for Nick Leeson, the stakes soon became very high.
[ 4m38s497ms - 4m43s7ms ] [ Speaker 1 ] Leeson's plan to recover his team's loss was to bet that the Japanese stock market would go up,
[ 4m43s7ms - 4m45s847ms ] [ Speaker 1 ] so he went long on the top 225 companies in Japan,
[ 4m45s847ms - 4m47s487ms ] [ Speaker 1 ] the NIK 225.
[ 4m47s917ms - 4m53s517ms ] [ Speaker 1 ] Ever since the Japanese asset price bubble peaked two years previously, the NIK had been dropping from 38,000 to 16,000.
[ 4m53s947ms - 4m57s7ms ] [ Speaker 1 ] And he was confident the market would soon bottom out and start rising,
[ 4m57s347ms - 4m58s907ms ] [ Speaker 1 ] but it continued to fall.
[ 4m59s677ms - 5m2s827ms ] [ Speaker 1 ] Over the next few weeks, it dropped to a low of 14,000,
[ 5m2s827ms - 5m6s67ms ] [ Speaker 1 ] and the whole time, Nick was betting the wrong way with ever bigger and riskier bets.
[ 5m6s127ms - 5m10s337ms ] [ Speaker 1 ] He would double down, betting double his losses, so the next win would bring him back above water.
[ 5m10s477ms - 5m15s157ms ] [ Speaker 1 ] This strategy should work when the next win comes along, but the market collapse was unrelenting,
[ 5m15s157ms - 5m17s947ms ] [ Speaker 1 ] and his losses ballooned from $40,000 to around $3 million.
[ 5m18s237ms - 5m20s517ms ] [ Speaker 1 ] In spite of this, Leeson remained confident.
[ 5m21s637ms - 5m23s217ms ] [ Speaker 1 ] And eventually his luck turned around.
[ 5m23s217ms - 5m26s167ms ] [ Speaker 1 ] In the spring of 1993, the market rebounded up to 20,000,
[ 5m26s167ms - 5m28s477ms ] [ Speaker 1 ] and by the summer, that account was back in credit.
[ 5m29s157ms - 5m32s637ms ] [ Speaker 1 ] Leeson goes out to celebrate that weekend, drinking and dancing on tables,
[ 5m32s637ms - 5m35s307ms ] [ Speaker 1 ] finally free of the hole he had dug himself into.
[ 5m38s227ms - 5m41s107ms ] [ Speaker 1 ] But on Monday morning, he made another trading error
[ 5m41s107ms - 5m42s687ms ] [ Speaker 1 ] on the futures market.
[ 5m42s687ms - 5m45s387ms ] [ Speaker 1 ] A damaging loss that Leeson didn't want to admit,
[ 5m45s387ms - 5m48s17ms ] [ Speaker 1 ] so he put the loss back into account 88888.
[ 5m48s247ms - 5m51s977ms ] [ Speaker 1 ] Confident that if he'd got out of the previous one, he could do it again.
[ 5m52s387ms - 5m55s217ms ] [ Speaker 1 ] He began making risky trades to try to recover that initial loss,
[ 5m55s217ms - 5m58s397ms ] [ Speaker 1 ] and as the losses mounted in the 58th account, it became harder and harder
[ 5m58s397ms - 6m0s27ms ] [ Speaker 1 ] to make new trades to cover the last loss.
[ 6m0s827ms - 6m3s227ms ] [ Speaker 1 ] By the end of 1993, his losses exceeded $30 million.
[ 6m6s107ms - 6m9s337ms ] [ Speaker 1 ] Leeson is obviously an extreme example, but this tendency to overestimate our abilities
[ 6m9s337ms - 6m11s627ms ] [ Speaker 1 ] is something we all share.
[ 6m11s627ms - 6m13s267ms ] [ Speaker 1 ] So the question is why?
[ 6m13s547ms - 6m17s337ms ] [ Speaker 3 ] The obvious explanation that a lot of people default to, that is,
[ 6m17s977ms - 6m24s847ms ] [ Speaker 3 ] we want to feel good about ourselves and pretend like we're well informed, that we enjoy enormous satisfaction
[ 6m25s7ms - 6m28s207ms ] [ Speaker 3 ] from being able to say, I know, or even better,
[ 6m28s207ms - 6m29s137ms ] [ Speaker 3 ] I told you so.
[ 6m29s467ms - 6m33s447ms ] [ Speaker 3 ] And so, uh, we pretend to ourselves and others that we know when we don't.
[ 6m33s767ms - 6m38s227ms ] [ Speaker 3 ] That is the the motivated egocentric version of an explanation for excessive faith in our own judgment.
[ 6m38s227ms - 6m41s147ms ] [ Speaker 26 ] Reykhelt had faith in the idea, if nothing else.
[ 6m41s417ms - 6m42s967ms ] [ Speaker 1 ] But what if it's something more uncomfortable,
[ 6m42s967ms - 6m44s117ms ] [ Speaker 1 ] stupidity?
[ 6m44s827ms - 6m48s17ms ] [ Speaker 1 ] Franz Reichelt was a tailor with no formal scientific or engineering training,
[ 6m48s17ms - 6m50s677ms ] [ Speaker 1 ] but he was obsessed with solving the problem of aviation safety.
[ 6m51s77ms - 6m55s107ms ] [ Speaker 1 ] He spent months designing a parachute suit, which repeatedly failed during testing.
[ 6m55s837ms - 6m59s337ms ] [ Speaker 1 ] But he became convinced the issue was that he didn't have enough height for it to work.
[ 6m59s577ms - 7m3s247ms ] [ Speaker 1 ] So, in February 1912, he took it to the Eiffel Tower, and rather than using a dummy to test it,
[ 7m3s247ms - 7m5s397ms ] [ Speaker 1 ] he jumped himself.
[ 7m6s577ms - 7m8s27ms ] [ Speaker 1 ] Tragic, but also really dumb.
[ 7m8s517ms - 7m9s917ms ] [ Speaker 1 ] Do you recognize this graph?
[ 7m10s707ms - 7m12s657ms ] [ Speaker 20 ] Uh, the like Dunning-Kruger graph.
[ 7m12s877ms - 7m14s657ms ] [ Speaker 1 ] Are you confident that this is the actual Dunning-Kruger graph?
[ 7m14s937ms - 7m18s67ms ] [ Speaker 27 ] Not at all. I, in fact, I think that this is not the Dunning-Kruger graph.
[ 7m18s67ms - 7m20s357ms ] [ Speaker 27 ] I think that this is a bit of a communication trick.
[ 7m20s467ms - 7m24s847ms ] [ Speaker 1 ] This is what people call the Mount Stupid curve, which will pop up if you search for the Dunning-Kruger effect into Google images.
[ 7m25s77ms - 7m30s677ms ] [ Speaker 28 ] As far as I understand it, um, it's a, it's an effect that says that when you know very little about it, your confidence is high,
[ 7m30s917ms - 7m33s877ms ] [ Speaker 28 ] and as you know more about it, your confidence sinks until you become a master at it.
[ 7m34s147ms - 7m37s207ms ] [ Speaker 20 ] But I think that the actual result was like a little bit more fuzzy than this.
[ 7m37s777ms - 7m44s377ms ] [ Speaker 1 ] It was. This graph doesn't actually show the Dunning-Kruger effect, it's just a meme that resonates with a lot of people and it became conflated with the effect.
[ 7m44s377ms - 7m48s777ms ] [ Speaker 1 ] In their original research, Dunning and Kruger tested people on tasks like grammar, logic, and humor,
[ 7m48s777ms - 7m50s697ms ] [ Speaker 1 ] and then they asked participants to estimate how well they performed.
[ 7m51s37ms - 7m52s247ms ] [ Speaker 1 ] That produced this curve.
[ 7m52s897ms - 7m56s657ms ] [ Speaker 1 ] You can see that those who performed worse had the largest mismatch between their confidence and performance.
[ 7m56s657ms - 7m58s437ms ] [ Speaker 1 ] They were the most overconfident.
[ 7m58s757ms - 8m0s887ms ] [ Speaker 1 ] Those who performed the best were actually slightly underconfident.
[ 8m1s247ms - 8m3s637ms ] [ Speaker 1 ] This suggests that overconfidence may be linked to how much we know.
[ 8m3s637ms - 8m5s877ms ] [ Speaker 1 ] Those who know less think that they know more than they do.
[ 8m6s147ms - 8m7s957ms ] [ Speaker 1 ] But to me, this effect looks a little like a statistical artifact,
[ 8m7s957ms - 8m13s397ms ] [ Speaker 1 ] because while I was doing my PhD, I asked students some physics questions, and I also asked for their confidence in their answers.
[ 8m13s397ms - 8m16s337ms ] [ Speaker 1 ] And when I looked at the results, accuracy spanned the full range
[ 8m16s337ms - 8m19s117ms ] [ Speaker 1 ] from nearly 0% to 100%.
[ 8m19s117ms - 8m22s777ms ] [ Speaker 1 ] But confidence varied over a much narrower range. All the scores were roughly in the middle.
[ 8m23s147ms - 8m27s37ms ] [ Speaker 1 ] This meant that poor performers were the most overconfident, and the highest performers were actually slightly underconfident.
[ 8m27s287ms - 8m28s817ms ] [ Speaker 1 ] This is exactly what Dunning and Kruger found.
[ 8m28s817ms - 8m33s57ms ] [ Speaker 1 ] So, maybe overconfidence isn't entirely due to how much we know, but also because most of us express at least kind of middle-of-the-road confidence.
[ 8m33s397ms - 8m36s577ms ] [ Speaker 1 ] But there is another factor at play here, which is how much information our brains are capable of processing.
[ 8m39s207ms - 8m43s227ms ] [ Speaker 1 ] Monday, the 27th of January 1986. It's 5:45 p.m. at the Kennedy Space Center in Cape Canaveral,
[ 8m43s227ms - 8m47s587ms ] [ Speaker 1 ] and the engineers from Morton Theocol, who made the Challenger Space Shuttle's rocket boosters, make an emergency conference call.
[ 8m47s807ms - 8m51s917ms ] [ Speaker 1 ] They've just seen the weather forecast, predicting temperatures overnight will plummet to 25 degrees Fahrenheit,
[ 8m51s917ms - 8m53s867ms ] [ Speaker 1 ] far colder than any previous shuttle launch.
[ 8m54s177ms - 9m0s287ms ] [ Speaker 1 ] They know the rubber O-rings that seal joints in the boosters become less flexible in the cold, but have just a few hours to gather data, create charts and present their case.
[ 9m0s697ms - 9m5s317ms ] [ Speaker 1 ] Over the next six hours, the engineers present 13 charts with data on O-ring temperature, hot gas erosion, joint rotation, and more.
[ 9m5s917ms - 9m10s387ms ] [ Speaker 1 ] But the data is scattered, incomplete, and not synthesized into a clear narrative.
[ 9m10s687ms - 9m18s67ms ] [ Speaker 1 ] They'd never tested below 53 degrees Fahrenheit, so NASA managers were trying simultaneously to track historical O-ring data, erosion patterns, joint dynamics, seal resiliency, pressure differentials, and more.
[ 9m18s317ms - 9m21s967ms ] [ Speaker 1 ] No single chart told the whole story, so overwhelmed by seemingly contradictory data
[ 9m21s967ms - 9m25s347ms ] [ Speaker 1 ] and confident that their rocket boosters were safe, Theocol management overruled their own engineers
[ 9m25s347ms - 9m27s107ms ] [ Speaker 1 ] and approved the launch.
[ 9m27s667ms - 9m31s227ms ] [ Speaker 1 ] At 11:38 the next morning, 73 seconds after launch,
[ 9m33s17ms - 9m34s87ms ] [ Speaker 1 ] all seven crew members were killed.
[ 9m36s397ms - 9m42s97ms ] [ Speaker 3 ] Calibrating your certainty requires thinking of all the ways that you could be wrong, and that's hard for finite fallible agents like us,
[ 9m42s97ms - 9m45s347ms ] [ Speaker 3 ] if it means considering everything that we don't know.
[ 9m45s527ms - 9m49s537ms ] [ Speaker 1 ] How many chunks of novel information you can hold in your head at one time is your short-term memory capacity.
[ 9m49s867ms - 9m53s537ms ] [ Speaker 1 ] In 2008, Hansen, Juslin, and Windman investigated how short-term memory capacity was linked to accuracy and overconfidence.
[ 9m53s537ms - 9m57s397ms ] [ Speaker 1 ] Participants were asked to give ranges for factual questions, like the length of a river or the population of a city.
[ 9m57s517ms - 10m1s167ms ] [ Speaker 1 ] People's ranges were consistently too narrow, which effectively meant they were being overconfident.
[ 10m1s167ms - 10m3s917ms ] [ Speaker 1 ] And those who had worse short-term memory were more often wrong and more likely to be overconfident.
[ 10m4s7ms - 10m9s57ms ] [ Speaker 1 ] Another study conducted by Conti in 2023 asked participants to keep sequences of letters in their mind while they judged their own performance.
[ 10m9s57ms - 10m13s87ms ] [ Speaker 1 ] As the memory load increased, confidence estimates became less accurate, even for participants with higher working memory capacities.
[ 10m13s327ms - 10m17s37ms ] [ Speaker 1 ] Together, these studies suggest that assessing your accuracy is a mentally taxing task.
[ 10m17s377ms - 10m21s87ms ] [ Speaker 1 ] So, overconfidence isn't necessarily about arrogance, it's your brain working at the limits of what it can track and hold.
[ 10m21s277ms - 10m23s807ms ] [ Speaker 1 ] And because of this, your brain can start using shortcuts.
[ 10m24s287ms - 10m27s747ms ] [ Speaker 1 ] Psychologist Daniel Kahneman describes these mental shortcuts as heuristics
[ 10m27s747ms - 10m29s627ms ] [ Speaker 1 ] that together create systematic errors called cognitive biases.
[ 10m29s967ms - 10m32s807ms ] [ Speaker 1 ] One shortcut we use a lot is substituting hard questions with easier related ones.
[ 10m32s957ms - 10m36s977ms ] [ Speaker 1 ] Researchers have tested this by asking students how happy they were in their life and how many dates they'd had in the last month.
[ 10m37s77ms - 10m39s887ms ] [ Speaker 1 ] Unsurprisingly, these two questions did not correlate.
[ 10m40s77ms - 10m43s567ms ] [ Speaker 1 ] There's a lot more to happiness than matches on Tinder, at least for most people.
[ 10m43s867ms - 10m47s87ms ] [ Speaker 1 ] However, if you switch it around and ask about their dates first,
[ 10m47s87ms - 10m49s387ms ] [ Speaker 1 ] suddenly the correlation jumps to 0.66.
[ 10m49s637ms - 10m51s707ms ] [ Speaker 1 ] Working out how happy you are in your life is a difficult question.
[ 10m51s707ms - 10m55s397ms ] [ Speaker 1 ] You have to consider many things and balance them all out.
[ 10m55s397ms - 10m58s97ms ] [ Speaker 1 ] So, when you're primed with the information about your dating life,
[ 10m58s97ms - 11m1s497ms ] [ Speaker 1 ] you're very likely to substitute that hard question, like, how happy am I in my life,
[ 11m1s497ms - 11m3s237ms ] [ Speaker 1 ] with how many dates have I recently had?
[ 11m3s567ms - 11m6s407ms ] [ Speaker 1 ] Overconfidence from misprocessing information like this can be disastrous.
[ 11m7s577ms - 11m9s347ms ] [ Speaker 1 ] So, why are our brains wired this way?
[ 11m9s347ms - 11m12s227ms ] [ Speaker 1 ] I mean, you might expect natural selection to have wiped out the confidently incorrect.
[ 11m12s657ms - 11m15s677ms ] [ Speaker 1 ] But there is evidence that overconfidence can actually be advantageous.
[ 11m17s177ms - 11m18s677ms ] [ Speaker 1 ] Overconfidence can massively improve your status.
[ 11m18s967ms - 11m23s867ms ] [ Speaker 1 ] In a scientific version of The Apprentice, scientists in 2012 compared participants' own assessments of their skill with objective measures.
[ 11m24s117ms - 11m30s37ms ] [ Speaker 1 ] They placed them in group tasks to see who is chosen as a leader and whose ideas influence the group, tracking status over multiple sessions and assessing whether the desire for status led participants to exaggerate their abilities.
[ 11m30s297ms - 11m34s537ms ] [ Speaker 1 ] The results were clear. Overconfident individuals were more likely to lead, assert themselves, and maintain influence,
[ 11m34s837ms - 11m37s207ms ] [ Speaker 1 ] even when their actual abilities were mid.
[ 11m37s207ms - 11m38s957ms ] [ Speaker 1 ] And the evidence certainly shows people react better to confident individuals.
[ 11m38s957ms - 11m44s197ms ] [ Speaker 1 ] Using an FMRI, researchers at the University of Sussex measured brain activity of people after hearing unconfident versus confident advice.
[ 11m44s367ms - 11m48s97ms ] [ Speaker 1 ] And those who listened to the confident advice had increased activity in the ventromedial prefrontal cortex.
[ 11m48s97ms - 11m51s777ms ] [ Speaker 1 ] That's a brain region associated with processing rewards and expected satisfaction.
[ 11m51s977ms - 11m55s797ms ] [ Speaker 1 ] This means that human brains are biologically tuned to be influenced by confident individuals.
[ 11m55s797ms - 11m57s717ms ] [ Speaker 1 ] We literally feel better when we hear confident people.
[ 11m57s897ms - 12m5s337ms ] [ Speaker 3 ] But recognizing that dynamic highlights a potentially problematic incentive for anyone who's contending for positions that they want.
[ 12m5s707ms - 12m10s527ms ] [ Speaker 3 ] People who express more confidence in employment interviews or political campaigns,
[ 12m10s527ms - 12m12s227ms ] [ Speaker 3 ] for instance, do
[ 12m12s227ms - 12m19s997ms ] [ Speaker 3 ] earn the confidence of interviewers and potential voters, even if they are being overconfident, they can't actually deliver, they don't actually know the answer, but they can talk a good line to impress others, even if they can't ultimately deliver on those grand assertions.
[ 12m20s227ms - 12m26s167ms ] [ Speaker 3 ] They know the audience will place more faith in them if they express confidence. Well, they should express maximal confidence.
[ 12m27s377ms - 12m29s157ms ] [ Speaker 1 ] Leeson knew this and he took advantage of it.
[ 12m29s157ms - 12m32s637ms ] [ Speaker 1 ] While he was secretly racking up huge losses in the infamous 58s account,
[ 12m32s637ms - 12m34s407ms ] [ Speaker 1 ] he was publicly posting huge profits
[ 12m34s407ms - 12m35s367ms ] [ Speaker 1 ] and everyone believed the illusion.
[ 12m35s447ms - 12m37s187ms ] [ Speaker 2 ] They come in and they don't test any records.
[ 12m38s77ms - 12m39s207ms ] [ Speaker 2 ] So I can't be happier.
[ 12m39s607ms - 12m40s727ms ] [ Speaker 2 ] They didn't test one record.
[ 12m41s137ms - 12m45s37ms ] [ Speaker 1 ] As Leeson's hidden losses mounted, he requested huge sums from head office to keep doubling down,
[ 12m45s37ms - 12m47s47ms ] [ Speaker 1 ] up to $5 million at a time.
[ 12m47s267ms - 12m51s237ms ] [ Speaker 1 ] Bering's management, barely understanding futures and believing in their star trader, they granted his requests
[ 12m51s237ms - 12m52s847ms ] [ Speaker 1 ] and continued to grant future requests.
[ 12m53s57ms - 12m56s657ms ] [ Speaker 2 ] Every day that I make one of these requests for additional money, I never expect it to come.
[ 12m56s657ms - 12m59s367ms ] [ Speaker 2 ] I expect somebody to say that, what the hell's going on?
[ 13m0s257ms - 13m2s937ms ] [ Speaker 1 ] By autumn 1994, the account was nearly $260 million in the red.
[ 13m3s417ms - 13m6s57ms ] [ Speaker 1 ] To mask this, Leeson began buying futures from himself,
[ 13m6s57ms - 13m8s127ms ] [ Speaker 1 ] inflating his perceived profits further.
[ 13m8s127ms - 13m11s407ms ] [ Speaker 1 ] At CIMEX's 10th anniversary in September, Bering's received two awards, largely credited to Leeson.
[ 13m11s757ms - 13m15s47ms ] [ Speaker 1 ] In December, he was flown to New York, seemingly responsible for $44 million in Bering's turnover that year.
[ 13m15s557ms - 13m21s307ms ] [ Speaker 1 ] Some traders raised doubts that these kinds of profits could be made from the low-risk trading he was supposed to be doing, but management's faith in Leeson's talent was unshakable, and they dismissed these concerns.
[ 13m21s877ms - 13m24s817ms ] [ Speaker 1 ] Bering's overconfidence in Leeson and Leeson's overconfidence in himself
[ 13m24s817ms - 13m26s647ms ] [ Speaker 1 ] would be the bank's downfall.
[ 13m26s937ms - 13m32s37ms ] [ Speaker 1 ] The figures are so big, it seems like the ultimate confidence trick, but there's a partial explanation for the delusion on both sides.
[ 13m32s37ms - 13m38s167ms ] [ Speaker 1 ] Leeson's and Bering's overconfidence was amplified by the complexity and unpredictability of the market and the trades he was making.
[ 13m38s167ms - 13m39s677ms ] [ Speaker 1 ] It's sort of an issue of feedback.
[ 13m42s597ms - 13m46s827ms ] [ Speaker 1 ] In a controlled environment where there are clear rules and guaranteed outcomes, like in a chess match,
[ 13m46s827ms - 13m50s57ms ] [ Speaker 1 ] there is clear feedback on whether decisions are good or bad.
[ 13m50s57ms - 13m54s67ms ] [ Speaker 1 ] With reliable feedback, professional chess players are able to learn to make better decisions with more accurate confidence.
[ 13m54s257ms - 13m59s37ms ] [ Speaker 1 ] But in a noisy environment where there is rarely consistent or timely consequences for predictions, this feedback is unreliable.
[ 13m59s327ms - 14m3s87ms ] [ Speaker 1 ] Whether our confidence is accurate or misplaced is increasingly hard to judge, even amongst experts.
[ 14m3s157ms - 14m5s137ms ] [ Speaker 1 ] It's especially problematic for political pundits.
[ 14m5s247ms - 14m7s327ms ] [ Speaker 29 ] This is going to be a landslide.
[ 14m7s327ms - 14m8s887ms ] [ Speaker 29 ] I think Romney's going to win by quite a bit.
[ 14m8s977ms - 14m11s67ms ] [ Speaker 30 ] So right now, we have Hillary's about a 75 or an 80% favor.
[ 14m11s217ms - 14m17s497ms ] [ Speaker 1 ] For example, prior to 2024, political analyst Alan Lichtman had accurately predicted the winner of nine of the 10 previous US presidential elections, using his 13 keys to the White House method.
[ 14m17s747ms - 14m22s767ms ] [ Speaker 1 ] Using the same strategy in 2024, he predicted that will be a president breaking
[ 14m22s767ms - 14m25s787ms ] [ Speaker 1 ] president.
[ 14m25s787ms - 14m26s707ms ] [ Speaker 31 ] Oh my god!
[ 14m27s37ms - 14m27s667ms ] [ Speaker 32 ] This is crazy.
[ 14m28s17ms - 14m31s7ms ] [ Speaker 1 ] He attributed his miscalculation to the spread of disinformation that misled the electorate.
[ 14m31s277ms - 14m34s837ms ] [ Speaker 1 ] This noisy environment made it difficult to discern key issues like the actual state of the economy.
[ 14m35s7ms - 14m39s277ms ] [ Speaker 1 ] Similarly, the feedback Leeson had received was inconsistent.
[ 14m39s277ms - 14m41s7ms ] [ Speaker 1 ] He was making some bad trades, but he had also won it all back before,
[ 14m41s217ms - 14m44s37ms ] [ Speaker 1 ] and this significantly clouded his judgment, amplifying his overconfidence.
[ 14m44s377ms - 14m47s737ms ] [ Speaker 1 ] By 1995, Leeson's losses were in the hundreds of millions,
[ 14m47s737ms - 14m50s677ms ] [ Speaker 1 ] and Bering's had unwittingly sent him $1 billion.
[ 14m50s997ms - 14m54s817ms ] [ Speaker 1 ] For a bank with around $700 million in capital base, they were legally only allowed to lend around a quarter of that,
[ 14m54s817ms - 14m56s657ms ] [ Speaker 1 ] but no one questioned it.
[ 14m56s657ms - 14m58s737ms ] [ Speaker 1 ] They were all blinded by his apparent success.
[ 14m58s937ms - 15m1s847ms ] [ Speaker 1 ] At this point, his positions were so big, he estimates that he was probably half of the entire NIK futures market.
[ 15m1s847ms - 15m4s97ms ] [ Speaker 1 ] So all he could do was buy himself some time and hope that the market went his way.
[ 15m4s417ms - 15m7s27ms ] [ Speaker 1 ] And for a while, it worked.
[ 15m7s27ms - 15m9s347ms ] [ Speaker 1 ] The economy was stable, and he couldn't see anything on the horizon that would change this.
[ 15m9s347ms - 15m10s527ms ] [ Speaker 1 ] But then disaster struck.
[ 15m11s297ms - 15m14s327ms ] [ Speaker 33 ] Japan is tonight in a state of mourning and of shock.
[ 15m15s567ms - 15m18s27ms ] [ Speaker 1 ] On the 17th of January 1995, the Great Hanshin earthquake struck Japan,
[ 15m18s27ms - 15m19s827ms ] [ Speaker 1 ] 20 kilometers from the city of Kobe.
[ 15m20s227ms - 15m22s117ms ] [ Speaker 1 ] With a magnitude of 6.9, it devastated the city,
[ 15m22s117ms - 15m23s867ms ] [ Speaker 1 ] which was one of Japan's key ports.
[ 15m24s27ms - 15m25s867ms ] [ Speaker 1 ] This devastation spread to the stock market.
[ 15m25s867ms - 15m27s927ms ] [ Speaker 1 ] The NIK index plunged 1,055 points.
[ 15m27s927ms - 15m30s337ms ] [ Speaker 1 ] Leeson, attempting to double down again, risked even more money.
[ 15m30s337ms - 15m32s877ms ] [ Speaker 1 ] He bet heavily that the NIK would make a rapid recovery,
[ 15m33s187ms - 15m34s147ms ] [ Speaker 1 ] but it didn't.
[ 15m34s147ms - 15m37s157ms ] [ Speaker 1 ] And in the end, in today's money, Leeson had lost $2.8 billion.
[ 15m37s237ms - 15m38s937ms ] [ Speaker 1 ] On the 23rd of February, Leeson went on the run.
[ 15m39s277ms - 15m42s67ms ] [ Speaker 1 ] Three days later, Bering's, one of the oldest and most trusted banks in the world,
[ 15m42s67ms - 15m43s867ms ] [ Speaker 1 ] collapsed.
[ 15m43s997ms - 15m46s227ms ] [ Speaker 1 ] Overconfidence was at least partially to blame
[ 15m46s227ms - 15m47s117ms ] [ Speaker 1 ] for its downfall.
[ 15m47s477ms - 15m51s537ms ] [ Speaker 1 ] Realizing the walls were closing in, Leeson fled to Malaysia, and then Thailand,
[ 15m51s537ms - 15m53s517ms ] [ Speaker 1 ] but his escape was short-lived.
[ 15m53s517ms - 15m56s67ms ] [ Speaker 1 ] He was eventually arrested in Germany and extradited to face justice,
[ 15m56s67ms - 15m58s397ms ] [ Speaker 1 ] marking the end of a spectacularly destructive gamble.
[ 15m58s557ms - 16m0s247ms ] [ Speaker 1 ] He was just 28 years old.
[ 16m2s577ms - 16m6s147ms ] [ Speaker 1 ] Now, we don't all bring down banks, but we are all vulnerable to overconfidence.
[ 16m6s327ms - 16m12s247ms ] [ Speaker 1 ] In a complex world with unclear, noisy feedback where our brains are overwhelmed, a set of simplistic biases can take over.
[ 16m12s657ms - 16m14s767ms ] [ Speaker 1 ] And we all too often end up thinking we know more than we do.
[ 16m15s77ms - 16m17s377ms ] [ Speaker 1 ] So, what can we actually do about this?
[ 16m17s547ms - 16m21s387ms ] [ Speaker 3 ] I try to get better at calibrating my confidence judgments
[ 16m21s387ms - 16m23s617ms ] [ Speaker 3 ] by keeping track and keeping score.
[ 16m24s287ms - 16m28s487ms ] [ Speaker 3 ] So, uh, when a colleague asks me, how long is it going to take you to get me comments on this paper draft we're working on,
[ 16m28s817ms - 16m30s317ms ] [ Speaker 3 ] I don't promise
[ 16m30s317ms - 16m31s257ms ] [ Speaker 3 ] I'll do it by Friday.
[ 16m31s497ms - 16m36s547ms ] [ Speaker 3 ] I'm much more likely to say something like, I think there's a 60% chance I can get you comments by Friday.
[ 16m36s967ms - 16m41s517ms ] [ Speaker 3 ] They'll often uh react with a quizzical look or a an a laugh.
[ 16m41s737ms - 16m45s397ms ] [ Speaker 1 ] Well, practicing and being aware of our calibration is the obvious way to improve, but so is being intellectually humble.
[ 16m45s687ms - 16m49s317ms ] [ Speaker 34 ] I think that uh, the best medicine for
[ 16m49s317ms - 16m52s227ms ] [ Speaker 34 ] overconfidence is not so much information as feedback.
[ 16m52s227ms - 16m54s87ms ] [ Speaker 34 ] Um, and I get plenty of that.
[ 16m54s747ms - 16m57s447ms ] [ Speaker 34 ] Though I also, I think people are right that sometimes I do have a little bit of overconfidence.
[ 16m57s617ms - 17m1s717ms ] [ Speaker 3 ] If we want to become more accurate, we should capitalize on the wisdom of the crowd by listening more to others.
[ 17m2s147ms - 17m6s917ms ] [ Speaker 3 ] In particular, we should listen to people who disagree with us.
[ 17m7s167ms - 17m12s247ms ] [ Speaker 3 ] Understanding the best arguments of your critics, understanding what information those who disagree with you have that you lack,
[ 17m12s247ms - 17m13s547ms ] [ Speaker 3 ] is very helpful for making better decisions.
[ 17m13s647ms - 17m16s137ms ] [ Speaker 1 ] The best calibrated people aren't those who know the most,
[ 17m16s137ms - 17m18s157ms ] [ Speaker 1 ] it's those who know what they don't know.
[ 17m18s317ms - 17m21s117ms ] [ Speaker 1 ] So, true wisdom lies not in being certain,
[ 17m21s117ms - 17m23s217ms ] [ Speaker 1 ] but in knowing the limits of your own certainty.
[ 17m23s437ms - 17m25s607ms ] [ Speaker 1 ] And that's an idea that's inspired our latest project.
[ 17m25s787ms - 17m26s647ms ] [ Speaker 35 ] Very good questions.
[ 17m26s647ms - 17m27s687ms ] [ Speaker 36 ] All those questions I asked,
[ 17m27s687ms - 17m28s317ms ] [ Speaker 37 ] Oh!
[ 17m29s137ms - 17m30s337ms ] [ Speaker 1 ] Well, they come from a new board game that we've made.
[ 17m30s337ms - 17m31s527ms ] [ Speaker 1 ] It's called Elements of Truth.
[ 17m32s167ms - 17m35s667ms ] [ Speaker 1 ] The game contains over 800 fascinating science trivia questions with a twist.
[ 17m35s667ms - 17m39s267ms ] [ Speaker 1 ] The number of points you win on each question depends on how confident you are.
[ 17m39s887ms - 17m41s137ms ] [ Speaker 1 ] You can bid any number
[ 17m41s137ms - 17m42s67ms ] [ Speaker 1 ] from one to 10.
[ 17m42s67ms - 17m46s317ms ] [ Speaker 1 ] If you're not sure, you can play a low number, or you can try to follow the lead of someone else who you think should know the answer.
[ 17m46s937ms - 17m53s517ms ] [ Speaker 1 ] We've tested this game with scientists, teachers, and students, and what we've found is that it regularly leads to discussions that go way beyond the initial questions.
[ 17m54s177ms - 17m58s907ms ] [ Speaker 1 ] The core game comes with 200 questions that cover all aspects of science, and there are five additional packs on specific topics
[ 17m58s907ms - 18m2s417ms ] [ Speaker 1 ] like physics, technology, engineering, and astronomy, plus there's a Vertasium pack on concepts covered in many of our most popular videos.
[ 18m3s247ms - 18m6s447ms ] [ Speaker 1 ] We're launching the game through Kickstarter to give you the opportunity to shape it with us.
[ 18m6s947ms - 18m10s907ms ] [ Speaker 1 ] Over the next month, you'll be able to submit questions for a special community pack.
[ 18m11s297ms - 18m15s47ms ] [ Speaker 1 ] This is your chance to etch your name into Vertasium history with a credited question in the game.
[ 18m16s387ms - 18m20s577ms ] [ Speaker 1 ] To reserve your copy and get involved, use this QR code or the link in the description to head over to Kickstarter.
[ 18m21s427ms - 18m24s647ms ] [ Speaker 1 ] It is only because of you that I've been able to make this channel and this game,
[ 18m24s877ms - 18m28s197ms ] [ Speaker 1 ] so as always, I want to thank you for your support and thank you for watching.