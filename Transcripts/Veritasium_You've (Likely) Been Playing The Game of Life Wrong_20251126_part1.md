---
title: Veritasium_You've (Likely) Been Playing The Game of Life Wrong_20251126_part1
audio_file: Veritasium_You've (Likely) Been Playing The Game of Life Wrong_20251126_part1.mp3
note_id: 4df6a5e9-98c0-4aeb-91a0-b8e665721a6d
date_processed: '2026-01-06'
classification:
  primary_domain: Physics
  sub_domains:
  - Statistical Mechanics
  - Probability Theory
  - Economics
  - Game Theory
  difficulty_level: Intermediate
  content_type: Explainer
entities:
  people:
  - name: Speaker 1
    role: Narrator/Host
    contribution: Explains normal distribution, power laws, Pareto income data, and
      three gambling games.
  - name: Speaker 2
    role: Commentator/Guest
    contribution: Provides examples of power laws, discusses log‑normal distributions
      and multiplicative random effects.
  - name: Vilfredo Pareto
    role: Economist
    contribution: Discovered the Pareto (power‑law) distribution of income.
  - name: Abraham de Moivre
    role: Mathematician
    contribution: Early work on the normal distribution (bell curve).
  works_cited:
  - title: Income tax records analysis (England, Italy, France, Prussia)
    author: Vilfredo Pareto
    year: 1890
  - title: De Moivre's Theorem on the normal distribution
    author: Abraham de Moivre
    year: 1733
  concepts_mentioned:
  - Normal distribution
  - Power law
  - Log‑normal distribution
  - Pareto distribution
  - Expected value
  - Median
  - Criticality
  laws_theories_cited:
  - Pareto principle (80/20 rule)
  - Central Limit Theorem (implied)
  - Law of Large Numbers (implied)
concepts:
- name: Normal distribution
  definition: A symmetric probability distribution characterized by a bell‑shaped
    curve where most observations cluster around a mean.
  parent_concepts:
  - Probability distribution
  related_concepts:
  - Central Limit Theorem
  - Expected value
  abstraction_level: Fundamental
  confidence: 1.0
- name: Power law
  definition: A relationship where the frequency of an event scales as a constant
    exponent of the size of the event (P(x) ∝ x^‑α).
  parent_concepts:
  - Probability distribution
  related_concepts:
  - Pareto distribution
  - Criticality
  - Scale invariance
  abstraction_level: Theoretical
  confidence: 1.0
- name: Log‑normal distribution
  definition: A distribution of a variable whose logarithm is normally distributed,
    often arising from multiplicative random processes.
  parent_concepts:
  - Probability distribution
  related_concepts:
  - Normal distribution
  - Multiplicative processes
  abstraction_level: Theoretical
  confidence: 1.0
- name: Pareto distribution
  definition: A specific power‑law distribution describing how a small number of items
    account for a large proportion of a quantity, often used for income or wealth.
  parent_concepts:
  - Power law
  related_concepts:
  - Pareto principle
  - Income inequality
  abstraction_level: Applied
  confidence: 1.0
- name: Expected value
  definition: The long‑run average payoff of a random variable, calculated as the
    sum of each outcome weighted by its probability.
  parent_concepts:
  - Probability theory
  related_concepts:
  - Median
  - Risk assessment
  abstraction_level: Fundamental
  confidence: 1.0
relationships:
- source_concept: Power law
  target_concept: Normal distribution
  relationship_type: contradicts
  strength: 0.95
  evidence: Speaker 2 notes power laws have far heavier tails than a normal distribution.
  reasoning: The two distributions predict very different frequencies of extreme events.
- source_concept: Log‑normal distribution
  target_concept: Normal distribution
  relationship_type: derives_from
  strength: 0.9
  evidence: Speaker 1 explains that taking logs of multiplicative random effects yields
    a normal distribution.
  reasoning: A log‑normal arises when the logarithm of the variable follows a normal
    distribution.
- source_concept: Pareto distribution
  target_concept: Power law
  relationship_type: equivalent_to
  strength: 0.98
  evidence: Speaker 1 describes Pareto's income data as following a power‑law with
    exponent ~1.5.
  reasoning: Pareto distribution is a specific instance of a power‑law distribution.
- source_concept: Expected value
  target_concept: Median
  relationship_type: contrasts
  strength: 0.85
  evidence: Speaker 1 notes that for the multiplicative game the expected value is
    $1 while the median payout is about $0.61.
  reasoning: Expected value and median can differ dramatically for skewed distributions.
- source_concept: Multiplicative random effects
  target_concept: Log‑normal distribution
  relationship_type: causes
  strength: 0.95
  evidence: Speaker 2 explains that multiplying random percentages each year leads
    to a log‑normal distribution.
  reasoning: Product of random variables becomes additive in log space, yielding a
    normal distribution of logs.
cross_domain_insights:
- connection_type: structural_analogy|principle_application
  source_domain: Physics
  source_concept: Normal distribution (Gaussian errors)
  target_domain: Finance
  target_concept: Log‑returns of asset prices approximated as Gaussian
  insight: Both contexts assume many independent small perturbations add up to a bell‑shaped
    distribution.
  explanation: In measurement physics, random errors from many sources converge to
    a Gaussian by the Central Limit Theorem; similarly, daily price changes are modeled
    as the sum of many tiny trades and news items, leading to a Gaussian approximation
    for log‑returns.
  potential_applications:
  - Risk‑adjusted portfolio optimization using variance as a proxy for uncertainty
  - Design of robust sensor networks by borrowing financial VaR techniques
  confidence: 0.88
  historical_example: Bachelier's 1900 thesis applied Brownian motion (Gaussian increments)
    to stock prices, directly importing the physics concept of random walks.
