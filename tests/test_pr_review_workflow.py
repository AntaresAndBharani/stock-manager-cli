"""Static contract tests for the PR Review workflow and prompt."""

from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
PR_REVIEW_WORKFLOW = REPO_ROOT / ".github" / "workflows" / "pr-review.yml"
PR_REVIEW_PROMPT = REPO_ROOT / ".github" / "workflows" / "prompts" / "pr-review.md"


def test_pr_review_workflow_enables_opus_advisor_and_preserves_readonly_scope() -> None:
    content = PR_REVIEW_WORKFLOW.read_text(encoding="utf-8")

    assert content.count("uses: anthropics/claude-code-action@v1") == 3
    assert content.count('          settings: \'{"advisorModel": "opus"}\'') == 3
    assert (
        content.count(
            "--model claude-opus-5-5 --effort high --advisor opus "
            '--permission-mode dontAsk --allowedTools "Read" "Grep" "Glob" "Write" '
            '--disallowedTools "Agent,Task"'
        )
        == 3
    )
    assert "claude-sonnet-5" not in content
    assert "review_output.json" in content


def test_pr_review_prompt_documents_advisor_and_headless_constraints() -> None:
    prompt = PR_REVIEW_PROMPT.read_text(encoding="utf-8")

    assert "Advisor Mode Guidance (Opus Advisor)" in prompt
    assert "--advisor opus" in prompt
    assert "Headless CI Execution Constraints" in prompt
    assert "Agent" in prompt
    assert "review_output.json" in prompt
