from app.agent.graph import graph


def test_agent_returns_ranked_jobs():
    state = {
        "cv_text": "Python developer with APIs and backend experience.",
        "target_role": "Backend Engineer",
    }
    result = graph.invoke(state)

    assert "ranked_jobs" in result
    assert len(result["ranked_jobs"]) == 3
    assert result["ranked_jobs"][0]["score"] >= result["ranked_jobs"][-1]["score"]
    assert result["summary"]
