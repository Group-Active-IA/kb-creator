from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = (ROOT / "SKILL.md").read_text(encoding="utf-8")
STATE = (ROOT / "assets/state-contract.md").read_text(encoding="utf-8")


class KnowledgeBaseContractTests(unittest.TestCase):
    def test_confirmed_import_takes_precedence_over_source_autodetection(self):
        self.assertRegex(SKILL, r"(?im)^- .*`import`.*fuentes confirmadas")
        self.assertRegex(SKILL, r"(?im)^- .*`interview`.*Mode B")
        self.assertIn("fuera de `docs/`", SKILL)
        self.assertIn('`"ingest"` (Mode A)', STATE)

    def test_partial_resume_uses_verified_outputs_and_writes_only_pending(self):
        self.assertRegex(SKILL, r"(?im)^.*ejecución interrumpida.*pendientes del plan confirmado")
        self.assertIn("solo los archivos pendientes", SKILL)
        self.assertIn('version >= 2', STATE)
        self.assertIn('Preserve unknown fields and other phase records', STATE)

    def test_reusing_canonical_kb_preserves_files_without_running_generation(self):
        self.assertRegex(SKILL, r"(?im)^- .*`reuse`.*núcleo obligatorio.*sin escribir")
        self.assertRegex(SKILL, r"(?im)^.*`reuse`.*orquestador registra")
        self.assertRegex(SKILL, r"(?im)^.*KB parcial.*no sobrescrib")

    def test_only_needed_files_are_created_and_omissions_are_listed(self):
        for text in ("Núcleo obligatorio", "`01`, `02`, `06`, `09`, `10`", "`03`, `04`, `05`, `07`, `08`",
                     "solo si **no aplica**", "condicional omitido con su motivo"):
            self.assertIn(text, SKILL)
        self.assertIn("No resumas hasta perder información", SKILL)

    def test_nothing_said_in_conversation_is_left_untraced(self):
        section = SKILL.split("### Nada en el aire", 1)[1].split("### Mode A", 1)[0]
        for text in ("trazabilidad", "**Suposición**", "**(TBD)**", "cuál manda"):
            self.assertIn(text, section)


    def test_update_variant_keeps_current_docs_clean_and_archives_replaced_text(self):
        section = SKILL.split("### Variante `update`", 1)[1].split("### Mode A", 1)[0]
        for text in ("Impacto, sin escribir", "lista aprobada", "knowledge-base/archivo/", "quién lo aprobó", "No renumeres"):
            self.assertIn(text, section)


if __name__ == "__main__":
    unittest.main()
