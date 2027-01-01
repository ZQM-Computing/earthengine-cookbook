# Image collections and export validation

Google Earth Engine processes geospatial raster data on Google's
infrastructure: you describe a computation over image collections, and the
service executes it near the data. This page describes a disciplined
workflow for building such a computation and validating its output. It
complements the offline NDVI pattern in this repository, which computes an
index from bundled numeric samples with the Python standard library and does
not connect to Earth Engine. Account access, authentication, dataset
availability, and live execution are not validated by this repository, so
confirm them in your own project before relying on any result.

## Think in collections, filters, and reductions

The core object is the image collection: a stack of images from one sensor or
product, each with bands, properties such as acquisition time, and a
footprint. Work proceeds by filtering the collection (by date, region, and
quality properties), mapping a function over the remaining images (masking
clouds, computing an index, scaling bands), and reducing the stack to a
result (a median composite, a time series at points, a zonal statistic).
Writing the workflow in that order, and inspecting the collection size after
each filter, catches the most common error early: a filter combination that
matches no images, or far more than intended, producing a composite that
looks plausible and means nothing.

Record the exact dataset identifiers and versions used. Earth Engine hosts
multiple collections for similar products, including surface reflectance and
top-of-atmosphere variants, and they are not interchangeable. An index
computed from unscaled digital numbers, or from a collection whose band names
differ from the ones assumed, yields numbers that can still fall in a
believable range. Check band names, scale factors, and units from the dataset
documentation for the specific collection, and apply scaling explicitly in
code rather than relying on display stretching.

## Masking and quality

Cloud and shadow masking decides whether a composite represents the ground or
the weather. Use the quality bands supplied with the collection, following
the producer's documented bit meanings, and apply the mask before computing
indices or reductions. A median composite over a long window hides some cloud
contamination but also hides real change; a short window preserves timing but
may have no clear observation for some pixels. State the window and the
minimum observation count you require, and produce an observation-count band
alongside the result so that areas built from one image are distinguishable
from areas built from fifty. Treating both as equally reliable is a quiet
source of overconfident maps.

Indices deserve the same care. NDVI, for example, is a ratio of near-infrared
and red reflectance; its value depends on atmospheric correction, sensor
band placement, and masking. The offline pattern in this repository computes
the arithmetic from sample values, which validates the formula, not the
imagery pipeline. In live work, sanity-check index ranges over known surfaces
such as open water, dense vegetation, and bare ground within your region
before interpreting change.

## Scale, projection, and sampling

Earth Engine computations carry a scale (pixel size) and a projection, and
reductions use the scale you request, resampling as needed. Requesting a
finer scale than the source data supports invents detail and multiplies
computation; requesting a coarser scale aggregates, which may be correct for
a regional statistic but wrong for a parcel-level one. Set the scale
deliberately for each reduction and export, and note it in the output
metadata. When sampling at points or reducing over polygons, confirm the
geometry is in the expected coordinate system and that small polygons are
not being represented by a single pixel centroid by accident. Area
calculations should use an appropriate equal-area approach rather than
counting pixels in a geographic projection.

## Exports and validation

Exports to cloud storage or Drive run as asynchronous tasks. Treat an export
as a deliverable with a specification: region, scale, projection, band list,
data type, and file format, recorded beside the code that produced it. Check
the finished file, not just the task status: open it, confirm dimensions,
band count, value ranges, and georeferencing, and compare a few locations
against an independent source or a previous validated export. A task that
completes with an empty or clipped raster has still "succeeded" from the
scheduler's point of view.

Watch data types on export. Reflectance scaled to integers, indices stored
as floats, and masked pixels represented as a fill value must be documented,
or the next user will interpret fill as a real zero. Keep the code that
generated an export under version control with the parameters used, so the
export can be regenerated; an exported file without its generating code is
an orphan.

## Quotas, cost, and access hygiene

Earth Engine use is governed by project quotas and terms that depend on the
account type, and heavy computations can hit memory, time, or concurrency
limits. Design for those limits: filter early, reduce before exporting,
avoid materializing huge intermediate collections, and split large regions
or long time ranges into tiles or periods that complete reliably. Keep
credentials and service-account keys out of repositories, use the least
privilege that can run the computation and write the export destination, and
separate exploratory work from production exports so an experiment cannot
overwrite a published output. Finally, cite datasets as their producers
require and record processing steps in any delivered product. A map whose
imagery source, date window, masking, and scale cannot be stated is not
ready to support a decision, however polished it looks.