- connection_type: structural_analogy|historical_precedent
  source_domain: Physics
  source_concept: Power law scaling in avalanche size distributions
  target_domain: Urban studies
  target_concept: Zipf's law for city population sizes
  insight: Both phenomena exhibit scale‑invariant behavior where the probability of
    an event scales as a power of its size.
  explanation: In self‑organized criticality, the frequency of avalanches follows
    P(s)∝s^‑α; city sizes follow P(N)∝N^‑β with β≈1, reflecting the same lack of characteristic
    scale and the same mathematical form.
  potential_applications:
  - Predictive models for infrastructure demand using renormalization‑group ideas
  - Design of resilient supply chains that anticipate heavy‑tailed demand spikes
  confidence: 0.81
  historical_example: Mandelbrot (1960s) noted the similarity between earthquake magnitudes
    (Gutenberg‑Richter law) and city size distributions, prompting cross‑disciplinary
    scaling studies.
- connection_type: metaphor|principle_application
  source_domain: Physics
  source_concept: Log‑normal distribution of particle sizes in aerosols
  target_domain: Biology
  target_concept: Distribution of organism body masses across species
  insight: Multiplicative growth processes produce log‑normal outcomes in both particle
    agglomeration and biological evolution.
  explanation: When a quantity grows by random proportional factors (e.g., coagulation
    of droplets or incremental metabolic gains), the logarithm of the size becomes
    normally distributed, yielding a log‑normal distribution of the original size.
  potential_applications:
  - Ecological niche modeling using log‑normal priors
  - Improved aerosol health risk assessments by borrowing ecological size‑distribution
    methods
  confidence: 0.84
  historical_example: Gibrat's law (1931) on firm size, originally an economic observation,
    was later linked to log‑normal distributions in physics of fragmentation.
- connection_type: structural_analogy|principle_application
  source_domain: Physics
  source_concept: Pareto distribution of extreme events (e.g., high‑energy cosmic
    rays)
  target_domain: Insurance
  target_concept: Heavy‑tailed loss distributions for catastrophic claims
  insight: Both domains model the tail risk with a Pareto law, emphasizing that rare,
    high‑impact events dominate expectations.
  explanation: The probability of an event exceeding size x decays as x^‑α; in cosmic
    ray flux and insurance losses, α<2 leads to infinite variance, forcing reliance
    on expected value truncation or tail‑risk measures.
  potential_applications:
  - Adapting astrophysical tail‑risk mitigation (e.g., shielding strategies) to reinsurance
    pricing
  - Using extreme‑value theory from particle physics to improve catastrophe bond structuring
  confidence: 0.79
  historical_example: Vilfredo Pareto's 1896 income study inspired the 1930s development
    of actuarial models for large claim sizes, later formalized in physics as the
    Lévy‑stable distribution.
- connection_type: principle_application|historical_precedent
  source_domain: Physics
  source_concept: Expected value as ensemble average in statistical mechanics
  target_domain: Artificial intelligence (reinforcement learning)
  target_concept: Expected return (value function) for policy evaluation
  insight: Both treat the expected value as the long‑run average over many realizations,
    guiding optimal decision making.
  explanation: In thermodynamics, macroscopic observables are ensemble averages; in
    RL, the value of a state/action is the expected sum of future rewards, mathematically
    identical to a weighted average over stochastic trajectories.
  potential_applications:
  - Designing energy‑aware RL agents by mapping thermodynamic free energy to reward
    shaping
  - Applying fluctuation‑dissipation relations to quantify exploration‑exploitation
    trade‑offs
  confidence: 0.86
  historical_example: John von Neumann's 1947 work on game theory borrowed the concept
    of expected utility from statistical physics, later forming the basis of modern
    RL.
bridge_concepts:
- concept: Heavy‑tailed distribution
  appears_in_domains:
  - Physics
  - Economics
  - Ecology
  - Network Science
  role: Provides a common mathematical language for describing rare, high‑impact events
    across systems.
  examples:
  - Power‑law energy release in earthquakes (Physics)
  - Pareto wealth distribution (Economics)
  - Species abundance curves in ecosystems (Ecology)
  - Degree distribution in scale‑free networks (Network Science)
- concept: Central Limit Theorem (CLT)
  appears_in_domains:
  - Physics
  - Finance
  - Psychometrics
  - Computer Science
  role: Explains why sums of independent random variables converge to a normal distribution,
    underpinning error analysis and risk modeling.
  examples:
  - Measurement error aggregation in experiments (Physics)
  - Daily stock return aggregation (Finance)
  - Test score aggregation in standardized testing (Psychometrics)
  - Noise reduction in Monte‑Carlo simulations (Computer Science)
- concept: Expected value
  appears_in_domains:
  - Physics
  - Economics
  - Decision Theory
  - Artificial Intelligence
  role: Serves as the fundamental criterion for optimality when outcomes are stochastic.
  examples:
  - Average kinetic energy of particles (Physics)
  - Expected profit of an investment (Economics)
  - Utility maximization under uncertainty (Decision Theory)
  - Value function in reinforcement learning (AI)
mental_models:
- name: Scale invariance
  description: A system exhibits the same statistical form regardless of the observation
    scale.
  applied_to:
  - Understanding power‑law size distributions of physical events
  - Modeling city‑size hierarchies
  transferable_to:
  - Analyzing fractal patterns in biology
  - Designing algorithms for self‑similar data structures in computer science
- name: First‑principles decomposition
  description: Break a complex phenomenon into fundamental, well‑understood building
    blocks before re‑assembling.
  applied_to:
  - Deriving the normal distribution from independent error sources
  - Constructing log‑normal models from multiplicative growth steps
  transferable_to:
  - Engineering system reliability analysis
  - Policy design in economics by isolating micro‑behaviors
- name: Risk‑tail focus
  description: Prioritize analysis of the distribution tail where rare, extreme outcomes
    dominate expectations.
  applied_to:
  - Pareto modeling of high‑energy particle flux
  - Insurance loss modeling
  transferable_to:
  - Cybersecurity threat modeling
  - Climate‑change impact assessment
analogies_used:
- source_domain: Everyday life
  source_concept: Throwing darts at a dartboard
  target_domain: Physics
  target_concept: Normal distribution of measurement errors
  mapping:
    dartboard center: true value
    scatter of darts: observed measurements
    distance from center: error magnitude
  pedagogical_value: Visualizes how many small, independent deviations produce a bell‑shaped
    cluster around the true value, making abstract statistics concrete.
