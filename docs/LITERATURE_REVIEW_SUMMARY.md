# Literature Review Summary: 15-Minute City, Spatial Accessibility, and Urban Equity

This document summarizes the papers stored in the `papers/` folder and translates them into a research background for the thesis on spatial justice and the 15-minute city in Tehran.

See the [changelog](CHANGELOG.md#r-007) for the request and review that established the relevance ratings.

## How to read the relevance ratings

Each paper has a **Thesis relevance** rating, a specific use in the Tehran study, and, where applicable, a limit on transferring its findings or parameters. The rating measures fit to the current thesis design. Assess the strength and type of evidence separately before citing the paper or adopting a method.

| Rating | Criterion |
|---|---|
| **Core** | Primary source for a central concept or method, or a close empirical or domain comparator for persona design, walking speed, weighting, or spatial inequity. |
| **High** | Supports a specific decision, comparison, or interpretation in the current study. |
| **Supporting** | Provides useful context, a supplementary comparison, or evidence for a limitation. |
| **Limited** | Mainly relevant to work outside the current design or to a possible future extension. |

### Core reading shortlist by thesis component

| Component | Core paper | Use in the thesis |
|---|---|---|
| Concept and service categories | Moreno et al. (2021), §3.19 | Frame the 15-minute city and organize everyday services. |
| Minimum coverage, reachable options, and preferences | Murgante & Annunziata (2025), §2, paper 4; Guzman et al. (2024), §3.1; Vale & Lopes (2023), §3.9 | Compare distinct network measures and separate service preferences and population-weighted reporting from competition. |
| Decay and within-city reference | Vale & Pereira (2017), §3.33; Murgante & Annunziata (2025), §2, paper 4; Yang et al. (2023), §3.32 | Compare plausible decay shapes, sensitivity to parameters and scaling by a city maximum. |
| Origin selection and aggregation error | Apparicio et al. (2017), §3.35; Hewko et al. (2002), §3.36 | Compare a single representative point with fine-scale residential origins and check service-specific local errors separately from overall rank agreement. |
| Walking behaviour in Iran | Ahmadipour et al. (2021), §3.34; Macioszek et al. (2022), §3.31 | Distinguish observed walking distance and mode choice from walking speed and willingness to walk to a potential destination. |
| Supply, demand, and competition | Luo & Wang (2003), §3.17 | Cite the two-step accessibility method underlying the model. |
| Walking speed | Shirani et al. (2024), §3.30; Shafabakhsh et al. (2013), evidence table below; Plaza-Herrera & Mercadé-Aloy (2025), §2, paper 1; Liu et al. (2026), §3.21 | Use field observations from Tehran for sample-specific reference speeds and the network studies for age-specific catchments and a common-speed sensitivity test. |
| Persona design and mobility barriers | Pirinen (2022), §3.16 | Inform how the survey-derived personas and their mobility barriers are documented. |
| Demographic weighting and spatial patterns | Mañago et al. (2025), §2, paper 3 | Compare demographic weighting, reporting options, and spatial clustering. |
| Spatial inequality | European pedestrian accessibility comparison, §3.9 | Compare how inequality in 15-minute access is measured and reported. |

The initial ratings are based on the existing paper summaries and the current research design. Revisit them when a full-text check, a new paper, or a change in scope affects their usefulness. The shortlist identifies where to start reading. Specific parameters for Tehran still need evidence for their intended use.

### Walking speed evidence for Tehran personas

The [walking-speed evidence and methods note](WALKING_SPEED_EVIDENCE.md) integrates these references with the additional full-text reviews (§§3.20–3.30) and specifies how to select and test persona speeds.

These are candidate references for parameter selection. Once personas are derived, speed selection will account for each group's age-band distribution and relevant self-reported mobility characteristics. [Questionnaire analysis](QUESTIONNAIRE_ANALYSIS.md)

| Thesis relevance | Study and setting | Values and use in Tehran |
|---|---|---|
| **Core** | Shirani et al. (2024), video observations at two busy Tehran pedestrian corridors in 2019 | In normal weather, the aggregate mean was 1.09 m/s and the 15th percentile was 0.79 m/s, equivalent to 981 m and 711 m in 15 minutes under constant speed. Use as local comparison scenarios. Table 3 gives significance tests by age and weight strata without reporting stratum-specific mean speeds. [§§3.1, 4 and Figure 3](../papers/10.22119_ijte.2024.469042.1670.pdf#page=8) |
| **Core** | Shafabakhsh et al. (2013), field observations in six Tehran districts in 2011 for a sidewalk simulation study | Mean speeds of 0.98 m/s for older women and 1.03 m/s for older men, equivalent to 882 m and 927 m in 15 minutes at constant speed. Use as a local reference for matching older personas. The observation year, site selection and focus on observed pedestrians limit transfer to all older residents. [Full text](https://hrcak.srce.hr/en/file/164458) |
| **Core** | Plaza-Herrera & Mercadé-Aloy (2025), Barcelona, Table 3 and §2.4 | Model assumptions of 4.0 km/h up to age 14, 5.0 for ages 15–30, 4.5 for ages 31–64 and 2.7 for ages 65+. These correspond to 1,000, 1,250, 1,125 and 675 m in 15 minutes. The older-adult value was chosen near a low percentile of prior studies. Use as a precedent for age-specific catchments and a candidate conservative scenario. [Article](https://doi.org/10.1016/j.cities.2025.106091) |
| **High** | Murtagh et al. (2021), meta-analysis of outdoor walking in apparently healthy adults | Mean usual outdoor speed of 1.31 m/s, equivalent to 1,179 m in 15 minutes at constant speed. Compare with the current 1,200 m baseline where the persona is reasonably represented by the population studied. The pooled mean does not describe a specific Tehran persona. [Article](https://doi.org/10.1007/s40279-020-01351-3) |

---

## 1. Research context and main takeaway

The reviewed studies use pedestrian networks to examine whether everyday services can be reached within a practical time budget. Accessibility varies by location and can vary by age, mobility, service eligibility and individual priorities. Minimum coverage, reachable alternatives and capacity per person answer different questions. The distinction matters for this thesis because it determines whether neighborhood population and facility capacity are needed to calculate access or whether population alone is needed to describe its distribution among residents. See the [method comparison for Tehran](#method-comparison-for-tehran).

---

## 2. Paper-by-paper summary

### 1) Inclusive 15-minute cities: An age-sensitive assessment of active accessibility in the metropolitan area of Barcelona
File: `1-s2.0-S0264275125003919-main.pdf`

- Main idea: The 15-minute city should be evaluated not only for the average resident, but for different age groups.
- Method: For cadastral blocks, the authors combine census age composition and household locations with walking service areas for four age groups. They test whether at least one eligible destination per service type is reachable and use the age-specific population to report coverage. A separate 0–10 indicator scores reachable destination counts, or reachable hectares for green space with a minimum 1 ha criterion (§2.4, eq. 1 and Table 4).
- Findings: Modelled coverage varies across age groups and across the metropolitan area. Population weights describe who lives in areas with coverage. The service-area scores do not allocate facility capacity to those residents.
- Why it matters: It strongly supports the idea that spatial justice is not only geographic but also demographic and social.
- Relevance to thesis: This paper supports the need to distinguish between average accessibility and equity-sensitive accessibility, which aligns with the thesis objective of combining accessibility and justice.
- **Thesis relevance: Core.** Use age-specific service areas and service eligibility to inform persona modelling, and distinguish minimum coverage from the number of reachable choices. A Tehran speed still requires a match to the persona evidence.

### 2) Exploring the 15-minute neighbourhoods: An evaluation based on the walkability performance to public facilities
File: `1-s2.0-S2352146521009455-main.pdf`

- Main idea: Urban accessibility is strongly tied to how quickly essential services can be reached by active modes.
- Method: Caselli et al. (2022) model walking at 3 km/h with delays for traversing intersections and map the distribution of residents in 5-, 10- and 15-minute network service areas around public facilities (§§3–4). [DOI](https://doi.org/10.1016/j.trpro.2021.12.045)
- Findings: The share of residents in a time band varies by facility type and how the routes are represented. The calculation reports residential exposure to service areas without allocating facility supply.
- Why it matters: It reinforces the need to use real pedestrian networks rather than simple geometric distances.
- Relevance to thesis: Very relevant because the thesis is based on walk-network distance and 15-minute thresholds.
- **Thesis relevance: High.** Methods: pedestrian-network routing. Use to justify following connected walkable streets and to discuss missing route barriers; examine the full text before borrowing any numerical parameter.

### 3) Developing a Geospatial Framework for Calculating a 15-Minute City Index (FMCI): The Case of Quezon City
File: `134261.pdf`

- Main idea: Mañago et al. (2025) operationalize six urban functions as a population-weighted index of pedestrian access.
- Method: GIS walking service areas use a uniform speed of 70.62 m/min. Service-area overlays indicate whether a function is reachable. The authors weight urban functions for different age groups and aggregate scores using the age composition of each barangay (§§2.4–2.5).
- Findings: The results section reports 56 of 142 barangays with a full score (39.4%), and the conclusion reports 57. Global Moran’s I was 0.485, with high-score clusters mainly in the south and low-score clusters mainly in the north (§§3.3–4).
- Relevance to thesis (network modeling, weighting, spatial equity): This is an empirical comparator for demographic weighting and spatial clustering. Its service-area scores measure reachability. Tehran’s 2SFCA additionally allocates capacity across competing demand. [DOI](https://doi.org/10.5220/0013426100003935)
- **Thesis relevance: Core.** Methods and results: demographic weighting, reporting, and spatial clustering. Use age-group service weights as a comparison for questionnaire-derived weights and barangay aggregation as one reporting option. Its uniform walking speed and reachability scores represent different assumptions.

### 4) Application of the 15-Minute City Criteria to a Metropolitan Area: A Case Study of the Metropolitan City of Cagliari, Italy
File: `Application-of-the-15-Minute-City-Criteria-to-a-Metropolitan-Area_-A-Case-Study-of-the-Metropolitan-City-of-Cagliari-Italy.pdf`

- Main idea: The 15-minute city concept can be applied to metropolitan regions, not only central urban cores.
- Method: Murgante and Annunziata (2025) compare distance to the nearest service (AD) with Attraction Reach (AR). The latter sums reachable destinations with unit magnitude and the linear network-distance weight 1 − d/R. Their 1,200 m radius represents 20 minutes at 3.6 km/h. They normalize the measures by range and combine service categories using AHP weights based on potential frequency of use (pp. 14–16, Table 3). [DOI](https://doi.org/10.4018/IJEPR.371757)
- Findings: The two indices capture different aspects of central and peripheral disadvantage. The authors map scores by quintile and tabulate population in access classes. They also report positive associations between access and urban form, including population density and intersection density. Population density is a separate explanatory variable, and AR uses no population denominator.
- Why it matters: It highlights the spatial mismatch between service distribution and metropolitan expansion.
- Relevance to thesis: Important for the Tehran case, where neighborhood-level inequalities are likely shaped by urban geography and peripheral disadvantage.
- **Thesis relevance: Core.** Direct comparison of nearest-service distance and a distance-weighted sum of opportunities. Use the paired measures to design the Tehran comparison and treat the radius, decay and weights as case-specific.

### 5) From urban planning techniques to 15-minute neighbourhoods: A theoretical framework and GIS-based analysis of pedestrian accessibility to public services
File: `ET_2021_85_10.pdf`

- Main idea: The paper moves from classic urban planning concepts to a 15-minute neighborhood framework.
- Method: The Parma study uses pedestrian-network service areas in time bands through 15 minutes. Its traversal costs include estimated walking time and intersection delays. It overlays population data to assess residential coverage by service (§§3–4). [DOI](https://doi.org/10.48295/ET.2021.85.10)
- Findings: The neighborhood scale matters; service access is shaped by both land-use mix and pedestrian network quality.
- Why it matters: It bridges planning theory with operational GIS methods.
- Relevance to thesis: This paper is highly relevant to the thesis methodology because it supports a neighborhood-scale, GIS-based, network-dependent interpretation of 15-minute access.
- **Thesis relevance: High.** Methods and theory: connect neighborhood planning principles to the GIS accessibility workflow. Use for the choice of spatial scale and network analysis.

### 6) Analysis of 15-Minute City Index regarding Spatial and Sociodemographic Attributes: Based on a Case Study of Amsterdam
File: `Koljensic Petar - 2022 - Analysis of 15-Minute City Index regarding Spatial and...pdf`

- Main idea: The 15-minute city should be assessed across social and spatial dimensions, not only as a physical proximity measure.
- Method: The thesis builds network isochrones under walking and cycling scenarios, dissolves isochrones for the same amenity type and measures their area overlap within grid cells. Amenity types have equal weight in the composite index (methods chapter, eq. 10).
- Findings: A cell can have a lower score when its area is only partly covered or fewer amenity types cover it. This partial-area metric compares spatial coverage across scenarios without counting alternatives of the same type or allocating their capacity.
- Why it matters: It strengthens the argument that 15-minute city outcomes are socially differentiated.
- Relevance to thesis: Useful for framing the equity dimension of the Tehran study and for considering how geography and demographics interact.
- **Thesis relevance: High.** Literature review and discussion: compare how geography and sociodemographic differences enter a composite index. Use for interpreting group differences in Tehran, with the Amsterdam setting kept explicit.

### 7) Investigating factors affecting realization of the 15-minute city in urban neighborhoods (Case study: Ahmadabad neighborhood, Mashhad)
File: `URBANPLANING10_113.pdf`

- Main idea: The 15-minute city is not only a policy concept but a neighborhood-level urban form issue.
- Method: Local case study in a neighborhood of Mashhad, with AHP-based weighting of factors under urban planning.
- Findings: Factors such as accessibility to services, walking infrastructure, and proximity to jobs are key to realization.
- Why it matters: It captures the Iranian urban planning context and the role of neighborhood design.
- Relevance to thesis: Very relevant because it provides a local Iranian perspective on the operationalization of the 15-minute city concept.
- **Thesis relevance: High.** Iranian literature and weighting methods: compare the Mashhad AHP design with Tehran’s questionnaire-based service weights. Cite as a local precedent and distinguish the criteria and respondents before comparing weights.

### 8) Theoretical model of the realization of the 15-minute city in urban planning (systematic review / meta-synthesis)
File: `USD_Volume 4_Issue 11_Pages 89-111.pdf`

- Main idea: The paper develops a theoretical model for the realization of the 15-minute city through a systematic review.
- Method: Meta-synthesis and conceptual model building.
- Findings: Key factors include proximity, mixed land use, public services, social needs, and environmental sustainability.
- Why it matters: It provides the conceptual framework behind many empirical applications.
- Relevance to thesis: Very useful for establishing the theoretical foundation of the thesis and for connecting the concept to urban planning theory.
- **Thesis relevance: Supporting.** Theory: use the synthesis to organize concepts such as proximity, mixed land use and everyday services. Use primary methodological studies to justify model parameters.

### 9) Walkability Index for Elderly Health: A Proposal
File: `Walkability_Index_for_Elderly_Health_A_Proposal.pdf`

- Main idea: Walkability is not universal; it must be assessed differently for older adults.
- Method: Proposal of a walkability index oriented toward elderly health and daily accessibility.
- Findings: Elderly mobility is affected by sidewalk quality, pedestrian safety, route continuity, and local service access.
- Why it matters: It shows that access is shaped not only by distance but by route quality and vulnerability.
- Relevance to thesis: It strengthens the case for age-sensitive analysis and supports the inclusion of walkability-related justice considerations.
- **Thesis relevance: Supporting.** Limitations and persona interpretation: explain why older residents’ experienced accessibility can depend on safety and sidewalk conditions. Use published walking-speed studies for speed selection.

### 10) The integration of geospatial analyses based on AI in GIS in the context of the “15-minute city” concept
File: `bb81ddf12bf59145929079b5699c7bc398ed.pdf`

- Main idea: AI-supported geospatial analysis can enhance urban accessibility assessment.
- Method: GIS-based analysis integrated with AI-assisted geospatial methods.
- Findings: Spatial analysis can be improved by combining computational intelligence with classic GIS operations, especially in large urban scales.
- Why it matters: It shows how modern urban analysis moves beyond basic mapping toward machine-assisted scenario testing.
- Relevance to thesis: Less central to the core thesis but useful as a methodological direction for future expansion, especially for scaling and automation.
- **Thesis relevance: Limited.** Future work: optional background on AI-assisted GIS. The current index uses network walking times and mapped service opportunities. This study offers background on AI-assisted GIS.

### 11) Designing the 15-minute city at the street scale: a bottom-up analysis of social proximity
File: `csanchezpedreno,+01BROWNRIGG_CyT220+Mtds.pdf`

- Main idea: The 15-minute city should be assessed at the street level, not only at the neighborhood or city scale.
- Method: Bottom-up, neighborhood-level, social proximity analysis.
- Findings: Social proximity and local service access are shaped by small-scale urban design, not only by administrative boundaries.
- Why it matters: It broadens the concept from service coverage to lived urban experience.
- Relevance to thesis: It supports the idea that access should be evaluated at multiple scales and that the human experience of the city matters.
- **Thesis relevance: Supporting.** Discussion and limitations: interpret what neighborhood averages may miss about local social interaction and street design. Its street-scale evidence has a different unit of analysis.

### 12) The role of GIS in promoting the 15-minute city concept for sustainable urban development using network analysis (Case study: El Rehab city)
File: `document.pdf`

- Main idea: A GIS-based network analysis approach can operationalize the 15-minute city concept in a planned city.
- Method: The El Rehab study builds ArcGIS network service areas for several facilities and evaluates the share of the study area reachable under walking and cycling scenarios. The assumed 15-minute walking range is 1,200 m (§§3.3.4, 4).
- Findings: The walking coverage differs by service, with about 54% of the study area covered for schools and about 19% for medical care. These percentages refer to land area.
- Why it matters: It shows the practical value of GIS tools for planning and policy.
- Relevance to thesis: Directly relevant because the thesis uses the same principle of GIS + network analysis for Tehran.
- **Thesis relevance: High.** Methods and visualization: compare the workflow for mapping pedestrian service coverage and locating service gaps. Use as a GIS case precedent for maps of Tehran’s neighborhoods.

### 13) Post-Pandemic Urban Planning: Applying the 15-Minute City Approach in Iranian Cities (Case Study: Mehrshahr, Karaj)
File: `mdrsjrns-v3n2p97-en.pdf`

- Main idea: The 15-minute city model is a useful planning response after the pandemic, especially in Iranian urban systems.
- Method: Sheyki and Babakhani (2022) combine documentary and field observations with GIS analysis of routes with sidewalks at 400, 800 and 1,200 m (5, 10 and 15 minutes under their assumption). They use SWOT and QSPM to rank planning responses (p. 104).
- Findings: The study identifies gaps in the mix of uses and breaks or poor paving in pedestrian routes in Mehrshahr. Its network bands characterize reachability. The study does not estimate supply per resident.
- Why it matters: It connects global literature with Iranian urban conditions and policy debates.
- Relevance to thesis: Highly relevant because it grounds the 15-minute city concept in the Iranian urban context and strengthens the local justification for the Tehran study.
- **Thesis relevance: High.** Iranian literature and policy discussion: establish a nearby Iranian planning precedent. Use the Karaj case to contextualize Tehran while keeping the two study scales and settings explicit.

### 14) The 15-minute city concept: The case study within a neighbourhood of Thessaloniki
File: `shoina-et-al-2024-the-15-minute-city-concept-the-case-study-within-a-neighbourhood-of-thessaloniki-1.pdf`

- Main idea: Shoina et al. (2024) examine how the 15-minute city could be implemented in a Thessaloniki neighborhood.
- Method: QGIS mapping using circular Euclidean buffers for 5, 10 and 15 minutes, combined with a SWOT analysis.
- Findings: The case identifies local characteristics favorable to proximity planning and stresses public engagement. The authors flag circular buffers and the absence of observed origin–destination trips as limitations (p. 706).
- Relevance to thesis (network modeling, neighborhood planning): The buffer limitation supports using pedestrian-network distances in Tehran. The case also informs interpretation of neighborhood-scale findings and the role of resident participation. [DOI](https://doi.org/10.1177/0734242X241259926)
- **Thesis relevance: Supporting.** Methods and limitations: cite the authors’ stated circular-buffer limitation when justifying pedestrian-network distances. Its engagement and SWOT approach can inform discussion of local planning.

### 15) Mapping the Implementation Practices of the 15-Minute City
File: `smartcities-07-00083.pdf`

- Main idea: The 15-minute city is being implemented in different ways around the world, and the practice is diverse.
- Method: Review and mapping of implementation practices.
- Findings: There is no single universal model; practice varies based on institutional context, planning culture, transport systems, and governance.
- Why it matters: It reminds us that access indicators must be adapted to local conditions rather than copied blindly.
- Relevance to thesis: Important for contextualizing the Tehran model and for recognizing that local institutions and data conditions matter.
- **Thesis relevance: Supporting.** Literature review: summarize variation in implementation across places. Use to explain Tehran-specific choices in the discussion, alongside primary sources for quantitative decisions.

---

## 3. New papers added from the v2 review stage

### 3.1 Is proximity enough? A critical analysis of a 15-minute city considering individual perceptions
File: `1-s2.0-S0264275124000969-main.pdf`

- Main idea: The paper argues that physical proximity alone is not sufficient; individual perceptions and lived experience shape whether a 15-minute city is truly functional.
- Method: For 42,656 cadastral blocks in Bogotá, Guzman et al. (2024) count establishments by type on the 15-minute walking network and normalize the counts as inputs to a composite assessment. The study also uses stated preferences to weight activities and includes walkability and balance across activities (§§4.1–4.3). [DOI](https://doi.org/10.1016/j.cities.2024.104882)
- Findings: The authors examine how the resulting accessibility levels are distributed by socioeconomic strata and across residents. The service counts use no competition denominator. The preference weights change the contribution of activities to the combined score.
- Why it matters: This paper challenges the simplistic assumption that geographic proximity automatically equals justice or usability.
- Relevance to thesis: Very relevant, because the thesis relies on objective network access but also needs to acknowledge that perceived access and real lived access are not identical.
- **Thesis relevance: Core.** Compare how questionnaire-derived priorities can be combined with network opportunities and reported across social groups. Tehran requires its own weights and local inputs.

### 3.2 An assessment framework for 15-minute Cities: Progress worldwide and the impact of urban form
File: `1-s2.0-S0965856425002113-main.pdf`

- Main idea: The paper proposes a framework for assessing 15-minute cities worldwide and examines the role of urban form.
- Method: Wang, Tsoi and Loo (2025) compare 35 cities using travel times to the first and third closest opportunities by service type on a network that permits walking and transit. Each zone is assigned a population-weighted average of accessibility across its home locations. Population is also used to report resident shares. The time needed to reach all essential types is governed by the slowest category (§§3.2.1–3.2.2, eqs. 5–6).
- Findings: The closest destination and the third closest destination answer questions about minimum coverage and redundancy, respectively. Neither calculation assigns demand to destinations.
- Why it matters: It strengthens the argument that the concept is not universal in practice; local morphology, density, and street structure matter.
- Relevance to thesis: Useful for contextualizing the Tehran case and for justifying a city-specific adaptation rather than a generic global formula.
- **Thesis relevance: High.** A first-versus-third-nearest comparison can test whether apparent coverage depends on a single destination. Population weighting also illustrates reporting access for residents rather than averaging zones.

### 3.3 The 15-minute city revisited: A GIS approach to measuring, visualizing, and analyzing accessibility by proximity and by public transport supply
File: `1-s2.0-S2214367X25001693-main.pdf`

- Main idea: The paper revisits the 15-minute city concept and evaluates accessibility both by proximity and by public transport supply.
- Method: Mouratidis (2026) uses a populated 100 m grid in Copenhagen. One measure counts grocery stores within a 15-minute network walk (850 m at the assumed speed). Another sums daily transit departures at stops within a 10-minute walk (565 m). The study uses population to report residential coverage (§§4.4, 4.6.1). [DOI](https://doi.org/10.1016/j.tbs.2025.101151)
- Findings: About 12% of residents had no grocery within the modelled 15-minute walk. Grocery counts and available transit departures describe different opportunities. The study discusses destination quality and capacity as separate dimensions.
- Why it matters: It moves beyond the simple walk-only model and reminds researchers that accessibility is sensitive to available transport modes and connectivity.
- Relevance to thesis: Relevant but not central, because the thesis focuses on walking accessibility and neighborhood-level active access.
- **Thesis relevance: Supporting.** Methods and scope: clarify the difference between walking access to a stop and the destinations reachable by public transport. The latter is a separate analysis from Tehran’s walk-only routing.

### 3.4 A robust method for evaluating the potentials of 15-minute cities: Implications for sustainable urban futures
File: `1-s2.0-S2666683924000646-main.pdf`

- Main idea: The paper proposes a robust method to assess the potentials of 15-minute cities at the urban scale.
- Method: Wang et al. (2024) test if each 200 m residential grid reaches at least one POI of each type within a network threshold of 1,080 m (15 minutes at 1.2 m/s, including a connector). A location set covering model then estimates how many additional sites would be required to meet coverage goals. [DOI](https://doi.org/10.1016/j.geosus.2024.07.004)
- Findings: The procedure identifies coverage deficits and compares the additional sites needed to close them. These are modelled siting needs under a reachability criterion. Facility capacity and resident competition are outside that calculation.
- Why it matters: It supports the idea that 15-minute city analysis should move beyond static counts toward more integrated assessment frameworks.
- Relevance to thesis: Useful as a methodological guide for building a stronger evaluation framework and for discussing sustainability implications.
- **Thesis relevance: High.** Use as a precedent for mapping category deficits. The facility siting model is a separate application from the Tehran accessibility comparison.

### 3.5 Are Italian cities already 15-minute? Presenting the Next Proximity Index: A novel and scalable way to measure it, based on open data
File: `1-s2.0-S2667091723000134-main.pdf`

- Main idea: The paper proposes a new index for proximity-based accessibility using open data.
- Method: Olivari et al. (2023) calculate shortest walking-network times from OSM nodes to the nearest destination in each of eight categories at 5 km/h, and aggregate node-level results to H3 cells. NEXI reports an average-time measure and a 0–100 composite with category weights. Population is a separate overlay identifying where low proximity affects more residents (§§3.1–3.3). [DOI](https://doi.org/10.1016/j.urbmob.2023.100057)
- Findings: The indicators distinguish differences in modelled proximity across locations and identify missing categories. A cell-average minimum time does not establish that each resident has that travel time.
- Why it matters: It provides evidence that proximity metrics can be standardized and scaled across cities.
- Relevance to thesis: Useful for thinking about how to create a citywide, comparable, and reproducible spatial metric, especially in a Tehran context.
- **Thesis relevance: High.** Methods and reproducibility: compare a citywide open-data proximity index with Tehran’s workflow. Use to inform an optional proximity benchmark or reproducible reporting of inputs.

### 3.6 A novel evaluation framework for 15-minute city using satellite imagery
File: `3748636.3764182.pdf`

- Main idea: The paper uses satellite imagery to evaluate the physical and spatial structure of 15-minute cities.
- Method: Remote sensing and spatial feature extraction combined with urban evaluation.
- Findings: Built form and land-use patterns visible from imagery can help proxy service access and neighborhood compactness.
- Why it matters: It expands the data frontier beyond standard GIS and OSM datasets.
- Relevance to thesis: Less direct for the current Tehran model, but useful for future extensions that combine urban form and remote sensing.
- **Thesis relevance: Limited.** Future work: satellite imagery could support a separate built-form analysis. Tehran’s current route and service inputs come from OSM.

### 3.7 Assessing the readiness for 15-minute cities: a literature review on performance metrics and implementation challenges worldwide
File: `Assessing the readiness for 15-minute cities  a literature review on performance metrics and implementation challenges worldwide.pdf`

- Main idea: This paper reviews the readiness of cities to implement 15-minute city planning and identifies key performance metrics and implementation barriers.
- Method: Literature review of implementation standards, barriers, and performance measures.
- Findings: Cities differ widely in readiness, and implementation is shaped by governance, land-use patterns, infrastructure, and inequality.
- Why it matters: It provides a strong policy framing for why the concept must be contextualized rather than copied directly.
- Relevance to thesis: Highly relevant for the conceptual framing of Tehran as a city with specific governance and urban form constraints.
- **Thesis relevance: Supporting.** Literature review and policy discussion: frame implementation barriers, governance and readiness. Use primary case studies to support particular quantitative choices.

### 3.8 Quantifying and visualizing the 15-Minute walkable city concept across Europe: a multicriteria approach
File: `Quantifying and visualizing the 15-Minute walkable city concept across Europe  a multicriteria approach.pdf`

- Main idea: This paper quantifies and visualizes the 15-minute walkable city concept using a multicriteria approach.
- Method: Bartzokas-Tsiompras and Bakogiannis (2023) use OECD population-weighted accessibility indicators for seven service categories. The indicators express the ratio of destinations reachable in a 15-minute network walk to those within a 1 km straight-line radius. They combine the indicators using equal-weight PROMETHEE II outranking and min–max scaling. [DOI](https://doi.org/10.1080/17445647.2022.2141143)
- Findings: The resulting city comparisons express relative accessibility and depend on category aggregation. A relative reachable share can be high even when the number of nearby destinations is small.
- Why it matters: It supports the use of multi-criteria evaluation rather than simple one-criterion coverage measures.
- Relevance to thesis: Very relevant, because the project also combines multiple service categories and weighting logic in a multicriteria framework.
- **Thesis relevance: High.** Methods: compare multicriteria combination of service categories and visualization of results. Use it to assess aggregation choices, with Tehran’s persona-specific weights estimated separately.

### 3.9 Accessibility inequality across Europe: a comparison of 15-minute pedestrian accessibility in cities with 100,000 or more inhabitants
File: `s42949-023-00133-w.pdf`

- Main idea: The paper compares 15-minute pedestrian accessibility across European cities and measures inequality.
- Method: Vale and Lopes (2023) analyse 585 European cities with OSM walking networks and services. They distinguish total reachable destinations from variety, the number of service types represented among those destinations. They average results from 0.7, 0.9 and 1.1 m/s scenarios. H3-level population is used after scoring to compute a population-weighted pseudo-Gini alongside a territorial Gini (Methods, Accessibility measures and Analysis of inequality). [DOI](https://doi.org/10.1038/s42949-023-00133-w)
- Findings: Variety generally shows less inequality than total counts. The two Gini calculations distinguish inequality across the mapped units from inequality weighted by residents. Neither adjusts destinations for competing demand.
- Why it matters: It provides a strong empirical basis for the spatial inequality dimension of the research.
- Relevance to thesis: Central to the project’s objective of evaluating not only access but also social and spatial inequity.
- **Thesis relevance: Core.** Spatial-equity analysis: use as a direct empirical comparator for the distribution of 15-minute pedestrian access. Compare units of analysis and access definitions before interpreting numerical differences.

### 3.10 Barcelona under the 15-Minute City Lens: Mapping the Accessibility and Proximity Potential Based on Pedestrian Travel Times
File: `smartcities-05-00010-v2.pdf`

- Main idea: The paper maps accessibility and proximity potential in Barcelona based on pedestrian travel times.
- Method: Ferrer-Ortiz et al. (2022) use cadastral origins and a walking speed of 1.25 m/s. They test 24 indicators across five functions against indicator-specific 5-, 10- or 15-minute network thresholds, then map how many indicators are simultaneously satisfied (§3.2 and Table 1). [DOI](https://doi.org/10.3390/smartcities5010010)
- Findings: The maps show where different combinations of service requirements are met. The number of indicators met describes breadth of coverage across services, independent of how many alternatives are available for a given indicator.
- Why it matters: It shows the value of pedestrian travel-time analyses for identifying service gaps and local deprivation.
- Relevance to thesis: Strongly relevant because the Tehran approach similarly relies on pedestrian travel times and spatially explicit neighborhood analysis.
- **Thesis relevance: High.** Methods and visualization: reference pedestrian travel-time maps and spatial identification of service gaps. Use as a cartographic precedent if such maps are selected as outputs.

### 3.11 A framework on 15-minute city and sustainable urban futures
File: `1-s2.0-S2352146525007069-main.pdf`

- Main idea: The paper frames the 15-minute city as part of broader sustainable urban future planning.
- Method: Conceptual and applied framing of the city as a sustainable, proximate, and service-oriented urban system.
- Findings: The concept should be understood not just as a planning ideal but as a sustainability and quality-of-life strategy.
- Why it matters: It expands the literature beyond access metrics to include urban sustainability and social livability.
- Relevance to thesis: Useful for situating the project within the broader sustainability discourse of urban planning.
- **Thesis relevance: Supporting.** Theory and discussion: link everyday proximity to sustainability and quality of life. Use as background for policy interpretation.

### 3.12 A broader literature and method review on 15-minute cities and public service accessibility
File: `100-Article Text-103-1-10-20261010.pdf`

- Main idea: This paper broadens the literature base on 15-minute cities by connecting them to public service accessibility and urban function.
- Method: Review and synthesis of urban accessibility literature and planning practice.
- Findings: A city’s service structure and accessibility performance determine whether the 15-minute objective is operationally achievable.
- Why it matters: It strengthens the need for context-sensitive and evidence-based evaluation.
- Relevance to thesis: It complements the earlier review by emphasizing that accessibility is a function of service structure, not just distance.
- **Thesis relevance: Supporting.** Literature review: position public-service access within the broader urban service structure. Verify the bibliographic details and use primary studies for specific method claims.

### 3.13 15min City Score Toolkit – Urban Walkability Analytics
File: `TT_Working Papers Collection_15min City Score Toolkit – Urban Walkability Analytics (2024)_Albashir et al_r02.pdf`

- Main idea: Albashir et al. (2024) automate a proximity-based score in an open-source Python toolkit and QGIS plugin.
- Method: The toolkit builds one-minute isochrones through minute 15 and chooses the first reachable facility of each of eight equally weighted categories. The paper describes its decay as exponential (§3.3). The published QGIS script and notebook v1 both implement the inverse power $t^{-0.08}$ for positive minute classes, with class 0 set to 1. Thus classes 0 and 1 both get weight 1. Classes 5, 10 and 15 get approximately 0.879, 0.832 and 0.805, respectively. Categories with no destination in the 15-minute search receive zero. The curve goes to zero at the exclusion rule, rather than at minute 15 itself. [Published QGIS script](https://zenodo.org/records/14231353) · [Published notebook](https://zenodo.org/records/14231427)
- Findings: The working paper reports a demonstration across 112 cities and shows how a diagnostic map can expose category-level service gaps alongside the composite score (§§3.3–4).
- Relevance to thesis (OSM data, network modeling, sensitivity analysis): The toolkit offers a proximity-only benchmark and an example of using a finer origin grid. Tehran’s capacity, population competition and survey weights measure additional components. The paper does not establish a per-metre decay coefficient for Tehran. [DOI](https://doi.org/10.5281/zenodo.14231533)
- **Thesis relevance: High.** Methods and sensitivity analysis: use the OSM toolkit as a proximity benchmark or a precedent for testing origin resolution. Its time-based decay and equal weights require separate treatment from Tehran’s distance-based decay and questionnaire weights.

### 3.14 A Persona-Based Approach for Identifying Accessibility Issues in Elderly and Disabled Users’ Interaction with Home Appliances
File: `applsci-11-00368-v3.pdf`

- Main idea: Lee et al. (2021) use evidence-based personas to communicate accessibility barriers in product design.
- Method: Focus-group interviews and observation of 52 participants informed eight personas across four groups: people with visual, hearing or spinal cord impairments and older adults (§§2–3).
- Findings: The persona cards reveal both shared and persona-specific barriers, including variation within each user group. The authors describe personas as a tool for defining problems and retain the need for direct user involvement (§5).
- Relevance to thesis (persona design, indirect): The study offers a way to document within-group variation and trace persona characteristics to evidence. Its home-appliance setting provides no estimates of urban walking speed, service preferences or MCDA weights. [DOI](https://doi.org/10.3390/app11010368)
- **Thesis relevance: Supporting.** Persona documentation: use as an indirect example of tracing persona characteristics to evidence and describing within-group variation. Transfer the documentation practice from its product-design setting.

### 3.15 Validation of Walk Score® for Estimating Neighborhood Walkability: An Analysis of Four US Metropolitan Areas
File: `ijerph-08-04160.pdf`

- Main idea: Duncan et al. (2011) test how well the historical Walk Score corresponds to independent GIS walkability indicators.
- Method: The authors analyze 733 residential addresses in four U.S. metropolitan areas with 400, 800 and 1,600 m street-network buffers. They compare GIS indicators and Walk Score with Spearman correlations, including analyses that account for spatial autocorrelation (§2).
- Findings: Retail destination and intersection density were among the indicators with significant moderate correlations. Strength varied by indicator and geography, and associations generally strengthened at the largest buffer (§§3–5).
- Relevance to thesis (validation, sensitivity analysis): The study provides a design for comparing the Tehran index with external indicators at several scales. The historical score itself used straight-line distances (§2.4). The correlations support a proximity benchmark and provide no empirical calibration of Tehran’s per-capita saturation thresholds. [DOI](https://doi.org/10.3390/ijerph8114160)
- **Thesis relevance: High.** Validation: use the multi-scale GIS comparisons and rank correlations as a precedent if an independent benchmark is available. The study does not calibrate Tehran’s per-capita saturation thresholds.

### 3.16 Developing personas for studying transport poverty – Case the City of Vantaa
File: `master_Pirinen_Pinja_2022.pdf`

- Main idea: Pirinen’s (2022) master’s thesis investigates how personas can make transport poverty visible in local planning.
- Method: Twenty-one semi-structured interviews with Vantaa residents facing mobility challenges informed five qualitative personas (chapters 3–4).
- Findings: Physical and economic constraints interact with urban design and transport provision. Examples include winter maintenance, travel costs, long journeys and difficulties navigating the transport environment (chapter 5).
- Relevance to thesis (persona design, spatial equity): The study supports interpreting Tehran’s group-specific scores alongside residents’ experiences. The five personas characterize barriers in Vantaa and provide no numeric service preferences for Tehran. [Thesis at the City of Vantaa](https://www.vantaa.fi/sites/default/files/document/Diplomity%C3%B6%20Developing%20personas%20for%20studying%20transport%20poverty.pdf)
- **Thesis relevance: Core.** Persona design and equity interpretation: closest reviewed domain example of using personas to study mobility barriers. Borrow how persona traits are documented and interpreted; Tehran’s quantitative extraction must follow its own survey data.

### 3.17 Measures of spatial accessibility to health care in a GIS environment: Synthesis and a case study in the Chicago region
File: `nihms-1714490.pdf`

- Main idea: Luo and Wang (2003) formalize the two-step floating catchment area method and relate it to a gravity model for primary-care accessibility.
- Method: For the ten-county Chicago region, the method first divides each physician location’s supply by the population within a network travel-time catchment, then sums reachable supply-to-population ratios at each demand location. The baseline uses equal weights inside the catchment. The paper distinguishes a simple gravity sum of distance-weighted supply (§3, eq. 5) from gravity with a competing-population denominator (eq. 6). The authors compare several catchment thresholds and separately vary the gravity model’s friction parameter.
- Findings: Larger catchments reduced spatial variance in 2SFCA scores in this case. Higher friction increased variance in the gravity model (sensitivity analysis and Table 1).
- Relevance to thesis (2SFCA, spatial equity, sensitivity analysis): The paper establishes the two-step supply–demand structure. Tehran extends the baseline with exponential decay in both steps. The Chicago thresholds and friction parameters are specific to their travel setting and formulation. [DOI](https://doi.org/10.1068/b29120)
- **Thesis relevance: Core.** Methods: cite as the primary source for the two 2SFCA steps and the treatment of competition for capacity. Use a separate source to justify exponential decay and its coefficient, since the base method weights destinations equally inside the threshold.

### 3.18 Walk Score™ as a global estimate of neighborhood walkability
File: `nihms238844.pdf`

- Main idea: Carr et al. (2010) assess how a proximity score relates to objective conditions and residents’ perceptions.
- Method: The authors used Pearson correlations to compare Walk Score with GIS measures and survey responses for the home addresses of 296 participants from two studies (Methods and Table 2).
- Findings: Walk Score correlated positively with intersection density (`r = 0.81`), transit access (`r = 0.52`) and reported crime (`r = 0.52` in each of the two years examined). Its association with perceived access to nearby physical-activity facilities was statistically nonsignificant.
- Relevance to thesis (validation, spatial equity): A proximity benchmark can check one dimension of the Tehran index. Reported safety, perceived access and other lived barriers merit separate interpretation. [DOI](https://doi.org/10.1016/j.amepre.2010.07.007)
- **Thesis relevance: Supporting.** Validation and discussion: compare proximity indicators with perceived access and other conditions. Use as complementary evidence if discussing what an external walkability score measures.

### 3.19 Introducing the “15-Minute City”: Sustainability, resilience and place identity in future post-pandemic cities
File: `smartcities-04-00006.pdf`

- Main idea: Moreno et al. (2021) connect everyday proximity with sustainability, resilience and place identity in post-pandemic planning.
- Method: This conceptual paper reviews urban-planning debates and presents the 15-minute city through four dimensions: density, proximity, diversity and digitalization.
- Findings: The framework describes six everyday functions, covering living, working, commerce, healthcare, education and entertainment. It proposes access by walking or cycling as part of a human-scale urban structure (§5).
- Relevance to thesis (theory, service classification): The paper grounds the use of everyday urban functions as a starting point for defining Tehran’s survey categories. Service selection, pedestrian speed and MCDA weights require their own local justification. [DOI](https://doi.org/10.3390/smartcities4010006)
- **Thesis relevance: Core.** Theory and questionnaire design: cite for the 15-minute city concept and six everyday functions, and use the framework to explain Tehran’s service categories. The local operational choices need their own evidence.

---

### 3.20 Outdoor Walking Speeds of Apparently Healthy Adults — Murtagh et al. (2021)
File: `s40279-020-01351-3.pdf`

- **Question and method.** This systematic review and random-effects meta-analysis distinguishes outdoor pace instructions and describes speed, cadence and exercise intensity. Four databases were searched through March 2019. It includes 35 studies and 14,015 ambulatory, community-dwelling, apparently healthy adults across multiple outdoor settings and protocols.
- **Findings.** Pooled speeds for slow, usual, medium, fast and maximal conditions were 0.82, 1.31, 1.47, 1.72 and 1.62 m/s, respectively. These categories pool different study groups; the ordering of fast and maximal averages cannot be read as a within-person ordering. The usual category used 111 study groups and 13,609 participants, with a 95% confidence interval for the mean of 1.27–1.35 m/s and `I² = 99.30%`. Slow walking was represented by nine groups and 201 participants (§3.2; Table 3, p. 135).
- **Thesis relevance: High.** Cite as a benchmark for usual outdoor speed in a comparable adult persona (1.31 m/s → 1,179 m in 15 minutes). Heterogeneity, uneven reporting of study populations and different recording conditions limit transfer of the pooled mean. The confidence interval does not measure between-person variation (§4.1). [DOI](https://doi.org/10.1007/s40279-020-01351-3)

### 3.21 Assessing Spatial Equity in Older Adults’ Walking Accessibility to Healthcare Facilities — Liu et al. (2026)
File: `liu-et-al-2026-assessing-spatial-equity-in-older-adults-walking-accessibility-to-healthcare-facilities-a-case-study-of.pdf`

- **Question and method.** The Shanghai study asks how walking speed, time threshold and facility type affect access and equity for ages 60–69, 70–79 and 80+. It uses populated 100 m grid centroids, a pedestrian network, hospital and pharmacy POIs, Gaussian time decay and thresholds from 5 to 30 minutes. Step 1 uses total-population demand and common-population travel times. Step 2 uses 1.29, 1.20 and 0.96 m/s for the three age groups, based on gait norms cited by the authors. Hospital supply uses relative tier weights of 1, 5 and 25, informed by minimum bed requirements for each tier. These are proxies, expressed as relative units. Pharmacies receive equal unit supply. The analysis uses population-weighted Gini, local block-constrained permutation, spatial block subsampling and a common-speed counterfactual (pp. 6–10).
- **Findings.** The 80+ group had the lowest coverage and highest inequality under age-specific assumptions. For the six hospital/pharmacy–threshold combinations compared in Figure 9, the 80+ coverage gap was roughly 5.4–11.6 percentage points for hospitals and 6.4–8.3 for pharmacies. Assigning all groups 1.29 m/s reduced the gap to around zero or slightly reversed it (pp. 15–16).
- **Thesis relevance: Core.** Use the common-speed counterfactual to test the contribution of the speed parameter and the two-step setup as one example of shared competition if 2SFCA is retained. The weights and speeds are study inputs. Normative source populations, gridded population and the simplified pedestrian network constrain transfer of the numerical values (pp. 17–18). [DOI](https://doi.org/10.1177/27541231261504109)

### 3.22 Pedestrian Walking Speed Analysis — Giannoulaki and Christoforou (2024)
File: `sustainability-16-04813.pdf`

- **Question and method.** This systematic review classifies determinants of pedestrian speed into flow characteristics, pedestrian attributes, layout, ambient conditions and behaviour. The authors searched Scopus in May 2022 and retained 96 studies after full-text review. They synthesize observational and experimental results and compare measured effects across settings (§§2–3).
- **Findings.** Higher pedestrian density generally accompanies lower speed. Age effects commonly follow a rise and subsequent decline, with variation by setting and measurement method. Phone tasks and walking in groups often slow people down. The evidence on carrying baggage is context-dependent; observation site, protocol and environmental conditions contribute to variability (Tables 1, 3, 4 and 6; §4).
- **Thesis relevance: High.** Use the review to identify relevant questionnaire attributes, contextual limitations and study designs when selecting evidence. Its clinical and disability exclusions, single database and cross-setting heterogeneity restrict use as a universal correction table. [DOI](https://doi.org/10.3390/su16114813)

### 3.23 Mapping Perceived and Actual Walking Speed During Overground Locomotion — De Bartolo et al. (2026)
File: `s00426-026-02424-0.pdf`

- **Question and method.** Fifty-four apparently healthy adults completed two short overground experiments with inertial sensors and a 0–100 self-rating after each trial. The first experiment instructed slow, comfortable and fast walking. In the second, participants produced a self-defined five-level continuum. The analysis retained 756 trial observations and used mixed-effects models for repeated trials.
- **Findings.** Perceived and measured speeds increased in order within both experiments and were strongly associated. Across protocols, the self-defined intermediate speed was 0.175 m/s faster on average than instructed comfortable walking. Self-defined slow was 0.243 m/s faster than instructed slow, and self-defined fast was 0.321 m/s slower than instructed fast (Figure 3, p. 10).
- **Thesis relevance: High.** Use to interpret subjective pace labels in the questionnaire, if available, and to document the wording and test conditions of reference studies. The convenience sample skewed young, walked a short course during one session and provides no normative conversion from survey labels to sustained outdoor speed (p. 16). [DOI](https://doi.org/10.1007/s00426-026-02424-0)

### 3.24 Walking Capacity and Daily Movement Behaviours After Ischemic Stroke — Ezeugwa et al. (2027 issue; ©2026)
File: `Physiotherapy Res Intl - 2026 - Ezeugwa - Walking Capacity and Daily Movement Behaviours After Ischemic Stroke  A Potential.pdf`

- **Question and method.** The Canadian cross-sectional study compares 19 acute and 25 subacute ambulatory adults with ischemic stroke. It combines 24-hour activPAL monitoring, a six-minute walk, a timed up-and-go test and a 10 m usual-pace walk with the central 6 m timed across three trials (§§2.1–2.5).
- **Findings.** Mean short-test speed was 0.71 m/s (SD 0.28) in the acute and 0.89 m/s (SD 0.24) in the subacute group (`p = .03`). Six-minute walking distance and measured daily movement behaviours showed no statistically significant between-group differences, and both groups spent about 12 hours a day sedentary. Speed was the only capacity measure associated with daily movement outcomes; after exploratory severity adjustment, the sedentary-time association persisted in both groups (§3; Tables 2–3).
- **Thesis relevance: Supporting.** Use in limitations to distinguish functional test capacity from movement or access realised in daily life. These are selected ambulatory clinical groups from different care settings. The small cross-sectional sample and exploratory tests limit inference and application to broader personas (p. 7). The PDF is assigned to volume 32 (2027); its filename and copyright refer to 2026. [DOI](https://doi.org/10.1002/pri.70372)

### 3.25 Developmental Trajectory of Gait Speed — Kaul (2025)
File: `Volume II.pdf`

- **Question and method.** This is the gait-speed contribution on proceedings pp. 202–212 (PDF pp. 218–228), within the 337-page ICEGMICL volume. It reports random-effects pooling for comfortable and maximum gait pace, and polynomial modelling of age patterns. The chapter reports 127 studies, 24,583 participants aged 3–97, and walkways from 3 to 30 m, most commonly 6–10 m (§§2–3).
- **Findings.** The reported comfortable means rise from 0.83 m/s at ages 3–5 to 1.39 at ages 18–29, then fall to 1.15 at ages 65–74, 1.00 at 75–84 and 0.82 at 85+. The article reports age-related variation and moderate to high between-study heterogeneity (Table 1, pp. 207–209; §3.2).
- **Thesis relevance: Supporting.** Use as a route to age-stratified literature, especially for children and older groups. The inclusion wording in §2.1 describes healthy adults while the results include children; the supplementary study-level material described in the chapter is not bundled here. Together with short test lengths, this limits using the estimates directly as Tehran route speeds. [Proceedings chapter](../papers/Volume%20II.pdf#page=218)

### 3.26 Spatial Network Analysis of Pedestrian Accessibility to Emergency Assembly Areas — Ozturk and Akgol (2026)
File: `proceding12-gis.pdf`

- **Question and method.** The Ortahisar, Trabzon case models pedestrian access to the nearest emergency assembly area on an OSM-derived network. It allocates neighborhood population to 18,508 building origins using footprint proportions and compares walking assumptions of 1.2, 1.0 and 0.8 m/s (Tables 1–2; pp. 290–291).
- **Findings.** Of 288,723 represented residents, 286,905 were assigned to a reachable assembly area without a time limit. Measured as a proportion of all represented residents, 15-minute coverage was 84.38%, 78.68% and 70.24% at the three speeds; 10-minute coverage was 70.24%, 63.34% and 52.12%. Demand allocation among assembly areas was uneven (§6).
- **Thesis relevance: High.** Use the same-geography scenario design and fixed denominator when reporting how slower movement changes network coverage. The chosen values are assumptions for emergency access, and footprint allocation redistributes known totals within neighborhoods. It offers no direct calibration of routine Tehran walking speed or citywide population totals. [Proceedings paper](../papers/proceding12-gis.pdf)

### 3.27 Spatial Inequalities and Multiservice Deficits in Urban Pedestrian Accessibility — Navarro-García et al. (2026)
File: `urbansci-10-00675.pdf`

- **Question and method.** The Peru study compares access to education, primary care, food markets and parks in an agglomeration of three cities. For 1,030 unweighted spatial units, it computes nearest-service network distance with edge projection plus approximate access/egress connectors, classifies coverage at 5, 10 and 15 minutes, counts inaccessible service categories and tests spatial clustering. Its primary walking-speed scenario is 5 km/h, with 4 and 6 km/h for sensitivity (§§3.5–3.8).
- **Findings.** At the primary speed and 15 minutes, coverage was 55.05% for basic education, 27.57% for primary care, 21.07% for parks and 20.10% for food markets. About 68.54% of spatial units missed at least three categories; global Moran’s I was 0.898. At 4 and 6 km/h, primary-care coverage was 22.23% and 34.56% (§4.5, Figure 7). Comparing progressively smaller urban boundaries raised percentages partly by excluding peripheral origins; the resolution comparison used a common footprint.
- **Thesis relevance: High.** Use its controlled scenario comparisons, transparent denominator and network connections as precedents when auditing sensitivity around the 15-minute cutoff. Its estimated times reflect uniform-speed assumptions and its unweighted units describe spatial coverage. Population coverage and persona-specific speeds in Tehran require corresponding data and assumptions (§6). [DOI](https://doi.org/10.3390/urbansci10110675)

### 3.28 Geospatial Modeling of Healthcare Accessibility in Ethiopia — Engda et al. (2026)
File: `s12982-026-03139-8.pdf`

- **Question and method.** A nationwide AccessMod analysis models access to 28,290 georeferenced public and private health facilities on 90 m friction grids. It contrasts walking and multimodal travel at 60 and 120 minutes and compares catchment demand with service norms. Model walking speeds vary by land cover from 1 km/h over wetlands to 5 km/h on roads; the primary road assumption is 5 km/h and the paper discusses a lower 3.5–4 km/h range in difficult conditions (Tables 1–2; p. 10).
- **Findings.** Under walking-only conditions, 29% of people were beyond two hours from government facilities and 19% when private facilities were included. A separate emergency threshold found 51% beyond 60 minutes on foot. The analysis shows geographic variation and discusses seasonal, input-data and mobility constraints (Abstract; §5).
- **Thesis relevance: Supporting.** Use to document why a route-surface speed model needs locally relevant terrain, network and validation data and how modelled speeds should be reported. National raster travel times at 60/120 minutes and assumed road speeds have limited applicability to Tehran’s 15-minute persona calibration. [DOI](https://doi.org/10.1186/s12982-026-03139-8)

### 3.29 Urban Pedestrian Heat Adaptation for Sustainable Urban Design — Li et al. (2026)
File: `sustainability-18-11922.pdf`

- **Question and method.** The review organizes 83 studies (80 from the database screen and three added during editorial assessment) by environmental exposure, human thermal state and behavioural response. Studies use field observation, environmental modelling, spatial analyses and simulation (§§2–3).
- **Findings.** Heat exposure and comfort were studied more systematically than linked individual behaviour. Three studies obtained thermal-state and behaviour-related information from the same participants. One paired video-recorded walking speed with subsequent thermal ratings, and two used self-reported activity. None established that a measured individual thermal state preceded the behavioural decision. The proposed feedback model requires validation (p. 14; §§4.4 and 5).
- **Thesis relevance: Supporting.** Document heat and shade as conditional influences on walking. This review supplies no transferable correction factor for Tehran’s personas. A heat-sensitive speed scenario would need relevant route-level exposure and paired behavioural evidence. [DOI](https://doi.org/10.3390/su182311922)

---

### 3.30 Evaluation of Factors Affecting Pedestrian Walking Speed in Pedestrianized Areas — Shirani et al. (2024)
File: `10.22119_ijte.2024.469042.1670.pdf`

- **Question and method.** The authors study how observed speeds in two busy Tehran pedestrian corridors vary with weather and pedestrian characteristics. Video was taken during peak activity periods along the Tajrish Square–Shariati Street route and on Panzdah-e-Khordad Street over three months in 2019. The analysis used 5,805 speed observations, 4,935 in normal weather and 870 in rain. Age and weight categories were assigned from appearance and were unavailable for the rainy-weather comparison. The authors report descriptive statistics and independent-sample comparisons (pp. 1824–1830, Tables 1–5).
- **Findings.** For all observations in normal weather, mean speed was **1.09 m/s** and the 15th-percentile speed (V15) was **0.79 m/s**. The aggregate rainy-weather values in the abstract were 1.12 and 0.99 m/s, respectively (p. 1821; Figure 3 and discussion, p. 1828). The paper reports no statistically significant umbrella comparison within either sex in Table 5. The site mix differs by weather: 712 of the 870 rain observations came from Panzdah-e-Khordad, as did 2,352 of 4,935 normal-weather observations. These group-level observations do not isolate a causal weather effect.
- **Evidence limits.** Table 3 compares males and females within apparent age and weight categories. It gives no subgroup speed means or sample sizes and no direct young–middle-aged contrast. The text identifies teenagers as under 20 but gives no usable numeric cutoff between young and middle-aged. Some entries disagree with their significance labels at the stated 5% threshold, for example `p = .061` marked significant for thin middle-aged pedestrians and `p = .000` marked non-significant for thin older pedestrians. The reported `T = 1.312` and `p = .000` for the male rain comparison in Table 4 are also inconsistent under the stated test. Treat these inferential entries cautiously (pp. 1829–1830).
- **Thesis relevance: Core.** This is a local observational reference for busy urban pedestrian corridors. At constant speed, the normal-weather mean and V15 give **981 m** and **711 m** as comparison scenarios for a 15-minute network analysis. They describe the sampled corridors and observation periods. The paper cannot calibrate separate 18–25 and 30–45 persona speeds, or establish that either group walks faster than the other in Tehran. [Full text](../papers/10.22119_ijte.2024.469042.1670.pdf) · [DOI](https://doi.org/10.22119/ijte.2024.469042.1670)

---

### 3.31 The Effect of Distance Intervals on Walking Likelihood in Different Trip Purposes — Macioszek et al. (2022)

File: `sustainability-14-03406.pdf`

- **Question and data.** The Qazvin study examines how walking versus other modes varies with trip distance, age, trip purpose and other characteristics. A revealed-preference household travel survey covered 9,938 households and 29,840 individuals across 113 traffic analysis zones. The cleaned modelling sample contains 14,463 trip observations, 10,000 mandatory and 4,463 discretionary. Table 1 reports 22.0% walking in the mandatory sample and 31.7% in the discretionary sample. These are shares within each trip group (§3).
- **Method.** The authors estimate a separate binary logit for each purpose group. Distance is the shortest path between the origin and destination zone centroids. They use seven distance bands, with trips below 0.25 mi (about 400 m) as the reference. The models include age-by-distance interactions and controls such as time of day, driver licensing and built-environment variables (§§3–4, Table 4).
- **Findings.** The main distance coefficients become increasingly negative. Table 4 reports marginal effects relative to the reference band of −3.31 and −7.10 percentage points for mandatory and discretionary trips, respectively, in the roughly 400–800 m band. For roughly 800–1,200 m, the effects are −11.03 and −10.23 percentage points. Several age interactions change sign between trip purposes. The distance penalty is generally larger for discretionary trips, with the 800–1,200 m band an exception in the main effects (§§4.3–4.4).
- **Thesis relevance: High.** Iranian behavioural evidence for the direction of decay and variation by trip purpose and age. The models predict walking-mode choice for trips with an observed destination, conditional on covariates. Their distance-band effects are not time-based weights for possible destinations in Tehran. The under-400 m reference band also leaves within-band variation unidentified. Cite for interpretation and for testing the sensitivity of a shared decay rule across service groups. [DOI](https://doi.org/10.3390/su14063406)

### 3.32 Walkability Measurement of 15-Minute Community Life Circle in Shanghai — Yang et al. (2023)

File: `land-12-00153.pdf`

- **Question and data.** The study maps residential-community walkability and coverage of 14 facility types in Shanghai, then examines the spatial association between walkability and population density across 16 districts. It uses AutoNavi community and service POIs, the street network and block lengths, and yearbook population density (§§2.1–2.2).
- **Method.** An ArcGIS network OD matrix uses a 1,200 m cutoff at an assumed 80 m/min. The authors assign full weight through five minutes and describe a Gaussian-shaped decline to zero at 15 minutes. Equation 1 gives the piecewise expression and fixes the Gaussian centre at five minutes. It leaves the offset, amplitude and spread without numeric values in the methods, so the exact intermediate weights cannot be recovered from the expression and endpoints alone. The paper adjusts community Walk Scores for intersections and block lengths, then divides the overall score by the observed community maximum to express it on a 0–100 scale. A separate binary indicator measures whether at least one facility of each type is within the network cutoff (§2.2.1, eq. 1; §2.2.2).
- **Findings.** Higher scores cluster centrally and lower scores are common in the periphery. Bus stops and commercial services generally have better coverage. Parks and primary or middle schools have lower coverage. The authors report a positive spatial association between population density and walkability (§§3–4).
- **Thesis relevance: Core.** Direct precedent for a short-trip plateau followed by decay and for normalization by an observed city maximum. Shanghai normalizes an overall Walk Score. Tehran’s decision D-12 sets a separate maximum for each service before applying persona weights. Treat five minutes and the Gaussian form as design precedents. The article does not calibrate those values for Tehran or provide a complete numerical curve to transfer. [DOI](https://doi.org/10.3390/land12010153)

### 3.33 The influence of the impedance function on gravity-based pedestrian accessibility measures — Vale & Pereira (2017)

File: `0265813516641685.pdf`

- **Question and data.** The Santarém, Portugal, study asks how the form and parameters of a pedestrian impedance function affect gravity-based access. It calculates network distances from 6,841 building origins to 51 schools. Building positions were adjusted to entrances and nonwalking street segments were removed from the routing network. The study treats schools as a single destination class (§§Material and methods, Discussion and conclusion).
- **Method.** The authors compare 20 measures: inverse power, exponential, Gaussian, cumulative opportunities and cumulative–Gaussian, with four parameterizations per family. Their cumulative–Gaussian gives a weight of 1 through distance $a$ and $\exp[-(d-a)^2/v]$ beyond it. They set $a$ to 200 or 400 m and choose $v$ by setting the point of half weight 200 or 300 m farther. The authors choose these parameters as contrasting scenarios. They suggest time as a preferable cost unit when modelling perceived closeness (eq. 2, Table 2, and Material and methods).
- **Findings.** Ranks agreed more closely than normalized values. High and low accessibility locations generally persisted, whereas origins around 200–400 m from the nearest school were most sensitive. Effective range, where the curve is zero or nearly zero, separated the results more than the functional shape. The cumulative–Gaussian was comparatively stable under the parameter variations and represents an initial range of equal weight (Fig. 6 and Discussion and conclusion).
- **Thesis relevance: Core.** Use the two-anchor parameterization as a reproducible candidate for Tehran and examine sensitivity of both relative scores and ranks. The Portuguese anchors are modelling scenarios for one city and school access. The point at which the continuous tail is small is distinct from Tehran’s explicit 15-minute cutoff. [DOI](https://doi.org/10.1177/0265813516641685)

### 3.34 Impact of built environment on walking in the case of Tehran, Iran — Ahmadipour et al. (2021)

File: `J.JTH.2021.101083.pdf`

- **Question and data.** The study uses Tehran’s 2014 origin–destination survey and a 24-hour travel diary to study home-based shopping and recreation. The sample consists of 743 residents in districts 5 and 12, 70% from district 5. Table 1 reports a mean walking trip distance of 0.81 km and a standard deviation of 0.69 km. The text reports about 54% walking in the sample; Table 2 lists 331 zero observations among 743, which would imply about 55.5% nonzero if calculated on the same base. Retain the descriptive figure as reported rather than treating it as an exact estimate (§§2.2–2.3, Tables 1–2).
- **Method.** A two-stage Heckman selection model uses a binary probit for walking versus other modes and a linear distance model for trips made on foot. Trip distances use the network distance from Google Maps. Some built-environment variables are measured in a 0.81 km circular buffer around the residence. This buffer has a different role from the observed trip-distance mean and a potential accessibility cutoff (§§2.2–2.4).
- **Findings.** The model reports a negative correlation between unobserved factors in the choice and distance stages ($\rho=-0.25$). Longer distance to the nearest gym and high parking supply at trip destinations are associated with lower walking choice. Residential density and commercial density are positively associated with walking distance. Mixed land use has a positive distance coefficient, but its $p=0.13$ in Table 2. The study also shows that being at least 50 years old is positively associated with mode choice for these trips, a result about observed walking behaviour in the sample (§§3–4, Table 2).
- **Thesis relevance: High.** Direct Tehran evidence for interpretation of travel behaviour and local limitations. The reported mean is an observed trip-length statistic from two districts and two trip purposes. It does not identify a maximum acceptable time, a half-weight point, or a curve for all 26 services. Distinguish associations with walking choice and distance from walking speed and the prospective accessibility of destinations. [DOI](https://doi.org/10.1016/j.jth.2021.101083)

### 3.35 The approaches to measuring the potential spatial access to urban health services revisited — Apparicio et al. (2017)

File: `s12942-017-0105-9.pdf`

- **Question and method.** In metropolitan Montréal the study compares six distance types (including shortest walking-network time), 14 access measures and four ways to represent census tracts. The four use the tract centroid, or population-weighted averages of accessibility calculated from dissemination areas, blocks, and block origins adjusted with a land-use map. The last is the study reference. The authors calculate access to 535 health facilities and present the detailed comparisons for hospitals (Tables 3, 6 and 7).
- **Findings.** Compared with the fine-origin reference, the absolute difference in time on foot to the closest hospital has a median of 1.61 minutes, a mean of 4.17 minutes and a 90th percentile of 10.22 minutes. For the count of hospitals within a 10-minute walk, Spearman correlation between the tract-centroid and reference methods is 0.740. High agreement on some metrics coexists with sizable errors for particular tracts or short-range counts (Tables 6–7).
- **Thesis relevance: Core.** Direct design for the Tehran origin sensitivity comparison. Compare continuous score differences and short-threshold coverage locally, alongside rank agreement. The Montréal measurements do not calibrate Tehran error, and the study reference is a finer model rather than observed ground truth. [DOI](https://doi.org/10.1186/s12942-017-0105-9)

### 3.36 Measuring neighbourhood spatial accessibility to urban amenities: does aggregation error matter? — Hewko et al. (2002)

File: `hewko2002.pdf`

- **Question and method.** For 199 Edmonton neighborhoods, compare Euclidean distance to the nearest facility using the geometric centroid, a population-weighted mean center, and the population-weighted mean of distances from 18,396 postal-code points. The last is the study benchmark. The analysis covers 301 playgrounds, 132 community halls and 19 leisure centres, and compares ranks and local spatial patterns (§§4–5).
- **Findings.** Origin choice changed rankings and local spatial clusters for playgrounds, changed fewer results for community halls, and produced little change for leisure centres. One population-weighted point still missed part of the playground pattern.
- **Thesis relevance: Core.** Test origin sensitivity by service and prioritize local amenities. A population-weighted centroid remains a one-point model, distinct from a population-weighted average of fine-origin scores. The distance is straight-line and the measure is nearest facility. The size of the effects cannot be transferred to Tehran's network-based decayed index. [DOI](https://doi.org/10.1068/a34171)

### 3.37 Comparative Framework for Multi-Modal Accessibility Assessment Within the 15-Minute City Concept — Bahale et al. (2025)

File: `ijgi-14-00479-v4.pdf`

- **Question and method.** For Ward 60 in Kalyan Dombivli, India, the study compares park and playground accessibility using QGIS, OSMnx and space syntax. Routing uses centroids of 25 m and 100 m square cells, with 253 and 18 origins respectively. The design includes multiple modes and a destination study extent of 1,200 m around the ward centre (§§2.2–2.3.8, Table 2).
- **Findings.** The two scales show similar broad walking patterns in the reported maps. Details vary with the origin spacing and how origins connect to the road network. A coarse grid can miss route variation represented in the fine grid (§3, Figs. 8 and 10–13; §5).
- **Thesis relevance: High.** A practical precedent for comparing two origin resolutions with OSMnx and treating the connection rule as a separate source of differences. One small ward, one destination family and a distinct multimodal setup provide no basis for a universal Tehran grid size. [DOI](https://doi.org/10.3390/ijgi14120479)

## Method comparison for Tehran

For a fixed origin, service category and walking-speed scenario, all four measures share a pedestrian network, routable origins, eligible service locations and a rule for calculating route costs. The 15-minute threshold is a time budget. Its corresponding distance varies with the assumed speed. The extra data and interpretations differ by measure. If routing stops at minute 15, record destinations beyond the search as outside the threshold. Establishing disconnection or an exact longer travel time requires checking beyond that search.

| Measure | What it measures | Additional inputs | Spatial-equity claim it supports |
|---|---|---|---|
| Time to the nearest service | Minimum walk time in minutes. Compare with 15 minutes to identify whether there is at least one reachable option. | Category eligibility and a routing horizon long enough to return any exact times reported beyond 15 minutes. | Identify places or persona scenarios with longer minimum trips or without minimum coverage. A single destination can meet the coverage criterion regardless of its alternatives or capacity. Olivari et al. (2023), §3.5; Navarro-García et al. (2026), §3.27. |
| Cumulative opportunities | How many distinct destinations in a category are reachable in 15 minutes. A separate variety measure counts categories with at least one reachable option. | A consistent rule for identifying and deduplicating facilities. Each in-range destination contributes one count. | Identify where residents would face fewer potential alternatives or fewer types of service. Treat counts as potential choices and interpret a zero as a deficit under the modelled threshold. Vale & Lopes (2023), §3.9; Guzman et al. (2024), §3.1; Plaza-Herrera & Mercadé-Aloy (2025), §2, paper 1. |
| Decayed opportunities | Sum across reachable options, giving closer ones more weight. A unit destination weight yields a weighted opportunity count. Decay of the nearest destination alone remains a proximity measure. | A decay function and documented parameters in the corresponding time or distance units. Optional capacity or quality weights require separate evidence. | Identify where the set of opportunities is collectively harder to reach, even where raw counts tie. A unit-weight sum describes proximity-weighted choice. The result depends on the assumed decay and still changes at a hard cutoff. Murgante & Annunziata (2025), §2, paper 4; Albashir et al. (2024), §3.13; Luo & Wang (2003), §3.17. |
| Two-step floating catchment area (2SFCA) | First, divide each facility’s supply by the potential demand reachable around it; second, sum accessible supply-to-demand ratios for each origin. Decay may enter one or both steps depending on the formulation. | Service-specific supply and demand populations geocoded to origins. Define capacity units, eligible demand, catchments and competition across origin and facility boundaries. | Compare modelled potential capacity per person under shared demand, including differences hidden by equal travel times or facility counts. The calculation does not observe actual utilisation, congestion or waiting times. With unit capacity, interpret the output as potential facilities per person. Luo & Wang (2003), §3.17; Liu et al. (2026), §3.21. |

The publisher abstract of Weng et al. (2019) identifies Shanghai as the case and an adapted Walk Score as the basis for measurement. The full text was unavailable for this check, so the specific decay form and the provenance of the current Tehran coefficient are not inferred from that source. [Publisher abstract](https://doi.org/10.1016/j.jth.2019.05.005)

### Decay functions for the Tehran index

Searches of the text layers of the 45 local PDFs were followed by a check of the relevant method sections and equations. The studies give several explicit rules, with different empirical foundations.

| Study | Applied decay and parameter choice | Relevance to Tehran |
|---|---|---|
| Murgante & Annunziata (2025), pp. 14–16 and Table 3 | Attraction Reach sums the unit opportunities within the network radius, with linear weight $1-d/R$. The weight is zero at the radius. The 1,200 m radius represents 20 minutes at 3.6 km/h. The rule uses the specified radius to set the slope. | The closest precedent in the local library for summing multiple walking opportunities with a cutoff. Applying the same structure to a 15-minute time budget gives weights 0.67, 0.33 and 0 at 5, 10 and 15 minutes. [DOI](https://doi.org/10.4018/IJEPR.371757) |
| Albashir et al. (2024), §3.3 and published v1 code | The paper says exponential. Both published implementations use the inverse power $t^{-0.08}$ on 0–15 minute search classes for the nearest amenity in each category, with $f(0)=1$. At 15 minutes the applied weight is 0.805; a missing category scores zero. | Time-based proximity precedent. The paper and code describe different functional forms. [Paper](https://doi.org/10.5281/zenodo.14231533) · [QGIS code](https://zenodo.org/records/14231353) · [Notebook](https://zenodo.org/records/14231427) |
| Liu et al. (2026), p. 8 | Gaussian on network walking time inside the catchment, with $σ=T/3$ specified by the authors. At a 15-minute threshold, $σ=5$ minutes gives weights of about 0.61, 0.14 and 0.01 at 5, 10 and 15 minutes. | A fully specified rule in a shared-demand 2SFCA healthcare application. The paper treats alternatives to its fixed decay as a sensitivity issue. [DOI](https://doi.org/10.1177/27541231261504109) |
| Luo & Wang (2003), §3 | Compare power friction parameters in the gravity model using Chicago road travel times. Their original 2SFCA gives equal weights within the catchment. | Precedent for showing how the friction choice affects accessibility results. The driving parameters apply to a different scale and mode. [DOI](https://doi.org/10.1068/b29120) |

Plaza-Herrera and Mercadé-Aloy (2025) and Mouratidis (2026) discuss decay as a possible extension and use threshold-based reachability for the calculations reviewed here. Vale and Lopes (2023) point to cumulative Gaussian impedance as an alternative to their threshold counts; the source they cite is Vale and Pereira (2017). Duncan et al. (2011) describe a historical Walk Score decay without deriving a coefficient from walking data.

Yang et al. (2023), §3.32, add a five-minute full-weight plateau with a Gaussian-shaped decline toward 15 minutes. This shows a concrete alternative to discounting from the first minute. The unreported Gaussian coefficients prevent an exact numerical comparison. Macioszek et al. (2022), §3.31, provide Iranian evidence of a general distance penalty and differences by trip purpose. Their distance-band models do not identify a continuous time-decay function for Tehran. A linear decline from minute 0 and a five-minute plateau followed by decline remain defensible design options to compare. Either design can be stated independently of the normalization by Tehran’s maximum.

Vale & Pereira (2017), §3.33, give an explicit way to set the slope after the full-weight range. In time units let $a$ be the end of full weight and $h>a$ the travel time at which weight is 0.5. Above $a$, the equivalent expression is $2^{-((t-a)/(h-a))^2}$. The 15-minute eligibility limit applies separately and this tail has positive weight at 15. The comparable calculations should document behaviour near the cutoff and distinguish changes in raw opportunity sums, gaps to the Tehran reference and neighborhood ranks. Ahmadipour et al. (2021), §3.34, provide a local mean trip distance for shopping and recreation, with no observed tolerance curve. Neither $a$ nor $h$ follows from that mean.

**External source awaiting addition to the repository.** Ariza-Álvarez et al. (2021), _Comparing walking accessibility variations between groceries and other retail activities for seniors_. Section 3.2 derives 12 stated time-willingness curves across four subgroups and three retail types, and §3.3 uses negative exponential decay in the accessibility calculation. The approach illustrates the type of data needed for behavioral calibration. The Tehran questionnaire asks about the importance of proximity and does not record acceptable walking times. [University of Zaragoza PDF](https://zaguan.unizar.es/record/99389/files/texto_completo.pdf#page=1) · [DOI](https://doi.org/10.1016/j.retrec.2019.100745) · [Questionnaire analysis](QUESTIONNAIRE_ANALYSIS.md)

The implemented Tehran function gives full weight through five minutes, declines linearly to one-third at minute 15, and excludes later destinations (D-13). The one-third boundary weight is a design choice. If the questionnaire measured acceptable walking times, those responses could inform a behavioral comparison.

#### Weight and threshold inventory

Weights below are destination or route-impedance weights prior to any category weighting or normalization. Full-weight range, half-weight point, threshold for inclusion, and zero-weight point are recorded independently. Rounded values are calculated from the original rule unless stated otherwise.

| Source and rule | Full weight / half weight | End of reach or zero weight |
|---|---|---|
| Murgante & Annunziata, Cagliari, linear | 1 only at zero travel distance; 0.75 at 5 min, 0.50 at 10, 0.25 at 15. The minutes use the article's 3.6 km/h. | Exactly 0 at 1,200 m, equivalent to 20 min. |
| Yang et al., Shanghai, Gaussian-shaped decline | 1 through 5 min; intermediate weights and half-weight point cannot be recovered because the equation's offset, amplitude and spread are unspecified. | Described as reaching 0 at 15 min, equivalent to 1,200 m at 80 m/min. |
| Liu et al., Shanghai healthcare, time Gaussian | Weight is 1 at 0. The function uses $\sigma=T/3$ and tests caps $T=5$ through 30 min at one-minute intervals. For $T=15$ min, half weight at about 5.89 min, with weights 0.607 at 5 and 0.135 at 10. | At each cap the weight is $\exp(-4.5)\approx 0.011$. Trips beyond the cap are excluded. |
| Albashir et al., QGIS and notebook v1, inverse power | 1 in minute classes 0 and 1; approximately 0.879 at 5, 0.832 at 10, 0.805 at 15. The lowest in-range weight exceeds 0.5. | The search ends at minute 15. A category without a facility in that search gets zero. |
| Vale & Pereira, Santarém, cumulative–Gaussian | Four scenario pairs (full-weight range; half-weight distance) in network metres: (200; 400), (200; 500), (400; 600), (400; 700). | The continuous tail approaches zero. The equation has no separate finite cutoff for this family. |
| Vale & Pereira, four other families (Table 2) | Cumulative: full weight through 400, 600, 800 or 1,000 m, depending on scenario. Pure Gaussian: half weight at 100, 200, 300 or 400 m. Exponential: nominal target weights 0.50, 0.375, 0.25 or 0.125 at 200 m. Inverse power: nominal target weights 0.25, 0.125, 0.062 or 0.031 at 50 m. The target weights are the criteria as printed. | Cumulative counts are zero beyond the respective cap. Other functions decline continuously. |
| Walk Score, official method; Duncan et al. historical validation | Current public method assigns maximum points through 5 min (about 0.25 mi as described). The public summary does not give the intermediate weights. | No points beyond a 30-minute walk. [Official method](https://www.walkscore.com/methodology.shtml) |
| Olivari et al., NEXI-Global | At the aggregate scale, 100 represents all categories within 15 min. The inputs are closest amenity times by category, and 5 km/h implies 1,250 m in 15 min. | An aggregate score of 0 represents no category within 30 min. These are endpoint meanings of a composite proximity score. |
| Luo & Wang, original 2SFCA and comparator | Original 2SFCA uses unit weights within each of seven road travel-time cutoffs, from 20 to 50 min in 5-min steps. A separate inverse-power gravity model tests exponents from 1.0 to 2.2 in steps of 0.2. | Trips beyond the selected 2SFCA cutoff are excluded. These travel times are for driving. |

Several other studies use distance or time thresholds for different purposes:

- **Vale & Lopes (2023)** count all in-range opportunities with equal weights up to 15 minutes. Their three assumed speeds give limits of 630, 810 and 990 m. **Plaza-Herrera & Mercadé-Aloy (2025)** also use a binary 15-minute test for each service before the quality calculation, with age-dependent ranges of 675, 1,000, 1,125 and 1,250 m. Their quality scale concerns the number of reachable amenities (or area for green space), not a route weight.
- **Ferrer-Ortiz et al. (2022)** give each indicator its own 5-, 10- or 15-minute yes/no coverage rule. **Navarro-García et al. (2026)** compare nearest-service coverage at 5, 10 and 15 minutes. **Mouratidis (2026)** counts groceries within 15 minutes / 850 m and sums transit departures at stops within 10 minutes / 565 m. These limits classify or count in-range opportunities at equal weights.
- **Macioszek et al. (2022), Qazvin**, use roughly 400 m distance bands. The reference is below 400 m, followed by roughly 400–800, 800–1,200, 1,200–1,600, 1,600–2,000, 2,000–2,400 and above 2,400 m. Table 4 reports changes in probability of choosing to walk, not opportunity weights. **Ahmadipour et al. (2021), Tehran**, report an observed 810 m mean with 690 m standard deviation and use an 810 m home buffer for some environment variables. Neither figure is a tolerance or weighting threshold.
- **Ariza-Álvarez et al. (2021), Granada**, ask for acceptable walking time in eight bands from under 5 to more than 60 min, with boundaries at 5, 10, 15, 20, 30, 45 and 60 min. These are questionnaire categories for fitting 12 group-by-retail willingness curves. The reported difference in the 20–30 min band for weekly retail does not set a common half-weight point. [Article and questionnaire](https://zaguan.unizar.es/record/99389/files/texto_completo.pdf#page=10)
- **Weng et al. (2019):** the publisher abstract establishes a 15-minute framework and adaptation of Walk Score. The original numerical anchors cannot be confirmed from that abstract. [Publisher](https://doi.org/10.1016/j.jth.2019.05.005)

### Routing origins and spatial reporting units

The origin used to calculate network travel time and the spatial unit used to report the result are separate choices. Assigning a centroid result to a polygon changes the presentation. It provides no additional observations within that polygon.

| Study and method section | Routing origin or coverage approach | Reporting unit and interpretation |
|---|---|---|
| Murgante & Annunziata (2025), p. 12, Representation of the Area of Interest | Geometric centroids of census tract polygons are origin points for network measures that include decay. | A tract is represented by its centroid. This is the closest precedent for the proposed Tehran calculation, although Tehran's supplied coordinates are representative points of unverified derivation. |
| Plaza-Herrera & Mercadé-Aloy (2025), §§2.2–2.4 | Centroids of 18,368 cadastral blocks. The network catchment is calculated at each origin for four age-group speeds. | Block accessibility and age-group coverage. Census tract population is distributed to blocks by the number of registered households. This adds detail by using smaller origin units. |
| Ferrer-Ortiz et al. (2022), §§3.2.2–3.2.3 | Network service areas are checked against residential cadastral parcel centroids. | The parcel indicators describe coverage at the representative point of each parcel. |
| Olivari et al. (2023), §3.1; Vale & Lopes (2023), Methods | Both calculate access at network nodes. | Olivari et al. average node-level proximity in the reporting area. Vale & Lopes assign each H3 cell the result of the node closest to its centroid. The latter is a single-node proxy at a fine spatial resolution. |
| Navarro-García et al. (2026), §§3–4 | One centroid per 250 m grid cell. Alternatives include 200 m and 500 m grids over a common extent. | Broad patterns were comparatively stable in the alternative resolutions, while local differences remained. The units are not population weighted. |
| Liu et al. (2026), Methods; Ozturk & Akgol (2026), Tables 1–2 and methods | Populated 100 m grid centroids in Shanghai and building-level origins in Trabzon, respectively. | Grid- or building-level access can be summarized for residents. The building-level study distributes known neighborhood population by building footprints rather than observing residents at individual addresses. |
| Mañago et al. (2025), §§2.4–3.2; Koljensic (2022), p. 106 | Network service-area polygons are generated around destinations and overlaid with reporting units. | Quezon City summarizes overlap into barangays. Amsterdam calculates the percentage of each 100 m cell covered. This is genuine area-based coverage. Its denominator is land area unless residential population is assigned separately. |

**Implications for Tehran.** Decision D-14 uses one representative point per neighborhood in the current calculation. The corresponding neighborhood polygon displays that point’s score. A multiple-origin sensitivity comparison remains open. Establish the provenance of the points and resolve the two Marzdaran records before interpreting one result per neighborhood. A polygon layer supports spatial joins and maps. If the intended result represents residents or within-neighborhood variation, compare the point-based baseline to several residential origins in a purposive set of neighborhoods with different sizes and network structures. Hold destinations, speeds and weights fixed. Compare per-service scores, rank changes and 15-minute coverage before deciding whether to extend the finer approach. With population known at small-area scale, aggregate the scores of fine origins with their population weights. An unweighted average of origin scores describes the sampled locations, while area overlap describes the share of land covered. Keep the 15-minute catchments network-based so that walking trips can cross neighborhood borders.

**Evidence for the origin comparison.** Apparicio et al. (§3.35) show that local errors and short-window opportunity counts can be sensitive even when global ranks agree. Hewko et al. (§3.36) show differences by service and distinguish a weighted center from a weighted mean of scores. Bahale et al. (§3.37) provide an example of checking grid resolution and network connection. In Tehran, compare an origin's raw category score against the aggregate of scores calculated from the selected fine origins. For a direct comparison, preserve destination, speed, weight and reference definitions. Check absolute differences and local changes in coverage and rank. If no fine-scale population is available, interpret the multiple-origin average as a spatial sample, with its denominator documented.

### Interpreting distribution and inequality

- **Across places.** Report the distribution of category scores, the share of origins outside the standard and the spatial concentration of deficits. A count of underserved neighborhoods weights neighborhoods equally. State the origin representation before drawing conclusions about larger areas or their residents. Navarro-García et al. (2026), §3.27; Vale & Lopes (2023), §3.9.
- **Across residents.** For any of the four scores, use official population counts as a separate reporting weight to estimate resident coverage or population-weighted inequality. Check the source, reference year, geographical match and resolution. A neighborhood population attached to its representative origin gives an estimate under that spatial assumption. Population in the first step of 2SFCA instead defines potential competition. Vale & Lopes (2023), §3.9; Plaza-Herrera & Mercadé-Aloy (2025), §2, paper 1; Liu et al. (2026), §3.21.
- **Across personas.** Compare speed and importance scenarios for the same origins. A claim about the proportion of actual residents of a given persona who are underserved also requires their spatial distribution. Use the same speed to isolate the effect of service preferences, or the same weights to isolate the effect of speed. Guzman et al. (2024), §3.1; Plaza-Herrera & Mercadé-Aloy (2025), §2, paper 1; Liu et al. (2026), §3.21.
- **Judgment about spatial justice.** Report who or which places fall short against an explicit minimum-access standard and how deficits are distributed. Assess conclusions in relation to that standard, data resolution and eligibility rules. Inequality or spatial clustering alone does not establish why a deficit exists. Navarro-García et al. (2026), §3.27; Vale & Lopes (2023), §3.9.

### Implications for the Tehran analysis

1. Use nearest-service time and 15-minute coverage by category as the common starting point for the 26 mapped categories. Show variety separately. Compare the count and the decayed count for the same facilities to test where the number and relative proximity of choices change the picture.
2. Hold the pedestrian network, origins, destinations, eligibility rules and speed scenarios constant across measures. Compare deficits and category-level rankings before any composite score or capping. When testing the effect of competition, also match the catchment, weighting function and facility supply across the decayed-opportunities and 2SFCA calculations.
3. Screen population and capacity for a complementary 2SFCA analysis of services with defensible data. Bed counts can measure bed supply where documented. A unit facility count or a floor-area proxy answers a different question unless its relation to the service capacity is established. Evaluate reporting weights separately from the decision to model competition.

The case studies provide precedents for Tehran’s choice of indicators. The locally specific contribution is to compare neighborhood access using walking speeds and service priorities for questionnaire-derived personas. The main implementation uses decayed opportunities with a common Tehran maximum per service. The reference speed, persona inputs and any complementary capacity-based analysis remain open. The corresponding thesis discussion is in [Chapters 2 and 3](../THESIS_REPORT.qmd). See the [priority sequence](open_items.md#6-priority-sequence) for the next steps.
