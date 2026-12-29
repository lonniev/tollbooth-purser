"""The composition skill as a caller meets it: an MCP resource and a prompt."""

import re

from fastmcp import Client

from purser_mcp import catalog, server

SKILL_URI = "skill://sponsor-a-person/SKILL.md"
PROMPT = "sponsor_a_person"

#: Purser tools the skill names, checked against the live tool list.
PURSER_TOOLS = (
    "purser_save_organization",
    "purser_save_member",
    "purser_save_project",
    "purser_assign_member",
    "purser_set_operators",
    "purser_record_funding",
    "purser_get_organization",
    "purser_funding_ledger",
)

#: Operator tools the skill names. Each Operator registers them through
#: ``register_standard_tools``; Purser's own prefixed copies prove the names.
OPERATOR_CAPABILITIES = (
    "request_peer_grant",
    "receive_peer_grant",
    "purchase_credits",
    "check_payment",
)


def _text(contents) -> str:
    parts = []
    for item in contents:
        text = getattr(item, "text", None)
        if text:
            parts.append(text)
    return "\n".join(parts)


def _prompt_text(result) -> str:
    chunks = []
    for message in result.messages:
        content = message.content
        text = getattr(content, "text", None)
        if text:
            chunks.append(text)
        elif isinstance(content, list):
            chunks.extend(getattr(part, "text", "") for part in content)
    return "\n".join(chunks)


async def test_the_composition_skill_is_served_as_a_resource_and_a_prompt():
    async with Client(server.mcp) as client:
        resources = await client.list_resources()
        uris = {str(resource.uri) for resource in resources}
        assert SKILL_URI in uris

        body = _text(await client.read_resource(SKILL_URI))
        assert "purser_save_member" in body
        assert "purser_save_project" in body
        assert "budget" in body.lower()
        assert "purser_assign_member" in body
        assert "purser_set_operators" in body
        assert "request_peer_grant" in body
        assert "purchase_credits" in body
        assert "purser_record_funding" in body
        assert "never holds or spends sats" in body

        prompts = await client.list_prompts()
        names = {prompt.name for prompt in prompts}
        assert PROMPT in names

        prompt = _prompt_text(await client.get_prompt(PROMPT))
        assert prompt == catalog.get_skill("sponsor-a-person")["body"]
        assert "never holds or spends sats" in prompt
        assert "purser_record_funding" in prompt


async def test_the_skill_names_only_real_tool_calls():
    skill = catalog.get_skill("sponsor-a-person")["body"]
    named = set(re.findall(r"`([a-z][a-z0-9_]+)`", skill))

    async with Client(server.mcp) as client:
        served = {tool.name for tool in await client.list_tools()}

    for name in PURSER_TOOLS:
        assert name in named
        assert name in served

    for capability in OPERATOR_CAPABILITIES:
        assert capability in named
        assert f"purser_{capability}" in served

    invented = {
        name for name in named
        if name.startswith("purser_") and name not in served
    }
    assert invented == set()
