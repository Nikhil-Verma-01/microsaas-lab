"""Unit and regression tests for Phase 3: Wedge Finder, MVP Designer, and GTM Evaluator."""
from __future__ import annotations

import json
import unittest
from unittest.mock import MagicMock, patch

from src.pipeline.gtm import evaluate_gtm
from src.pipeline.mvp import design_mvp
from src.pipeline.schema import (
    AlternativeType,
    CompetitorRecord,
    CompetitorResearch,
    CritiqueVerdict,
    GTMPlan,
    GTMVerdict,
    HostileCritique,
    MVPSpec,
    ProductArchetype,
    SearchIntent,
    SolutionHypothesis,
    UsageFrequency,
    WedgeAssessment,
    WedgeVerdict,
)
from src.pipeline.wedge import assess_wedge, format_canonical_wedge


class TestPipelinePhase3(unittest.TestCase):
    def setUp(self) -> None:
        self.hypothesis = SolutionHypothesis(
            opportunity_id="opp_test_001",
            cluster_id=0,
            solution_name="SpecSync Extension",
            archetype=ProductArchetype.IN_SITU_DEVFLOW,
            target_segment="Backend engineers designing REST APIs in VS Code",
            triggering_context="Writing OpenAPI YAML manually while coding FastAPI endpoints",
            replaced_workaround="Switching between browser Swagger Editor and local IDE",
            core_mechanism="In-editor live bi-directional linting and schema-to-route sync",
            why_incumbent_fails="Postman and Swagger Editor are out-of-band external web tools that require manual file export",
            key_assumptions=["Engineers write OpenAPI before implementation"],
            search_queries=["openapi vs code extension", "swagger live lint ide"],
            likely_failure_modes=["High maintenance keeping up with VS Code API changes"],
        )

        self.surviving_critique = HostileCritique(
            opportunity_id="opp_test_001",
            strongest_reasons_to_reject=["Incumbent extensions exist on VS Code Marketplace"],
            unsupported_assumptions=["Developers want bidirectional sync instead of code-first generation"],
            evidence_that_contradicts=[],
            likely_failure_modes=["Users disable extension if linting lags"],
            cheapest_test_to_disprove="Interview 5 API engineers about their daily OpenAPI editor",
            additional_research_needed=[],
            incumbent_absorption_risk="medium",
            commoditization_risk="low",
            workflow_friction_risk="low",
            verdict=CritiqueVerdict.SURVIVES_WITH_CONDITIONS,
        )

        self.rejected_critique = HostileCritique(
            opportunity_id="opp_test_001",
            strongest_reasons_to_reject=["Completely commoditized by free VS Code 42crunch OpenAPI extension"],
            unsupported_assumptions=["Willingness to pay exists for basic editor linting"],
            evidence_that_contradicts=["42crunch OpenAPI extension has 1M+ installs for free"],
            likely_failure_modes=["Zero developer conversion to paid plan"],
            cheapest_test_to_disprove="Check marketplace install numbers",
            additional_research_needed=[],
            incumbent_absorption_risk="high",
            commoditization_risk="high",
            workflow_friction_risk="low",
            verdict=CritiqueVerdict.REJECT,
        )

    def test_canonical_wedge_formatting(self) -> None:
        """Verify helper creates the exact canonical wedge sentence."""
        stmt = format_canonical_wedge(
            target_segment="Backend engineers",
            specific_job="sync OpenAPI specs to FastAPI code",
            context="local VS Code development",
            limitation="Swagger Editor requires browser export and context switching",
            advantage="live in-editor bi-directional route generation",
            friction="manual file export or cloud sync",
        )
        self.assertTrue(stmt.startswith("For Backend engineers who needs to sync OpenAPI specs"))
        self.assertIn("existing alternatives fail because", stmt)
        self.assertIn("This product provides", stmt)
        self.assertIn("without requiring manual file export or cloud sync", stmt)

    def test_hostile_critique_rejection_fast_gate(self) -> None:
        """Verify hostile critic REJECT verdict immediately kills the wedge without an LLM call."""
        mock_client = MagicMock()
        assessment = assess_wedge(
            hypothesis=self.hypothesis,
            competitors=None,
            critique=self.rejected_critique,
            client=mock_client,
            force=True,
        )
        self.assertIsNotNone(assessment)
        self.assertEqual(assessment.verdict, WedgeVerdict.NO_WEDGE)
        self.assertFalse(assessment.is_defensible)
        self.assertIn("Rejected in hostile critique", assessment.rejection_reason or "")
        # Client should never be called
        mock_client.chat.completions.create.assert_not_called()

    def test_anti_buzzword_wedge_detection(self) -> None:
        """Verify differentiation relying purely on buzzwords ('AI-powered', 'simpler') is rejected."""
        mock_client = MagicMock()
        mock_response = MagicMock()
        mock_response.choices = [
            MagicMock(
                message=MagicMock(
                    content=json.dumps({
                        "opportunity_id": "opp_test_001",
                        "target_segment": "Backend engineers",
                        "specific_job": "write specs",
                        "context": "local IDE",
                        "existing_alternative_failure": "Hard to use",
                        "evidence_for_gap": ["Users want simple"],
                        "proposed_differentiation": "AI-powered",  # BANNED BUZZWORD
                        "why_not_just_a_feature_label": "Because it has AI",
                        "reason_incumbent_might_not_solve": "They don't have this prompt",
                        "wedge_statement": "For devs, existing tools fail. We provide AI.",
                        "wedge_confidence_basis": "Assumption",
                        "critical_unknowns": [],
                        "is_defensible": True,
                        "verdict": "credible_wedge",
                    })
                )
            )
        ]
        mock_client.chat.completions.create.return_value = mock_response

        assessment = assess_wedge(
            hypothesis=self.hypothesis,
            competitors=None,
            critique=self.surviving_critique,
            client=mock_client,
            force=True,
        )
        self.assertIsNotNone(assessment)
        self.assertEqual(assessment.verdict, WedgeVerdict.NO_WEDGE)
        self.assertIn("Proposed differentiation relies purely on buzzwords", assessment.rejection_reason or "")

    def test_wedge_rejection_blocks_mvp_design(self) -> None:
        """Verify candidates with NO_WEDGE are immediately blocked from MVP design."""
        mock_client = MagicMock()
        rejected_wedge = WedgeAssessment(
            opportunity_id="opp_test_001",
            target_segment="Backend engineers",
            existing_alternative_failure="Market saturated",
            wedge_statement="No wedge exists.",
            is_defensible=False,
            verdict=WedgeVerdict.NO_WEDGE,
            rejection_reason="Market saturated",
        )
        mvp = design_mvp(
            hypothesis=self.hypothesis,
            wedge=rejected_wedge,
            client=mock_client,
            force=True,
        )
        self.assertIsNone(mvp)
        mock_client.chat.completions.create.assert_not_called()

    def test_mvp_scoping_enforces_non_features_and_estimates(self) -> None:
        """Verify MVP design output contains explicit non-features and time bounds."""
        mock_client = MagicMock()
        mock_response = MagicMock()
        mock_response.choices = [
            MagicMock(
                message=MagicMock(
                    content=json.dumps({
                        "opportunity_id": "opp_test_001",
                        "hypothesis_to_test": "FastAPI routes can be generated live from OpenAPI in VS Code",
                        "primary_user": "FastAPI backend engineer",
                        "trigger": "Saving openapi.yaml",
                        "core_workflow": "On save, parse openapi.yaml and scaffold missing route stubs in routes/",
                        "inputs": ["openapi.yaml file"],
                        "outputs": ["routes/api_stubs.py"],
                        "minimum_features": ["YAML AST parser", "Route stub generator", "VS Code on-save watcher"],
                        "explicit_non_features": [
                            "Multi-tenant SaaS dashboard",
                            "Team collaboration comments",
                            "Cloud hosting/sync",
                        ],
                        "acceptance_criteria": [
                            "Generates valid FastAPI code from OpenAPI 3.1 YAML in < 500ms",
                            "Passes flake8 and black linting",
                        ],
                        "success_metric": "Used by 10 independent developers in active repos",
                        "prebuild_validation_experiment": "CLI prototype run on 5 public openapi.yaml specs",
                        "frontend_estimate": "1 day (VS Code extension UI shell)",
                        "backend_estimate": "3 days (AST generator and watcher)",
                        "integration_estimate": "1 day",
                        "security_and_testing_estimate": "1 day",
                        "deployment_estimate": "1 day",
                        "total_estimate_range": "1-2 weeks",
                        "estimated_days": 7,
                        "maintenance_risks": ["OpenAPI spec version drift (3.0 vs 3.1)"],
                        "assumptions": ["Developers keep openapi.yaml in the repo root"],
                    })
                )
            )
        ]
        mock_client.chat.completions.create.return_value = mock_response

        valid_wedge = WedgeAssessment(
            opportunity_id="opp_test_001",
            target_segment="FastAPI backend engineers",
            existing_alternative_failure="Swagger Editor requires external browser context",
            wedge_statement="For FastAPI backend engineers, SpecSync provides in-editor live route generation.",
            is_defensible=True,
            verdict=WedgeVerdict.CREDIBLE_WEDGE,
        )

        mvp = design_mvp(
            hypothesis=self.hypothesis,
            wedge=valid_wedge,
            client=mock_client,
            force=True,
        )
        self.assertIsNotNone(mvp)
        self.assertGreaterEqual(len(mvp.explicit_non_features), 3)
        self.assertIn("Multi-tenant SaaS dashboard", mvp.explicit_non_features)
        self.assertLessEqual(mvp.estimated_days, 14)
        self.assertIn("1-2 weeks", mvp.total_estimate_range)

    def test_wedge_rejection_blocks_gtm_evaluation(self) -> None:
        """Verify candidates with NO_WEDGE are immediately blocked from GTM evaluation."""
        mock_client = MagicMock()
        rejected_wedge = WedgeAssessment(
            opportunity_id="opp_test_001",
            target_segment="Backend engineers",
            existing_alternative_failure="Market saturated",
            wedge_statement="No wedge exists.",
            is_defensible=False,
            verdict=WedgeVerdict.NO_WEDGE,
        )
        gtm = evaluate_gtm(
            hypothesis=self.hypothesis,
            wedge=rejected_wedge,
            client=mock_client,
            force=True,
        )
        self.assertIsNone(gtm)
        mock_client.chat.completions.create.assert_not_called()

    def test_gtm_evaluation_intent_and_unknowns(self) -> None:
        """Verify GTM evaluation correctly maps search intent, first experiment, and unknown variables."""
        mock_client = MagicMock()
        mock_response = MagicMock()
        mock_response.choices = [
            MagicMock(
                message=MagicMock(
                    content=json.dumps({
                        "opportunity_id": "opp_test_001",
                        "target_user_profile": "Python FastAPI developers using VS Code",
                        "top_distribution_channels": [
                            "VS Code Extension Marketplace",
                            "r/FastAPI subreddit",
                            "GitHub Topics (tag: openapi, fastapi)",
                        ],
                        "channel_specific_reasoning": "Developers search directly inside VS Code marketplace for 'FastAPI openapi'",
                        "exact_search_or_community_intents": [
                            "how to auto generate fastapi routes from openapi yaml",
                            "fastapi openapi vs code extension",
                        ],
                        "first_experiment": "Publish to VS Code Marketplace with 3-minute Loom video demo on r/FastAPI",
                        "experiment_cost_and_time": "$0 budget, 4 days",
                        "success_threshold": "20 installs and 3 GitHub issues filed within 7 days",
                        "first_100_users_path": "Marketplace organic discovery + weekly tutorial blog on dev.to",
                        "usage_frequency": "daily",
                        "search_intent": "utility",
                        "monetization_model": "Free OSS CLI / basic extension + paid team schema registry ($19/mo)",
                        "willingness_to_pay_evidence": "unknown - need to test if developers pay for team registry",
                        "required_search_or_ad_data": "unknown",
                        "key_economic_unknowns": ["Free-to-paid conversion rate for solo developers"],
                        "verdict": "conditional",
                    })
                )
            )
        ]
        mock_client.chat.completions.create.return_value = mock_response

        valid_wedge = WedgeAssessment(
            opportunity_id="opp_test_001",
            target_segment="FastAPI backend engineers",
            existing_alternative_failure="Swagger Editor requires external browser context",
            wedge_statement="For FastAPI backend engineers, SpecSync provides in-editor live route generation.",
            is_defensible=True,
            verdict=WedgeVerdict.CREDIBLE_WEDGE,
        )

        gtm = evaluate_gtm(
            hypothesis=self.hypothesis,
            wedge=valid_wedge,
            client=mock_client,
            force=True,
        )
        self.assertIsNotNone(gtm)
        self.assertEqual(gtm.search_intent, SearchIntent.UTILITY)
        self.assertEqual(gtm.usage_frequency, UsageFrequency.DAILY)
        self.assertEqual(gtm.verdict, GTMVerdict.CONDITIONAL)
        self.assertEqual(gtm.experiment_cost_and_time, "$0 budget, 4 days")
        self.assertIn("unknown", gtm.willingness_to_pay_evidence.lower())


if __name__ == "__main__":
    unittest.main()
