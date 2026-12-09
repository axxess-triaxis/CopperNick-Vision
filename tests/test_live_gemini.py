"""Live test: the real Gemini API, through the agent's own client (coppernick.agent.build_client).

Skipped unless GEMINI_API_KEY is set, so the offline suite never calls the network. CI runs it with the
repository secret in .github/workflows/live-gemini.yml. It looks models up, which spends no tokens.
"""

from __future__ import annotations

import os

import pytest

from coppernick.agent import build_client
from coppernick.rag.embeddings import EMBEDDING_MODEL

pytestmark = pytest.mark.skipif(not os.environ.get("GEMINI_API_KEY"), reason="GEMINI_API_KEY not set; live Gemini test skipped")


def test_key_accepted_and_agent_and_embedding_models_served():
    client = build_client()
    agent_model = os.environ.get("COPPERNICK_GEMINI_MODEL", "gemini-3.8-flash")
    for name in (agent_model, EMBEDDING_MODEL):
        model = client.models.get(model=name)
        assert model.name.endswith(name)
