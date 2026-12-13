# Copyright (c) 2024 Microsoft Corporation.
# Licensed under the MIT License

from types import SimpleNamespace

from graphrag.query.context_builder.source_context import build_text_unit_context


def test_build_text_unit_context_does_not_mutate_input_and_is_deterministic():
    units = [
        SimpleNamespace(short_id=str(i), text=ch, attributes=None)
        for i, ch in enumerate("ABCDE")
    ]
    original_order = list(units)
    tokenizer = SimpleNamespace(num_tokens=len)

    ctx1, records1 = build_text_unit_context(
        units,
        tokenizer=tokenizer,
        max_context_tokens=30,
        random_state=86,
    )
    ctx2, records2 = build_text_unit_context(
        units,
        tokenizer=tokenizer,
        max_context_tokens=30,
        random_state=86,
    )

    assert units == original_order
    assert ctx1 == ctx2
    assert list(records1.keys()) == list(records2.keys())
    assert records1["sources"].equals(records2["sources"])
