# Copyright © LFV


import pytest


@pytest.mark.skip(reason="Need to check how a hatch plugin can be tested")
def test_hooks():
    pass


@pytest.mark.parametrize(
    "configured, expected",
    [
        (None, []),
        ("build/junit.xml", ["build/junit.xml"]),
        (["build/**/junit.xml"], ["build/**/junit.xml"]),
        (["a.xml", "b.xml"], ["a.xml", "b.xml"]),
    ],
)
def test_test_results_patterns_are_normalised_to_a_list(configured, expected):
    from reqstool_python_hatch_plugin.build_hooks.reqstool import ReqstoolBuildHook

    hook = ReqstoolBuildHook.__new__(ReqstoolBuildHook)
    hook._BuildHookInterface__config = {} if configured is None else {"test_results": configured}

    assert hook._get_test_result_patterns() == expected