- source_domain: Wealth inequality
  source_concept: Few people own most of the wealth
  target_domain: Physics
  target_concept: Pareto distribution of extreme events
  mapping:
    richest individuals: largest energy bursts
    wealth share: event probability
    distribution tail: high‑impact regime
  pedagogical_value: Leverages familiar socioeconomic patterns to illustrate why heavy‑tailed
    physics phenomena dominate averages despite being rare.
tags:
  hierarchical:
  - '#Science → #Statistics → #ProbabilityDistributions → #NormalDistribution'
  - '#Science → #Statistics → #ProbabilityDistributions → #PowerLaw'
  - '#Science → #Statistics → #ProbabilityDistributions → #LogNormalDistribution'
  - '#Economics → #IncomeDistribution → #ParetoDistribution'
  topical:
  - '#PowerLaw'
  - '#LogNormal'
  - '#Pareto'
  - '#ExpectedValue'
  - '#Median'
  - '#Criticality'
  methodological:
  - '#ThoughtExperiment'
  - '#Derivation'
  - '#Simulation'
  people:
  - '#Speaker1'
  - '#Speaker2'
  - '#VilfredoPareto'
  - '#AbrahamDeMoivre'
  concepts:
  - '#NormalDistribution'
  - '#PowerLaw'
  - '#LogNormalDistribution'
  - '#ParetoDistribution'
  - '#ExpectedValue'
  temporal:
  - '#1800s'
  - '#1700s'
summary: ''
key_ideas: []
---
## Key Concepts

**Normal distribution**  
A symmetric probability distribution characterized by a bell‑shaped curve where most observations cluster around a mean.

**Power law**  
A relationship where the frequency of an event scales as a constant exponent of the size of the event (P(x) ∝ x^‑α).

**Log‑normal distribution**  
A distribution of a variable whose logarithm is normally distributed, often arising from multiplicative random processes.

**Pareto distribution**  
A specific power‑law distribution describing how a small number of items account for a large proportion of a quantity, often used for income or wealth.

**Expected value**  
The long‑run average payoff of a random variable, calculated as the sum of each outcome weighted by its probability.

## Cross-Domain Connections

**Physics → Finance**

*Both contexts assume many independent small perturbations add up to a bell‑shaped distribution.*

In measurement physics, random errors from many sources converge to a Gaussian by the Central Limit Theorem; similarly, daily price changes are modeled as the sum of many tiny trades and news items, leading to a Gaussian approximation for log‑returns.

**Physics → Urban studies**

*Both phenomena exhibit scale‑invariant behavior where the probability of an event scales as a power of its size.*

In self‑organized criticality, the frequency of avalanches follows P(s)∝s^‑α; city sizes follow P(N)∝N^‑β with β≈1, reflecting the same lack of characteristic scale and the same mathematical form.

**Physics → Biology**

*Multiplicative growth processes produce log‑normal outcomes in both particle agglomeration and biological evolution.*

When a quantity grows by random proportional factors (e.g., coagulation of droplets or incremental metabolic gains), the logarithm of the size becomes normally distributed, yielding a log‑normal distribution of the original size.

## Full Transcription



