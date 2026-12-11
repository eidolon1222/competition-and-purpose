# Work with this GitHub repository

**Repository:** [eidolon1222/competition-and-purpose](https://github.com/eidolon1222/competition-and-purpose). **Owner:** `eidolon1222`.

The owner created this repository with **public** visibility. The owner's original Python and Lean code uses MIT. Original research prose and explanatory figures use CC BY 4.0. See the [license scope](../LICENSE) and [notices for data, archives and sources](../THIRD_PARTY_NOTICES.md).

## Get a local copy

```bash
git clone https://github.com/eidolon1222/competition-and-purpose.git
cd competition-and-purpose
python -m unittest discover -s tests -v
```

Python 3.11 or later is required. The initial Python implementation uses only the standard library. See the [student guide](student-guide.md) for experiments and the [formal README](../formal/README.md) for Lean installation and proof verification.

## Make a change

Create a branch for your research question, preserve the assumptions and provenance of each experiment, and follow [CONTRIBUTING.md](../CONTRIBUTING.md). Use a pull request to make the reasoning and verification easy to review.

The connected account used for remote changes must be the repository owner's authorized account. The connection label is **SofiyaGithub**; the actual GitHub username is **eidolon1222**. Existing work must be inspected and preserved before a change is uploaded.

## Check automated verification

Open the repository's [Actions page](https://github.com/eidolon1222/competition-and-purpose/actions) and select **Research checks**. The workflow runs the Python tests, example experiments, Lean build, and compiled theorem audit after a push or pull request. Read [the verification record](validation.md) for checks already observed and their limitations.

A successful run verifies the checked source revision and its model calculations. It does not show that the model accurately describes real intelligence, competition, or goal change.

