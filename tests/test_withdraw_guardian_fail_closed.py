"""Negative tests proving withdraw_guardian remains inert and fail-closed."""

import ast
import contextlib
import io
import os
import runpy
from pathlib import Path
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "withdraw_guardian.py"


class WithdrawGuardianFailClosedTests(unittest.TestCase):
    def test_running_script_aborts_with_nonzero_exit(self):
        env = os.environ.copy()
        env.update({
            "PRIVATE_KEY": "TEST_ONLY_NOT_A_SECRET",
            "ALCHEMY_API_KEY": "TEST_ONLY_NOT_A_SECRET",
            "OPENAI_API_KEY": "TEST_ONLY_NOT_A_SECRET",
        })
        captured = io.StringIO()
        with contextlib.redirect_stderr(captured):
            with mock.patch.dict(os.environ, env, clear=True):
                with self.assertRaises(SystemExit) as raised:
                    runpy.run_path(str(SCRIPT), run_name="__main__")
        self.assertEqual(raised.exception.code, 2)
        self.assertIn("BLOQUEADO (FAIL-CLOSED)", captured.getvalue())

    def test_script_imports_no_network_or_signing_dependencies(self):
        tree = ast.parse(SCRIPT.read_text(encoding="utf-8"))
        imported = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imported.update(alias.name.split(".")[0] for alias in node.names)
            elif isinstance(node, ast.ImportFrom) and node.module:
                imported.add(node.module.split(".")[0])
        self.assertLessEqual(imported, {"sys"})

    def test_script_has_no_signer_or_broadcaster_calls(self):
        tree = ast.parse(SCRIPT.read_text(encoding="utf-8"))
        forbidden = {
            "sign_transaction", "send_raw_transaction", "from_key",
            "HTTPProvider", "load_dotenv", "getenv",
        }
        calls = {
            node.func.attr for node in ast.walk(tree)
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
        }
        calls.update(
            node.func.id for node in ast.walk(tree)
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
        )
        self.assertTrue(forbidden.isdisjoint(calls), forbidden.intersection(calls))


if __name__ == "__main__":
    unittest.main()
