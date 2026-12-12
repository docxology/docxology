# Full Text: A Local-First Visual Archive of Pen-and-Ink Science Art: Metadata, High-Resolution Renditions, and On-Device Embedding Analysis

> Extracted from `docxology-art_combined.pdf`

> 3 figures extracted to `images/`

---

## Page 1

A Local-First Visual Archive of Pen-and-Ink Science
Art: Metadata, High-Resolution Renditions, and
On-Device Embedding Analysis
A data descriptor for 943 works, 2009–2026
Daniel Ari Friedman
Active Inference Institute
daniel@activeinference.institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25024929
2026-12-09

## Page 2

Contents
1
Abstract
2
2
Introduction
3
3
Data and Archive
4
3.1
Source and scope . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
4
3.2
Metadata
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
4
3.3
Images and renditions
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
4
3.4
Temporal coverage . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
5
3.5
Duplicate review . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
5
3.6
File inventory . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
5
4
Methods
7
4.1
Acquisition and rendition selection . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
4.2
Embedding model
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
4.3
PCA, t-SNE, and k-means . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
4.4
Neighbours, image metrics, and duplicate review
. . . . . . . . . . . . . . . . . . . . . . . . .
8
4.5
Viewer and manuscript rendering . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
5
Results
9
5.1
Completeness and storage . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
5.2
Temporal profile
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
5.3
Embedding structure . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
5.4
Duplicate evidence . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
5.5
Metric coverage . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
6
Reproducibility
12
6.1
Environment
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
12
6.2
Regeneration order . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
12
6.3
Determinism and provenance
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
12
6.4
Validation boundaries
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
13
6.5
Manuscript render
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
13
7
Limitations
14
7.1
Sampling and scope
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
14
7.2
Platform and metadata dependence . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
14
7.3
Embedding and clustering limits
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
14
7.4
Image metrics and duplicate review . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
14
7.5
Licensing and reuse . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
15
7.6
Validation and interpretation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
15
8
Conclusion
16
9
References
17

## Page 3

1
Abstract
This data descriptor documents docxology-art, a local-first visual archive of 943 pen-and-ink science art-
works made by Daniel Ari Friedman between 2009 and 2026. The version 1.0.0 archive contains the complete
metadata record set, 943 archived image renditions, 943 640-pixel thumbnails, six curated collections, 2,090
distinct tags, and a dependency-free browser viewer that runs from local files. The high-resolution tree
occupies 3.04 GB and the thumbnails 103 MB. Rendition quality is uneven because it follows the sizes Flickr
offered: 867 works are archived at X-Large 4K, 20 at X-Large 3K, 33 at Large 2048, nine at Large 1600, 11
at Large, and three at Medium 640.
The descriptor separates stable metadata from derived evidence. Metadata sync, rendition acquisition, image
probing, manifest hashing, statistics, and site generation are deterministic, resumable stages with atomic
JSON writes.
The visual-analysis layer uses Apple Vision FeaturePrint revision 2 to embed each 1024-
pixel working copy as a 768-dimensional unit vector, entirely on-device and without a network call. A two-
dimensional t-SNE projection (perplexity 30, seed 42), 2D and 3D PCA views, 12 k-means clusters, and exact
top-12 cosine neighbours support browsing and exploratory comparison. The same pass computes brightness,
contrast, saturation, ink coverage, edge density, palettes, and 64-bit average hashes. The duplicate audit
isolates one near-duplicate pair: 49465092626 and 55349041831, with average-hash Hamming distance 0
and cosine similarity 0.9998. We document the archive’s provenance, validation boundaries, and limits, and
align the release with the FAIR principles [Wilkinson et al., 2016] and data citation guidance [FORCE11,
2014].
2

## Page 4

