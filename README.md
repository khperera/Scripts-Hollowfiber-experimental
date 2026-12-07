# Hollow-fiber morphology and rheology

Exploratory analysis of how polymer rheology and spinning conditions relate to the hollow fraction of melt-spun fibers. The notebooks combine image-derived cross-sectional measurements with rheological properties, compare processing conditions and produce the figures retained here.

<img src="Comparehollow.png" width="650" alt="Archived hollow fraction versus flow rate at temperature 230, grouped by relaxation time">

*Historical output: hollow fraction versus flow rate at the condition labeled temperature 230, grouped by relaxation time.*

## Explore the included table

This preview needs only Python 3.10+:

~~~sh
python examples/summarize_fibers.py
python examples/summarize_fibers.py --output demo-output/fiber-summary.json
~~~

It reads [35denierFiberData.csv](35denierFiberData.csv), reports missingness, and groups recorded hollow fractions by polymer, temperature and the original Was CFD? flag. It does not refit a model or assume independent replicates.

## Research approach

- **Morphology:** area, circularity and solid/hollow fraction from image-analysis exports.
- **Rheology:** zero-shear viscosity and relaxation-time quantities.
- **Processing:** temperature, spinning speed/flow labels and dimensionless groups.

The notebooks join these views to explore material/process relationships. They are preserved as research experiments rather than a production processing package.

| File | Contents |
|---|---|
| [FiberAnalysis2.ipynb](FiberAnalysis2.ipynb) | Start here for the broader merged analysis and plotting experiments. |
| [FiberAnalysis1.ipynb](FiberAnalysis1.ipynb) | Earlier morphology parsing and statistical summaries. |
| [35denierFiberData.csv](35denierFiberData.csv) | Included processed morphology/rheology table. |
| [RelaxationTimeCalcs.csv](RelaxationTimeCalcs.csv) | Supporting rheological quantities. |
| [Comparehollow.png](Comparehollow.png), [fullrelax.png](fullrelax.png) | Selected saved figures. |

## Data conventions

Hollow in the processed CSV is a fraction: the preview multiplies it by 100 for a percentage. Blank values remain missing. The raw CFD flag stays separate rather than silently pooling records with potentially different provenance.

Other fields include Polymer Type, Temperature, Spinning Speed, Average Area, Stdev Area, Average Solid Fract, Relaxation Time and Zero Shear Viscosity. Some notebook cells rescale relaxation time or reconstruct area; inspect the specific transformation before comparing raw values with plotted axes.

See [the reproduction notes](docs/REPRODUCIBILITY.md) for raw-file expectations and dependencies.

## Interpretation

These are exploratory associations across materials and processing conditions. Sample counts, masking decisions, transformations and CFD labels matter. The preview summarizes the included table; it does not reproduce microscopy measurements or establish a causal mechanism.

Existing research files and outputs are preserved. No project redistribution license is currently declared.
