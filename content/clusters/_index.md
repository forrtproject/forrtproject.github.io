+++
# FORRT Clusters — full taxonomy (SEO + landing)
# Use _index.md (not index.md) so Hugo treats /clusters/ as a section and builds /clusters/cluster-N/ pages.
type = "clusters"
layout = "single"
# `title` → <title> and Open Graph (both append "| FORRT"), JSON-LD — not the on-page H1
title = "FORRT Clusters: Open and Reproducible Science Topics"
# Visible page heading (short); reverse of pre-SEO "FORRT's Clusters"
heading_title = "FORRT's Clusters"

# Used in <meta name="description"> and Open Graph
summary = "FORRT's 11 clusters of open scholarship topics, each with sub-clusters and references for teaching and mentoring."

# Page bundle image → og:image, twitter previews, etc. (see site_head sharing_image_resource)
sharing_image_resource = "FORRT_Clusters.webp"
sharing_image_alt = "Diagram of FORRT's eleven open science clusters taxonomy"

keywords = [ "open science clusters", "reproducible research", "FORRT taxonomy", "replicability", "open scholarship", "research transparency", "FAIR data", "meta-research", "research integrity", "teaching open science" ]

draft = false

[sitemap]
  changefreq = "monthly"
  priority = 0.9
+++