2
Introduction
Pen-and-ink science art occupies a narrow intersection: the images are made with inexpensive tools, but they
encode scientific motifs, diagrams, lettering, and commentary that reward close visual and textual study.
Daniel Ari Friedman has published 943 such works on Flickr between 2009 and 2026, under noncommercial
Creative Commons licenses [Flickr, 2026, Creative Commons, 2013]. The public photostream preserves the
works as platform records, but it does not provide a stable local corpus, a documented metadata schema,
file-integrity evidence, or an analysis layer that a reader can reproduce offline.
This paper describes the archive built to fill that gap.
It is a data descriptor and methods report, not
an art-historical interpretation. Its subject is the archive itself: what was collected, how each field was
derived, which computations produced the derived layers, how the release can be reproduced, and what the
evidence does and does not support. The distinction matters because visual archives often present derived
coordinates, clusters, and similarity scores as if they were neutral descriptions. Here the provenance of every
layer is explicit, and the interpretive limits are stated alongside the results.
The archive is deliberately local-first. High-resolution renditions, thumbnails, metadata, analysis outputs,
and the browser viewer live in one repository. The viewer is plain HTML, CSS, and JavaScript and has no
runtime dependencies. The visual-analysis stage runs on the machine that holds the images, through Apple’s
Vision framework, with no downloaded model, API key, or network request. That design keeps a study of
the corpus possible when a platform changes its terms, retires a rendition size, or stops serving an old URL.
It also makes the archive’s failures visible: a missing image is a manifest failure, a stale link is a resolver
failure, and a hash mismatch is a validation failure rather than a silent substitution.
The archive makes five contributions. First, it provides a versioned metadata schema and provenance chain
for 943 works, including source identifiers, collection membership, license fields, dates, and the untouched
Flickr size map. Second, it provides a complete local rendition set at the best available tier up to 4096 pixels,
together with 640-pixel grid previews and a manifest of dimensions, byte counts, and SHA-256 digests. Third,
it provides a reproducible on-device embedding analysis: 768-dimensional Vision FeaturePrint vectors, PCA
and t-SNE projections, 12 k-means clusters, exact cosine neighbours, image metrics, and a perceptual-hash
duplicate review. Fourth, it provides an offline viewer and a manuscript whose figures and tables are bound
to the same generated records. Fifth, it gives a bounded account of the archive’s limitations, including
platform dependence, uneven rendition quality, and the difference between geometric similarity and artistic
similarity.
The work follows the FAIR principles for findable, accessible, interoperable, and reusable data [Wilkinson
et al., 2016], and it follows the data-citation principle that a release should have a stable identifier and a
citable record separate from the paper that describes it [FORCE11, 2014]. The manuscript source is rendered
through the docxology/template standalone manuscript contract [Friedman, 2026b]; the archive itself is the
citable object [Friedman, 2026a]. The remainder of the paper describes the data and file inventory, the
acquisition and analysis methods, the results, the reproduction path, the limitations, and the release identity.
3

## Page 5

3
Data and Archive
3.1
Source and scope
The archive contains every work in the public docxology/docxology artwork export snapshot dated 2026-
10-06: 943 pen-and-ink works dated 2009–2026. The export supplies data/artworks.json and the curated
table pages/ART_COLLECTIONS.md; the sync stage copies the first and records the SHA-256 of the second.
Records remain in the export’s newest-first order. Flickr remains the authoritative source for each work’s
identity, original page, license, and remote size map [Flickr, 2026].
The unit of observation is one Flickr photo record. Inclusion is exhaustive with respect to the export: no
work is dropped for style, quality, resolution, or license. Three works lack a rendition larger than 640 pixels,
and they remain in the archive with their actual tier recorded. The archive is a derived artifact. It does not
replace the original Flickr records, and it does not claim to be a catalogue raisonné.
3.2
Metadata
Each master record preserves the source fields id, title, desc, tags, date, date_upload, views, media,
flickr_url, license, license_name, license_url, and the untouched sizes map. The sync stage adds
slug, year, decade, month, tag_count, highres, thumb, and collections. Descriptions are converted from
Flickr markup to plain text; tags are kept as published. Year and month use the date taken when present
and otherwise fall back to the upload date.
Six curated collections organize 398 memberships across the 943 works: Neuroscience & Molecular Biology
(111 works), Americana & Seals (139), Sacred Geometry & Kabbalistic Triangles (63), Collective Behavior &
Ants (46), Lettering & Verse (31), and Active Inference (8). A work joins a collection when any normalized
Flickr tag appears in the collection’s tag list, or when a configured keyword phrase occurs in the title;
matching is case-insensitive. Collections may overlap, so the counts are not a partition of the archive. The
archive contains 2,090 distinct tags. The most frequent tags are drawing (909 works), ink (907), draw (897),
and art (881).
The collection definitions, membership, and the SHA-256 of the source collection file live in data/
collections.json. A curation change therefore changes a recorded hash instead of silently rewriting the
archive’s history.
3.3
Images and renditions
The archive selects the largest Flickr-generated rendition up to 4096 pixels on the long edge, in this order:
X-Large 4K, X-Large 3K, Large 2048, Large 1600, Large, and the original-size fallback. There is no upscaling.
The fetched image is probed for format, dimensions, byte count, and SHA-256 before it enters data/image-
manifest.json; a failed probe is a fetch failure, not a silent substitution. The manifest reports complete:
true, 943 images, and an empty failure list.
The resulting distribution is uneven because it follows Flickr’s available renditions fig. 1. In total, 867 works
are archived at X-Large 4K, 20 at X-Large 3K, 33 at Large 2048, nine at Large 1600, 11 at Large, and three
at Medium 640. The 640-pixel works are retained rather than upscaled: the manifest records the tier actually
served, which is Flickr’s Medium rendition for these three files. In total, 940 of the 943 renditions have a
long edge of at least 1024 pixels. The high-resolution tree occupies 3,043,445,671 bytes (3.04 GB), and the
thumbnails occupy 102,670,149 bytes (103 MB). Thumbnails are generated locally from the high-resolution
file for 937 works and taken from Flickr’s Medium 640 rendition for six.
The manifest also records orientation from the probed dimensions: 566 landscape, 329 portrait, and 48
square works. These labels describe the image rectangle, not the composition.
4

