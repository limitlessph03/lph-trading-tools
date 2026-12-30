"""Comprehensive verification suite for LPH Trading Tools packaging, evidence extraction, and NotebookLM pipeline."""

from __future__ import annotations

import hashlib
import io
import json
import shutil
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest import mock

import pypdf

from pipeline.build_all import main as cli_main
from pipeline.extract_evidence import (
    compare_platform_parity,
    parse_mql_source,
    parse_set_file,
    parse_tpl_file,
)
from pipeline.notebooklm_api import (
    GeminiNotebookEnterpriseClient,
    NotebookLMConfig,
    PreflightStatus,
)
from pipeline.package_tools import METAEDITOR5
from pipeline.release_workflow import (
    CompileOutcome,
    _default_compiler_runner,
    approve_staged_release,
    stage_incoming_releases,
)
from pipeline.video_workflow import (
    VideoMetadata,
    approve_video_release,
    discover_video_incoming,
    find_ffmpeg_binary,
    stage_video_releases,
)

REPO_ROOT = Path(__file__).resolve().parent.parent


class _FakeHttpResponse:
    """Minimal HTTP response context manager for mocking urllib.request.urlopen."""

    def __init__(self, payload: dict) -> None:
        self._body = json.dumps(payload).encode("utf-8")

    def read(self) -> bytes:
        return self._body

    def __enter__(self) -> "_FakeHttpResponse":
        return self

    def __exit__(self, exc_type, exc, tb) -> bool:
        return False


class TestEvidenceExtraction(unittest.TestCase):
    """Unit tests for MQL4/MQL5 static evidence extraction and parity comparison."""

    def test_ignores_commented_ordersend_and_classifies_readonly_ea(self) -> None:
        src = b"""
        #property version "2.50"
        // Decision support only. Never calls OrderSend(Symbol(), OP_BUY, 0.1, Ask, 3, 0, 0);
        /* CTrade trade; trade.Buy(0.1); */
        input string Inp_Sec = "----- MAIN SETTINGS -----";
        input int Lookback = 24, Horizon = 12;
        int OnInit() { return(INIT_SUCCEEDED); }
        void OnTick() { }
        """
        ev = parse_mql_source("LPH_GoldRetrace_Context_MT5.mq5", src, {"LPH_GoldRetrace_Context_MT5.ex5"})
        self.assertEqual(ev.platform, "MT5")
        self.assertEqual(ev.version, "2.50")
        self.assertFalse(ev.places_orders)
        self.assertEqual(ev.component_role, "Expert Advisor (Read-Only)")
        self.assertEqual(ev.install_folder, "MQL5/Experts/")
        self.assertTrue(ev.has_compiled_binary)
        self.assertEqual([(i.name, i.default, i.section) for i in ev.inputs], [
            ("Lookback", "24", "Main Settings"),
            ("Horizon", "12", "Main Settings"),
        ])

    def test_detects_active_order_execution_and_webrequest_excluding_property_link(self) -> None:
        src = b"""
        #property version "1.05"
        #property link "https://www.mql5.com"
        #include <Trade\\Trade.mqh>
        CTrade m_trade;
        void CallApi() {
            char res[], data[]; string hdr;
            WebRequest("GET", "https://api-gcp.binance.com/api/v3/depth", "", 2000, data, res, hdr);
        }
        void OnTick() {
            m_trade.Buy(0.01);
        }
        """
        ev = parse_mql_source("SampleEA.mq5", src)
        self.assertTrue(ev.places_orders)
        self.assertEqual(ev.web_urls, ["https://api-gcp.binance.com"])

    def test_parses_mt4_ini_and_xml_templates_and_set_files(self) -> None:
        ini_tpl = (
            "<chart>\n<indicator>\nname=main\n</indicator>\n"
            "<indicator>\nname=Custom Indicator\nname=LPH_Institutional_Zones_MT4_v1.20_FINAL_VERIFIED\n</indicator>\n"
            "<expert>\nname=PAXG_Binance_OrderBook_Panel_EA_v105_CLUSTER_MODE\n</expert>\n</chart>\n"
        ).encode("utf-8")
        parsed_ini = parse_tpl_file("test.tpl", ini_tpl)
        self.assertEqual(parsed_ini["indicators"], ["LPH_Institutional_Zones_MT4_v1.20_FINAL_VERIFIED"])
        self.assertEqual(parsed_ini["experts"], ["PAXG_Binance_OrderBook_Panel_EA_v105_CLUSTER_MODE"])

        set_bytes = b"TouchToleranceATR=0.22||0.18||0.01||1.0\nTouchToleranceATR,F=0\nPivotStrength=6\n"
        parsed_set = parse_set_file("gold.set", set_bytes)
        self.assertEqual(parsed_set["values"], {"TouchToleranceATR": "0.22", "PivotStrength": "6"})

    def test_detects_condensed_mt5_port_parity(self) -> None:
        s4 = parse_mql_source(
            "Tool.mq4",
            ("#property indicator_chart_window\ninput int A = 1;\ninput int ShowMinorFibLevels = 1;\n" + "// pad\n" * 200 + "int OnCalculate(){return 0;}").encode(),
        )
        s5 = parse_mql_source(
            "Tool.mq5",
            b"#property indicator_chart_window\ninput int A = 1;\nint OnCalculate(){return 0;}",
        )
        notes = compare_platform_parity([s4, s5])
        self.assertTrue(any("Simplified MT5 port" in n or "parity" in n.lower() for n in notes))


