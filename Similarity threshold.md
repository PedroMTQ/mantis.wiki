# Defining a similarity threshold


In order to set a similarity threshold, we annotated all the Swiss-Prot reviewed proteins created after 2010 (as of 2020/04/14) and checked which annotations contained Enzyme commission numbers, Gene ontology identifiers, or KEGG orthology identifiers. We then evaluated whether the text description of each annotation was similar and whether they agreed or disagreed in the previously listed identifiers. The similarity score of the annotation descriptions from Mantis and Swiss-Prot was calculated (0 to 1, 1 being very similar annotation descriptions) and plotted.

![scatter_nlp](./Images/scatter_nlp.png)

The group with agreeing identifiers (plots on the left) clustered at 1 and 0 and the group of disagreeing identifiers (plots on the right) clustered close to 0. We then defined the similarity score as 0.8 (0-1). We used sensitivity and specificity to evaluate the performance of our method, where:
- True-positives (TP) = similarity score is above the threshold and identifiers agree
- True-negatives (TN) = similarity score is below the threshold and identifiers disagree
- False-positives (FP) = similarity score is above the threshold and identifiers disagree
- False-negatives (FN) = similarity score is below the threshold and identifiers agree
- Specificity = ${\frac{TN}{TN+FP}}$
- Sensitivity = ${\frac{TP}{TP+FN}}$

The average specificity and sensitivity between all identifiers was 89\% and 59\% respectively.
The main goal of the current analysis is on assessing whether we are able to correctly identify which annotations have a dissimilar description and don’t have intersecting identifiers (specificity).
In the current scenario, sensitivity is unimportant for two reasons:
- the reference datasets from Mantis may contain data from Swiss-Prot (TPs inflation)
- two annotations may completely agree in identifiers but, while describing the same function, be lexically different (FNs inflation)

In conclusion, with high specificity (89\%) we may conclude that our approach is capable of correctly identifying when annotation descriptions are similar enough to be considered complementary. 