## Page 6

3.4
Temporal coverage
Upload years span 2009–2026 with substantial gaps fig. 2. The record peaks at 186 works in 2017, followed by
145 in 2018 and 158 in 2019. No works carry 2011, 2024, or 2025 upload dates, and 2026 contains one work.
These are upload dates, not creation dates. A drawing made earlier can appear later in the photostream,
and a year with no uploads is not a year without work.
3.5
Duplicate review
The archive computes a 64-bit average hash from an 8×8 grayscale thumbnail and compares every pair by
Hamming distance. One near-duplicate pair stands out: 49465092626 and 55349041831 have distance 0
and cosine similarity 0.9998. The audit also lists lower-confidence candidates at distances 1–4. Those are
review suggestions, not confirmed duplicates and not grounds for deletion.
3.6
File inventory
tbl. 1 summarizes the files a reader needs in order to reuse or verify the release.
Table 1: File inventory for version 1.0.0. data/artworks.json is the master record set; the other JSON and
JavaScript files are derived, and the two image trees hold the local renditions.
Path
Role
Scale in version 1.0.0
data/artworks.json
Master metadata records
943 works
data/artworks-index.json
Compact navigation index
943 works
data/collections.json
Collection definitions and
membership
6 collections, 398 memberships
data/flickr-downloads.json
Current per-work rendition links
943 works
data/image-manifest.json
Dimensions, bytes, SHA-256, and
tier
943 images
data/analysis.js
Embeddings, projections, clusters,
neighbours, metrics
943 works
data/stats.json
Descriptive statistics and viewer
distributions
943 works
data/artworks.js
Viewer data bundle
943 works
images/highres/
Archived high-resolution
renditions
943 JPEG files
images/thumbs/
640-pixel grid previews
943 JPEG files
The resolution tiers are repeated as a compact table for readers who need the counts without reading the
figure tbl. 2.
Table 2: High-resolution rendition tiers recorded in data/image-manifest.json, ordered from largest to
smallest. The long-edge values are the nominal tier labels; the manifest’s probed dimensions are authoritative
for each file.
Rendition tier
Long edge (pixels)
Works
X-Large 4K
4096
867
X-Large 3K
3072
20
Large 2048
2048
33
Large 1600
1600
9
Large
1024
11
Medium 640
640
3
Total
—
943
5

## Page 7

Figure 1: High-resolution rendition tier for the 943 archived works, ordered from largest to smallest. Counts
are the tier values recorded in data/image-manifest.json: 867 X-Large 4K, 20 X-Large 3K, 33 Large 2048,
nine Large 1600, 11 Large, and three Medium 640. The rendered figure labels each bar with its count and
share; the 4K tier accounts for 91.9% of works, and 920 works (97.6%) are at least 2048 pixels on the long
edge.
Figure 2: Works per upload year, 2009–2026. Bars show annual counts from the 943 records; the red line is
the cumulative total, which reaches 943 in 2026. The peak is 186 works in 2017. Zero-height years are years
without an upload in this export, not missing data. Upload dates are not creation dates.
6

![page7_img1.png](images/page7_img1.png)

![page7_img2.png](images/page7_img2.png)

## Page 8

