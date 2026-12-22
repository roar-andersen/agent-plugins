"""Skriver alle EHDS-visningene og -malene som Mermaid til en mappe utenfor repoet, for kontroll med ehds_mermaid_parse.mjs."""
import importlib.util
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('ehds_diagram', ROOT / 'plugins/ehds/skills/ehds/scripts/diagram.py')
diagram = importlib.util.module_from_spec(spec)
spec.loader.exec_module(diagram)

target = Path(sys.argv[1])
target.mkdir(parents=True, exist_ok=True)
for view in diagram.read_json(diagram.MODEL_JSON)['views']:
    for direction in ('TB', 'LR'):
        (target / f"{view['id']}-{direction}.mmd").write_text(diagram.render_mermaid(view['id'], direction), encoding='utf-8')
for name, template in diagram.load_templates().items():
    (target / f'mal-{name}.mmd').write_text(template['code'], encoding='utf-8')