class TestPackagesAndToolsJson(unittest.TestCase):
    """Verify updated downloadable archives and tools.json integrity."""

    def test_tools_json_matches_local_clean_compiled_zips(self) -> None:
        tools = json.loads((REPO_ROOT / "tools.json").read_text(encoding="utf-8"))
        self.assertEqual(len(tools), 14)
        self.assertEqual(len({tool["id"] for tool in tools}), len(tools))
        trend = next(tool for tool in tools if tool["id"] == "lph-trend-context")
        self.assertEqual(trend["platform"], "MT5")
        self.assertTrue(trend["downloadUrl"].endswith("/download.html?tool=" + trend["id"]))
        hero = REPO_ROOT / "files" / trend["imageUrl"].rsplit("/", 1)[-1]
        self.assertEqual(hero.read_bytes()[8:12], b"WEBP")
        with zipfile.ZipFile(REPO_ROOT / "files" / trend["fileUrl"].rsplit("/", 1)[-1]) as archive:
            self.assertIsNone(archive.testzip())
            names = {Path(name).name for name in archive.namelist()}
            stem = "LPH_TrendContext_" + trend["version"].replace(".", "_")
            self.assertTrue({stem + ".ex5", stem + ".mq5", "TrendContext_Visual_Guide.html"} <= names)
        for tool in tools:
            zip_name = tool["fileUrl"].rsplit("/", 1)[-1].replace("%20", " ")
            zp = REPO_ROOT / "files" / zip_name
            self.assertTrue(zp.is_file(), f"Missing ZIP referenced by tools.json: {zp}")
            with zipfile.ZipFile(zp, "r") as zf:
                names = zf.namelist()
                name_set = set(names)
                self.assertFalse(any(" - copy" in n.lower() for n in names), f"Found duplicate Copy file in {zp.name}")
                self.assertFalse(any(n.lower().endswith(".log") for n in names), f"Found build .log in {zp.name}")
                for n in names:
                    if n.endswith(".mq4"):
                        self.assertIn(n[:-4] + ".ex4", name_set, f"Missing compiled .ex4 for {n} in {zp.name}")
                    elif n.endswith(".mq5"):
                        self.assertIn(n[:-4] + ".ex5", name_set, f"Missing compiled .ex5 for {n} in {zp.name}")

    def test_mt5_archives_include_mql5_safe_core_header_and_no_ex4(self) -> None:
        for zname in ("LPH_MT5_Indicators.zip", "LPH_MT5_Analysis_and_Risk_Utilities.zip", "LPH_MacroTechnical_MultiScanner.zip"):
            zp = REPO_ROOT / "files" / zname
            with zipfile.ZipFile(zp, "r") as zf:
                mt5_headers = [n for n in zf.namelist() if n.endswith("LPH_MacroTechnical_Core.mqh") and ("MT5" in n or "Include/" in n)]
                self.assertTrue(mt5_headers, f"Missing MQL5 LPH_MacroTechnical_Core.mqh in {zname}")
                if zname != "LPH_MacroTechnical_MultiScanner.zip":
                    self.assertFalse(any(n.endswith(".ex4") for n in zf.namelist()), f"Stray .ex4 in MT5 zip {zname}")
                # Verify MT5 header uses MQL5 StringGetCharacter(...) rather than MQL4 StringGetChar(...)
                mt5_only = [n for n in mt5_headers if "MT4" not in n]
                for hdr_arc in mt5_only:
                    hdr_bytes = zf.read(hdr_arc)
                    self.assertNotIn(b"StringGetChar(", hdr_bytes, f"MQL4 StringGetChar( leaked into {zname}:{hdr_arc}")
                    self.assertIn(b"StringGetCharacter(", hdr_bytes, f"Expected MQL5 StringGetCharacter( in {zname}:{hdr_arc}")

    def test_gold_retrace_places_mt4_and_mt5_in_experts_only(self) -> None:
        zp = REPO_ROOT / "files" / "LPH_Gold_Retrace_Probability_MT4_MT5.zip"
        with zipfile.ZipFile(zp, "r") as zf:
            names = [n for n in zf.namelist() if not n.endswith("/")]
            self.assertIn("LPH_Gold_Retrace_Probability/MT4/Experts/LPH_GoldRetrace_Context_MT4_v2.40_FINAL.ex4", names)
            self.assertIn("LPH_Gold_Retrace_Probability/MT5/Experts/LPH_GoldRetrace_Context_MT5.ex5", names)
            self.assertFalse(any("mt4 version/" in n.lower() and ".mq5" in n.lower() for n in names))

    def test_production_keeps_verified_v431_and_separates_v432_candidate(self) -> None:
        # Production ZIPs ship verified v4.31 and keep unverified v4.32 UI candidate quarantined in candidates/
        prob_names = zipfile.ZipFile(REPO_ROOT / "files" / "LPH_ProbabilitySuite.zip").namelist()
        self.assertTrue(any("v4_31" in n and n.endswith(".ex5") for n in prob_names))
        self.assertFalse(any("v4_32" in n for n in prob_names))
        self.assertFalse(any("quant_radar" in n.lower() or "extensionprobabilitymap" in n.lower() for n in prob_names))

        mt5_lib_names = zipfile.ZipFile(REPO_ROOT / "files" / "LPH_MT5_Indicators.zip").namelist()
        self.assertTrue(any("v4_31" in n and n.endswith(".ex5") for n in mt5_lib_names))
        self.assertFalse(any("v4_32" in n for n in mt5_lib_names))

        cand_dir = REPO_ROOT / "candidates" / "lph-extension-probability-map" / "MT5"
        if cand_dir.exists():
            self.assertTrue((cand_dir / "LPH_Canonical_ProbabilitySuite_MT5_v4_32_UI_CANDIDATE.mq5").is_file())
            self.assertTrue((cand_dir / "LPH_Canonical_ProbabilitySuite_MT5_v4_32_UI_CANDIDATE.ex5").is_file())
            self.assertTrue((cand_dir / "CANDIDATE_STATUS.md").is_file())

        # MacroTechnical solo ZIP excludes optional LPH4 & Quant Radar scanners
        macro_names = zipfile.ZipFile(REPO_ROOT / "files" / "LPH_MacroTechnical_MultiScanner.zip").namelist()
        self.assertFalse(any("lph4" in n.lower() or "quant_radar" in n.lower() for n in macro_names))

        # TrendFib and PAXG solo ZIPs do not bundle multi-indicator .tpl templates
        for zname in ("LPH_Auto_TrendFib_Volume_Confluence.zip", "LPH_PAXG_OrderBook_Dashboard.zip"):
            names = zipfile.ZipFile(REPO_ROOT / "files" / zname).namelist()
            self.assertFalse(any(n.lower().endswith(".tpl") for n in names), f"Unexpected .tpl in solo ZIP {zname}")

        # Separated optional tools exist as clean individual archives
        self.assertTrue((REPO_ROOT / "files" / "LPH_MultiPair_Quant_Radar.zip").is_file())
        self.assertTrue((REPO_ROOT / "files" / "LPH_ExtensionProbabilityMap_EA.zip").is_file())


