# Open Items and Remaining Work

This document groups unfinished work by research component. Implementing and validating the 15-minute city accessibility score is one component of the broader thesis, alongside literature synthesis, spatial-equity analysis, and thesis writing.

See the [changelog and request log](CHANGELOG.md) for the reviews, decisions, and questions that inform these items.

---

## 1. Literature review and theoretical foundation

### Completed
- Papers in `papers/` reviewed and summarized in [the literature review summary](LITERATURE_REVIEW_SUMMARY.md).
- Implementation analysis documented in [the technical review](IMPLEMENTATION_ANALYSIS.md).
- Theoretical and methodological foundations for the 15-minute city, accessibility, distance decay, and 2SFCA documented.

### Remaining
- Finalize the core papers to cite in the thesis and distinguish primary sources from background sources.
- Develop the consolidated summary into a polished academic literature review chapter.
- Add and verify APA-style in-text citations and full references.
- Distinguish literature supporting the conceptual framework from literature supporting the methods.

---

## 2. Implement and validate the 15-minute city score

This work package covers the full score calculation, from demand and service data through the category scores and the weighted `Index_15Min`. It is a component of the research, not the whole thesis.

### Completed
- Core calculation pipeline implemented in `src/main.py`: walk-network distance, distance decay, 2SFCA-style supply-demand calculation, score capping, weighted aggregation, and output generation.
- OSM category mapping and network-node assignment implemented.
- Capacity and geometry processing logic established.
- Questionnaire responses collected and held by the researcher. They will be added to the repository in a later phase.
- Research design specifies that personas are derived from questionnaire responses and differ in service-importance weights and walking speeds.
- Walking speeds will be assumed from published research using each persona's mean age and other relevant characteristics.

### Remaining
- Verify the older official neighborhood population dataset identified by the researcher. Record source, reference year, join keys and boundary alignment. Use it where required by the selected model or the equity analysis.
- Once the questionnaire responses are added, define and document a reproducible procedure for deriving and interpreting personas from them.
- Determine and document the response-to-weight procedure and calculate and validate service-importance weights for each persona (including AHP consistency checks if AHP is used).
- Use the [walking-speed evidence and methods note](WALKING_SPEED_EVIDENCE.md) and the [reviewed papers](LITERATURE_REVIEW_SUMMARY.md#walking-speed-evidence-for-tehran-personas). Once persona profiles are available, match reference and sensitivity speeds to the observed age and mobility characteristics; document the rationale and test a common-speed comparison.
- Apply persona-specific weights to the index and walking speeds to the 15-minute network catchments. The current pipeline uses one provisional weight set and a 1,200 m baseline catchment.
- Decide which outputs to report, including how to present persona-specific results and whether to report an aggregate index.
- Validate that the implemented OSM-tag-to-questionnaire-category mapping matches the study's predefined categories.
- Align the OSM query and the classifier. The classifier accepts healthcare-only and railway-only tags omitted from the query, and its broad railway-station rule can assign a non-metro station to the metro category.
- Compare proximity and cumulative-opportunity measures, with and without distance decay, against 2SFCA. Record what each measure captures, the data it requires, and which equity claims it supports.
- If capacity-based analysis is retained, document direct measures, possible proxies and missing data by service. Review whether published, service-specific evidence supports any proposed conversion from area to capacity. Review population estimation from area separately if official counts require spatial redistribution or supplementation.
- Validate finite, positive input populations and capacities before scoring. Document and log when default area or inferred hospital capacity is used.
- Correct and validate spatial calculations that require a projected CRS, including neighborhood demand-point/centroid generation.
- Run a pilot on a subset of neighborhoods, keeping nearby demand that competes for facilities in the first 2SFCA step. Inspect intermediate values and output ranges before a full Tehran calculation.
- Run sensitivity analysis for the distance-decay parameter and access threshold; assess weight sensitivity after the MCDA weight workflow is implemented.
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
- Explain the methodological rationale for combining 2SFCA, distance decay, capping, and questionnaire-derived weights.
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

1. Review walking-speed evidence for use with questionnaire-derived personas. This review can proceed before the questionnaire data are added.
2. Compare 2SFCA with network-based alternatives using existing and new studies. Verify the official population dataset and screen capacity evidence to determine which comparisons are feasible before investing in capacity estimates.
3. Once the questionnaire responses are added, derive personas, service weights and representative speeds. Validate the chosen pipeline, its category mapping and its spatial processing in a pilot.
4. Run the full calculation, sensitivity and spatial-equity analyses.
5. Finalize the thesis chapters, references and reproducible deliverables.
