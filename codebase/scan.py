import sys
from pathlib import Path

from pipeline.build import build_project

def main():
    if len(sys.argv) < 2:
        print("Usage: python scan.py <path-to-project>")
        sys.exit(1)

    project_path = Path(sys.argv[1]).resolve()

    if not project_path.exists() or not project_path.is_dir():
        print(f"Invalid directory: {project_path}")
        sys.exit(1)

    result = build_project(project_path)

    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)

    output_file = output_dir / "project.json"
    output_file.write_text(result)

    print(f"Project analysis written to {output_file}")

if __name__ == "__main__":
    main()