class TestDocsAndNotebookLMPackages(unittest.TestCase):
    """Verify generated docs, illustrated PDFs, steering prompts, and downloadable packages."""

    def test_all_expected_packages_and_pdfs_exist_and_parse(self) -> None:
        idx_path = REPO_ROOT / "notebooklm_packages" / "index.json"
        self.assertTrue(idx_path.is_file())
        manifests = json.loads(idx_path.read_text(encoding="utf-8"))
        ids = {m["id"] for m in manifests}
        self.assertIn("universal-mt4-mt5-installation", ids)
        self.assertIn("lph-trendfib-volume-confluence", ids)
        self.assertIn("lph-gold-retrace-probability", ids)
        self.assertIn("lph-paxg-orderbook-dashboard", ids)
        self.assertGreaterEqual(len(manifests), 15)

        for m in manifests:
            pdir = REPO_ROOT / "notebooklm_packages" / m["id"]
            prompt = pdir / m["steering_prompt_file"]
            self.assertTrue(prompt.is_file())
            self.assertGreater(len(prompt.read_text(encoding="utf-8")), 200)

            pkg_zip = pdir / m["download_zip"]
            self.assertTrue(pkg_zip.is_file())

            pdf_sources = [s["file"] for s in m["sources"] if s["mime_type"] == "application/pdf"]
            self.assertEqual(len(pdf_sources), 1)
            reader = pypdf.PdfReader(str(pdir / pdf_sources[0]))
            self.assertGreaterEqual(len(reader.pages), 3)
            full_text = "\n".join(page.extract_text() or "" for page in reader.pages)
            self.assertGreater(len(full_text.strip()), 500)

        paxg_ev = json.loads((REPO_ROOT / "docs" / "generated" / "lph-paxg-orderbook-dashboard.evidence.json").read_text(encoding="utf-8"))
        self.assertIn("https://api.binance.com", paxg_ev["requires_webrequest_urls"])
        self.assertTrue(paxg_ev.get("fileSize", "").startswith("ZIP"))
        paxg_src = (REPO_ROOT / "notebooklm_packages" / "lph-paxg-orderbook-dashboard" / "01_source_lph-paxg-orderbook-dashboard.md").read_text(encoding="utf-8")
        self.assertNotIn("(``)", paxg_src)
        self.assertNotIn("mql5.com", paxg_src.lower())


