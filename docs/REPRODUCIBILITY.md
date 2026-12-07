# Reproduction guide

## Included-data preview

python examples/summarize_fibers.py reads the processed 35-denier table using the standard library. It reports finite hollow-fraction observations separately from missing records and groups by polymer, temperature and the raw CFD flag.

A mean is a descriptive row average, not an image-count-weighted estimate or a confidence interval.

## Notebook inputs

The initial cells open a Tk folder picker and search for tab-delimited TXT image-analysis exports. Those raw exports are not bundled. Expected measurements include Area, Circ., %Area, AR, Round and MinFeret; returnName() splits filenames into sample/temperature/denier/flow/spinning identifiers.

Both notebooks define their own helpers. Start a fresh kernel for one notebook rather than mixing cells from both. FiberAnalysis1.ipynb uses a parent-relative relaxation-time CSV path; the second notebook uses a root-relative path.

## Dependencies

The notebooks import NumPy, pandas, SciPy, Matplotlib, seaborn and Tk. Jupyter is needed for execution. Original package versions were not committed; current packages do not guarantee exact historical reproduction.

Some figures request very high DPI. Use smaller values during exploration to reduce memory and rendering time.

## Scientific bookkeeping

- Preserve missing/masked records and the Why masked? field.
- Explain any pooling of CFD-labeled and other observations.
- Distinguish within-sample image statistics from between-experiment variability.
- Check relaxation-time scaling: some cells divide by 0.159155.
- Record input files and transformations before reporting a quantitative result.

Captions describe saved outputs; this presentation pass does not imply a newly validated model.