4
Methods
4.1
Acquisition and rendition selection
Metadata sync is a dependency-free Python stage. It prefers a sibling checkout of the public docxology/
docxology repository and otherwise reads the raw GitHub files; it writes data/artworks.json, data/
artworks-index.json, and data/collections.json through a temporary file followed by an atomic replace.
When a payload body is unchanged, the existing generated_at timestamp is reused, so an idempotent run
does not manufacture a new build time.
Flickr’s static per-size URLs contain secrets that eventually go stale, usually answering 410 Gone or 429.
The resolver reads each public photo’s size page, selects the best available rendition under the archive’s 4k
policy, and records the current download URL and any advertised dimensions in data/flickr-downloads.
json. It is resumable and defaults to one HTML request per second. The fetch stage prefers the resolved
URL and then the static candidates; it downloads to a partial file, probes the result, and records the outcome
atomically. The manifest stores width, height, bytes, format, tier, SHA-256, and source URL for every image
and thumbnail. A rerun skips verified files and retries only missing or failed ones.
The rendition policy takes the largest available generated size up to 4096 pixels on the long edge: X-Large 4K,
X-Large 3K, Large 2048, Large 1600, Large, then the original-size fallback. No image is upscaled, and the
manifest records the tier actually served; three works resolve to Medium 640. Thumbnails are 640-pixel grid
previews; fetch_images.py --thumb-mode local creates them from the high-resolution file with sips, and
six works instead use Flickr’s Medium 640 rendition. The manifest’s probed dimensions are authoritative,
not the advisory values on the size page.
scripts/validate.py checks metadata identity and duplicate identifiers, every local image and thumbnail,
manifest completeness, the recorded statistics, and the viewer data bundle. Passing --hash recomputes
SHA-256 for every file and fails on a mismatch. Validation is structural: it can establish that a file is the
file the manifest describes, not that a title or tag is correct.
4.2
Embedding model
Each high-resolution JPEG is decoded into an aspect-preserving thumbnail with a maximum long edge of
1024 pixels (kCGImageSourceThumbnailMaxPixelSize), then passed to VNGenerateImageFeaturePrintRe
quest with imageCropAndScaleOption = .scaleFit. The helper is a small Swift program that uses the
system Vision framework [Apple Inc., 2026]. It records the request’s current revision, which is revision 2 for
this release, and the dimension actually returned, which is 768. The analysis asserts that every row has the
same length. No model is downloaded, no API key is used, and no image, embedding, or metadata leaves
the machine.
In Python the matrix is rejected if it contains non-finite values or a zero vector, and every row is divided by
its L2 norm. For unit vectors 𝑣𝑖and 𝑣𝑗, cosine similarity is the dot product 𝑠𝑖𝑗= 𝑣𝑖⋅𝑣𝑗, so the published
neighbour scores are comparable across works without further rescaling. The raw FeaturePrint payload is
not assumed to be unit length.
4.3
PCA, t-SNE, and k-means
The normalized matrix is centered by subtracting its mean vector and decomposed with an economy singular
value decomposition: 𝑋centered = 𝑈𝑆𝑉⊤, with the retained scores 𝑈𝑆. For 943 works the analysis keeps 128
PCA components; the scores are not whitened. PCA signs are arbitrary, so the positive or negative direction
of a component carries no meaning.
Two display projections use the first two and first three PCA scores. The 2D plane and the t-SNE plane
share one 0.5th–99.5th percentile span across both axes; the 3D view scales each axis separately. Coordinates
are clipped to [−1.15, 1.15] so that a few extreme works cannot collapse the rest of the cloud into the centre.
The third coordinate 𝑧is a PCA score, not a t-SNE coordinate. These scales are display decisions; the PCA
and t-SNE planes are navigation aids, not metric reconstructions of the original space.
7

## Page 9

The 2D t-SNE projection uses the first 50 PCA scores, not the raw 768-d vectors [van der Maaten and
Hinton, 2008]. The configured parameters are two components, requested perplexity 30, PCA initialization,
automatic learning rate, 1000 iterations, and random seed 42. The effective perplexity is min(30, max(5, (𝑛−
1)/3)), which is 30 for 943 works. The output is robust-scaled with the same global percentile transform
used for the PCA plane.
Clusters are fit with scikit-learn’s KMeans on the first 64 PCA scores: 𝑘= 12, n_init = 20, and random_
state = 42 [MacQueen, 1967, Pedregosa et al., 2011]. Cluster identifiers are remapped after fitting so that
id 0 is the largest cluster, id 1 the next largest, and so on. Each cluster receives up to four distinctive tags.
A tag is eligible when it is absent from a generic stop list, occurs in at least 8% of the cluster (with a floor
of three works), and has lift above 1.40, where lift is the tag’s share inside the cluster divided by its share
in the archive. The display label combines the dominant curated collection, when one is present, with the
first two distinctive tags. These labels are editorial summaries of a geometric partition, not ground-truth
categories.
4.4
Neighbours, image metrics, and duplicate review
For every work the analysis retains the exact top 12 cosine neighbours in the original normalized 768-
dimensional space, sorted by descending score and then by artwork identifier. A similarity tie at the twelfth
position can therefore select an arbitrary member of the tie, but the score distribution is not approximated
or sampled.
Image metrics are computed from a 128×128 RGB resize of each high-resolution image. Brightness is mean
luma using the ITU-R BT.709 coeﬀicients; contrast is the standard deviation of luma; saturation is the
mean channel range; ink coverage is the fraction of pixels with luma below 0.32; and edge density is the
mean absolute horizontal and vertical gradient. A 96×96 median-cut quantization supplies up to six palette
colours, and an 8×8 grayscale average hash supplies a 64-bit perceptual hash. These statistics describe pixels,
not artistic quality.
Near-duplicate review compares average-hash Hamming distances. Pairs at distance at most 5 enter the
review list, which is ordered by distance and score and capped at 60 entries. Groups unite members at
distance at most 3 only when the mean cosine similarity of all member pairs is at least 0.93. This yields one
near-duplicate pair, a group of size two, in the current archive. The wider list is a review aid; it does not
delete, merge, or relabel any work.
4.5
Viewer and manuscript rendering
The viewer is plain HTML, CSS, and JavaScript. Its data is loaded as script globals so that index.html also
works when opened from file://; the page requests no external font, script, image, or tracker. It provides
a thumbnail grid, a detail view with local high-resolution images, search and filters, a t-SNE/PCA map, and
an analysis dashboard. Rendering the archive does not require a web server, although serving the directory
is recommended for correct MIME types and caching.
The manuscript is authored in Pandoc Markdown and rendered through the docxology/template standalone
manuscript contract [Friedman, 2026b]. Pandoc converts the source [MacFarlane, 2026]; the PDF route uses
XeLaTeX and natbib, while the HTML route uses citeproc, and both consume the same references.bib.
Figure labels and accessibility text are declared in figures/figure_registry.json and bound to the ren-
dered image paths.
Prose values are pinned to the version 1.0.0 artifacts named in the text, and the
manuscript source carries no build-time substitution of numeric values.
8

