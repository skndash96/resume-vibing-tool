import sys
import os
from pdflatex import PDFLaTeX


def main():
    if len(sys.argv) != 2:
        print("Usage: uv run main.py <name>")
        print("Example: uv run main.py one_column")
        sys.exit(1)

    name = sys.argv[1]
    tex_path = os.path.join("tex", f"{name}.tex")

    if not os.path.exists(tex_path):
        print(f"Error: {tex_path} does not exist.")
        sys.exit(1)

    os.makedirs("output", exist_ok=True)

    pdfl = PDFLaTeX.from_texfile(tex_path)
    pdfl.set_output_directory("output")
    pdfl.set_jobname(name)

    # Run pdflatex process
    pdf, log, completed_process = pdfl.create_pdf(
        keep_pdf_file=True, keep_log_file=True
    )
    print(f"Successfully generated output/{name}.pdf")


if __name__ == "__main__":
    main()
