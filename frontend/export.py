def to_markdown(report: str, title: str = "Research Report") -> str:
    return f"# {title}\n\n{report}"

def to_pdf(report: str, title: str = "Research Report") -> bytes:
    try:
        from markdown_pdf import MarkdownPdf, Section
        import tempfile, os
        pdf = MarkdownPdf()
        pdf.add_section(Section(f"# {title}\n\n{report}"))
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as f:
            path = f.name
        pdf.save(path)
        with open(path, "rb") as f:
            data = f.read()
        os.remove(path)
        return data
    except ImportError:
        return to_markdown(report, title).encode("utf-8")