## Page 10

5
Results
5.1
Completeness and storage
The version 1.0.0 manifest reports complete: true, 943 high-resolution images, 943 thumbnails, and no
failures. The high-resolution tree occupies 3,043,445,671 bytes (3.04 GB), the thumbnails 102,670,149 bytes
(103 MB), and every image record carries probed dimensions and a SHA-256 digest. The resolution tiers in
tbl. 2 show a clear concentration: 867 works (91.9%) are archived at X-Large 4K, 920 (97.6%) are at least
2048 pixels on the long edge, and 940 (99.7%) are at least 1024 pixels. Only three works fall back to the
640-pixel Medium rendition.
This distribution is a property of what Flickr generated and still served, not a curatorial preference for
higher-resolution works. A work’s tier can change if a larger rendition becomes available and the fetch stage
is rerun with upgrade enabled; the manifest records the tier actually probed, so a later change is visible in
review.
5.2
Temporal profile
fig. 2 shows the upload-year profile. The archive grows slowly in its first years, accelerates through 2014–2017,
and peaks at 186 works in 2017. The cumulative curve reaches 617 works by 2018, 775 by 2019, and 943
by 2026. The zero-height years 2011, 2024, and 2025 are part of the record, not missing values: the export
contains no work with those upload years. The 2026 point is a single work uploaded on 21 June 2026.
Because these dates come from Flickr’s upload metadata, they measure when a work entered the photostream,
not when it was drawn. The archive preserves the distinction by naming the field date_upload alongside
date. Any chronological argument about the artist’s development should use the dates with that caveat,
and should check individual records where the two fields differ.
5.3
Embedding structure
The 943 works form 12 k-means clusters whose sizes range from 53 to 141 and sum to 943. In data/analysis.
js, the largest cluster contains 141 works and its label combines Neuroscience & Molecular Biology with the
tags blackandwhite and triangle. The next largest contains 110 works and its label combines Americana
& Seals with the tags lettering and letters; a third contains 100 works and its label begins with the
tags rojo and contrast. The smallest cluster contains 53 works and its label combines Sacred Geometry
& Kabbalistic Triangles with the tags trippy and pattern. Nine of the twelve label values begin with a
dominant curated collection; three are built from distinctive tags alone. The figure legend shows the first
three tags for each cluster, so it displays the tag part of each label and the cluster size.
fig. 3 displays the t-SNE plane with cluster colours, numbered centres, and a legend that gives each cluster’s
tag summary and size. The clusters overlap substantially. That overlap is expected: the partition minimizes
within-cluster variance in a 64-dimensional PCA space, while the figure shows a different, nonlinear 2D
projection. Neither the colours nor the labels identify an artwork’s genre. They provide a coarse way to
move through 943 works and to compare a work with its neighbours.
The archive also reports exact top-12 cosine neighbours for every work. Those neighbours are computed in
the original 768-dimensional FeaturePrint space, so they do not inherit the distortion of the t-SNE plane.
The neighbour lists are the appropriate evidence for visual similarity; the map is the navigation aid.
5.4
Duplicate evidence
The duplicate audit reports one near-duplicate pair. Works 49465092626 and 55349041831 have average-
hash Hamming distance 0 and cosine similarity 0.9998, which is consistent with the same artwork being
represented twice in the photostream. The archive keeps both records and both files. A duplicate finding is
evidence for review, not a license to delete a record that may have distinct metadata, comments, or views.
9

## Page 11