[ 0m0s110ms ] Speaker 1: Some things are not normal.
[ 0m3s240ms ] Speaker 1: By that, I mean if you go out in the world and start measuring things like human height, IQ, or the size of apples on a tree, you will find that for each of these things, most of the data clusters around some average value.
[ 0m19s120ms ] Speaker 1: This is so common that we call it the normal distribution, but some things in life are not like this.
[ 0m28s196ms ] Speaker 2: Nature shows power laws all over the place.
[ 0m30s306ms ] Speaker 2: That seems weird.
[ 0m30s936ms ] Speaker 2: Like is nature tuning itself to criticality.
[ 0m34s146ms ] Speaker 2: If you make a crude measure of how big is a world war by how many people it kills, you find that it follows a power law.
[ 0m40s706ms ] Speaker 2: The outcome will vary in size over 10 million, 100 million.
[ 0m45s366ms ] Speaker 2: It's much more likely hood of really big events than you would expect from a normal distribution, and they will totally skew the average.
[ 0m54s566ms ] Speaker 2: The system you're looking at doesn't have any inherent physical scale.
[ 0m59s66ms ] Speaker 1: It's really hard to know what's going to happen next.
[ 1m0s16ms ] Speaker 2: The more you measure, the bigger the average is, which is really weird, it sounds impossible.
[ 1m5s706ms ] Speaker 1: It's, it's very important you try to understand, you know, which game you're playing and what are the payoffs going to be in the in the long run.
[ 1m14s310ms ] Speaker 1: In the late 1800s, Italian engineer Vilfredo Pareto stumbled upon something no one had seen before.
[ 1m20s70ms ] Speaker 1: See, he suspected there might be a hidden pattern in how much money people make.
[ 1m24s20ms ] Speaker 1: So, he gathered income tax records from Italy, England, France, and other European countries, and for each country, he plotted the distribution of income.
[ 1m34s80ms ] Speaker 1: Each country he looked at, he saw the same pattern, a pattern which still holds in most countries to this day.
[ 1m43s50ms ] Speaker 1: And it's not a normal distribution.
[ 1m46s700ms ] Speaker 1: If you think about a normal distribution like height, there's a clearly defined average, and extreme outliers basically never happen.
[ 1m56s160ms ] Speaker 1: I mean, you're never going to find someone who is say five times the average height.
[ 2m0s10ms ] Speaker 1: That would be physically impossible.
[ 2m240ms ] Speaker 1: But Pareto's income distributions were different.
[ 2m4s830ms ] Speaker 1: Take this curve for England.
[ 2m6s150ms ] Speaker 1: It shows the number of people who earn more than a certain income.
[ 2m9s170ms ] Speaker 1: The curve starts off declining steeply.
[ 2m11s60ms ] Speaker 1: Most people earn relatively little, but then it falls away gradually, much more slowly than a normal distribution would, and it spans several orders of magnitude.
[ 2m22s950ms ] Speaker 1: There were people who earned five times, 10 times, even 100 times more than others.
[ 2m29s130ms ] Speaker 1: That kind of spread just wouldn't happen if income were normally distributed.
[ 2m34s140ms ] Speaker 1: Now, to shrink this huge spread of data, Pareto calculated the logarithms of all the values and plotted those instead.
[ 2m42s30ms ] Speaker 1: In other words, he used a log log plot.
[ 2m44s300ms ] Speaker 1: And when he did that, the broad curve transformed into a straight line.
[ 2m48s80ms ] Speaker 1: The gradient was around -1.5.
[ 2m52s100ms ] Speaker 1: That means each time you double the income, say from 200 lb to 400 lb, the number of people earning at least that amount drops off by a factor of 2 to the power of 1.5, which is around 2.8.
[ 3m4s10ms ] Speaker 1: And this pattern holds for every doubling of income.
[ 3m7s70ms ] Speaker 1: So Pareto could describe the distribution of incomes with one simple equation.
[ 3m11s750ms ] Speaker 1: The number of people who earn an income greater than or equal to X is proportional to 1 over X to the power of 1.5.
[ 3m21s380ms ] Speaker 1: Now, that's what Pareto saw for England, but he performed the same analysis on data from Italy, France, Prussia, and a bunch of other countries, and he saw the same thing again and again.
[ 3m33s80ms ] Speaker 1: Each time the data transformed into a straight line, and the gradients were remarkably similar.
[ 3m38s940ms ] Speaker 1: That meant Pareto could describe the income distribution in each country with the same equation, 1 over the income to some power, where that power is just the absolute gradient of the logarithmic graph.
[ 3m51s330ms ] Speaker 1: This type of relationship is called a power law.
[ 3m56s140ms ] Speaker 1: When you move from the world of normal distributions to the world of power laws, things change dramatically.
[ 4m2s50ms ] Speaker 1: So, to illustrate this, let's take a trip to the casino to play three different games.
[ 4m8s30ms ] Speaker 1: At table number one, you get 100 tosses of a coin.
[ 4m13s540ms ] Speaker 1: Each time you flip and it lands on heads, you win $1.
[ 4m17s590ms ] Speaker 1: So, the question is, how much would you be prepared to pay to play this game?
[ 4m22s70ms ] Speaker 1: Well, we need to work out how much you'd expect to win in this game and then pay less than that expected value.
[ 4m26s680ms ] Speaker 1: So, the probability of throwing a head is one half.
[ 4m30s30ms ] Speaker 1: Multiply that by $1 and multiply that by 100 tosses, that gives you an expected payout of $50.
[ 4m37s80ms ] Speaker 1: So, you should be willing to pay anything less than $50 to play this game.
[ 4m41s90ms ] Speaker 1: Sure, you might not win every time, but if you play the game hundreds of times, the small variations either side of the average will cancel out and you can expect to turn a profit.
[ 4m50s670ms ] Speaker 1: One of the first people to study this kind of problem was Abraham de Moivre in the early 1700s.
[ 4m57s70ms ] Speaker 1: He showed that if you plot the probability of each outcome, you get a bell-shaped curve, which was later coined the normal distribution.
[ 5m6s66ms ] Speaker 2: Normal distributions, the traditional explanation is that when there are a lot of effects that are random that are adding up, that's when you expect normals.
[ 5m18s6ms ] Speaker 2: So like, how tall I am depends on a lot of random things about my nutrition, about my parents' genetics, all kinds of things.
[ 5m27s66ms ] Speaker 2: But, but if they if these random effects are additive, that is what tends to lead to normals.
[ 5m37s380ms ] Speaker 1: At table number two, there's a slightly different game.
[ 5m40s70ms ] Speaker 1: You still get 100 tosses of the coin, but this time, instead of potentially winning a dollar on each flip, your winnings are multiplied by some factor.
[ 5m50s180ms ] Speaker 1: So, you start out with $1, and then every time you toss a head, you multiply your winnings by 1.1.
[ 5m57s740ms ] Speaker 1: If, instead, the coin lands on tails, you multiply your winnings by 0.9.
[ 6m2s10ms ] Speaker 1: And after 100 tosses, you take home the total, that is the dollar you started with times the string of 1.1s and 0.9s.
[ 6m9s80ms ] Speaker 1: So, how much should you pay to play this game?
[ 6m12s680ms ] Speaker 1: Well, on each flip, your payout can either grow or shrink.
[ 6m18s240ms ] Speaker 1: And each is equally likely each time you toss the coin.
[ 6m22s70ms ] Speaker 1: So, the expected factor each turn is just 1.1 + 0.9 / 2, which is one.
[ 6m30s440ms ] Speaker 1: So, if you started out with $1, then your expected payout is just $1.
[ 6m37s30ms ] Speaker 1: That means you should be willing to pay anything less than a dollar to play this game, right?
[ 6m42s60ms ] Speaker 1: Well, if you look at the distribution of payouts, you can see that you could win big.
[ 6m47s480ms ] Speaker 1: If you tossed 100 heads, you'd win 1.1 to the power of 100.
[ 6m51s300ms ] Speaker 1: That's almost $14,000.
[ 6m54s60ms ] Speaker 1: Although the chance of that happening is around 1 in 10 to the power of 30.
[ 6m58s400ms ] Speaker 1: You'd be more likely to win the lottery three times in a row.
[ 7m1s210ms ] Speaker 1: On the other hand, the median payout is around 61 cents.
[ 7m5s80ms ] Speaker 1: So, if you're only playing the game one time and you want even odds of turning a profit, well then you should pay less than 61 cents.
[ 7m14s170ms ] Speaker 1: Though, either way, if you played the game hundreds of times, your payout would average out to $1.
[ 7m20s500ms ] Speaker 1: Now, watch what happens if we switch the X-axis from a linear scale to a logarithmic scale.
[ 7m25s600ms ] Speaker 1: Well then, you see the curve transforms into a normal distribution.
[ 7m29s130ms ] Speaker 1: That's why this type of distribution is called a log normal distribution.
[ 7m33s270ms ] Speaker 2: When random effects multiply, if I have a certain wealth and then my wealth goes up by a certain percentage next year because of my investments, and then the year after that it it changes by another random factor.
[ 7m50s670ms ] Speaker 2: As opposed to adding, I'm multiplying year after year.
[ 7m53s860ms ] Speaker 2: If you have a big product of random numbers, when you take the log of a product, that's the sum of the logs.
[ 8m1s6ms ] Speaker 2: So, if so what was a product of random numbers then gets translated into sums of logs of random numbers.
[ 8m9s36ms ] Speaker 2: And that's what leads to the so-called log normal distribution.
[ 8m13s946ms ] Speaker 2: And log normal distributions produce big inequalities.
[ 8m20s56ms ] Speaker 2: You don't just see a mean, you see a mean with a big long tail.
[ 8m24s236ms ] Speaker 2: It's much more likely hood of really big events, in this case, tremendous wealth being obtained than you would expect from a normal distribution.
[ 8m35s540ms ] Speaker 1: The reason this curve is so asymmetric is because the downside is capped at zero.
[ 8m40s270ms ] Speaker 1: So, at most you could lose $1.
[ 8m43s300ms ] Speaker 1: But the upside can keep growing up to nearly $14,000.
[ 8m50s450ms ] Speaker 1: Now, let's go on to table three.
[ 8m52s380ms ] Speaker 1: Again, you'll be tossing a coin.
[ 8m54s530ms ] Speaker 1: But this time, you start out with a dollar and the payout doubles each time you toss the coin.
[ 9m0s960ms ] Speaker 1: And you keep tossing until you get a heads.
[ 9m4s540ms ] Speaker 1: Then the game ends.
[ 9m6s170ms ] Speaker 1: So, if you get heads on your first toss, you get $2.
[ 9m10s40ms ] Speaker 1: If you get a tails first and then hit a heads on your second toss, you get $4.
[ 9m14s350ms ] Speaker 1: If you flipped two tails and then a head, on your third toss, you'd get $8, and so on.
[ 9m21s30ms ] Speaker 1: If it took you to the nth toss to get a heads, you would get 2 to the N.
[ 9m27s300ms ] Speaker 1: So, how much should you pay to play this game?
[ 9m30s640ms ] Speaker 1: Well, as in our previous example, we need to work out the expected value.
[ 9m34s140ms ] Speaker 1: So, suppose you throw a head on your first try.
[ 9m37s150ms ] Speaker 1: The payout is $2 and the probability of that outcome is a half.
[ 9m41s510ms ] Speaker 1: So, the expected value of that toss is a dollar.
[ 9m45s10ms ] Speaker 1: If it takes you two tosses to get a heads, then the payout is $4, and the probability of that happening is 1/4.
[ 9m52s80ms ] Speaker 1: So, again, the expected value is $1.
[ 9m54s810ms ] Speaker 1: We also need to add in the chance that you flip heads on your third try.
[ 9m58s20ms ] Speaker 1: In that case, the payout is $8 and the probability of that happening is 1/8.
[ 10m2s410ms ] Speaker 1: So, again, the expected value is $1.
[ 10m5s60ms ] Speaker 1: And we have to keep repeating this calculation over all possible outcomes.
[ 10m10s400ms ] Speaker 1: We have to keep adding $1 for each of the different options for flipping the coin, say 10 times until it lands on heads or 100 times before you get heads.
[ 10m17s920ms ] Speaker 1: I know it's extremely unlikely, but the payout is so huge that the expected value of that outcome is still a dollar.
[ 10m26s160ms ] Speaker 1: So, it still increases the expected value of the whole game.
[ 10m30s20ms ] Speaker 1: This is known as the Saint Petersburg paradox.
[ 10m34s20ms ] Speaker 1: If you look at the distribution of payouts, you can see it's uncapped.
[ 10m38s130ms ] Speaker 1: It spans across all orders of magnitude.
[ 10m40s750ms ] Speaker 1: You could get a payout of $1,000, $100,000 or even a million dollars or more.
[ 10m46s70ms ] Speaker 1: And while a million dollar payout is unlikely, it's not that unlikely, it's around one in a million.
[ 10m55s10ms ] Speaker 1: Now, if you transform both axes to a log scale, you see a straight line with a gradient of -1.
[ 11m4s30ms ] Speaker 1: The payout of the Saint Petersburg paradox follows a power law.
[ 11m8s70ms ] Speaker 1: The specific power law in this case is that the probability of a payout X is equal to X to the power of -1, or 1/X.
[ 11m19s180ms ] Speaker 1: In the previous games, when you have a normal distribution, or even a log normal distribution, you can measure the width of that distribution, its standard deviation.
[ 11m28s100ms ] Speaker 1: And in a normal distribution, 95% of the data fall within two standard deviations from the mean.
[ 11m34s80ms ] Speaker 1: But with a power law, like in the St. Petersburg paradox, there is no measurable width.
[ 11m39s870ms ] Speaker 1: The standard deviation is infinite.
[ 11m43s750ms ] Speaker 1: This makes power laws a fundamentally different beast with some very weird properties.
[ 11m48s967ms ] Speaker 2: Imagine you take a bunch of random samples and then average them, and then take more random samples and average them, you'll find that the average keeps going up.
[ 12m1s67ms ] Speaker 2: It doesn't converge.
[ 12m217ms ] Speaker 2: The more you measure, the bigger the average is, which is really weird, it sounds impossible, but it's because it has such a heavy tail, meaning the probability of really whopping big events is so significant that if you keep measuring, occasionally you're going to measure one of those extreme outliers, and they will totally skew the average.
[ 12m25s867ms ] Speaker 2: It's sort of like saying, you know, if you're standing in a room with Bill Gates or Elon Musk, the average wealth in that room, you know, is going to be 100 billion dollars or something because the average is dominated by one outlier.
[ 12m44s110ms ] Speaker 1: And that same idea, one outlier can dominate the average, shows up online, too.
[ 12m49s310ms ] Speaker 1: A handful of companies, servers, and data centers hold the personal information of millions of people.
[ 12m55s40ms ] Speaker 1: So, when one of them gets hacked, it can have ripple effects across the whole network.
[ 13m0s90ms ] Speaker 1: We've had scammers get a hold of email addresses and phone numbers of writers on our team, and then send them messages pretending to be me.
[ 13m10s40ms ] Speaker 1: That is where today's sponsor Nord VPN comes in.
[ 13m13s80ms ] Speaker 1: Nord VPN encrypts your internet traffic so your personal data stays private even when the wider system isn't.
[ 13m20s70ms ] Speaker 1: It protects you from hackers, trackers, and malware with threat protection, even when you're not connected to a VPN.
[ 13m27s250ms ] Speaker 1: Within just 15 minutes of registering a new email, we saw that five leaks had already been detected.
[ 13m34s60ms ] Speaker 1: Nord VPN lets you browse securely from anywhere in the world by routing your connection through encrypted servers in over 60 countries.
[ 13m42s80ms ] Speaker 1: You can try it completely risk-free with a 30-day money-back guarantee.
[ 13m46s930ms ] Speaker 1: Just scan this QR code or go to nordvpn.com/veritasium to get a huge discount on a two-year plan plus four extra months free.
[ 13m57s240ms ] Speaker 1: That's nordvpn.com/veritasium for a huge discount.
[ 13m59s960ms ] Speaker 1: I'll put the link down in the description.
[ 14m2s50ms ] Speaker 1: I'd like to thank Nord VPN for sponsoring this video.
[ 14m5s130ms ] Speaker 1: And now back to power laws.
[ 14m8s300ms ] Speaker 1: So, why do you get a power law from the simple St. Petersburg setup?
[ 14m13s300ms ] Speaker 1: If you look at the payout X, you can see it grows exponentially with each toss of the coin.
[ 14m20s40ms ] Speaker 1: X equals 2 to the N.
[ 14m21s340ms ] Speaker 1: But if you look at the probability of tossing the coin that many times to get a heads, you can see that this probability shrinks exponentially.
[ 14m29s870ms ] Speaker 1: So, the probability of flipping a coin n times is a half to the power of n.
[ 14m35s300ms ] Speaker 1: But we're not really interested in the number of tosses, we're interested in the payout.
[ 14m39s200ms ] Speaker 1: Now, we know that X equals 2 to the N, so instead of writing 2 to the N in our probability equation, we can just write X.
[ 14m47s40ms ] Speaker 1: So, we end up with this, the probability of a payout of X dollars is equal to 1 over X, or in other words, X to the power of -1.
[ 14m57s560ms ] Speaker 2: You put them together, the exponentials conspire to make a power law.
[ 15m3s150ms ] Speaker 2: And that's a very common thing in nature, that a lot of times when we see power laws, there are two underlying exponentials that are dancing together to make a power law.
[ 15m14s300ms ] Speaker 1: One example of this is earthquakes.
[ 15m16s960ms ] Speaker 1: If you look at data on earthquakes, you find that small earthquakes are very common, but earthquakes of increasing magnitude become exponentially rarer.
[ 15m29s200ms ] Speaker 1: But the destruction that earthquakes cause is not proportional to their magnitude, it's proportional to the energy they release.
[ 15m36s140ms ] Speaker 1: And as earthquakes grow in magnitude, that energy grows exponentially.
[ 15m41s130ms ] Speaker 2: So there's this exponential decay in frequency of earthquakes of a given magnitude, and an exponential increase in the amount of energy released by earthquakes of a certain magnitude.
[ 15m55s530ms ] Speaker 2: So when you combine those two exponentials to eliminate the magnitude, what you find is a power law.
[ 16m2s50ms ] Speaker 1: But power laws also reveal something deeper about the underlying structure of a system.
[ 16m7s60ms ] Speaker 1: To see this in action, let's go back to the third coin game and the St. Petersburg paradox.
[ 16m13s60ms ] Speaker 1: Now, you can draw all the different outcomes as a tree diagram, where the length of each branch is equal to its probability.
[ 16m20s370ms ] Speaker 1: So, starting with a single line of length one, and then a half for the first two branches, a quarter for the next four, and so on.
[ 16m29s60ms ] Speaker 1: Now, when you zoom in, you keep seeing the same structure repeating at smaller and smaller scales.
[ 16m34s80ms ] Speaker 1: It's self-similar, like a fractal.
[ 16m36s880ms ] Speaker 1: And that's no coincidence.
[ 16m38s360ms ] Speaker 1: We see the same fractal-like pattern in the veins on a leaf, river networks, the blood vessels in our lungs, even lightning.
[ 16m47s210ms ] Speaker 1: And in all of these cases, we can describe the pattern with a power law.
[ 16m52s80ms ] Speaker 1: Power laws and fractals are intrinsically linked.
[ 16m55s450ms ] Speaker 1: That's because power laws reveal something fundamental about a system's structure.
[ 17m1s70ms ] Speaker 1: So, I've got a magnet and I've got a screw.
[ 17m3s230ms ] Speaker 1: And you'll notice if I bring them close together, then the screw gets attracted to the magnet, and that's because there's a lot of iron in it, which is ferro magnetic.
[ 17m10s330ms ] Speaker 1: But watch what happens if I start heating this up.
[ 17m15s80ms ] Speaker 1: You see that?
[ 17m15s930ms ] Speaker 1: Ah, there it went.
[ 17m16s880ms ] Speaker 1: There it went.
[ 17m18s240ms ] Speaker 1: You see, you heat it up and suddenly it becomes non-magnetic.
[ 17m21s900ms ] Speaker 1: To find out what happened, let's zoom in on this magnet.
[ 17m25s20ms ] Speaker 1: Inside a magnet, each atom has its own magnetic moment, which means you can think of it like its own little magnet or compass.
[ 17m32s100ms ] Speaker 1: If one atom's moment points up, its neighbors tend to point that way, too, since this lowers the system's overall potential energy.
[ 17m38s130ms ] Speaker 1: Therefore, at low temperatures, you get large regions called domains where all the moments align.
[ 17m45s300ms ] Speaker 1: And when many of these domains also align, their individual magnetic fields reinforce to create an overall field around the magnet.
[ 17m53s50ms ] Speaker 1: But if you heat up the magnet, each atom starts vibrating vigorously.
[ 17m57s70ms ] Speaker 1: The moments flip up and down, and so the alignment can break down.
[ 18m2s20ms ] Speaker 1: And when all the moments cancel out, then there's no longer a net magnetic field.
[ 18m7s490ms ] Speaker 1: Now, if you have the right equipment, you can balance any magnetic material right on that transition point, right between magnetic and non-magnetic.
[ 18m16s80ms ] Speaker 1: This is called the critical point, and it occurs at a specific temperature called the Curie temperature.
[ 18m23s220ms ] Speaker 1: I asked Casper and the team to build a simulation to show what's going on inside the magnet at this critical point.
[ 18m32s330ms ] Speaker 3: Each pixel represents the magnetic moment of an individual atom.
[ 18m36s270ms ] Speaker 3: Let's say red is up and blue is down.
[ 18m39s260ms ] Speaker 3: Now, when the temperature is low, we get these big domains where the magnetic moments are all aligned, and you get an overall magnetic field.
[ 18m47s480ms ] Speaker 3: But if we really crank up the temperature, then all of these moments start flipping up and down, and so they cancel out, and the magnet loses its magnetism.
[ 18m55s650ms ] Speaker 3: So, that's exactly what happened in our demo.
[ 18m59s50ms ] Speaker 1: But if we tune the temperature just right, right to that Curie temperature, then the pattern becomes way more interesting.
[ 19m9s90ms ] Speaker 4: That looks like a map.
[ 19m11s60ms ] Speaker 3: Like a map?
[ 19m11s660ms ] Speaker 4: Yeah, it almost looks like the Mediterranean or something.
[ 19m15s560ms ] Speaker 4: It's almost stable, like atoms that are pointing one way tend to point that way for a while, but there is clearly fluctuations as well, so domains are constantly coming and going.
[ 19m36s970ms ] Speaker 4: It's both got some elements of stability and some persistence over time, some features which are consistent, but it's also not locked in place, right?
[ 19m49s300ms ] Speaker 4: Because you notice changes over time.
[ 19m52s150ms ] Speaker 1: If you zoom in, you find that the same kinds of patterns repeat at all scales.
[ 19m56s100ms ] Speaker 1: You've got domains of tens of atoms, hundreds, thousands, even millions.
[ 20m1s160ms ] Speaker 1: There's just no inherent scale to the system, that is, it's scale-free.
[ 20m5s70ms ] Speaker 1: It's just like a fractal.
[ 20m6s440ms ] Speaker 1: And if you plot the size distribution of the domains, you get a power law.
[ 20m15s20ms ] Speaker 2: The underlying geometry suddenly shows a fractal character that it doesn't have on either side of the phase transition.
[ 20m21s340ms ] Speaker 2: Right at the phase transition, you get fractal behavior, and that pops out as a power law.
[ 20m26s680ms ] Speaker 1: In fact, whenever you find a power law, that indicates you're dealing with a system that has no intrinsic scale.
[ 20m33s230ms ] Speaker 1: And that is a signature of a system in a critical state, which turns out has huge consequences.
[ 20m41s530ms ] Speaker 1: See, normally in a magnet, below the Curie temperature, each atom can influence only its neighbors.
[ 20m47s810ms ] Speaker 1: If one atom's magnetic moment flips up, then that means that its neighbors are slightly more likely to point up too.
[ 20m53s560ms ] Speaker 1: But that influence is local.
[ 20m55s120ms ] Speaker 1: It dies out just a few atoms away.
[ 20m57s440ms ] Speaker 1: But as the magnet approaches its critical temperature, those local influences start to chain together.
[ 21m3s70ms ] Speaker 1: One spin nudges its neighbor, and that neighbor nudges the next, and so on, like a rumor spreading through a crowd.
[ 21m10s390ms ] Speaker 1: And the result is that the effective range of influence keeps expanding.
[ 21m15s10ms ] Speaker 1: And right at the critical point, it becomes effectively infinite.
[ 21m19s180ms ] Speaker 1: A flip on one side can cascade throughout the entire material.
[ 21m25s70ms ] Speaker 1: So, you get these small causes, just a single flip, to reverberate throughout the entire system.
[ 21m32s370ms ] Speaker 2: And it gets right into that that point where the system is maximally unstable, anything can happen.
[ 21m41s320ms ] Speaker 2: It's also maximally interesting in a way.
[ 21m43s560ms ] Speaker 2: It's, it means the system is most unpredictable, most uncertain.
[ 21m50s40ms ] Speaker 1: It's really hard to know what's going to happen next.
[ 21m51s230ms ] Speaker 2: And that seems to be a natural procedure that happens in in many different systems in the world.
[ 21m57s440ms ] Speaker 1: One such system is forest fires.
[ 22m3s350ms ] Speaker 1: In June 1988, a lightning strike started a small fire near Yellowstone National Park.
[ 22m10s300ms ] Speaker 1: This was nothing out of the ordinary.
[ 22m12s20ms ] Speaker 1: Each year Yellowstone experiences thousands of lightning strikes.
[ 22m16s130ms ] Speaker 1: Most don't cause fires, and those that do tend to burn a few trees, maybe even a few acres before they fizzle out.
[ 22m23s80ms ] Speaker 1: Three quarters of fires burn less than a quarter of an acre.
[ 22m27s920ms ] Speaker 1: The largest fire in the park's recent history occurred in 1931.
[ 22m33s80ms ] Speaker 1: That burned through 18,000 acres, an area slightly larger than Manhattan.
[ 22m39s200ms ] Speaker 1: But the 1988 fire was different.
[ 22m42s50ms ] Speaker 1: That initial spark spread, slowly at first, covering several thousand acres, then, over the next couple of months, it merged with other small fires to create an enormous complex of megafires that blazed across 1.4 million acres of land.
[ 22m58s990ms ] Speaker 1: That's around the size of the entire state of Delaware.
[ 23m2s60ms ] Speaker 1: That's 70 times bigger than the previous record, and 50 times the area of all the fires over the previous 15 years combined.
[ 23m11s490ms ] Speaker 1: So, what was so special about the 1988 fire?
[ 23m14s600ms ] Speaker 1: Well, to find out, we made a forest fire simulator.
[ 23m19s130ms ] Speaker 3: We've got a grid of squares, and on each square, either a tree could be there, it could grow, or it could not be there.
[ 23m29s130ms ] Speaker 3: There's going to be some probability for lightning strikes, so, you know, the higher the probability, the more fires we're going to have.
[ 23m37s20ms ] Speaker 3: We can run this.
[ 23m39s760ms ] Speaker 4: So trees are growing.
[ 23m41s540ms ] Speaker 4: Trees are growing.
[ 23m43s460ms ] Speaker 4: Forest is filling in.
[ 23m47s50ms ] Speaker 4: Nice.
[ 23m47s260ms ] Speaker 4: Getting pretty dense.
[ 23m49s310ms ] Speaker 4: What do you expect is going to happen?
[ 23m50s990ms ] Speaker 4: I expect to see some fires, probably, you know, now that, oh, that was good.
[ 24m4s330ms ] Speaker 4: That was a good little fire.
[ 24m5s240ms ] Speaker 4: Whoa.
[ 24m9s130ms ] Speaker 4: Whoa.
[ 24m11s600ms ] Speaker 4: No way.
[ 24m15s800ms ] Speaker 4: Oh, that's crazy.
[ 24m17s560ms ] Speaker 4: You haven't adjusted the parameters, right?
[ 24m19s10ms ] Speaker 3: Not yet.
[ 24m19s140ms ] Speaker 4: Not yet.
[ 24m19s470ms ] Speaker 4: This seems like a very critical situation just by itself.
[ 24m24s840ms ] Speaker 4: I say that because of how big that fire was.
[ 24m27s300ms ] Speaker 3: This sort of system will tune itself to criticality, and you can you can see it start to happen.
[ 24m36s70ms ] Speaker 3: So, right now, I think it's a good moment where you have basically domains of a lot of different sizes, and then one way to think about it is if some of these domains become too big, then you get a single fire, like that one, perfectly timed, right?
[ 24m50s670ms ] Speaker 3: It's just going to propagate through the whole thing and burn it back down a little.
[ 24m54s170ms ] Speaker 3: But then if it goes too hard, then now you've got all these domains where there are no trees, and so it's going to, you know, grow again to bring it back to that critical state.
[ 25m2s80ms ] Speaker 4: I can see how it's the feedback mechanism, right?
[ 25m5s80ms ] Speaker 4: That the fire gets rid of all the trees and there's nothing left to burn, and then that has to fill in again.
[ 25m11s630ms ] Speaker 4: Yeah.
[ 25m12s200ms ] Speaker 4: Yeah, but if there hasn't been a fire, then the forest gets too thick and then it's right for this sort of massive fire.
[ 25m24s70ms ] Speaker 3: Yeah, and if you let it run, what you get is, again, a power law distribution.
[ 25m29s10ms ] Speaker 3: So, this is log log.
[ 25m30s120ms ] Speaker 3: So, it should be a straight line.
[ 25m31s410ms ] Speaker 2: That kind of stuff seems so totally random and unpredictable, and it is in one way, and yet it follows a pattern.
[ 25m41s100ms ] Speaker 2: There's a consistent mathematical pattern to all these kind of disasters.
[ 25m46s70ms ] Speaker 2: Um, it's, it's shocking.
[ 25m47s930ms ] Speaker 4: Is there something fractal about this?
[ 25m50s330ms ] Speaker 4: Mostly in terms of the I guess domains of the trees when you're at that critical state.
[ 25m56s140ms ] Speaker 3: So, you get very dense areas, you get non-dense areas.
[ 26m1s10ms ] Speaker 1: And as a result, when a single lightning bolt strikes, you can get fires of all sizes.
[ 26m5s60ms ] Speaker 1: Most often, you get small fires of 10 or fewer trees burning.
[ 26m9s120ms ] Speaker 1: A little less frequently, you get fires of less than 100 trees, and then every once in a while, you get these massive fires that reverberate throughout the entire system.
[ 26m21s90ms ] Speaker 1: Now, you might expect that because the fire is so large, there has to be a significant event causing it.
[ 26m26s70ms ] Speaker 1: But that's not the case because the cause for each fire is the exact same.
[ 26m30s330ms ] Speaker 1: It's a single lightning strike.
[ 26m33s180ms ] Speaker 1: The only difference is where it strikes and the exact makeup of the forest at that time.
[ 26m39s200ms ] Speaker 1: So, in some very real way, the large fires are nothing more than magnified versions of the small ones, and even worse, they're inevitable.
[ 26m48s70ms ] Speaker 1: So, what we've learned is that for systems in a critical state, there are no special events causing the massive fires.
[ 26m53s520ms ] Speaker 1: There was nothing special about the Yellowstone fire.
[ 26m58s70ms ] Speaker 1: In 1935, the US Forest Service established the so-called 10:00 a.m. policy.
[ 27m5s80ms ] Speaker 1: The plan was to suppress every single fire by 10:00 a.m. on the day following its initial report.
[ 27m12s30ms ] Speaker 1: Now, naively, this strategy makes sense.
[ 27m15s80ms ] Speaker 1: I mean, if you keep all fires under strict control, then none can ever get out of hand.
[ 27m19s800ms ] Speaker 1: But it turns out, this strategy is extremely