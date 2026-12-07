# Full Text: Rendering H3 Cells on Mercator and Dymaxion Maps

> Extracted from `h3-dymaxion.pdf`

---

## Page 1

Rendering H3 Cells on Mercator and Dymaxion Maps
Projection seams, local distortion, and sampled coverage
Daniel Ari Friedman
FractiAI
Active Inference Institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.24796567
December 3, 2026
1
Abstract
A map can draw the same H3 cell on a tiled Mercator map or an unfolded Dymaxion net. The two routes share the
geographic boundary and use different coordinate orders, units, and rules at seams. We specify those interfaces and test
point round trips and rendered seams. We also compare a bounded grid sampler with exhaustive cell-center membership
through H3 resolution 4, and estimate local map distortion with spherical tangent probes calibrated against analytic
Mercator. The results separate reversible coordinate conversion from map distortion, and the number of cells drawn from
the completeness of a viewport query. These distinctions help explain what an interactive map can show under a fixed
sampling budget.
Figure 1: Geographic input vertices for Leaflet and the projected Airocean SVG output for the same H3 cell. The panels
use separate scales and omit basemap imagery.
2
How the client draws an H3 cell
Geodesic discrete global grids organize cells over the Earth at multiple resolutions. H3 provides the indexing operation
for this application, assigning an identifier to the cell containing a geographic position at a chosen resolution. [Sahr et al.,
2003, H3 contributors] Drawing the cell leaves the identifier intact. The application can present different sampled sets in
different views because the geographic view samples the current viewport and the Dymaxion view samples a grid spanning
the globe. A move event supplies geographic bounds, center, and zoom on the tiled map. Controls supply a view choice
and an inclusive range of integer H3 resolutions. Sampling yields cell identifiers, and the rendering route supplies the
corresponding geometry. This separates the map state, the selected H3 cells, and their displayed shapes. [H3 contributors,
2026, docxology, 2026f,e]
2.1
Coordinate order and units
Write g = (𝜑, 𝜆) for a geographic location, with latitude 𝜑and longitude 𝜆in degrees.
For a fixed resolution r,
latLngToCell(𝜑, 𝜆, r) yields one H3 identifier. The default cellToBoundary emits each boundary vertex in the same

## Page 2

latitude-first order. Its GeoJSON mode instead emits longitude first and repeats the initial position to close the ring. The
point projection helper adapts a latitude-first input to D3’s longitude-first convention. The inverse adapts the result back
to latitude first. D3’s forward output is an ordered pair on a plane with the projection’s configured scale and origin. [H3
contributors, 2026, Butler et al., 2016, D3 contributors, a, docxology, 2026c]
Table 1: A numeric pair needs an order, units, and an operation that gives it meaning.
Interface or payload
Order
Units and role
H3 default boundary or Leaflet
geographic input
Latitude, longitude
Angular degrees
H3 GeoJSON boundary or D3 geographic
input
Longitude, latitude
Angular degrees
Leaflet Web Mercator CRS position
x, y
Projected metres before the layer’s pixel
transform
D3 projected point or emitted SVG
vertex
x, y
Drawing units for the configured scale
and origin
H3 cell identifier
Encoded index
Identity at one H3 resolution
Figure 2: H3 supplies geographic boundary vertices. The geographic route passes latitude first to Leaflet. The planar
route passes longitude first to D3 and draws the projected x and y output.
2.2
Geographic Web Mercator and longitude copies
Mercator maps coordinates from the globe to a rectangular plane. The tiled route supplies geographic vertices to Leaflet,
whose default map coordinate reference system is EPSG:3857. [Snyder, 1987] In Leaflet’s spherical Mercator implemen-
tation, the projection computes x = R × 𝜆and y = (R/2) × log((1 + sin 𝜑)/(1 −sin 𝜑)) with longitude and
latitude in radians. The radius is 6,378,137 metres and the latitude is clamped to about 85.0511° north or south. Leaflet
places those projected positions in the tile and layer coordinate system at the chosen zoom. The D3 Mercator helper uses
its own scale and origin for point projections. The app’s Robinson option selects the same geographic route as Mercator.
[Leaflet contributors, a,b,c, docxology, 2026c]
Longitudes that differ by a full turn denote the same meridian. The geographic adapter makes that equivalence explicit
for each cell. Let w(a) reduce an angular difference to the interval from −180° inclusive through 180° exclusive. Given
viewport longitude 𝜆0, cell-center longitude 𝜆c, and vertex longitude 𝜆v, the adapter chooses a center copy 𝜆c' = 𝜆0 +
w(𝜆c −𝜆0) and uses 𝜆v' = 𝜆c' + w(𝜆v −𝜆c). It preserves the vertex latitude. This keeps a boundary near 180° on
a continuous longitude interval even if its canonical vertices straddle ±180°. [docxology, 2026e, Leaflet contributors, a]
2