Figure 3: Two-dimensional t-SNE projection of the 943 works from 768-dimensional Apple Vision Fea-
turePrint revision 2 embeddings, coloured by the 12 k-means clusters. The projection uses the first 50 PCA
scores, perplexity 30, PCA initialization, 1000 iterations, and seed 42. Numbers mark cluster centres; the
legend gives each cluster’s tag summary and size. Axes are robustly scaled t-SNE coordinates without units,
and cluster overlap is expected.
10

![page11_img1.png](images/page11_img1.png)

## Page 12

Lower-confidence candidates appear at Hamming distances 1–4.
Their cosine scores are lower than the
distance-0 pair, and the group rule requires a mean cosine of at least 0.93, so they remain candidates rather
than confirmed duplicates. No work was removed or merged on the basis of the audit.
5.5
Metric coverage
Brightness, contrast, saturation, ink coverage, edge density, a six-colour palette, and a 64-bit average hash
are present for all 943 works. These metrics can support stratified sampling, figure selection, or quality
control on the image pipeline. They cannot establish artistic quality, originality, or historical importance,
and they should not be used as a ranking of the works.
11

## Page 13

6
Reproducibility
6.1
Environment
The metadata, fetch, site, and validation stages use only the Python standard library. Visual analysis needs
numpy, scikit-learn, and pillow, which the Makefile supplies through uv so they do not enter the viewer’s
runtime:
uv run --with numpy --with scikit-learn --with pillow \
python3 scripts/analyze_images.py
Embeddings are produced by scripts/vision_embed.swift, which requires macOS, a Swift toolchain, and
the system Vision framework. The manuscript needs Pandoc and a XeLaTeX installation with the Latin
Modern fonts [MacFarlane, 2026, Friedman, 2026b].
No analysis step downloads a model or contacts a
remote service; only metadata sync, link resolution, and image fetching use the network, and those stages
are explicit.
6.2
Regeneration order
The archive stages are independent and write disjoint file sets. Run them in dependency order:
make sync
make resolve
make fetch
make analyze
make site
make check
make test
make sync refreshes metadata from the public export. make resolve obtains current Flickr download links.
make fetch downloads missing renditions and thumbnails, skipping files that already match the manifest.
make analyze builds the embeddings, projections, clusters, neighbours, metrics, and duplicate review. make
site rebuilds the viewer data bundle and statistics. make check validates the result, and make test runs
the standard-library unit tests.
The analysis cache is .cache/embeddings.f32 plus .cache/embeddings.meta.json. The cache is reused
only when the artwork count, file sizes, and modification times match the current inputs; --force-
embeddings rebuilds it. A changed high-resolution file therefore invalidates the cache instead of silently
mixing old and new vectors.
6.3
Determinism and provenance
The t-SNE and k-means stages are seeded with 42, k-means uses n_init = 20, and the projections read fixed
PCA scores. JSON writers use a temporary file followed by an atomic replace, and an unchanged payload
keeps its previous generated_at value. These choices make repeated runs on one machine reproducible in
content. They do not promise bit-for-bit identical floating-point output across scikit-learn, NumPy, macOS,
or Vision revisions; the model and revision are recorded so a future difference is attributable.
data/artworks.json records the source repository, source paths, source count, and the source’s gener-
ated_at value.
data/collections.json records the SHA-256 of the exact collection file used.
data/
image-manifest.json records a SHA-256 for every high-resolution image and thumbnail. data/analysis.
js records the model name, revision, dimension, normalization, metric, projection parameters, cluster param-
eters, and its own build time. Together these fields make the release’s inputs and derived state inspectable
without relying on this paper’s prose.
12

## Page 14

6.4
Validation boundaries
make check runs scripts/validate.py. It checks metadata identity and duplicate identifiers, the presence
and readability of every local image and thumbnail, manifest completeness, recorded statistics, and the
viewer data bundle. python3 scripts/validate.py --hash additionally recomputes every SHA-256 and
fails on mismatch. The tests exercise the sync, fetch, build, analysis, and validation code with local fixtures;
they do not certify that a title, tag, or collection assignment is semantically correct.
Structural validation is deliberately separated from scholarly judgment. A green check means the archive is
internally consistent with its manifest. It does not mean that the corpus is representative, that the licenses
were interpreted for a particular reuse, or that the clusters correspond to art-historical categories.
6.5
Manuscript render
The manuscript configuration enables PDF and HTML and disables slides, DOCX, and EPUB. The render
is performed with the docxology/template standalone manuscript pipeline at the pinned template revision,
not by a command in this repository’s Makefile. This section therefore documents the data pipeline only;
README.md gives the exact render and validation commands and the template checkout revision.
The manuscript uses the same bibliography for both editions: natbib for the PDF and citeproc for HTML.
Figure accessibility text is authored in figures/figure_registry.json, so a figure cannot silently lose its
alternative when the rendered format changes. Prose values are pinned to the version 1.0.0 artifacts and
name their source in the surrounding text; the manuscript source contains no build-time substitution of
numeric values.
13