class TestOfficialNotebookLMClient(unittest.TestCase):
    """Verify official Gemini Notebook Enterprise REST requests and CLI graceful fallback."""

    def test_upload_package_calls_official_discoveryengine_endpoints(self) -> None:
        calls: list[tuple[str, str, dict[str, str]]] = []

        def fake_urlopen(req, timeout=30):
            hdrs = {k.lower(): v for k, v in req.header_items()}
            calls.append((req.get_method(), req.full_url, hdrs))
            if req.full_url.endswith("/notebooks"):
                return _FakeHttpResponse({"notebookId": "nb-test-123", "name": "projects/1/locations/global/notebooks/nb-test-123"})
            return _FakeHttpResponse({"sourceId": {"id": "src-1"}})

        cfg = NotebookLMConfig(
            project_number="1234567890",
            project_id="lph-quant-engine-staging",
            location="global",
            endpoint_location="global",
            access_token="ya29.test-token",
        )
        client = GeminiNotebookEnterpriseClient(cfg, urlopen_fn=fake_urlopen)
        pkg_dir = REPO_ROOT / "notebooklm_packages" / "universal-mt4-mt5-installation"
        result = client.upload_package(pkg_dir, create_audio=True)

        self.assertEqual(result["notebook_id"], "nb-test-123")
        self.assertEqual(calls[0][1], "https://global-discoveryengine.googleapis.com/v1alpha/projects/1234567890/locations/global/notebooks")
        upload_calls = [c for c in calls if "sources:uploadFile" in c[1]]
        self.assertGreaterEqual(len(upload_calls), 2)
        for _, url, hdrs in upload_calls:
            self.assertIn("/upload/v1alpha/projects/1234567890/locations/global/notebooks/nb-test-123/sources:uploadFile", url)
            self.assertEqual(hdrs.get("x-goog-upload-protocol"), "raw")
            self.assertTrue(hdrs.get("x-goog-upload-file-name"))
        self.assertTrue(any(c[1].endswith("/notebooks/nb-test-123/audioOverviews") for c in calls))

    def test_cli_upload_falls_back_cleanly_when_api_disabled(self) -> None:
        buf = io.StringIO()
        disabled = PreflightStatus(
            gcloud_available=True,
            authenticated=True,
            project_id="lph-quant-engine-staging",
            project_number="123456",
            discoveryengine_enabled=False,
            api_upload_ready=False,
            reasons=["API disabled"],
        )
        with mock.patch("pipeline.build_all.preflight_check", return_value=disabled), mock.patch("sys.stdout", buf):
            rc = cli_main(["--upload-notebooklm", "--tool-id", "lph-trendfib-volume-confluence"])
        self.assertEqual(rc, 0)
        out = buf.getvalue()
        self.assertIn("[FALLBACK]", out)
        self.assertIn("lph-trendfib-volume-confluence_notebooklm_package.zip", out)
        self.assertIn("02_video_overview_steering_prompt.txt", out)


