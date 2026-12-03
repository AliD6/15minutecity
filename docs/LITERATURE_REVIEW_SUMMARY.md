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
| Supply, demand, and competition | Luo & Wang (2003), §3.17 | Cite the two-step accessibility method underlying the model. |
| Walking speed | Plaza-Herrera & Mercadé-Aloy (2025), §2, paper 1 | Examine age-specific walking speeds as candidate evidence for assumptions by persona. |
| Persona design and mobility barriers | Pirinen (2022), §3.16 | Inform how the survey-derived personas and their mobility barriers are documented. |
| Demographic weighting and spatial patterns | Mañago et al. (2025), §2, paper 3 | Compare demographic weighting, reporting options, and spatial clustering. |
| Spatial inequality | European pedestrian accessibility comparison, §3.9 | Compare how inequality in 15-minute access is measured and reported. |

The initial ratings are based on the existing paper summaries and the current research design. Revisit them when a full-text check, a new paper, or a change in scope affects their usefulness. The shortlist identifies where to start reading. Specific parameters for Tehran still need evidence for their intended use.

---

## 1. Research context and main takeaway

The literature shows that the 15-minute city concept is not just about proximity; it is about whether daily needs are reachable on foot or by short active travel within a practical threshold. Most papers agree on three core ideas:

- Everyday urban services should be accessible within about 15 minutes on foot or by bike.
- Accessibility varies significantly by age, income, mobility, and location.
- A city can have nearby services but still be unequal if population pressure, service capacity, and spatial distribution are ignored.

Across the reviewed studies, the strongest patterns are:

1. Network-based accessibility measures are more realistic than Euclidean buffers.
2. Distance decay matters: services far away matter much less than nearby services.
3. Age-sensitive assessments show that elderly and vulnerable groups often face lower access.
4. Most studies still rely on service counts or simple coverage ratios, while fewer integrate supply-demand competition explicitly.
5. There is a clear research gap in combining OSM, network analysis, 2SFCA, MCDA weighting, and spatial equity in a single framework for Tehran.

This is the main methodological contribution of the current thesis.

---

## 2. Paper-by-paper summary

### 1) Inclusive 15-minute cities: An age-sensitive assessment of active accessibility in the metropolitan area of Barcelona
File: `1-s2.0-S0264275125003919-main.pdf`

- Main idea: The 15-minute city should be evaluated not only for the average resident, but for different age groups.
- Method: Active accessibility assessment over a metropolitan area, with age-specific thresholds and service categories.
- Findings: Access is uneven across age groups; seniors and some groups face significantly lower accessibility than younger populations.
- Why it matters: It strongly supports the idea that spatial justice is not only geographic but also demographic and social.
- Relevance to thesis: This paper supports the need to distinguish between average accessibility and equity-sensitive accessibility, which aligns with the thesis objective of combining accessibility and justice.
- **Thesis relevance: Core.** Methods: walking speed by persona. Use the Barcelona age-specific speeds as candidate evidence when matching persona profiles. Check the original speed assumptions and justify any transfer to Tehran.

### 2) 15-minute city and active accessibility / transportation research procedural paper
File: `1-s2.0-S2352146521009455-main.pdf`

- Main idea: Urban accessibility is strongly tied to how quickly essential services can be reached by active modes.
- Method: GIS and network-based analysis of service accessibility.
- Findings: A service network can be spatially close on paper but still weak in practice when network connectivity, travel times, and barriers are considered.
- Why it matters: It reinforces the need to use real pedestrian networks rather than simple geometric distances.
- Relevance to thesis: Very relevant because the thesis is based on walk-network distance and 15-minute thresholds.
- **Thesis relevance: High.** Methods: pedestrian-network routing. Use to justify following connected walkable streets and to discuss missing route barriers; examine the full text before borrowing any numerical parameter.

### 3) Developing a Geospatial Framework for Calculating a 15-Minute City Index (FMCI): The Case of Quezon City
File: `134261.pdf`

