---
id: cluster_analysis
type: Tool
domain: "Analyze Phase"
aliases: ["Clustering", "k-means", "hierarchical clustering", "dendrogram", "segmentation"]
tags: [lssbb/Tool, domain/analyze, phase/analyze]
bok: "ASQ CSSBB VI.A.3"
---
# Cluster Analysis

> Unsupervised techniques (hierarchical clustering with dendrograms, k-means) that group observations so that items in the same cluster are more similar to each other than to items in other clusters, based on a distance measure across several variables.

| Method | How | Notes |
|---|---|---|
| **Hierarchical (agglomerative)** | Start with every item alone; repeatedly merge the closest clusters; display a dendrogram | Linkage choice matters (Ward, complete, average) |
| **k-means** | Choose k; assign items to the nearest centroid; recompute; repeat | Needs k in advance (elbow / silhouette methods); sensitive to scaling and outliers |

**Always standardize the variables** with different units before clustering.

**LSS uses:** customer segmentation for VOC ([[Customer Segmentation]]); grouping products with similar routings into **product families** for [[Cellular Manufacturing (Work Cells)|cells]] and value streams; grouping failure reports or service tickets by similarity.

## Relationships

- **is part of**: [[Multivariate Analysis]]
- **is a type of**: [[Multivariate Analysis (Overview)]]
- **is related to**: [[Cellular Manufacturing (Work Cells)]], [[Customer Segmentation]], [[Multivariate Analysis (Overview)]]
- **is used in**: [[Analyze Phase]]
