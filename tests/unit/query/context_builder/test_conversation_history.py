# Copyright (c) 2024 Microsoft Corporation.
# Licensed under the MIT License

"""Tests for ConversationHistory."""

from graphrag.query.context_builder.conversation_history import ConversationHistory


def test_to_qa_turns_ignores_mid_conversation_system_messages():
    history = ConversationHistory.from_list([
        {"role": "system", "content": "initial prompt"},
        {"role": "user", "content": "hello"},
        {"role": "system", "content": "switch locale"},
        {"role": "assistant", "content": "hi"},
    ])

    qa_turns = history.to_qa_turns()
    assert len(qa_turns) == 1
    assert qa_turns[0].user_query.content == "hello"
    assert qa_turns[0].get_answer_text() == "hi"
