"""Write a compact, paste-ready product-photo prompt formula."""

from pathlib import Path

TEXT = """Change only brackets. Formula: Photograph [product] alone, centred on [background: seamless pale stone]; camera angle [angle: eye-level front]; lens [lens/aperture: 100mm macro, f/11]; lighting [source/direction: diffused window light, left]; style [mood: bright minimalist catalogue], crisp commercial detail, natural colour, generous negative space, no hands, props, logos or text.
Filled: Photograph a cobalt-blue enamel espresso cup alone, centred on seamless pale stone; camera angle eye-level front; lens 100mm macro, f/11; lighting diffused window light from the left, gentle shadow right; style bright minimalist catalogue, crisp commercial detail, natural colour, generous negative space, no hands, props, logos or text."""


def main() -> None:
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(TEXT, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