class TestIncomingReleaseWorkflow(unittest.TestCase):
    """End-to-end tests for incoming/ staging, compilation, preset checks, backups, and approval gate."""

    def _create_isolated_workspace(self, tmp_dir: Path) -> Path:
        ws = tmp_dir / "repo"
        ws.mkdir()
        shutil.copy2(REPO_ROOT / "tools.json", ws / "tools.json")
        (ws / "files").mkdir()
        for zname in ("LPH_MacroTechnical_MultiScanner.zip", "LPH_Auto_TrendFib_Volume_Confluence.zip"):
            shutil.copy2(REPO_ROOT / "files" / zname, ws / "files" / zname)
        shutil.copytree(REPO_ROOT / "assets", ws / "assets")
        shutil.copytree(REPO_ROOT / "docs", ws / "docs")
        (ws / "notebooklm_packages" / "universal-mt4-mt5-installation").mkdir(parents=True)
        shutil.copy2(
            REPO_ROOT / "notebooklm_packages" / "universal-mt4-mt5-installation" / "manifest.json",
            ws / "notebooklm_packages" / "universal-mt4-mt5-installation" / "manifest.json",
        )
        return ws

    @staticmethod
    def _stub_compiler_pass(src: Path, _inc: Path, out_bin_dir: Path, platform: str) -> CompileOutcome:
        bin_ext = ".ex5" if platform == "MT5" else ".ex4"
        out_bin_dir.mkdir(parents=True, exist_ok=True)
        bin_name = f"{src.stem}{bin_ext}"
        (out_bin_dir / bin_name).write_bytes(b"EX5_COMPILED_STUB")
        return CompileOutcome(
            source_file=src.name,
            platform=platform,
            compiler_used="MetaEditorStub",
            compiled_binary=bin_name,
            errors=0,
            warnings=0,
            status="PASSED",
            log_excerpt="Result: 0 errors, 0 warnings",
        )

    @staticmethod
    def _stub_compiler_fail(src: Path, _inc: Path, _out: Path, platform: str) -> CompileOutcome:
        return CompileOutcome(
            source_file=src.name,
            platform=platform,
            compiler_used="MetaEditorStub",
            compiled_binary=None,
            errors=2,
            warnings=0,
            status="FAILED",
            log_excerpt="error 256: undeclared identifier\nResult: 2 errors, 0 warnings",
        )

    def test_multiscanner_mt5_source_compiles_with_included_core(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            inc_dir = root / "inc"
            out_dir = root / "out"
            inc_dir.mkdir()
            out_dir.mkdir()

            with zipfile.ZipFile(REPO_ROOT / "files" / "LPH_MacroTechnical_MultiScanner.zip", "r") as zf:
                hdr_bytes = zf.read("LPH_MacroTechnical_MultiScanner/MT5/Include/LPH_MacroTechnical_Core.mqh")
                mq5_bytes = zf.read("LPH_MacroTechnical_MultiScanner/MT5/Indicators/LPH_MacroTechnical_MultiScanner_v1.mq5")

            self.assertIn(b"LphClassifyMacroForSymbol", mq5_bytes)
            (inc_dir / "LPH_MacroTechnical_Core.mqh").write_bytes(hdr_bytes)
            src_path = root / "LPH_MacroTechnical_MultiScanner_v1.mq5"
            src_path.write_bytes(mq5_bytes)

            if METAEDITOR5.is_file():
                res = _default_compiler_runner(src_path, inc_dir, out_dir, "MT5")
                self.assertEqual(res.status, "PASSED", res.log_excerpt)
                self.assertEqual(res.errors, 0, res.log_excerpt)
                self.assertTrue((out_dir / "LPH_MacroTechnical_MultiScanner_v1.ex5").is_file())

    def test_stage_blocks_compile_failure_and_refuses_promotion(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            ws = self._create_isolated_workspace(Path(td))
            inc = ws / "incoming" / "lph-trendfib-volume-confluence"
            inc.mkdir(parents=True)
            (inc / "LPH_Auto_TrendFib_Volume_Confluence_v1.mq5").write_text(
                '#property version "1.10"\nint OnInit(){ return broken_symbol; }\n',
                encoding="utf-8",
            )
            orig_bytes = (ws / "files" / "LPH_Auto_TrendFib_Volume_Confluence.zip").read_bytes()

            reports = stage_incoming_releases(ws, compiler_runner=self._stub_compiler_fail)
            self.assertEqual(len(reports), 1)
            self.assertEqual(reports[0]["status"], "BLOCKED_FIX_REQUIRED")
            self.assertEqual(reports[0]["compile_gate"], "FAILED")
            # Production ZIP remained untouched
            self.assertEqual((ws / "files" / "LPH_Auto_TrendFib_Volume_Confluence.zip").read_bytes(), orig_bytes)
            with self.assertRaises(ValueError):
                approve_staged_release(
                    ws,
                    "lph-trendfib-volume-confluence",
                    approved_by="owner",
                    runtime_verified="checked",
                )

    def test_approve_refuses_without_runtime_verification(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            ws = self._create_isolated_workspace(Path(td))
            inc = ws / "incoming" / "lph-trendfib-volume-confluence"
            inc.mkdir(parents=True)
            (inc / "LPH_Auto_TrendFib_Volume_Confluence_v1.mq5").write_text(
                '#property version "1.10"\ninput int InpLookbackBars = 200;\nint OnInit(){ return(0); }\n',
                encoding="utf-8",
            )
            stage_incoming_releases(ws, compiler_runner=self._stub_compiler_pass)
            with self.assertRaises(ValueError):
                approve_staged_release(
                    ws,
                    "lph-trendfib-volume-confluence",
                    approved_by="owner",
                    runtime_verified="   ",
                )

    def test_end_to_end_stage_and_approve_updates_only_target_product(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            ws = self._create_isolated_workspace(Path(td))
            inc = ws / "incoming" / "lph-macro-technical-multiscanner"
            inc.mkdir(parents=True)

            with zipfile.ZipFile(REPO_ROOT / "files" / "LPH_MacroTechnical_MultiScanner.zip", "r") as zf:
                mq5_text = zf.read(
                    "LPH_MacroTechnical_MultiScanner/MT5/Indicators/LPH_MacroTechnical_MultiScanner_v1.mq5"
                ).decode("utf-8", errors="replace")
            mq5_updated = mq5_text.replace('#property version   "1.00"', '#property version   "1.21"', 1)
            if '#property version   "1.21"' not in mq5_updated:
                mq5_updated = '#property version   "1.21"\n' + mq5_text
            (inc / "LPH_MacroTechnical_MultiScanner_v1.mq5").write_text(mq5_updated, encoding="utf-8")

            orig_macro_bytes = (ws / "files" / "LPH_MacroTechnical_MultiScanner.zip").read_bytes()
            orig_trendfib_bytes = (ws / "files" / "LPH_Auto_TrendFib_Volume_Confluence.zip").read_bytes()

            reports = stage_incoming_releases(ws, compiler_runner=self._stub_compiler_pass)
            self.assertEqual(len(reports), 1)
            rep = reports[0]
            self.assertEqual(rep["status"], "STAGED_AWAITING_APPROVAL")
            self.assertEqual(rep["dependency_gate"], "PASSED")
            self.assertEqual(rep["compile_gate"], "PASSED")
            self.assertEqual(rep["preset_gate"], "PASSED")
            self.assertTrue((ws / rep["staged_zip_rel"]).is_file())
            self.assertTrue((ws / rep["staged_doc_rel"]).is_file())
            self.assertTrue((ws / rep["staged_notebooklm_rel"]).is_file())
            # Production ZIP unchanged prior to approve
            self.assertEqual((ws / "files" / "LPH_MacroTechnical_MultiScanner.zip").read_bytes(), orig_macro_bytes)

            promoted = approve_staged_release(
                ws,
                "lph-macro-technical-multiscanner",
                approved_by="release-owner",
                runtime_verified="MT5 XAUUSD H1 loaded cleanly, 0 Journal errors",
            )
            self.assertEqual(promoted["status"], "APPROVED_PROMOTED_LOCALLY")
            # Backup preserved prior working archive
            backup_zip = ws / promoted["backup_dir_rel"] / "LPH_MacroTechnical_MultiScanner.zip"
            self.assertEqual(backup_zip.read_bytes(), orig_macro_bytes)
            # Target updated; unaffected sibling untouched
            self.assertNotEqual((ws / "files" / "LPH_MacroTechnical_MultiScanner.zip").read_bytes(), orig_macro_bytes)
            self.assertEqual((ws / "files" / "LPH_Auto_TrendFib_Volume_Confluence.zip").read_bytes(), orig_trendfib_bytes)
            # tools.json updated ONLY for target product
            tools = {t["id"]: t for t in json.loads((ws / "tools.json").read_text(encoding="utf-8"))}
            self.assertEqual(tools["lph-macro-technical-multiscanner"]["version"], "v1.21")
            self.assertFalse((ws / "incoming" / "lph-macro-technical-multiscanner").exists())
            self.assertTrue(any((ws / "incoming" / "_processed").rglob("LPH_MacroTechnical_MultiScanner_v1.mq5")))


class TestVideoPublishingWorkflow(unittest.TestCase):
    """Tests for NotebookLM video_incoming/ detection, validation, poster extraction, gate, and UI."""

    def test_video_stage_isolation_keeps_production_tools_json_untouched(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            ws = Path(td) / "repo"
            ws.mkdir()
            shutil.copy2(REPO_ROOT / "tools.json", ws / "tools.json")
            orig_bytes = (ws / "tools.json").read_bytes()
            vid_dir = ws / "video_incoming"
            vid_dir.mkdir()
            # Drop a small invalid MP4 just to confirm stage isolation writes ONLY to staging/
            (vid_dir / "LPH_Institutional_Zones_v1.mp4").write_bytes(b"NOT_AN_MP4")
            res = stage_video_releases(ws, check_remote_dedup=False)
            self.assertEqual(len(res["manifests"]), 1)
            self.assertEqual(res["manifests"][0]["product_id"], "lph-institutional-zones")
            self.assertEqual((ws / "tools.json").read_bytes(), orig_bytes)
            self.assertTrue((ws / "staging" / "lph-institutional-zones" / "video" / "tools.preview.json").is_file())

    def test_missing_mp4_is_reported_cleanly_and_upload_failure_keeps_tools_json_clean(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            ws = Path(td) / "repo"
            ws.mkdir()
            shutil.copy2(REPO_ROOT / "tools.json", ws / "tools.json")
            (ws / "files").mkdir()
            shutil.copy2(REPO_ROOT / "files" / "LPH_Institutional_Zones.zip", ws / "files" / "LPH_Institutional_Zones.zip")
            shutil.copytree(REPO_ROOT / "docs", ws / "docs")
            (ws / "video_incoming" / "lph-trendfib-volume-confluence").mkdir(parents=True)

            found, notes = discover_video_incoming(ws)
            self.assertEqual(found, {})
            self.assertTrue(any("lph-trendfib-volume-confluence" in n and "no `.mp4`" in n for n in notes))

            # Build the manifest inside the test workspace. Staging files are local-only.
            mp4_dir = ws / "video_incoming" / "lph-institutional-zones"
            mp4_dir.mkdir(parents=True)
            mp4 = mp4_dir / "LPH_Institutional_Zones_v1.mp4"
            mp4.write_bytes(b"\x00\x00\x00\x18ftypmp42dummy")
            meta = VideoMetadata(
                filename=mp4.name, file_size_bytes=mp4.stat().st_size, file_size_label=f"{mp4.stat().st_size} B",
                sha256=hashlib.sha256(mp4.read_bytes()).hexdigest(), md5_hex="0" * 32,
                duration_seconds=120.0, duration_formatted="2:00", width=1280, height=720,
                video_codec="h264", audio_codec="aac", fps=30.0, bitrate_kbps=2000, data_incomplete=False,
            )

            def mock_poster(_video, poster, **_kwargs):
                poster.write_bytes(b"JPG_POSTER")

            with mock.patch("pipeline.video_workflow.probe_mp4_metadata", return_value=meta), \
                 mock.patch("pipeline.video_workflow.extract_best_thumbnail", side_effect=mock_poster):
                staged = stage_video_releases(ws, check_remote_dedup=False)
            self.assertEqual(len(staged["manifests"]), 1)
            self.assertFalse(staged["manifests"][0]["blockers"])

            orig_tools_bytes = (ws / "tools.json").read_bytes()

            # Refuses without verification note
            with self.assertRaises(ValueError):
                approve_video_release(ws, "lph-institutional-zones", approved_by="owner", note=" ")
            self.assertEqual((ws / "tools.json").read_bytes(), orig_tools_bytes)

            # Failed upload leaves tools.json untouched and never creates broken links
            def failing_uploader(*_args, **_kwargs):
                raise RuntimeError("Simulated storage upload network outage")

            with self.assertRaises(RuntimeError):
                approve_video_release(
                    ws,
                    "lph-institutional-zones",
                    approved_by="owner",
                    note="verified",
                    uploader=failing_uploader,
                )
            self.assertEqual((ws / "tools.json").read_bytes(), orig_tools_bytes)

            # Successful approval uploads, verifies, backs up, updates ONLY target product, and archives MP4
            seen_uploads: list[str] = []

            def fake_uploader(local_file: Path, bucket: str, obj_path: str, ctype: str, sha: str):
                seen_uploads.append(f"{bucket}/{obj_path}|{ctype}|{sha[:8]}")
                return {
                    "uploaded": True,
                    "deduplicated": False,
                    "gs_uri": f"gs://{bucket}/{obj_path}",
                    "public_url": f"https://firebasestorage.googleapis.com/v0/b/{bucket}/o/fake?alt=media&token=test",
                }

            pub = approve_video_release(
                ws,
                "lph-institutional-zones",
                approved_by="release-owner",
                note="Previewed video + poster cleanly",
                uploader=fake_uploader,
            )
            self.assertEqual(pub["status"], "APPROVED_VIDEO_PUBLISHED")
            self.assertEqual(len(seen_uploads), 2)
            updated_tools = {t["id"]: t for t in json.loads((ws / "tools.json").read_text(encoding="utf-8"))}
            orig_tools = {t["id"]: t for t in json.loads(orig_tools_bytes.decode("utf-8"))}
            self.assertEqual(updated_tools["lph-institutional-zones"]["tutorialVideo"]["posterUrl"], "https://firebasestorage.googleapis.com/v0/b/lph-quant-engine-staging.firebasestorage.app/o/fake?alt=media&token=test")
            self.assertEqual(updated_tools["lph-extension-probability-map"], orig_tools["lph-extension-probability-map"])
            self.assertFalse((mp4_dir / "LPH_Institutional_Zones_v1.mp4").exists())
            self.assertTrue((ws / pub["archived_video_rel"]).is_file())
            self.assertTrue((ws / pub["backup_dir_rel"] / "previous_tutorial_video.json").is_file())

    def test_website_watch_tutorial_ui_and_no_autoplay(self) -> None:
        dl_html = (REPO_ROOT / "download.html").read_text(encoding="utf-8")
        gd_html = (REPO_ROOT / "godaddy-embed.html").read_text(encoding="utf-8")

        for html in (dl_html, gd_html):
            self.assertIn("Watch Tutorial", html)
            self.assertIn("controls playsinline", html)
            self.assertNotIn("autoplay", html.lower())
            self.assertIn("poster", html)
        self.assertIn("downloadBtn", dl_html)
        self.assertIn("watchTutorialBtn", dl_html)
        self.assertIn("lph-download", gd_html)
        self.assertIn("lph-watch", gd_html)

    def test_published_videos_branded_thumbnails_and_clean_archives(self) -> None:
        prod = {t["id"]: t for t in json.loads((REPO_ROOT / "tools.json").read_text(encoding="utf-8"))}

        # Branded product card artwork preserved on original entries
        self.assertTrue(prod["lph-extension-probability-map"]["imageUrl"].endswith("LPH_ExtensionProbabilityMap_Banner.jpg"))
        self.assertIn("img1.wsimg.com", prod["lph-institutional-zones"]["imageUrl"])
        self.assertIn("img1.wsimg.com", prod["lph-analysis-risk-utilities"]["imageUrl"])

        gd_html = (REPO_ROOT / "godaddy-embed.html").read_text(encoding="utf-8")
        self.assertIn("lph-thumb", gd_html)
        self.assertIn("tool.imageUrl", gd_html)
        self.assertIn("lphGuideVideoBtn", gd_html)

        # All 5 approved product tutorial videos & install guide published to Firebase Storage
        for vid_pid in (
            "lph-institutional-zones",
            "lph-extension-probability-map",
            "lph-gold-retrace-probability",
            "lph-computational-hedge-guard",
            "lph-macro-technical-multiscanner",
        ):
            tv = prod[vid_pid].get("tutorialVideo", {})
            self.assertTrue(str(tv.get("url", "")).startswith("https://firebasestorage.googleapis.com/"), vid_pid)
            self.assertTrue(str(tv.get("posterUrl", "")).startswith("https://firebasestorage.googleapis.com/"), vid_pid)
        self.assertNotIn("tutorialVideo", prod["lph-trendfib-volume-confluence"])

        vg_p = REPO_ROOT / "video_guides.json"
        self.assertTrue(vg_p.is_file())
        vg = json.loads(vg_p.read_text(encoding="utf-8"))
        self.assertTrue(
            vg.get("universal-mt4-mt5-installation", {}).get("url", "").startswith("https://firebasestorage.googleapis.com/")
        )

        # Confirm zero internal bots, harnesses, - Copy files, or quarantined candidates inside files/*.zip
        suspect = ("goldburst", "ut2", "ultimatetimebomb", "monday_gold", "candlebridge", "hgsafety", "v4_32", "v3_82", "v4.30", " - copy", "lphd1", "autotrader", "lotfix")
        for zp in sorted((REPO_ROOT / "files").glob("*.zip")):
            with zipfile.ZipFile(zp, "r") as zf:
                flagged = [n for n in zf.namelist() if any(tok in n.lower() for tok in suspect)]
                self.assertEqual(flagged, [], zp.name)


if __name__ == "__main__":
    unittest.main()

