PY_BIN ?= /opt/homebrew/Caskroom/miniconda/base/envs/applied-ml-hw/bin
QUESTIONS := Q1 Q2

PDFUNITE ?= /opt/homebrew/bin/pdfunite

.PHONY: generate-submission-pdfs combine-submission-pdfs install-pdf-deps

# Renders each saved notebook (outputs as they are, no re-run) to HTML, prints it to a paginated PDF with
# headless Chromium, and writes SUBMISSIONS_PDFs/<question>/<notebook>.pdf. submission_pdf.j2 wraps long lines
# and shrinks tables wider than the page to fit.
generate-submission-pdfs:
	@for q in $(QUESTIONS); do \
		mkdir -p SUBMISSIONS_PDFs/$$q; \
		$(PY_BIN)/jupyter nbconvert --to webpdf --template-file submission_pdf.j2 \
			--output-dir SUBMISSIONS_PDFs/$$q $$q/*.ipynb || exit 1; \
	done

# Joins each question's existing numbered PDFs (1-*.pdf, 2-*.pdf, ...; run generate-submission-pdfs first)
# into one file, SUBMISSIONS_PDFs/<question>.pdf, in numeric order. pdfunite comes with poppler (brew install poppler).
combine-submission-pdfs:
	@for q in $(QUESTIONS); do \
		$(PDFUNITE) SUBMISSIONS_PDFs/$$q/[1-9]-*.pdf SUBMISSIONS_PDFs/$$q.pdf || exit 1; \
		echo "SUBMISSIONS_PDFs/$$q.pdf:" SUBMISSIONS_PDFs/$$q/[1-9]-*.pdf; \
	done

# One time setup: the Playwright library nbconvert's webpdf exporter needs, plus its Chromium build.
install-pdf-deps:
	$(PY_BIN)/pip install "nbconvert[webpdf]"
	$(PY_BIN)/playwright install chromium
