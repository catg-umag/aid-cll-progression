#!/usr/bin/env python
# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "sigprofilerassignment==0.2.0",
# ]
# ///
from SigProfilerAssignment import Analyzer


def main():
    Analyzer.cosmic_fit(
        samples="../data/mat/tumoronly.tsv",
        input_type="matrix",
        output="../data/sigprofiler_assignment/tumoronly_fullcosmic",
        genome_build="GRCh38",
        exome=True,
        context_type="96",
    )


if __name__ == "__main__":
    main()
