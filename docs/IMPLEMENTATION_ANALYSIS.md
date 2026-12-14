# Implementation Analysis: 15-Minute City Accessibility and Spatial Justice Model

## Current assessment: feasibility with OSM and the available Tehran data

The index needs pedestrian network edges with lengths, eligible destination locations and categories, origin coordinates, scenario speeds, and service weights. The graph and destinations can come from OSM. Population or facility capacity is needed for separate analyses that use those quantities. The score measures potential access to mapped opportunities from a given origin.

### Verified local inputs

GDAL read 355 point records in WGS84 (EPSG:4326), with 355 distinct coordinate pairs across 22 districts. The supplied layer contains points. Their original source and derivation are unverified. A separate polygon layer is needed for a choropleth or area-based analysis. CODE, ID and ESRI_OID each contain duplicates. Two distinct points in district 2 share the name Marzdaran, CODE 215 and ID 19. Even the pair (REGION, CODE) is duplicated. The code computes a result for each row, so the two records need a documented resolution before a one-to-one neighborhood or population join.

No local OSM network or destination snapshot was found. The pipeline acquires both from OSMnx at run time. The common reference speed, final persona speeds and questionnaire-derived importance weights remain inputs. The existing values can run a provisional scenario.

### Category and routing audit

A static test passed every key/value in the current query through the classifier. At least one searched single-tag match reached each of 26 output categories. This checks category definitions in the code. OSMnx returns the union of tag alternatives by element type and ID. Separate elements can still represent the same actual facility. [OSMnx features API](https://osmnx.readthedocs.io/en/stable/user-reference.html#osmnx.features.features_from_place)

The printed questionnaire defines 27 importance items, including specialist clinics in Q4, social gathering spaces in Q17, electronic government service centers in Q23, and neighborhood councils or local management centers in Q26. The current hospital rule covers only part of Q4. The rules for pedestrian streets, town halls and government offices also need to be checked against their respective item definitions. The full audit traces the item wording to each classifier key. [Questionnaire analysis](QUESTIONNAIRE_ANALYSIS.md)

| Services in the current model | What can enter the score | Main interpretation or extraction issue |
|---|---|---|
| Q1–Q4: doctor, pharmacy, clinic, hospital | Tagged facilities | The request accepts both `amenity` and `healthcare` for clinics and hospitals (D-15). A doctor tag does not establish a general-practice specialty. |
| Q5, Q6–7, Q8: kindergarten, school, university | Tagged educational sites | Two school questionnaire items are pooled. Campus walking access can depend on the entrance. |
| Q9–Q13: bakery/greengrocer, supermarket, apparel/appliances, local market, mall | Tagged shops and markets | Keep the questionnaire definition explicit for convenience stores and the market/department-store grouping. Count each establishment once where multiple OSM elements represent it. |
| Q14–Q17: park, sports, culture and public space | Tagged sites, cafés and pedestrian features | Use a defensible access point for large parks and sports sites. Public-space rules combine cafés and pedestrian features. Counting road segments makes the result sensitive to OSM line segmentation. |
| Q18–Q22: bus, taxi, metro, terminal and main street | Tagged boarding points, stations, terminals and road segments | Metro requires both a station tag and a metro tag (D-16). Platform-only bus records and metro entrances are outside the current destination rules. The airport-terminal alternative is present only in the classifier. Main roads require a definition of accessible network entry. |
| Q23–Q27: post or e-government services, police/fire, religious/social centers, local management and work | Tagged facilities or offices and commercial land-use polygons | The town-hall and generic government-office rules are proxies requiring review. The current workplace rule pools offices and commercial land-use polygons. A polygon records a land use and yields neither an establishment count nor a job count. [OSM land-use tagging](https://wiki.openstreetmap.org/wiki/Tag:landuse%3Dcommercial) |

The classifier assigns the first matching category. If one feature legitimately represents two services, that rule affects the totals. The graph is clipped to the selected OSM place and uses OSMnx's default largest weakly connected component. Points and centroids are snapped to the nearest node. Travel time omits both connectors between the original locations and the graph. A long snap, a missing component or a city-edge destination can change eligibility around minute 15. A destination entrance or connection policy is particularly relevant to parks, metro stations and campuses. [OSMnx graph API](https://osmnx.readthedocs.io/en/stable/user-reference.html#osmnx.graph.graph_from_place) · [OSM metro tagging](https://wiki.openstreetmap.org/wiki/Metro_Mapping) · [OSM healthcare tagging](https://wiki.openstreetmap.org/wiki/Tag:healthcare%3Dclinic)

### Focused review of clinics, hospitals, metro stations and terminals

The OSMnx request selects features matching any requested tag. The classifier then uses all tags on each returned feature and assigns the first qualifying category. The review applied the request's tag matching and the existing classifier to 12 synthetic cases. The results describe code behavior. The number of affected features and the score impact in Tehran have yet to be measured. [OSMnx feature request](https://osmnx.readthedocs.io/en/stable/user-reference.html#osmnx.features.features_from_place) · [R-049](CHANGELOG.md#r-049)

| Service | Observed behavior in controlled cases before D-15 | Resolution or proposed rule |
|---|---|---|
| Q3 clinic and Q4 hospital | A feature tagged only `healthcare=clinic` or `healthcare=hospital` matched the classifier but missed the request. The `amenity` forms matched both stages. A clinic with both tags was assigned one category. | The request now includes both `healthcare` values. A regression test with a local OSM file confirmed one opportunity per element for each service with `amenity` alone, `healthcare` alone, and both matching tags. [R-050](CHANGELOG.md#r-050) · [Clinic tagging](https://wiki.openstreetmap.org/wiki/Tag:healthcare%3Dclinic) · [Hospital tagging](https://wiki.openstreetmap.org/wiki/Tag:healthcare%3Dhospital) |
| Q20 metro | `railway=station` alone missed the request and was accepted as metro by the classifier. Adding `landuse=commercial` caused the test feature to be requested and classified as metro. A train stop tagged `station=subway` also passed both stages. | The request now accepts `station=subway` and `subway=yes`. The classifier also requires `railway=station` or `public_transport=station`. The regression test exercises both metro tags, both station tags, and the exclusion of generic railway stations, stops, entrances and platforms. [R-052](CHANGELOG.md#r-052) · [Metro tagging](https://wiki.openstreetmap.org/wiki/Metro_Mapping) |
| Q21 terminal | `amenity=bus_station` is requested and classified as Q21. An `aeroway=terminal` feature misses the request when that is its only tag and can be classified as Q21 when retrieved via another requested tag. There is no separate passenger rail terminal rule. | Page 9 of the form specifies land, rail and air passenger terminals. Align extraction and classification for all three after checking local examples and choosing a counting rule for multimodal terminals. Distinguish the passenger rail terminal from a metro station or a general rail stop. [Questionnaire analysis](QUESTIONNAIRE_ANALYSIS.md) · [Bus station tagging](https://wiki.openstreetmap.org/wiki/Tag:amenity%3Dbus_station) · [Airport terminal tagging](https://wiki.openstreetmap.org/wiki/Tag:aeroway%3Dterminal) |

The metro rule was checked against OSM station records from a local Overpass cache. Shahid Modarres (`node 12215659097`, cache timestamp 2025-10-20) and two Teatr-e Shahr records (`5162910432` and `5162910433`, 2025-09-25) have both station tags and both metro tags. All three station records still qualify. The Shoush stop position (`13380425847`) has `railway=stop`, `public_transport=stop_position`, `station=subway`, and `subway=yes`. It qualified before D-16 and is now excluded. The two Teatr-e Shahr records are separate OSM elements. Their treatment as one or more opportunities is part of the counting-rule review. [OSM sample in JOSM](https://josm.openstreetmap.de/attachment/ticket/24918/teheran.osm#L437)

For a Tehran pilot, compare feature IDs and category assignments from the two sets of rules against a common OSM snapshot and inspect each changed case in the sample. Check the station tags on Line 5 separately, since OSM route analysis lists it as `train` within the metro network. Then rerun the model to quantify changes to raw values and category maxima. For Q21, the three modes are confirmed and the selection rules remain to be tested. [Tehran route analysis](https://wiki.openstreetmap.org/wiki/Tehran/Public_Transport/Analysis/Routes)

### Readiness and interpretation

The local points and OSM data structures support the method. The available OSMnx environment has run the local regression tests. A full empirical Tehran run and citywide extraction counts are pending. A run should report the OSM snapshot date and extent, tag matches, facility-counting rules, snap distances and categories with zero reference. A zero raw count means no eligible mapped opportunity was routed from that point under those choices. A zero-reference category must be interpreted using its raw values and reference status. Normalization by the observed maximum cannot compensate for differences in feature representation between locations. [Request R-038](CHANGELOG.md#r-038)

---

## Historical review of the previous 2SFCA implementation

The following numbered sections record the earlier review of the capacity-and-population pipeline. See [R-014](CHANGELOG.md#r-014) and [the implementation transition](CHANGELOG.md#r-036).

## 1. Overall assessment

The current implementation is methodologically consistent with the research design described in [AGENTS.md](../AGENTS.md), [CLAUDE.md](../CLAUDE.md), and [THESIS_REPORT.qmd](../THESIS_REPORT.qmd). The structure of the code follows the established logic of:

- 15-minute city accessibility concept from Moreno et al. (2021)
- distance decay from Weng et al. (2019)
- 2SFCA from Luo & Wang (2003)
- saturation / capping from Duncan et al. (2011) and Walk Score methodology
- neighborhood-level spatial access logic from contemporary applied studies in the literature review

In short: the implementation is a reasonable and defensible version of the research model, but it is not yet a fully validated final scientific pipeline because some inputs are placeholder values, especially population and weight data.

---

## 2. What the code is trying to implement

The script is designed to compute a neighborhood-level 15-minute city accessibility score and a weighted spatial justice index for Tehran.

The conceptual pipeline is:

1. Load neighborhood polygons.
2. Download the pedestrian network for Tehran.
3. Download POIs (amenities/services) from OSM.
4. Map each POI to a category matching the questionnaire variables.
5. Compute the nearest network node for each POI and each neighborhood centroid.
6. For each neighborhood, compute accessible services within 1200 meters.
7. Apply a distance decay function to weight nearby opportunities more than distant ones.
8. Compute a 2SFCA-style supply-to-demand ratio.
9. Normalize scores with a threshold cap and compute a weighted total index.
10. Save outputs to Shapefile, GeoPackage, and a field dictionary.

This is the correct overall research strategy for a neighborhood-level 15-minute city accessibility and spatial justice model, especially when the research goal is to combine network-based access, service capacity, and weighted social preferences.

---

## 3. Code-to-literature mapping

### 3.1 15-minute city logic

The idea that essential services should be reachable within 15 minutes on foot is directly grounded in the 15-minute city literature, especially:

- Moreno et al. (2021)
- Caselli et al. (2021)
- Mañago et al. (2025)
- Plaza-Herrera & Mercadé-Aloy (2025)

The code implements this via:

- `distance_threshold = 1200`
- `network_type='walk'`
- `nx.single_source_dijkstra_path_length(G, ref_node, cutoff=1200, weight='length')`

This is consistent with a 15-minute walking threshold because:

- 15 minutes × 80 m/min ≈ 1200 meters
- The model explicitly uses network distance rather than straight-line distance
- This matches the project standard in [AGENTS.md](../AGENTS.md) and [CLAUDE.md](../CLAUDE.md)

Evidence from the literature:

- Moreno et al. (2021): the definition of the 15-minute city appears in the abstract and introductory framing, where the city is described as one in which daily needs are reachable within a short active-travel window. This is the conceptual anchor for the 1200 m threshold used in the code. Quality: high, because this is the core conceptual definition of the concept itself.
- Caselli et al. (2021): in the framework and GIS-analysis sections, the authors operationalize neighborhood accessibility using pedestrian travel time and public-service reachability, which supports the walk-network threshold used here. Quality: high for conceptual and methodological relevance.
- Mañago et al. (2025): in the abstract and methods sections, the authors construct a 15-minute city index with service areas and network analysis; this directly supports the use of a 15-minute service radius. Quality: high.
- Plaza-Herrera & Mercadé-Aloy (2025): the title, abstract, and method emphasize age-sensitive active accessibility in a metropolitan context; the emphasis on active accessibility and travel-time constraints validates the use of an active-mobility threshold and walk-based accessibility analysis. Quality: high.

This is scientifically correct in principle.

### 3.2 Walking network and shortest-path logic

The network-based implementation is: 

- `G = ox.graph_from_place(place_name, network_type='walk')`
- `ref_node = ox.distance.nearest_nodes(G, X=row["lon"], Y=row["lat"])`
- `nx.single_source_dijkstra_path_length(G, ref_node, cutoff=1200, weight='length')`

This logic is standard in urban accessibility research using GIS and OSM. It is the correct method for computing path-based service reachability on a pedestrian network, rather than using Euclidean distance.

This is consistent with the literature cited in [THESIS_REPORT.qmd](../THESIS_REPORT.qmd), especially:

- Murgante & Annunziata (2025)
- Mañago et al. (2025)
- Caselli et al. (2021)
- Koljensic (2022)

Why it is correct:

- real pedestrian access is constrained by the street network
- shortest-path routing is the accepted method for evaluating service access
- using `weight='length'` ensures travel cost is measured in meters, not in abstract edge count

Source-specific evidence:

- Murgante & Annunziata (2025): in the abstract and method sections they explicitly use a 1200 m attraction-reach logic and network-based accessibility, which is conceptually the same as the current routing model. Quality: high.
- Mañago et al. (2025): the methods section describes service areas, network analysis, and spatial index construction; this is the strongest direct precedent for using OSM + network analysis with service buffers and walksheds. Quality: high.
- Caselli et al. (2021): the GIS and pedestrian-accessibility sections show that neighborhood analysis depends on real pedestrian routes, not Euclidean distance. Quality: high.
- Koljensic (2022): in the thesis-level methods and comparative discussion, the emphasis is on spatial and sociodemographic attributes, again supporting network-based service analysis. Quality: medium to high, because the paper is more comparative but still methodologically relevant.

This means the routing logic is not arbitrary; it follows the standard operating logic of GIS-based pedestrian accessibility studies.

### 3.3 Distance decay function

The code uses this formula:

- `math.exp(-beta * dist)`
- with `beta = 0.002`

This is a direct implementation of the exponential distance decay used in the literature, especially:

- Weng et al. (2019)
- Murgante & Annunziata (2025)
- the project design in [AGENTS.md](../AGENTS.md)

This matches the mathematical structure described in the project documentation:

- `f(d) = e^{-beta * d}`
- for `d <= 1200`
- and zero beyond that cutoff

This is correct and well-supported by the literature. The logic is sound because nearby services contribute much more to access than distant ones, which is exactly the point of distance decay.

Source-specific evidence:

- Weng et al. (2019): in the abstract and method sections, the authors explicitly use an exponential distance-decay function to model accessibility decline with distance. This is the closest direct match to the code’s `exp(-beta * d)` term. Quality: high.
- Murgante & Annunziata (2025): in the method section they use an attraction-reach approach with a distance-decay logic over a 1200 m threshold, which is conceptually similar to the current implementation. Quality: high.
- The project documentation in [AGENTS.md](../AGENTS.md) also formalizes the same structure mathematically, which gives a consistent research standard for the implementation. Quality: high as an internal methodological specification.

The key point is that the decay is not just a convenience—it is a well-established method for preventing all destinations within the threshold from being treated as equally valuable.

### 3.4 2SFCA supply-demand logic

The implementation contains the core two-step logic:

1. Step 1: compute service supply per demand weight:

   - `potential_demand += row["population"] * math.exp(-beta * dist)`
   - `poi_supply_ratios[pid] = capacity / potential_demand`

2. Step 2: for each neighborhood, aggregate weighted supply accessible from that neighborhood:

   - `raw_scores[cat] += poi_supply_ratios[pid] * math.exp(-beta * dist)`

This is the essence of the 2SFCA family, which was introduced by Luo & Wang (2003) and later extended with distance decay in enhanced 2SFCA approaches.

This is the strongest part of the implementation and matches the theory in the project documentation.

Why it is correct:

- 2SFCA explicitly models supply and demand together
- it avoids the major weakness of simple service-count approaches
- the use of a distance-decayed demand term is consistent with enhanced 2SFCA formulations

Source-specific evidence:

- Luo & Wang (2003): this paper is the foundational source for the 2SFCA method. In the abstract and method sections, the authors formalize the two-stage supply-demand logic and show that access is a function of both service availability and demand pressure. This is the direct methodological source behind the script’s `poi_supply_ratios` and neighborhood-level aggregation. Quality: very high.
- The project documentation in [THESIS_REPORT.qmd](../THESIS_REPORT.qmd) and [AGENTS.md](../AGENTS.md) explicitly explains the use of 2SFCA with distance decay and saturation, which is a faithful extension of the original method rather than a deviation from it. Quality: high.
- The enhanced version of the method (as discussed in the literature review and project notes) adds continuous decay within the catchment, which is exactly what the code does through the `exp(-beta * dist)` term. Quality: high.

This is the proper conceptual foundation for spatial justice analysis.

### 3.5 Capping and threshold saturation

The implementation uses:

- `capped_ratio = min(raw_ratio / ideal, 1.0)`
- `regions.at[idx, score_col(cat)] = round(capped_ratio * 100, 2)`

This is exactly the logic described in the research design and is consistent with:

- Duncan et al. (2011)
- Walk Score methodology
- AGENTS and CLAUDE documentation

This is scientifically reasonable because:

- a neighborhood should not receive unlimited score merely because it has an oversized service concentration
- the local objective is to measure whether a service meets the neighborhood need, not whether the neighborhood has an excessive number of facilities

Source-specific evidence:

- Duncan et al. (2011) / Walk Score methodology: in the methodological discussion, the value of a given service is treated as meaningful only up to a threshold of adequate access; beyond that, returns diminish. This is the direct conceptual basis for the code’s `min(raw_ratio / ideal, 1.0)` formula. Quality: high.
- Plaza-Herrera & Mercadé-Aloy (2025): the paper’s abstract and methods explicitly discuss age-sensitive accessibility and threshold-based evaluation of service adequacy, which supports the idea that accessibility should be normalized rather than left unbounded. Quality: high.
- The project specification in [AGENTS.md](../AGENTS.md) also formalizes the same logic as a research rule: after reaching the ideal threshold, the score saturates. This is consistent with the broader literature and not an ad hoc design decision. Quality: high.

This is one of the most defensible aspects of the model.

### 3.6 Weighting and MCDA logic

The script defines `global_weights` and then computes:

- `total_weighted_index += capped_ratio * global_weights[cat]`
- `Index_15Min = weighted_index * 100`

This is aligned with the project’s MCDA reasoning, where the weights are meant to reflect citizen preferences collected by questionnaire and then combined with accessibility scores.

This is conceptually valid, but the actual weights are still placeholders based on the project specification, not yet final MCDA outputs. That is acceptable as a prototype, but not as a finalized research result.

Source-specific evidence:

- Mañago et al. (2025): in the methods section, the authors explicitly construct a composite index using weighted service components, which supports the concept that a 15-minute city index should combine multiple service categories. The method is robust, but it does not validate a single final weight vector for Tehran. Quality: high for the general principle; medium for transferability to this exact dataset.
- Plaza-Herrera & Mercadé-Aloy (2025): the paper’s age-sensitive assessments and weighting logic show that different population groups can change the effective importance of services. This supports the idea that final weights should come from validated preference data rather than a generic default. Quality: high for the principle, medium for exact implementation.
- The project’s own documentation states clearly that weights are temporary placeholders and should eventually be replaced by the final AHP/Likert results. This is an honest and methodologically correct position. Quality: high.

This is therefore a legitimate prototype structure, but not yet a final weighted index claim.

### 3.7 OSM mapping logic

The function `get_category_from_tags` maps environmental tags such as:

- `amenity`, `shop`, `leisure`, `highway`, `station`, `office`

to the research categories such as `q14_park`, `q18_bus_stop`, `q4_hospital`, etc.

This is aligned with the mapping table in [AGENTS.md](../AGENTS.md) and the code design in [CLAUDE.md](../CLAUDE.md).

Why it is correct:

- the mapping is needed to connect OSM data to the research variables
- the code is consistent with the variable list in the questionnaire
- the ordering of conditions matters and is documented in the project rules

Source-specific evidence:

- The variable-to-tag mapping is supported by the project’s literature synthesis in [THESIS_REPORT.qmd](../THESIS_REPORT.qmd), which draws directly from the reviewed studies that use OSM and GIS to operationalize services such as parks, schools, transit, and healthcare. Quality: medium to high, because the literature is methodologically supportive but not all papers share the exact same OSM tag taxonomy.
- In the core 15-minute city papers, the method is consistently built on service categories (education, retail, recreation, health, transit, public facilities), and the code follows the same category structure. Quality: high for conceptual alignment.
- The practical issue is not the logic of the mapping itself, but the quality of tagging in OSM. Some categories are not consistently coded, so edge-case errors are possible. This is a known limitation of the data source, not a flaw in the general method. Quality: high.

In principle this is valid. In practice, the category mapping can still produce edge-case errors because many OSM features are imperfectly tagged.

---

## 4. What is implemented correctly

The following parts of the implementation are well-grounded and methodologically sound:

1. Use of pedestrian network rather than straight-line distance.
2. Use of a cutoff of 1200 meters.
3. Use of exponential decay for distance.
4. Use of 2SFCA-style supply-demand model.
5. Use of capping to avoid infinite or unrealistic scores.
6. Use of separate score columns for each category and a weighted overall index.
7. Use of GeoPackage + Shapefile + field dictionary output design.
8. Strong alignment with the project methodology described in the documentation.

These elements are not arbitrary—they are built directly from the literature and the project rationale.

---

## 5. What is still weak or not yet fully valid

These are the main limitations of the current implementation.

### 5.1 Population is placeholder data

This is the biggest issue.

The code contains:

- `if "population" not in regions.columns: regions["population"] = 5000`

This is explicitly identified in [AGENTS.md](../AGENTS.md) as a temporary fallback and is not acceptable as a final scientific result.

Why this matters:

- 2SFCA is fundamentally about supply relative to demand
- if every neighborhood has the same artificial population, the residential competition part becomes meaningless
- the results cannot be interpreted as real spatial justice without actual population data

This is the single most important limitation.

### 5.2 The model uses a single centroid per neighborhood

The script uses:

- `regions["lon"] = regions.geometry.centroid.x`
- `regions["lat"] = regions.geometry.centroid.y`

This is a common simplification, but it creates a Modifiable Areal Unit Problem (MAUP) and ignores internal variation within large neighborhoods.

This is discussed explicitly in [AGENTS.md](../AGENTS.md) as a known limitation.

Valid in a prototype, but not ideal for final scientific claims.

### 5.3 Some service types are conceptually simplified

Examples include:

- `q22_main_street` based on `highway in ['primary', 'secondary']`
- `q17_public_space` using `amenity='cafe'` or `highway='pedestrian'`

These are not equivalent to full service accessibility measures and may be overly broad or conceptually weak.

The literature supports the treatment of transport and public space as service categories, but the exact operationalization must be justified carefully.

### 5.4 Point feature capacity assumptions are rough

The code uses `area_sqm` for polygon-based features and a nominal capacity of `1.0` for most count-based features.

For some POIs, especially point-based public facilities, this can be too simplistic. This is acknowledged in the project documentation as a known limitation.

### 5.5 Final weights are not yet research-final

The script clearly states that weights are placeholders and should be replaced by the final MCDA results.

This means the current weighted overall index is a valid prototype, but it should not yet be presented as a final published result.

---

## 6. Is the implementation valid overall?

### Verdict: Methodologically valid as a research prototype, but not yet fully valid as a final empirical result.

This is the most accurate conclusion.

Why yes:

- the logic is consistent with established methods in the literature
- the formula choices are correct in concept
- the network and distance-decay elements are standard and defensible
- the 2SFCA and capping structure is appropriate for the research question

Why not final yet:

- population data are not real
- weight data are not final
- neighborhood representation is simplified
- some service definitions are rough
- no sensitivity or validation analysis has been done yet

So the answer is:

- as a methodological implementation: yes, it is credible and consistent with the literature
- as a final thesis finding: not yet, because the inputs and validation are incomplete

---

## 7. Final scientific judgment

The implementation in [src/main.py](../src/main.py) is a good and defensible prototype of the chosen research design. It is aligned with the main streams of literature used in the project:

- 15-minute city concept: Moreno et al. (2021)
- pedestrian network accessibility: Caselli et al. (2021), Mañago et al. (2025)
- distance decay: Weng et al. (2019)
- supply-demand logic: Luo & Wang (2003)
- threshold capping: Duncan et al. (2011), Walk Score methodology

The method is therefore correct in principle and structurally consistent with the literature.

However, its final empirical validity depends on replacing the temporary assumptions with real:

- population data,
- final MCDA weights,
- validated POI selection,
- and some sensitivity analysis.

Without that, it should be treated as a strong prototype rather than a final published scientific model.

---

## 8. Recommended next step

The next phase should not be a code rewrite; it should be a validation phase:

1. Replace the mock population with actual neighborhood or block-level population data.
2. Replace the temporary weights with final MCDA values from the questionnaire.
3. Run the pipeline on a small subset first and compare to known accessibility patterns.
4. Check sensitivity for beta and threshold values.
5. Then treat the model as a final empirical analysis.

At that point, the implementation will be scientifically much stronger and much closer to a final thesis-ready method.

---

## 9. Practical conclusion

If your question is: “Is my implementation correct based on the resources?”

The answer is:

- Yes, in terms of method and logic: strongly aligned with the literature.
- No, in terms of final scientific validity: not yet fully, because the current input data are not final.

This is a good research implementation for an MSc thesis pipeline, but it should be framed as a robust prototype that still needs real population data and validated weights before final conclusions are drawn.