## Page 15

7
Limitations
7.1
Sampling and scope
The archive is exhaustive with respect to one public export of one artist’s Flickr photostream, not a probabil-
ity sample of pen-and-ink art. It supports statements about these 943 records and should not be generalized
to other artists, periods, or platforms without a new sampling frame. The export snapshot is dated 2026-
10-06; later uploads, deletions, edits, or license changes are outside the version 1.0.0 record unless the sync
stage is rerun and a new version is released.
The archive is also not a catalogue raisonné.
It does not adjudicate attribution, completion, exhibition
history, or provenance beyond the Flickr record. Titles and descriptions are the artist’s published metadata,
and the archive preserves them rather than correcting them.
7.2
Platform and metadata dependence
Flickr is a live platform. Its size labels, generated renditions, download links, and metadata can change. The
resolver exists because per-size secrets expire, and the manifest records the URL and SHA-256 that actually
produced each local file. A future fetch can therefore fail, or obtain a different rendition, without rewriting
the evidence for an earlier run.
Upload dates are not creation dates, and view counts are time-dependent. Descriptions are converted from
HTML to plain text, which can lose emphasis or link structure.
Tags are kept as published, including
variants and misspellings; collection matching normalizes case and whitespace but does not lemmatize or
disambiguate.
A work can therefore be absent from a collection that a human reader would expect, or
present because of a broad keyword.
Three works have no rendition larger than 640 pixels. The archive retains them rather than upscaling, but
their effective resolution is far below the rest of the corpus. Any image-level comparison that treats all 943
works as equally resolved is misleading.
7.3
Embedding and clustering limits
Apple Vision FeaturePrint revision 2 is a general-purpose image embedding, not a model trained for pen-and-
ink drawings, scientific diagrams, or art historical classification [Apple Inc., 2026]. Its 768 dimensions have
no named semantic axes. The model is opaque, closed, and tied to Apple’s framework; a revision change can
alter every distance even when the images do not change. The archive records the revision and dimensions
so that such a change is visible, but it cannot reproduce an unavailable revision on another platform.
The t-SNE plane preserves local neighbourhood structure at the expense of global distances [van der Maaten
and Hinton, 2008]. Two distant regions of the map are not a measured dissimilarity, and the axes have
no units.
The 12-cluster k-means partition is a fixed choice, fitted on PCA scores rather than the raw
embeddings; a different 𝑘, initialization, or feature space would produce a different partition [MacQueen,
1967]. Cluster labels come from distinctive tags and a dominant collection. They are editorial summaries,
not validated categories, and no inter-rater reliability study was performed.
Exact top-12 cosine neighbours are more stable than the map, but cosine similarity in FeaturePrint space is
still a model-specific notion of visual similarity. It can group works by paper tone, line weight, or framing
rather than by subject. A neighbour list is evidence for comparison, not an interpretation of influence or
meaning.
7.4
Image metrics and duplicate review
Brightness, contrast, saturation, ink coverage, edge density, palettes, and average hashes are low-level pixel
statistics. They are sensitive to exposure, scanning, JPEG compression, and background paper. They do
not measure draftsmanship, legibility, iconographic content, or aesthetic value. Palette extraction uses a
median-cut quantization and does not recover artist pigments.
14

## Page 16

The duplicate audit uses a 64-bit average hash, which is robust to small global changes but weak against
crops, rotations, overlays, or strong recompression. A Hamming distance above 5 does not prove that two
works are different, and a low distance does not prove that they are the same file. The one reported pair is
strong evidence because the hash distance is 0 and the embedding similarity is 0.9998, but even that pair
was retained rather than merged. The wider candidate list is a review queue.
The archive does not perform optical character recognition. Lettering, captions, and handwritten text inside
the works are not transcribed, so the search index covers titles, descriptions, tags, and collection labels, not
the words drawn in the images.
7.5
Licensing and reuse
The repository license is CC BY-NC 4.0, but the images retain their per-work Flickr licenses: 942 works are
CC BY-NC 2.0 and one is CC BY-NC 4.0. The repository license does not relicense an image, and a reuse
must satisfy the image’s own license and attribution terms. Noncommercial restrictions apply. The archive
does not provide legal advice or a rights clearance for any work.
7.6
Validation and interpretation
The validation suite establishes internal consistency: identifiers, files, dimensions, hashes, manifests, statis-
tics, and the viewer bundle agree. It cannot establish that a record is historically accurate, that a collection
assignment is apt, or that a cluster is meaningful. Those are interpretive judgments that require reading the
works and the metadata.
Finally, the archive is not a preservation system. It stores JPEG renditions obtained from a platform, not
camera-original files, and it does not implement fixity monitoring, replicated storage, or format migration
beyond the manifest’s hashes.
Long-term preservation would require an independent repository with a
preservation policy.
15

