# Genre-Based File Organizer ? Semantic Clustering Prototype

Designed an academic document-organization project and developed an AI-assisted Python prototype for grouping Office files by their content.

The implementation extracts text from DOCX, XLSX and PPTX files; uses the external pretrained DistilBERT model for 768-dimensional first-token representations; groups normalized vectors with scikit-learn K-means; and indexes them with FAISS for similarity search. Tkinter and command-line interfaces provide progress reporting and copy/move workflows.

Sarthak Kulkarni's contribution covers the project direction, integration and review of AI-assisted implementation. Repository history preserves coding-agent authorship. DistilBERT, FAISS, scikit-learn and the Office-format parsers are external work credited to their creators.

The implementation is currently on the open, unmerged PR #1 branch; the default branch is a project landing page. This is an unreleased prototype: installer releases, cross-platform packaging, throughput and clustering quality have not been independently validated. Initial model download requires internet access; subsequent inference can use cached local weights without a paid provider key.

Recent file-safety fixes exclude the selected output directory from rescans, reject unsafe source/output overlap and ignore invalid similarity-search indices. Copy remains the default; move intentionally changes files. The initial May?June 2025 study period is retained; the repository implementation dates to October 2025.

Public overview, implementation branch and source credits: https://combustrrr.github.io/project-overviews/genre-organizer/

## Implementation status

The default branch is a landing page. Review the **unmerged [implementation PR #1](https://github.com/combustrrr/GenreBasedFileOrganiser/pull/1)** before running the prototype. The MIT notice exists on that implementation branch; external pretrained weights and dependencies retain their own terms. No executable release or packaging/performance benchmark has been verified.

## Run the unreleased implementation

Use Python 3.10+ in an isolated environment. Install requirements.txt, then run `python main.py --help` or `python gui.py`. The first model load downloads external DistilBERT weights. Only organize files you trust, keep backups, and prefer the default copy mode. The legacy packaging documents describe intended workflows; they are not verified release evidence.

Run `python -m unittest test_file_safety -q` for the lightweight filesystem regression check (no model download).
