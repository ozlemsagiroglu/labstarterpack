# Arıkan Lab Starter Pack

A set of self-paced bioinformatics courses for new members of the Arıkan Lab. The material covers the Linux command line, software environments, high-performance computing, workflow managers, and the analysis of 16S rRNA amplicon and shotgun metagenomic data. The content is available in Turkish and English.

Online version: https://ozlemsagiroglu.github.io/labstarterpack/

## Courses

The courses are independent of one another and may be taken in any order. Each course lists the background it assumes.

| Area | Course | Level |
|---|---|---|
| Foundations | Setup: preparing your computer | Beginner |
| | Terminal basics | Beginner |
| | Text processing and bash scripts | Intermediate |
| | Git and GitHub | Beginner |
| Environments and infrastructure | Software environments with conda | Beginner |
| | Containers: Apptainer | Intermediate |
| | HPC, Slurm and TRUBA | Intermediate |
| | Nextflow and nf-core | Advanced |
| Data analysis | Tables with Python | Beginner |
| | R basics | Beginner |
| Microbiome analyses | Raw data and quality control | Intermediate |
| | 16S rRNA amplicon analysis | Intermediate |
| | Shotgun metagenomics | Advanced |

Each course contains reading sections, exercises that are solved in the learner's own terminal, step-by-step terminal replays for analyses too demanding for a personal computer, and a short quiz.

## Usage

The course page can be used directly in a web browser at the address above. The exercises are solved in the learner's own terminal and require the exercise data package (approximately 2 MB), which is published together with the page:

```bash
curl -L -O https://ozlemsagiroglu.github.io/labstarterpack/starterpack-data.zip
unzip starterpack-data.zip
cd starterpack-data
```

The package contains the synthetic exercise data (`data/`), a small Nextflow pipeline (`workflows/`) and a conda environment file with all tools required for the exercises (`envs/starterpack.yml`). Users with access to this repository may clone it instead.

Progress is stored in the browser's local storage and is therefore specific to one browser on one computer. It can be exported to and imported from a JSON file, and a summary report can be copied, from the progress menu at the top right of the page.

## Repository structure

| Path | Contents |
|---|---|
| `index.html` | The course page (generated; do not edit directly) |
| `arikan-lab-starter-pack.html` | Redirect from the address of the first version to `index.html` |
| `starterpack-data.zip` | Exercise data package (generated from `data/`, `workflows/` and `envs/`) |
| `data/` | Synthetic exercise data |
| `workflows/` | A small Nextflow pipeline and an example configuration |
| `envs/` | Conda environment file |
| `_build/` | Page sources, data generator and tests |

## Editing the content

The page is generated from the sources in `_build/`. Course structure is defined in `courses.py`; lessons, exercises and replays are defined in `content_a.py`, `content_b.py`, `content_c.py` and the `lessons_*.py` files; figures are drawn in `figs.py`; exercise answers are listed in `build.py`; English versions of code blocks are produced from the translation table in `i18n_code.py`.

```bash
cd _build
python3 build.py        # regenerates ../index.html and ../starterpack-data.zip
python3 test_page.py    # checks all exercise answers (requires Playwright)
```

If `gen_data.py` is modified, the exercise answers in `build.py` must be updated accordingly.

## Notes

The data in this repository are synthetic. Outputs shown in the terminal replays are illustrative and were not taken from a single actual run. Queue names, limits and quotas on TRUBA are subject to change; refer to https://docs.truba.gov.tr for current information.

The lab's GitHub organisation is https://github.com/arikanlab.

The first version of this material was written by Umur Aslan.
