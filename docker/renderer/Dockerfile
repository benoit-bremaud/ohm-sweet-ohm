# Catalogue renderer: KiCad 9 (schematic to SVG) plus Inkscape (crop to the drawing).
# Inkscape is pinned: a new version must be a deliberate change, not a side effect of a rebuild.
# See docs/architecture/decisions/0002-schematic-rendering.md.
FROM kicad/kicad:10.0.9@sha256:a76312572fee46b01e877c387935de542c5715d5c538ae7a6b3557663e92cc10

USER root
RUN apt-get update \
  && apt-get install -y --no-install-recommends inkscape=1.2.2-2+b1 \
  && rm -rf /var/lib/apt/lists/*
USER kicad