## Page 3

2.3
Dymaxion winding and seam clipping
The Buckminster Fuller Institute credits Buckminster Fuller and Shoji Sadao with developing the current Dymaxion map.
The client uses the Airocean implementation in d3-geo-polygon to stream each closed H3 ring. [Buckminster Fuller
Institute, D3 contributors, 2026] The H3 GeoJSON output supplies longitude-first pairs with counterclockwise traversal.
D3’s spherical convention treats a clockwise outer ring as the smaller region on the sphere. The adapter preserves each
pair and reverses the traversal so that D3 streams the intended cell. The Airocean library supplies the orientation and
clipping for the unfolded icosahedral net. A boundary crossing a cut is emitted in separate planar subpaths, each still
associated with the same H3 identifier. The globe outline and graticule share that projection and the view bounds come
from the projected outline. [H3 contributors, 2026, Butler et al., 2016, D3 contributors, b, 2026, docxology, 2026d]
Figure 3: The Airocean projection cuts H3 cell 801bfffffffffff into two closed SVG pieces. They contain four and seven
emitted vertices, including repeated positions where present, and represent one cell.
The point helpers admit finite coordinates and return an unavailable value when a forward or inverse result is unavailable.
A pointwise inverse concerns the location returned from one projected point. Polygon clipping concerns how the entire
ring crosses the faces of the net. A point round trip and a seam test therefore observe different parts of the pipeline.
[docxology, 2026c,d]
2.4
Bounded sampling at each resolution
The sampler validates geographic bounds, clamps latitude to the poles, and interprets east and west as the angular interval
encountered moving eastward. It reduces longitude to a canonical interval and samples a full turn when the raw bounds
span at least 360°. It uses ten intervals per nondegenerate axis and includes both endpoints. A collapsed axis contributes
one coordinate. The probe list Q(B) for bounds B therefore has at most 121 entries, which can include coincident locations
at wrapped endpoints. [docxology, 2026e]
At resolution r, the selected set is S_r(B) = {latLngToCell(q, r) for q in Q(B)}. The implementation deduplicates
3

## Page 4

