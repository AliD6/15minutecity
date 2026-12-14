# Open Items and Remaining Work

This document groups unfinished work by research component. Implementing and validating the 15-minute city accessibility score is one component of the broader thesis, alongside literature synthesis, spatial-equity analysis, and thesis writing.

See the [changelog and request log](CHANGELOG.md) for the reviews, decisions, and questions that inform these items.

---

## 1. Literature review and theoretical foundation

### Completed
- Papers in `papers/` reviewed and summarized in [the literature review summary](LITERATURE_REVIEW_SUMMARY.md).
- Implementation analysis documented in [the technical review](IMPLEMENTATION_ANALYSIS.md).
- Theoretical and methodological foundations for the 15-minute city, accessibility, distance decay, and 2SFCA documented.
- Compared four network accessibility measures and their data requirements, supported equity claims, and limits. Checked relevant methods against the original papers and revised the summaries. [Method comparison](LITERATURE_REVIEW_SUMMARY.md#method-comparison-for-tehran)

### Remaining
- Finalize the core papers to cite in the thesis and distinguish primary sources from background sources.
- Develop the consolidated summary into a polished academic literature review chapter.
- Add and verify APA-style in-text citations and full references.
- Distinguish literature supporting the conceptual framework from literature supporting the methods.

---

## 2. Implement and validate the 15-minute city score

This work package covers the full score calculation, from walk-network and service data through the category scores and the weighted `Index_15Min`. It is a component of the research, not the whole thesis.

### Completed
- Core calculation pipeline implemented in `src/main.py`: walk-network time, piecewise decayed opportunities, normalization against a common Tehran maximum per category, scenario speeds and weights, and export of scores and references.
- OSM category mapping and network-node assignment implemented.
- Supplied origin points and destination centroids calculated in a projected CRS are snapped to network nodes.
- Questionnaire responses collected and held by the researcher. They will be added to the repository in a later phase.
- Reviewed all 60 items in the printed questionnaire and audited the mapping of its 27 importance items to 26 model categories. Verified that Q21 names land, rail and air passenger terminals. [Questionnaire analysis](QUESTIONNAIRE_ANALYSIS.md)
- Research design specifies that personas are derived from questionnaire responses and differ in service-importance weights and walking speeds.
- Walking speeds will be based on published evidence matched to each persona's reported age-band distribution and relevant mobility characteristics.

### Remaining
- Verify the older official neighborhood population dataset identified by the researcher. Record source, reference year, join keys and boundary alignment. Use it where required by the selected model or the equity analysis.
- Obtain the de-identified survey export, match it to the printed instrument, and confirm sampling, field dates, eligibility, response codes, conditional display and whether paired options were randomized. Then validate data quality and assess whether stable personas can be identified.
- Test direct weighting of the five-level importance items and consider a two-level approach using the binary group comparisons. Compare alternative ways to combine Q6 and Q7 into one key and validate weights and their sensitivity for each persona. The form records comparison direction, so the standard AHP intensity scale and consistency ratio are unavailable from the collected choices alone.
- Use the [walking-speed evidence and methods note](WALKING_SPEED_EVIDENCE.md) and the [reviewed papers](LITERATURE_REVIEW_SUMMARY.md#walking-speed-evidence-for-tehran-personas). Once persona profiles are available, match reference and sensitivity speeds to the observed age and mobility characteristics; document the rationale and test a common-speed comparison.
- Supply the final persona-specific weights and walking speeds when survey analysis is available. The command-line entry point accepts them, with provisional baseline inputs for standalone execution.
- Decide which outputs to report, including how to present persona-specific results and whether to report an aggregate index.
- Select the permanent common reference speed. The code computes each category maximum over Tehran neighborhoods and reports the reference locations and zero maxima.
- Assess sensitivity of the implemented time decay to the weight discontinuity after minute 15. The questionnaire did not ask about acceptable walking times by service, so estimates of behavioral decay would require other data.
### OSM inputs and routing issues to resolve

Use the [feasibility and mapping audit](IMPLEMENTATION_ANALYSIS.md#current-assessment-feasibility-with-osm-and-the-available-tehran-data) as the starting point.

- **Neighborhood origins and identifiers.** Confirm the intended treatment of the two Marzdaran points in district 2 (CODE 215, ID 19) before reporting one record per neighborhood. Document origin provenance and establish a unique join key. Obtain compatible polygon boundaries for choropleth mapping or joining neighborhood populations.
- **Origin representativeness.** Compare the score from each selected neighborhood’s representative point with scores from several residential origins as a sensitivity analysis. D-14 specifies representative points for the current calculation and polygons for display. Compare raw decayed scores, 15-minute coverage and ranks by service. Keep the network, destinations, scenario inputs and reference definition fixed. Specify the population, residential-point or area denominator before aggregation. [Origin review](LITERATURE_REVIEW_SUMMARY.md#routing-origins-and-spatial-reporting-units)
- **Tag extraction and classification.** The clinic and hospital extraction and the metro station rule are implemented and tested on local OSM files (D-15 and D-16). Check whether the query and classifier can distinguish general clinics (Q3) from specialist clinics covered by Q4. Verify the metro rule on Line 5. Align Q21 extraction and classification with land, rail and air passenger terminals, including the distinction between rail terminals and Q20 metro stations. Review the proxies for Q23 electronic government service centers and Q26 neighborhood management centers. Define the role of bus platforms and metro entrances, and check first-match classification for features that provide more than one service. [Item-by-item audit](QUESTIONNAIRE_ANALYSIS.md) · [R-050](CHANGELOG.md#r-050) · [R-052](CHANGELOG.md#r-052)
- **Unit of opportunity.** Define the counting unit for each service. Deduplicate different OSM representations of the same facility while retaining distinct facilities that snap to the same network node. Resolve Q17 (public space versus cafés and pedestrian features), Q22 (access to a main street versus the number of line segments) and Q27 (mapped workplaces versus commercial land use or jobs).
- **Pedestrian entry and network connection.** Define how to use entrances for large parks, campuses, hospitals and metro stations. Decide how to measure origin and destination connectors and handle long snaps or disconnected components. Check how the selected extraction extent affects routes and destinations near the city boundary. Record cases that move across the 15-minute threshold under these choices.
- **Tehran outputs and interpretation.** Record the OSM snapshot date and extraction extent and inspect category counts, raw scores, reference maxima and their locations. Distinguish a raw zero at an origin from an unavailable city reference. Check the categories and neighborhoods setting the reference maxima for effects of classification, counting and routing rules. Interpret results as potential access to mapped opportunities. A comprehensive audit of OSM coverage is outside the research scope.

### Full run and complementary analyses

- If capacity-based analysis is retained, document direct measures, possible proxies and missing data by service. Review whether published, service-specific evidence supports any proposed conversion from area to capacity. Review population estimation from area separately if official counts require spatial redistribution or supplementation.
- For a complementary 2SFCA analysis, validate population and supply inputs and document any proxies.
- Run a full Tehran calculation using the selected common reference and check raw category values, maxima, zero-reference categories, and output layers.
- Compare the current cutoff with the alternative that reaches zero at minute 15. Assess sensitivity to walking speeds and weights once the persona parameters are available.
- Check whether `score_q*` columns and `Index_15Min` are within expected ranges and scientifically plausible.
- Finalize a reproducible end-to-end workflow and ensure outputs can be regenerated from documented inputs and parameters.

---

## 3. Spatial justice analysis and interpretation

### Completed
- Conceptual framework for spatial justice and access equity established.
- The 2SFCA supply-demand perspective and the weighted index concept defined.

### Remaining
- Explain the spatial-equity results using a scientifically defensible interpretation.
- Identify underserved neighborhoods and investigate the reasons for their scores.
- Relate the results to documented urban inequality patterns in Tehran.
- Determine and, where appropriate, calculate spatial inequality diagnostics such as a Lorenz curve, Gini coefficient, and Moran's I.
- Interpret the results in relation to residents' daily service access and urban deprivation.

---

## 4. Thesis writing and reporting

### Completed
- Literature review summary and implementation analysis drafted.
- Project methods documented in the internal project documents.

### Remaining
- Write the literature review and methodology chapters in polished academic prose.
- Explain the design rationale for time decay, the Tehran maximum per category, and questionnaire-derived weights. Present capacity per person as a complementary analysis if defensible inputs become available.
- Document assumptions, limitations, data sources, and known data weaknesses.
- Write the results, discussion, and conclusion based only on reproducible analyses.
- Develop evidence-based planning and policy recommendations from the findings.

---

## 5. Final deliverables

### Required outputs
- Literature review, methodology, results and analysis, and discussion/conclusion chapters.
- Verified references list.
- Final code and reproducible workflow.

### Remaining
- Produce the final thesis chapters and supporting outputs.
- Ensure claims and reported results are supported by actual data and reproducible analysis.
- Finalize and verify the code, documentation, and research outputs together.

---

## 6. Priority sequence

1. Address the [OSM input and routing issues](#osm-inputs-and-routing-issues-to-resolve). Resolve neighborhood identifiers, align tag extraction and classification, and settle the counting and network-entry rules.
2. Set the common reference speed and supply each persona's speed and weights once the survey-derived parameters are available. See the [walking-speed evidence](WALKING_SPEED_EVIDENCE.md) and [execution guide](../CLAUDE.md#۳-اجرای-مدل-فرصتهای-تنزلدار).
3. Run the decayed-opportunities index across the Tehran origins. Check the reference maxima, zero-reference categories, layer exports and sensitivity of scores and ranks.
4. Screen official population for resident-weighted results and decide which services, if any, have defensible inputs for a complementary 2SFCA analysis.
5. Finalize the spatial-equity analyses, thesis chapters, references and reproducible deliverables.
