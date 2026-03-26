# Resume Planner

## What is Resume Planner
Resume Planner is a streamlined Python tool designed to automate the generation of LaTeX resumes. It takes a LaTeX source file from a dedicated directory, compiles it using `pdflatex`, and neatly organizes the output PDF into a designated directory.

## Advantage of this setup
- **Vibe Coding**: The highlight of this project is that students and professionals can simply "vibe code" their resume content with AI and easily generate a polished PDF, since the resume is represented as a structured LaTeX file.
- **Separation of Concerns**: Keeps your `tex/` source files cleanly separated from your `output/` compiled PDFs.
- **Easy Compilation**: A simple Python wrapper (`main.py`) handles the compilation process without having to remember complex `pdflatex` command-line arguments.
- **Clean Structure**: Automatically manages build artifacts and directories, keeping the project workspace clean.

## How to use this setup
Note this guide assumes usage of `uv` and Linux OS. If you're using some other OS or package manager, the steps should be figurable easily.
1. **Prerequisites**: Ensure you have Python 3.12+ and `texlive` installed on your system:
   ```bash
   sudo apt-get update && sudo apt-get install -y texlive-latex-base texlive-fonts-recommended texlive-latex-extra
   ```
2. **Install dependencies**: Install the project dependencies (managed via `uv` or `pip`).
   ```bash
   uv sync
   ```
3. **Usage**: Place your LaTeX file in the `tex/` directory (e.g., `tex/my_resume.tex`). Then run:
   ```bash
   uv run main.py my_resume
   ```
   The compiled PDF will be available at `output/my_resume.pdf`.

## How to contribute to this setup
Contributions are welcome! Here are some ideas for future improvements:
- **TODO**: Add **realtime viewing** / live-reload support (e.g., watching `.tex` files for changes and automatically recompiling/refreshing the PDF).
- **TODO**: Add support for other LaTeX engines like XeLaTeX or LuaLaTeX.

Feel free to fork the repository, make your changes, and submit a pull request!