## Page 17

8
Conclusion
The archive turns a platform-bound photostream into a documented local corpus: 943 works, 943 renditions,
943 thumbnails, six collections, 2,090 tags, a metadata schema, a file-integrity manifest, and a visual-analysis
layer that runs on the machine that holds the images. The data descriptor adds what a gallery alone does
not provide: provenance for each stage, explicit rendition tiers, exact hash and embedding evidence, and a
reproducible path from the public export to the rendered manuscript.
The analysis is intentionally modest in its claims. Twelve clusters, a t-SNE map, and top-12 neighbour
lists are useful ways to move through 943 works, but they are model-dependent summaries rather than
art-historical conclusions. The near-duplicate audit is strong for the one distance-0 pair and advisory for
everything else. The archive’s value lies in making those distinctions visible, so that a reader can reuse the
images and metadata without inheriting an unstated interpretation.
Several extensions would strengthen the resource without changing its identity. Optical character recognition
could make lettering and handwritten text searchable. A human-coded sample could test whether the cluster
labels correspond to recognizable visual categories. Additional artists or periods would turn a single-artist
archive into a comparative corpus, but would also require a new sampling frame and new license review. A
preservation repository with replicated storage and format migration would address the long-term fixity gap
that a GitHub repository and a manifest cannot close.
Version 1.0.0 is published at https://github.com/docxology/docxology-art, with the browser edition at
https://docxology.github.io/docxology-art/. The Zenodo record carries the concept DOI 10.5281/
zenodo.25024929 and the version DOI 10.5281/zenodo.25024930, with the record at https://zenodo.
org/records/25024930. The repository and manuscript are licensed CC BY-NC 4.0. The images retain
their per-work licenses: 942 works under CC BY-NC 2.0 and one under CC BY-NC 4.0. Reuse of an image
must satisfy that image’s license, and the archive does not relicense any work.
16

## Page 18

9
References
Bibliography entries are drawn from references.bib and any supplemental bibliography files in this direc-
tory. Citation keys in the manuscript use Pandoc bracket syntax; the PDF edition resolves them through
natbib and the HTML edition through citeproc.
Apple Inc. VNGenerateImageFeaturePrintRequest. https://developer.apple.com/documentation/vision/v
ngenerateimagefeatureprintrequest, 2026. Apple Developer Documentation, Vision framework; accessed 9
December 2026.
Creative Commons. Attribution-NonCommercial 4.0 international (CC BY-NC 4.0). https://creativecomm
ons.org/licenses/by-nc/4.0/, 2013. License deed; accessed 9 December 2026.
Flickr. Flickr services: API documentation. https://www.flickr.com/services/api/, 2026. Accessed 9
December 2026.
FORCE11. Joint declaration of data citation principles. https://force11.org/info/joint-declaration-of-data-
citation-principles-final/, 2014. Accessed 9 December 2026.
Daniel Ari Friedman. docxology-art: A local-first visual archive of pen-and-ink science art. https://github
.com/docxology/docxology-art, 2026a. Archive repository, version 1.0.0.
Daniel Ari Friedman. A template/ approach to Reproducible Generative Research: Architecture and Er-
gonomics from Configuration through Publication, 2026b. URL https://zenodo.org/records/19139090.
Research Project Template, version 5.2.0.
John MacFarlane. Pandoc: A universal document converter. https://pandoc.org, 2026. Accessed 9 December
2026.
J. MacQueen. Some methods for classification and analysis of multivariate observations. In Proceedings of
the Fifth Berkeley Symposium on Mathematical Statistics and Probability, Volume 1: Statistics, pages
281–297, Berkeley, CA, USA, 1967. University of California Press. URL https://projecteuclid.org/euclid
.bsmsp/1200512992.
Fabian Pedregosa, Gaël Varoquaux, Alexandre Gramfort, et al. Scikit-learn: Machine learning in Python.
Journal of Machine Learning Research, 12:2825–2830, 2011. URL https://jmlr.org/papers/v12/pedregos
a11a.html.
Laurens van der Maaten and Geoffrey Hinton. Visualizing data using t-SNE. Journal of Machine Learning
Research, 9:2579–2605, 2008. URL https://jmlr.org/papers/v9/vandermaaten08a.html.
Mark D. Wilkinson, Michel Dumontier, IJsbrand Jan Aalbersberg, et al. The FAIR guiding principles for
scientific data management and stewardship. Scientific Data, 3:160018, 2016. doi: 10.1038/sdata.2016.18.
URL https://doi.org/10.1038/sdata.2016.18.
17


---
*Extraction method: pymupdf*