identifiers within each resolution. Several positions can produce the same identifier, so |S_r(B)| ≤|Q(B)| ≤121. Over
an inclusive selection from resolution 0 through 15, the total count across layers is bounded by 16 × 121 = 1,936. This
bound applies to IDs sent to the renderer. The number of emitted path fragments depends on clipping, and other browser
work depends on the view. [docxology, 2026e,d]
The view reports the active resolution range and the number of rendered samples. Selecting a visible sample exposes its
H3 identifier, resolution, and geographic center. The Dymaxion view projects that center to the same SVG plane as the
boundary and marks its position, including at resolutions where an outline is hard to distinguish. Counts add samples
across the active resolution layers.
3
Evaluating placement, sampling, and distortion
Run the software and measurement checks from the repository root with the Node.js release in .node-version.
npm --prefix client ci
npm run check
node docs/manuscript/evidence/measure.mjs --check
node docs/manuscript/evidence/coverage.mjs --check
node docs/manuscript/evidence/distortion.mjs --check
The software tests use an asymmetric H3 cell at latLngToCell(37.77, -122.42, 8) to expose swapped axes in the
geographic adapter. They check the full boundary and compare the first vertex against [37.768823, -122.416823] in
latitude and longitude degrees. They also test equivalent viewport longitude copies, point extents, and one bound for every
resolution layer. The application test uses local Leaflet substitutes for its geographic branch and the actual SVG for its
Dymaxion branch. It exercises keyboard resolution changes, switching views, and preservation of the previous geographic
center and zoom. The production gate includes ESLint, TypeScript, and the Vite build. [docxology, 2026b,g,a]
The locked check passed all 31 Vitest tests across five files on Node.js 26.14.0. A separate production-build check used
Chromium 156.0.8078.79 at viewport widths of 320, 390, and 1,280 CSS pixels, each at a height of 800 pixels. Playwright
intercepted geographic tile requests and supplied a local fixture. The check exercised keyboard selection, touch and pointer
inspection, switching views, and visibility of the selected cell’s center marker. The full Dymaxion resolution range produced
1,458 SVG cell path elements at each tested width. This count describes rendered elements, which can contain several
clipped subpaths.
The measurement script loads the same projection, path, and sampling helpers the client uses. It ran on Node.js 26.14.0
with h3-js 4.5.0, d3-geo 3.1.2, and d3-geo-polygon 2.1.0. The receipt records those versions along with SHA-256 digests of
the client lockfile and the measured utility sources. Checksums bind those inputs to the replay. The point-grid, path, and
workload checks can be reproduced from the baseline receipt and project sources. Separate receipts bind the exhaustive
center counts and the local distortion estimates to the sampler and projection implementations.
3.1
Point round-trip residuals
The point grid contains 2,376 locations.
Latitude runs from −80° through 80° and longitude from −177.5° through
177.5°, each in 5° steps. Each helper projects every point and attempts to invert the result. Forward and inverse failures
are counted separately. Mercator and Dymaxion use the same input grid, and the measurement compares the original
geographic coordinates with their restored values before SVG serialization.
The residual is the spherical central angle between those positions. The script first wraps the longitude difference onto the
shorter arc, then converts differences and latitudes to radians. If h is the sum of sin2(Δ𝜑/2) and cos(𝜑) × cos(𝜑') ×
sin2(Δ𝜆/2), the angle is 2 asin(√h), converted back to degrees. Clamping h to the interval from 0 to 1 protects the
inverse trigonometric step from rounding. The central-angle form measures a common angular distance across latitudes.
Component residuals are retained in the receipt as diagnostics.
Table 2: Round-trip results on the shared coordinate grid. Maxima are rounded from the checked measurement receipt.
Projection helper
Forward failures
Inverse failures
Residuals above
0.0000001°
Maximum central angle
D3 Mercator
0
0
0
3.27 × 10-14°
D3 Airocean
0
0
0
6.91 × 10-11°
4

## Page 5

Figure 4: Grid maxima and residuals at six named locations for both projection helpers. Forward and inverse failures are
counted separately in the measurement receipt.
The Airocean grid maximum occurred at latitude −30° and longitude 102.5°. A separate check uses named points in
San Francisco, Quito, Tokyo, Reykjavík, Cape Town, and Sydney. These residuals describe numerical self-consistency
under the tested grid and dependencies. Area, shape, and distance distortion need a geographic reference external to the
projection pair. The precision of serialized SVG paths needs a separate comparison using the emitted drawing coordinates.
3.2
Split paths at the unfolded net
The script renders each of the 122 H3 resolution-zero cells through the same Airocean geometry path as the application.
It counts closed SVG subpaths from the emitted drawing commands and checks that their coordinates are finite. Of the
base cells, 87 produce one piece, 31 produce two, three produce three, and one produces four. The seam fixture in fig. 3
produces two pieces with four and seven emitted vertices. Its longest segment, including the closing segment of each piece,
is 63.994 SVG drawing units before figure scaling. For comparison, the San Francisco resolution-three fixture produces
one six-vertex piece. These results count fragments in the emitted geometry of the checked view.
3.3
Sampling work by window and resolution
The three windows are the full globe, a window around San Francisco from 37.5° to 38° N and 122.8° to 122° W, and an
antimeridian window from 10° S to 10° N running eastward from 170° E to 170° W. At each tested resolution the sampler
schedules 121 probes per window, then deduplicates the cell identifiers. Each count in the table is for one resolution and
one window. The full receipt records eleven resolutions and the bounds of each window.
Table 3: Distinct sampled identifiers for four selected resolutions. The last column is the total H3 population at that
resolution. [H3 contributors]
H3 resolution
Full globe sampled
San Francisco sampled
Antimeridian sampled
Global H3 cells
0
78
1
5
122
3
92
3
121
41,162
8
92
121
121
691,776,122
5

## Page 6

H3 resolution
Full globe sampled
San Francisco sampled
Antimeridian sampled
Global H3 cells
15
92
121
121
569,707,381,193,162
Figure 5: Each test window schedules 121 probes at each selected resolution. The curves show how many distinct H3
identifiers remain after deduplication at the tested resolutions.
Repeated positions in the same coarse cell explain the smaller counts in the San Francisco window. At higher resolutions,
the local and antimeridian windows reach the probe bound. The denominator is getNumCells(r) from h3-js, which counts
all H3 cells globally at that resolution, including pentagons. It serves as a reference cardinality. Area coverage and counts
of cells intersecting a given window require separate geometry.
3.4
Which cell centers does the sampler find?
To evaluate completeness against a defined query, we checked H3 resolution 0 through 4 in the three windows above. Let
C_r(B) be the identifiers whose H3 centers lie inside the closed geographic bounds of window B. The reference enumerates
all resolution-zero cells and their descendants at resolution r, checks that the identifiers are unique, and compares the
total with getNumCells(r). The enumerations contain 122, 842, 5,882, 41,162, and 288,122 cells respectively. The script
tests the centers returned by cellToLatLng. It accepts either side of the longitude cut for the antimeridian window and
all longitudes for the full globe. It records a SHA-256 digest of sorted reference identifiers for every window and resolution.
[H3 contributors, 2026, H3 contributors]
Let S_r(B) denote the unique production samples. A match is an identifier in both sets. Missed centers belong to C_r(B)
alone, and outside-center samples belong to S_r(B) alone. Center precision divides matches by |S_r(B)|. Center recall
divides matches by |C_r(B)|. The receipt uses null when a denominator is zero. A cell can contain a viewport probe
while its center lies outside. Polygon intersection and area coverage use different reference sets.
Table 4: Center membership at two resolutions. The receipt contains the complete comparison from resolution 0 through
4.
Window
Res.
Center reference
Sampled
Matched
Missed
Outside
Full globe
0
122
78
78
44
0
6

## Page 7

Window
Res.
Center reference
Sampled
Matched
Missed
Outside
Full globe
4
288,122
92
92
288,030
0
San
Francisco
0
0
1
0
0
1
San
Francisco
4
1
7
1
0
6
Antimeridian
0
2
5
2
0
3
Antimeridian
4
3,497
121
101
3,396
20
Figure 6: Production samples and an exhaustive H3 center reference for three windows from resolution 0 through 4. The
figure separates matches, missed centers, and sampled cells whose centers fall outside the window.
San Francisco has an empty center reference through resolution 3, so center recall is undefined at those levels. At resolution
4, its single reference center is matched among seven sampled cells. At the antimeridian and resolution 4, 101 of the 121
samples have centers inside the window, and the reference contains 3,497 centers. That gives center precision of 83.5%
and center recall of 2.89% under this rule.
A control keeps the count at 121 and places the probes at the midpoints of an 11-by-11 partition. In the antimeridian
window at resolution 4, all 121 distinct midpoint samples have centers inside the window, and center recall rises to 3.46%.
The difference isolates probe placement in this experiment. The application continues to use its endpoint-inclusive grid.
3.5
Local stretch and area on the sphere
A point can round-trip accurately while its neighbors stretch at different rates. To measure that stretch, the distortion
check applies the client’s point helpers at the same 2,376 sites as the round-trip test. It treats a location as a unit vector
u on the sphere and uses orthonormal unit tangents pointing east and north. Along either tangent t, the two probes
at distance h are cos(h)u + sin(h)t and cos(h)u −sin(h)t. The algorithm projects those points and divides their
positional difference by 2h. Using radians for h gives one column of the local Jacobian in drawing units per radian of
7

## Page 8

arc. The two columns measure the local east and north responses without applying the same longitude increment at every
latitude.
The check computes both a coarse stencil with h = 0.05° and a fine stencil with h = 0.025°. It excludes unavailable
or nonfinite results and degenerate matrices. It rejects a point when the relative Frobenius difference between the two
centered matrices exceeds 0.001, using the norm of the fine matrix as the denominator. A second screen compares forward
and backward one-sided matrices at the fine step, again divided by the norm of the fine centered matrix. It rejects a
relative difference above 0.01. These filters screen sensitivity to the tested step sizes, including unstable stencils near cuts
or changes in face. The admitted points use their fine centered estimate.
If 𝜎max and 𝜎min are the singular values of the fine Jacobian, anisotropy is 𝜎max / 𝜎min. It is one for equal stretch in
every local direction. Area scale is |det J|, or the product of the singular values. The receipt divides the area scale by
the independently admitted value at 0° N, 0° E for the same projection. This removes its configured uniform drawing
scale and gives a dimensionless factor relative to one equatorial point. Large or small factors describe local projected area
relative to that anchor. [Snyder, 1987, 1992]
Spherical Mercator supplies an analytic check. The eastward geographic distance per radian of longitude is proportional to
cos(𝜑). Mercator’s x coordinate is proportional to longitude, so the derivative along the unit east tangent has magnitude
proportional to sec(𝜑). Differentiating the Mercator y coordinate gives the same scale in the north direction. Thus its
expected anisotropy is one and its equator-normalized area is sec2(𝜑). The check uses a tolerance of 0.00001 for absolute
anisotropy error and for relative area-factor error, dividing the latter difference by sec2(𝜑). It separately compares the
measured equatorial determinant with the square of the installed Mercator scale, 1002. [Snyder, 1987, Leaflet contributors,
c]
All 2,376 Mercator sites pass. The largest absolute anisotropy error is 4.11e-6, and the largest relative area-factor error is
1.17e-11. The equatorial determinant differs from the theoretical scale by a relative 3.17e-8. At 80° latitude the measured
relative area factor is 33.1634. The analytic agreement checks the tangent normalization and numerical procedure on the
conformal route.
For Airocean, 2,365 of the 2,376 sites pass. Nine fail the paired-step screen and two fail the one-sided screen. The receipt
records those eleven coordinates and their rejection reasons. Across admitted sites, the anisotropy median is 1.133 and
the range is 1.003 to 1.255. The relative area factor has a median of 0.951 and a range of 0.905 to 1.023. Its reference
is Airocean’s own equatorial determinant, so the factors describe spatial change within that projection. These statistics
weight each admitted site equally.
8

## Page 9

Figure 7: Local anisotropy and area scale estimated from the two spherical tangent directions. The area factor uses each
projection’s equatorial reference. The comparison reports the admitted and excluded stencil counts.
4
What these results support
The H3 identifier gives the inspector a stable reference for the selected cell. Drawing the cell on a different map can
change its outline and the space it occupies. Geographic comparisons should use a quantity measured on the globe, such
as a cell’s area, with a unit and a stated geographic model. The local Jacobian measures the limiting stretch around one
admitted point on a sphere. It is useful for explaining the projection’s scale and shape behavior. It cannot substitute for
measuring a finite polygon, particularly if that polygon crosses faces of the unfolded net. Snyder’s equal-area polyhedral
projection illustrates a different construction with an area-preservation guarantee. The Airocean results here come from
the configured implementation and the tested probes. [Snyder, 1987, 1992]
The 5° grid omits the poles and leaves points between samples untested. Its statistics weight the admitted grid sites equally,
even though their geographic spacing varies with latitude. The stencil checks screen for instability at the measured scales.
A different orientation, projection implementation, or stencil can move the affected locations. Changes to the Airocean
path configuration also call for repeating the seam census and testing seam cases at additional H3 resolutions.
Sample counts tell a reader how much geometry the client has selected for rendering. A complete viewport query needs
an explicit membership rule. The center benchmark supplies one reproducible rule through resolution 4. Another useful
rule is positive-area intersection between a cell polygon and the viewport. That experiment would require an independent
boundary reference with consistent spherical edges and longitude wrapping. Precision and recall would then compare the
sample with that intersection reference, including cases that only touch the viewport boundary under the chosen rule.
For timing, fix the browser, device, viewport, and interactions. Use inert tiles to time geometry construction, drawing,
and updates in each view. Measure live OpenStreetMap tiles under stated cache and network conditions. The Dymaxion
view uses local resources. [Leaflet contributors, a]
9

## Page 10

References
Buckminster Fuller Institute. Dymaxion map. URL https://www.bfi.org/about-fuller/big-ideas/dymaxion-map/.
Howard Butler, Martin Daly, Allan Doyle, Sean Gillies, Stefan Hagen, and Tim Schaub. The GeoJSON format. Technical
Report RFC 7946, Internet Engineering Task Force, 2016. URL https://www.rfc-editor.org/rfc/rfc7946.
D3 contributors. D3 geographic projections, a. URL https://d3js.org/d3-geo/projection.
D3 contributors. D3 geographic geometry and spherical polygon winding, b. URL https://d3js.org/d3-geo.
D3 contributors. d3-geo-polygon 2.1.0: Spherical polygon clipping and polyhedral projections, 2026. URL https://github
.com/d3/d3-geo-polygon/tree/v2.1.0.
docxology. H3-Dymaxion projection switching and viewport preservation test. Versioned software source, 2026a. URL https:
//github.com/docxology/h3-dymaxion/blob/4203c206859db73f39b5e5791012ef616a481ea4/client/src/App.test.tsx.
docxology. H3-Dymaxion geographic boundary and sampling tests at the reviewed baseline. Versioned software source,
2026b. URL https://github.com/docxology/h3-dymaxion/blob/4203c206859db73f39b5e5791012ef616a481ea4/client/sr
c/utils/h3Cells.test.ts.
docxology. H3-Dymaxion coordinate helpers at the reviewed baseline. Versioned software source, 2026c. URL https://gi
thub.com/docxology/h3-dymaxion/blob/4203c206859db73f39b5e5791012ef616a481ea4/client/src/utils/projections.ts.
docxology. H3-Dymaxion airocean path adapter at the reviewed baseline. Versioned software source, 2026d. URL https:
//github.com/docxology/h3-dymaxion/blob/4203c206859db73f39b5e5791012ef616a481ea4/client/src/utils/dymaxion
Paths.ts.
docxology. H3-Dymaxion bounded h3 sampler and geographic adapter at the reviewed baseline. Versioned software source,
2026e. URL https://github.com/docxology/h3-dymaxion/blob/4203c206859db73f39b5e5791012ef616a481ea4/client/sr
c/utils/h3Cells.ts.
docxology. H3-Dymaxion map component at the reviewed baseline. Versioned software source, 2026f. URL https://gith
ub.com/docxology/h3-dymaxion/blob/4203c206859db73f39b5e5791012ef616a481ea4/client/src/components/Map.tsx.
docxology. H3-Dymaxion sampling and neighborhood tests at the reviewed baseline. Versioned software source, 2026g.
URL https://github.com/docxology/h3-dymaxion/blob/4203c206859db73f39b5e5791012ef616a481ea4/client/src/hook
s/useH3.test.ts.
H3 contributors. H3 grid construction and resolution. URL https://h3geo.org/docs/core-library/overview/.
H3 contributors. h3-js 4.5.0: Javascript bindings for H3, 2026. URL https://github.com/uber/h3-js/tree/v4.5.0.
Leaflet contributors. Leaflet 1.9.4 api reference, a. URL https://leafletjs.com/reference.html.
Leaflet contributors. Leaflet 1.9.4 default EPSG:3857 coordinate reference system, b. URL https://github.com/Leaflet/L
eaflet/blob/v1.9.4/src/geo/crs/CRS.EPSG3857.js.
Leaflet contributors. Leaflet 1.9.4 spherical mercator projection source, c. URL https://github.com/Leaflet/Leaflet/blob/
v1.9.4/src/geo/projection/Projection.SphericalMercator.js.
Kevin Sahr, Denis White, and A. Jon Kimerling. Geodesic discrete global grid systems. Cartography and Geographic
Information Science, 30(2):121–134, 2003. doi: 10.1559/152304003100011090.
John P. Snyder. Map projections: A working manual. Professional Paper 1395, United States Geological Survey, 1987.
John P. Snyder. An equal-area map projection for polyhedral globes. Cartographica, 29(1):10–21, 1992. doi: 10.3138/27h7-
8k88-4882-1752.
10


---
*Extraction method: pymupdf*