- Main idea: Mañago et al. (2025) operationalize six urban functions as a population-weighted index of pedestrian access.
- Method: GIS walking service areas use a uniform speed of 70.62 m/min. The authors weight the six functions for different age groups and aggregate scores using the age composition of each barangay.
- Findings: The results section reports 56 of 142 barangays with a full score (39.4%), and the conclusion reports 57. Global Moran’s I was 0.485, with high-score clusters mainly in the south and low-score clusters mainly in the north (§§3.3–4).
- Relevance to thesis (network modeling, weighting, spatial equity): This is an empirical comparator for demographic weighting and spatial clustering. Its service-area scores measure reachability. Tehran’s 2SFCA additionally allocates capacity across competing demand. [DOI](https://doi.org/10.5220/0013426100003935)
- **Thesis relevance: Core.** Methods and results: demographic weighting, reporting, and spatial clustering. Use age-group service weights as a comparison for questionnaire-derived weights and barangay aggregation as one reporting option. Its uniform walking speed and reachability scores represent different assumptions.

### 4) Application of the 15-Minute City Criteria to a Metropolitan Area: A Case Study of the Metropolitan City of Cagliari, Italy
File: `Application-of-the-15-Minute-City-Criteria-to-a-Metropolitan-Area_-A-Case-Study-of-the-Metropolitan-City-of-Cagliari-Italy.pdf`

- Main idea: The 15-minute city concept can be applied to metropolitan regions, not only central urban cores.
- Method: GIS-based application of accessibility criteria and service distribution across a metropolitan area.
- Findings: Accessibility is uneven across municipalities and peri-urban areas; metropolitan structures often create unequal access beyond city centers.
- Why it matters: It highlights the spatial mismatch between service distribution and metropolitan expansion.
- Relevance to thesis: Important for the Tehran case, where neighborhood-level inequalities are likely shaped by urban geography and peripheral disadvantage.
- **Thesis relevance: High.** Discussion: interpret center–periphery differences and compare a metropolitan case with Tehran’s neighborhood patterns. Use for interpretation rather than calibration.

### 5) From urban planning techniques to 15-minute neighbourhoods: A theoretical framework and GIS-based analysis of pedestrian accessibility to public services
File: `ET_2021_85_10.pdf`

- Main idea: The paper moves from classic urban planning concepts to a 15-minute neighborhood framework.
- Method: Theoretical framework plus GIS-based analysis of pedestrian accessibility to public services.
- Findings: The neighborhood scale matters; service access is shaped by both land-use mix and pedestrian network quality.
- Why it matters: It bridges planning theory with operational GIS methods.
- Relevance to thesis: This paper is highly relevant to the thesis methodology because it supports a neighborhood-scale, GIS-based, network-dependent interpretation of 15-minute access.
- **Thesis relevance: High.** Methods and theory: connect neighborhood planning principles to the GIS accessibility workflow. Use for the choice of spatial scale and network analysis.

### 6) Analysis of 15-Minute City Index regarding Spatial and Sociodemographic Attributes: Based on a Case Study of Amsterdam
File: `Koljensic Petar - 2022 - Analysis of 15-Minute City Index regarding Spatial and...pdf`

- Main idea: The 15-minute city should be assessed across social and spatial dimensions, not only as a physical proximity measure.
- Method: Spatial and sociodemographic analysis of the city of Amsterdam.
- Findings: Spatial structure and sociodemographic characteristics strongly affect access; outer areas and vulnerable groups often perform worse.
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
- **Thesis relevance: Limited.** Future work: optional background on AI-assisted GIS. The current model uses explicit network and supply–demand calculations, so this study has no direct role in parameter or model selection.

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
- Method: Network analysis and GIS-based spatial evaluation.
- Findings: Spatial accessibility to essential services can be clearly mapped and compared across areas.
- Why it matters: It shows the practical value of GIS tools for planning and policy.
- Relevance to thesis: Directly relevant because the thesis uses the same principle of GIS + network analysis for Tehran.
- **Thesis relevance: High.** Methods and visualization: compare the workflow for mapping pedestrian service coverage and locating service gaps. Use as a GIS case precedent for maps of Tehran’s neighborhoods.

### 13) Post-Pandemic Urban Planning: Applying the 15-Minute City Approach in Iranian Cities (Case Study: Mehrshahr, Karaj)
File: `mdrsjrns-v3n2p97-en.pdf`

- Main idea: The 15-minute city model is a useful planning response after the pandemic, especially in Iranian urban systems.
- Method: Iranian urban planning case study with neighborhood-level evaluation.
- Findings: The concept provides a path toward more resilient, local, and walkable urban planning.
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
- Method: Critical review and empirical analysis combining accessibility and perception-based evaluation.
- Findings: Even when services are nearby, real accessibility depends on how residents perceive distance, safety, comfort, and usability.
- Why it matters: This paper challenges the simplistic assumption that geographic proximity automatically equals justice or usability.
- Relevance to thesis: Very relevant, because the thesis relies on objective network access but also needs to acknowledge that perceived access and real lived access are not identical.
- **Thesis relevance: High.** Theory and limitations: distinguish modeled access from residents’ perceptions and lived barriers. Use alongside Tehran’s survey-based preferences when interpreting what the index captures.

### 3.2 An assessment framework for 15-minute Cities: Progress worldwide and the impact of urban form
File: `1-s2.0-S0965856425002113-main.pdf`

- Main idea: The paper proposes a framework for assessing 15-minute cities worldwide and examines the role of urban form.
- Method: Comparative assessment and review of global progress in 15-minute city implementation.
- Findings: Urban form strongly shapes the feasibility of 15-minute services, and implementation varies from city to city.
- Why it matters: It strengthens the argument that the concept is not universal in practice; local morphology, density, and street structure matter.
- Relevance to thesis: Useful for contextualizing the Tehran case and for justifying a city-specific adaptation rather than a generic global formula.
- **Thesis relevance: Supporting.** Discussion: use urban form to frame interpretations of observed access differences. Testing its effects in Tehran would require corresponding morphology variables.

### 3.3 The 15-minute city revisited: A GIS approach to measuring, visualizing, and analyzing accessibility by proximity and by public transport supply
File: `1-s2.0-S2214367X25001693-main.pdf`

- Main idea: The paper revisits the 15-minute city concept and evaluates accessibility both by proximity and by public transport supply.
- Method: GIS-based spatial analysis of accessibility patterns.
- Findings: Access by proximity and access by transit supply are not equivalent; multimodal supply strongly affects the practical service radius.
- Why it matters: It moves beyond the simple walk-only model and reminds researchers that accessibility is sensitive to available transport modes and connectivity.
- Relevance to thesis: Relevant but not central, because the thesis focuses on walking accessibility and neighborhood-level active access.
- **Thesis relevance: Supporting.** Methods and scope: clarify the difference between walking access to a stop and the destinations reachable by public transport. The latter is a separate analysis from Tehran’s walk-only routing.

### 3.4 A robust method for evaluating the potentials of 15-minute cities: Implications for sustainable urban futures
File: `1-s2.0-S2666683924000646-main.pdf`

- Main idea: The paper proposes a robust method to assess the potentials of 15-minute cities at the urban scale.
- Method: Evaluation framework for measuring implementation potential and sustainability consequences.
- Findings: The quality of urban accessibility depends on both service availability and system robustness across the urban fabric.
- Why it matters: It supports the idea that 15-minute city analysis should move beyond static counts toward more integrated assessment frameworks.
- Relevance to thesis: Useful as a methodological guide for building a stronger evaluation framework and for discussing sustainability implications.
- **Thesis relevance: Supporting.** Methods review and discussion: compare how citywide assessment frameworks define and combine service dimensions. Use it as a framework comparison; retain separate evidence for Tehran’s specifications.

### 3.5 Are Italian cities already 15-minute? Presenting the Next Proximity Index: A novel and scalable way to measure it, based on open data
File: `1-s2.0-S2667091723000134-main.pdf`

- Main idea: The paper proposes a new index for proximity-based accessibility using open data.
- Method: Open-data-based GIS measurement of a proximity index.
- Findings: The index can operationalize the 15-minute city in a scalable way across many places.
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
- Method: Multicriteria evaluation across European cities.
- Findings: Walkability and service accessibility are multi-dimensional and cannot be reduced to a single binary threshold.
- Why it matters: It supports the use of multi-criteria evaluation rather than simple one-criterion coverage measures.
- Relevance to thesis: Very relevant, because the project also combines multiple service categories and weighting logic in a multicriteria framework.
- **Thesis relevance: High.** Methods: compare multicriteria combination of service categories and visualization of results. Use it to assess aggregation choices, with Tehran’s persona-specific weights estimated separately.

### 3.9 Accessibility inequality across Europe: a comparison of 15-minute pedestrian accessibility in cities with 100,000 or more inhabitants
File: `s42949-023-00133-w.pdf`

- Main idea: The paper compares 15-minute pedestrian accessibility across European cities and measures inequality.
- Method: Cross-city comparison of pedestrian accessibility and inequality using service accessibility indicators.
- Findings: Accessibility is unequal even across relatively similar urban systems; some cities have far more balanced access than others.
- Why it matters: It provides a strong empirical basis for the spatial inequality dimension of the research.
- Relevance to thesis: Central to the project’s objective of evaluating not only access but also social and spatial inequity.
- **Thesis relevance: Core.** Spatial-equity analysis: use as a direct empirical comparator for the distribution of 15-minute pedestrian access. Compare units of analysis and access definitions before interpreting numerical differences.

### 3.10 Barcelona under the 15-Minute City Lens: Mapping the Accessibility and Proximity Potential Based on Pedestrian Travel Times
File: `smartcities-05-00010-v2.pdf`

- Main idea: The paper maps accessibility and proximity potential in Barcelona based on pedestrian travel times.
- Method: GIS mapping of pedestrian travel-time networks and service proximity.
- Findings: The city is easier to evaluate when spatial access is mapped in travel-time terms rather than administrative boundaries alone.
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
- Method: The toolkit snaps H3 cell centroids to an OSM walking network and builds one-minute isochrones through minute 15. It applies exponential decay to the travel time to the nearest facility in each of eight equally weighted categories, then scales the sum to 0–100 (§3).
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
- Method: For the ten-county Chicago region, the method first divides each physician location’s supply by the population within a network travel-time catchment, then sums reachable supply-to-population ratios at each demand location. The baseline uses equal weights inside the catchment. The authors compare several time thresholds and separately vary the gravity model’s friction parameter.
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

## 4. Cross-paper insights

The reviewed papers collectively suggest the following research direction for the thesis:

### A. The 15-minute city is a spatial accessibility concept, not just a slogan
Most studies define it in terms of walking distance or time thresholds, but only a subset measure service access in a precise and comparable manner.

### B. Accessibility is not equal to justice
A place may have services nearby but still suffer from unequal distribution, over-concentration, or unfair service competition. This is especially important in dense urban systems like Tehran.

### C. Distance decay and capacity matter
Studies increasingly show that proximity alone is too simplistic. The value of a service decreases with distance, and service capacity matters. This supports the use of a decay function + 2SFCA structure in the thesis.

### D. Vulnerable groups require different metrics
Elderly residents, children, and lower-mobility groups often face greater barriers. This supports the argument that equity should be evaluated not just by the average point, but by spatially differentiated disadvantage.

### E. GIS and OSM are central tools
Most of the empirical work uses GIS, network analysis, service areas, or data from open spatial platforms. This aligns directly with the thesis design using OSM, NetworkX, and GeoPandas.

---

## 4. Research gap revealed by the papers

The literature review clearly indicates a gap in the current state of the art:

- Many studies use binary access thresholds or simple service counts.
- Fewer studies apply continuous distance decay functions.
- Very few integrate both supply-demand competition and weighted citizen preferences into the same model.
- Local Iranian urban studies are often conceptual or small-scale, not citywide and network-based.
- There is limited work linking 15-minute city metrics with spatial justice in Tehran at the neighborhood level.

This is exactly where the current thesis contributes: it combines walk-network analysis, supply-demand competition, capacity thresholds, population context, and person-centered MCDA weights into a single spatial equity framework.

---

## 5. How these papers inform the thesis design

The papers collectively support the following decisions for the thesis:

- Use walk-network distance rather than straight-line distance.
- Use a 15-minute threshold equivalent to roughly 1200 meters.
- Apply distance decay to reflect diminishing access with increasing distance.
- Use 2SFCA to account for competition between demand points and service supply.
- Use threshold capping to avoid unlimited scores from over-supply.
- Use citizen-based weights rather than only expert-driven weights.
- Evaluate both neighborhood-level access and spatial inequality.

---

## 6. Bottom-line conclusion

The reviewed literature confirms that the 15-minute city is an important and widely discussed planning concept, but the real challenge is not only whether a service exists nearby. The real challenge is whether the service is actually accessible, sufficiently capacitated, equitably distributed, and valued by residents.

This thesis responds to that challenge by combining:

- OSM-based urban service data,
- network analysis,
- distance decay,
- 2SFCA supply-demand logic,
- threshold saturation,
- and citizen-prioritized weighting.

This makes the research methodologically stronger than the standard binary coverage approaches that dominate much of the literature.

---

## 7. Suggested next step for the thesis

Use this summary as the literature review foundation and then translate the findings into a formal literature review chapter with:

- conceptual definitions,
- an overview of the 15-minute city concept,
- a review of accessibility and justice models,
- the gap in Tehran-specific research,
- and the thesis contribution.

